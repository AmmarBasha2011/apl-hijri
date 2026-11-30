"""Known conversions and round trips. Usage: python test_hijri.py"""
import datetime
import sys
import hijri_funcs as h

ok = True


def check(name, cond):
    global ok
    print(("PASS  " if cond else "FAIL  ") + name)
    ok = ok and cond


check("1 Muharram 1445 = 2023-07-19", h.هجري_من_ميلادي(2023, 7, 19) == (1445, 1, 1))
check("1 Ramadan 1445 = 2024-03-11", h.هجري_من_ميلادي(2024, 3, 11) == (1445, 9, 1))
check("hijri to gregorian", h.ميلادي_من_هجري(1445, 9, 1) == datetime.date(2024, 3, 11))
bad = 0
day = datetime.date(1990, 1, 1)
for _ in range(40000):
    y, m, d = h.هجري_من_ميلادي(day)
    if h.ميلادي_من_هجري(y, m, d) != day or not (1 <= m <= 12 and 1 <= d <= 30):
        bad += 1
    day += datetime.timedelta(days=1)
check("round trip over 40000 days", bad == 0)
check("format", h.نسّق_هجري(1445, 9, 1) == "1 رمضان 1445 هـ")
check("format accepts the tuple", h.نسّق_هجري(h.هجري_من_ميلادي(2024, 3, 11)) == "1 رمضان 1445 هـ")
check("month name", h.اسم_شهر_هجري(12) == "ذو الحجة")
check("month length is 29 or 30", all(h.عدد_ايام_شهر_هجري(1445, m) in (29, 30) for m in range(1, 13)))
check("year length is 354 or 355", sum(h.عدد_ايام_شهر_هجري(1445, m) for m in range(1, 13)) in (354, 355))
for args in ((1445, 13, 1), (1445, 2, 31)):
    try:
        h.ميلادي_من_هجري(*args)
        check("bad date %r refused" % (args,), False)
    except ValueError:
        check("bad date %r refused" % (args,), True)
sys.exit(0 if ok else 1)
