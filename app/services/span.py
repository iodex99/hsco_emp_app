"""Periods longer than a month (owner, v1.17: "let the user select the period as per their liking like quarterly, half
yearly, yearly, everything, even if they want to see only certain month … also the reports generated").

A Span is the months the Overview (and its Excel / PDF) covers: one month, the financial-year quarter / half / year
(April–March) that contains it, every month in the app, or a custom from–to range. Only calculated months inside it
count. For a multi-month span each person's months are combined into one record (figures added up, averages
weighted by days present), so the Overview's definitions work unchanged over the whole period."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, timedelta
from types import SimpleNamespace
from typing import Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import MonthResult, Period

KINDS = {"m": "Month", "q": "Quarter", "h": "Half year", "y": "Year", "all": "All months", "custom": "Custom"}
CMP_WORD = {"m": "last month", "q": "previous quarter", "h": "previous half year", "y": "previous year",
            "all": "previous period", "custom": "previous period"}
FY_FIRST_MONTH = 4                       # Indian financial year: April–March
MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
# figures averaged (weighted by days present) instead of added up when months are combined
AVERAGED = {"avg_in_min", "avg_out_min", "avg_work_hours", "avg_late_min", "attendance_pct", "punctuality_pct",
            "utilisation_pct", "absence_pct", "attention_score"}
LAST = {"hours_per_day", "hours_from"}


def _ym(i: int) -> tuple[int, int]:
    return divmod(i, 12)[0], divmod(i, 12)[1] + 1


def _idx(y: int, m: int) -> int:
    return y * 12 + (m - 1)


def _parse(s: Optional[str]) -> Optional[tuple[int, int]]:
    try:
        y, m = str(s).split("-")[:2]
        y, m = int(y), int(m)
        return (y, m) if 1 <= m <= 12 and 2000 <= y <= 2100 else None
    except (ValueError, AttributeError):
        return None


def _fy(y: int, m: int) -> int:
    """First calendar year of the financial year a month belongs to (Oct 2026 → 2026, i.e. FY 2026-27)."""
    return y if m >= FY_FIRST_MONTH else y - 1


def _mlabel(a: tuple, b: tuple) -> str:
    if a == b:
        return f"{MON[a[1] - 1]} {a[0]}"
    if a[0] == b[0]:
        return f"{MON[a[1] - 1]}–{MON[b[1] - 1]} {a[0]}"
    return f"{MON[a[1] - 1]} {a[0]}–{MON[b[1] - 1]} {b[0]}"


@dataclass
class Span:
    kind: str
    first: tuple                    # (year, month) nominal start
    last: tuple                     # (year, month) nominal end
    periods: list = field(default_factory=list)      # calculated months inside, oldest first
    title: str = ""

    # --- what the pages and the workbook read (same names as a Period where they mean the same)
    @property
    def is_range(self) -> bool:
        return self.kind != "m"

    @property
    def months(self) -> int:
        return _idx(*self.last) - _idx(*self.first) + 1

    @property
    def start(self) -> date:
        return date(self.first[0], self.first[1], 1)

    @property
    def end(self) -> date:
        y, m = self.last
        return date(y + (m == 12), m % 12 + 1, 1) - timedelta(days=1)

    @property
    def year(self) -> int:
        return self.last[0]

    @property
    def month(self) -> int:
        return self.last[1]

    @property
    def key(self) -> str:
        return f"{self.first[0]:04d}-{self.first[1]:02d}~{self.last[0]:04d}-{self.last[1]:02d}"

    @property
    def label(self) -> str:
        return self.title or _mlabel(self.first, self.last)

    @property
    def status(self) -> str:
        return "FINALISED" if self.periods and all(p.status == "FINALISED" for p in self.periods) else "DRAFT"

    @property
    def cmp_word(self) -> str:
        return CMP_WORD.get(self.kind, "previous period")

    @property
    def query(self) -> str:
        """URL parameters that select this span again."""
        if self.kind == "custom" or self.kind == "all":
            return (f"span={self.kind}&from={self.first[0]:04d}-{self.first[1]:02d}"
                    f"&to={self.last[0]:04d}-{self.last[1]:02d}")
        return f"span={self.kind}&period={self.last[0]:04d}-{self.last[1]:02d}" if self.kind == "m" else \
            f"span={self.kind}&period={self.anchor}"

    anchor: str = ""                 # the month picked (period=…), kept for the selector

    @property
    def coverage(self) -> str:
        """'3 months' or '2 of 3 months calculated'."""
        n = len(self.periods)
        return f"{n} month{'s' if n != 1 else ''}" if n == self.months else f"{n} of {self.months} months calculated"

    def previous(self, db: Session) -> "Span":
        """The span of the same length just before (previous quarter / half / year / period)."""
        a = _idx(*self.first) - self.months
        b = _idx(*self.first) - 1
        sp = Span(self.kind, _ym(a), _ym(b))
        sp.periods = calculated(db, sp.first, sp.last)
        sp.title = _title(sp.kind, sp.first, sp.last)
        return sp


def calculated(db: Session, first: tuple, last: tuple) -> list:
    a, b = _idx(*first), _idx(*last)
    return [p for p in db.scalars(select(Period).where(Period.computed_at.is_not(None))
                                  .order_by(Period.year, Period.month)) if a <= _idx(p.year, p.month) <= b]


def _title(kind: str, first: tuple, last: tuple) -> str:
    rng = _mlabel(first, last)
    fy = _fy(*first)
    fyl = f"FY {fy}-{(fy + 1) % 100:02d}"
    if kind == "q":
        q = ((first[1] - FY_FIRST_MONTH) % 12) // 3 + 1
        return f"Q{q} {fyl} ({rng})"
    if kind == "h":
        return f"H{((first[1] - FY_FIRST_MONTH) % 12) // 6 + 1} {fyl} ({rng})"
    if kind == "y":
        return f"{fyl} ({rng})"
    if kind == "all":
        return f"All months ({rng})"
    return rng


def resolve(db: Session, period: Optional[Period], kind: Optional[str], frm: Optional[str] = None,
            to: Optional[str] = None) -> Span:
    """The span asked for in the URL: span=m|q|h|y|all|custom, period=YYYY-MM (the month it is built around),
    from / to = YYYY-MM (custom)."""
    kind = kind if kind in KINDS else "m"
    anchor = (period.year, period.month) if period else None
    if kind == "all":
        ps = calculated(db, (2000, 1), (2100, 12))
        if ps:
            first, last = (ps[0].year, ps[0].month), (ps[-1].year, ps[-1].month)
        else:
            kind, first = "m", anchor
            last = anchor
    elif kind == "custom":
        a, b = _parse(frm) or anchor, _parse(to) or anchor
        if a and b and _idx(*a) > _idx(*b):
            a, b = b, a
        first, last = a, b
        if first == last:
            kind = "m"
    elif kind in ("q", "h", "y") and anchor:
        y, m = anchor
        size = {"q": 3, "h": 6, "y": 12}[kind]
        off = (m - FY_FIRST_MONTH) % 12                       # months since the FY began
        a = _idx(_fy(y, m), FY_FIRST_MONTH) + (off // size) * size
        first, last = _ym(a), _ym(a + size - 1)
    else:
        kind, first, last = "m", anchor, anchor
    sp = Span(kind, first, last)
    sp.anchor = f"{anchor[0]:04d}-{anchor[1]:02d}" if anchor else ""
    sp.periods = calculated(db, first, last) if first else []
    sp.title = _title(kind, first, last) if first else ""
    return sp


def combine(datas: list[dict]) -> dict:
    """One record from a person's months: numbers added up, averages weighted by days present, the rest from the
    latest month."""
    out: dict = {}
    w_tot = sum((d.get("days_present") or 0) for d in datas) or 0
    for d in datas:
        for k, v in d.items():
            if k.startswith("_"):
                continue
            if isinstance(v, bool):
                out[k] = bool(out.get(k)) or v
            elif isinstance(v, (int, float)) and k not in LAST:
                if k in AVERAGED:
                    continue
                out[k] = round((out.get(k) or 0) + v, 4)
            else:
                out[k] = v
    for k in AVERAGED:
        vals = [(d.get(k), d.get("days_present") or 0) for d in datas if d.get(k) is not None]
        if vals:
            w = sum(x for _v, x in vals)
            out[k] = round(sum(v * x for v, x in vals) / w, 2) if w else round(sum(v for v, _x in vals) / len(vals), 2)
        elif any(k in d for d in datas):
            out[k] = None
    out["months"] = len(datas)
    out["_weight"] = w_tot
    return out


def combined_results(db: Session, periods: list, with_days: bool = True) -> list:
    """Each person's months of the span as one result (emp_no, name, group, data, days, flags), like MonthResult."""
    if not periods:
        return []
    from sqlalchemy.orm import defer
    q = select(MonthResult).where(MonthResult.period_id.in_([p.id for p in periods]))
    if not with_days:
        q = q.options(defer(MonthResult.days))
    order = {p.id: i for i, p in enumerate(periods)}
    by: dict = {}
    for r in sorted(db.scalars(q), key=lambda r: (r.emp_no, order[r.period_id])):
        by.setdefault(r.emp_no, []).append(r)
    out = []
    for emp, rows in sorted(by.items()):
        last = rows[-1]
        flags, seen = [], {}
        for r in rows:
            for f in r.flags or []:
                if f["code"] in seen:
                    seen[f["code"]]["months"] += 1
                else:
                    seen[f["code"]] = {**f, "months": 1}
                    flags.append(seen[f["code"]])
        for f in flags:
            if f["months"] > 1:
                f["message"] = f"{f.get('message', '')} (in {f['months']} months)".strip()
        days = [dd for r in rows for dd in (r.days or [])] if with_days else []
        out.append(SimpleNamespace(emp_no=emp, name=last.name, group=last.group, location=last.location,
                                   category=last.category, data=combine([r.data for r in rows]), days=days,
                                   flags=flags, period_id=last.period_id))
    return out
