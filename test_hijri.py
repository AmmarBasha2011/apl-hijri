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
for _ in range(30000):
    y, m, d = h.هجري_من_ميلادي(day)
    if h.ميلادي_من_هجري(y, m, d) != day or not (1 <= m <= 12 and 1 <= d <= 30):
        bad += 1
    day += datetime.timedelta(days=1)
check("round trip over 30000 days (default mode)", bad == 0)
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

# Umm al-Qura mode (the default) and the fast tabular mode
check("default is Umm al-Qura", h.هجري_من_ميلادي(2024, 3, 11) == h.هجري_من_ميلادي(2024, 3, 11, نوع="ام_القرى") == (1445, 9, 1))
check("1 Shawwal 1445 = 2024-04-10 (Umm al-Qura)", h.ميلادي_من_هجري(1445, 10, 1) == datetime.date(2024, 4, 10))
check("1 Muharram 1447 = 2025-06-26 (Umm al-Qura)", h.ميلادي_من_هجري(1447, 1, 1) == datetime.date(2025, 6, 26))
check("the two modes can differ by a day", any(
    h.هجري_من_ميلادي(datetime.date(2024, 1, 1) + datetime.timedelta(days=i))
    != h.هجري_من_ميلادي(datetime.date(2024, 1, 1) + datetime.timedelta(days=i), نوع="جدولي") for i in range(400)))
(first_h, first_g), (last_h, last_g) = h.مدى_ام_القرى()
check("range is 1343-01-01 .. 1500-12-30", first_h == (1343, 1, 1) and last_h == (1500, 12, 30))
check("range in Gregorian", first_g == datetime.date(1924, 8, 1) and last_g == datetime.date(2077, 11, 16))
bad = 0
day = first_g
while day <= last_g:
    y, m, d = h.هجري_من_ميلادي(day)
    if h.ميلادي_من_هجري(y, m, d) != day:
        bad += 1
    day += datetime.timedelta(days=1)
check("Umm al-Qura round trip over the whole range", bad == 0)
for fn in (lambda: h.هجري_من_ميلادي(1900, 1, 1), lambda: h.هجري_من_ميلادي(2100, 1, 1), lambda: h.ميلادي_من_هجري(1600, 1, 1)):
    try:
        fn()
        check("out of range refused", False)
    except ValueError as error:
        check("out of range refused with a pointer to جدولي", "جدولي" in str(error))
check("tabular works outside the range", h.هجري_من_ميلادي(2100, 1, 1, نوع="جدولي")[0] > 1500)
try:
    h.هجري_اليوم(نوع="غلط")
    check("unknown kind refused", False)
except ValueError:
    check("unknown kind refused", True)
sys.exit(0 if ok else 1)
