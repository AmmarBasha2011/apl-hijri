"""
APL - hijri: التاريخ الهجري والميلادي.

    هجري_اليوم()                        (1448, 6, 19)
    هجري_من_ميلادي(2026, 11, 30)        (1448, 6, 19)
    ميلادي_من_هجري(1445, 9, 1)          تاريخ ميلادي: 2024-03-11
    نسّق_هجري(1448, 6, 19)              "19 جمادى الآخرة 1448 هـ"
    اسم_شهر_هجري(9)                     "رمضان"
    عدد_ايام_شهر_هجري(1445, 9)          29 أو 30

ملاحظة: ده التقويم الحسابي (الجدولي). ممكن يختلف يوم واحد عن الرؤية الفعلية
أو عن تقويم أم القرى، فمتعتمدش عليه في موعد شرعي (رمضان، العيد) من غير تأكيد.
"""
import datetime as _dt
import math as _math

_MONTHS = ["محرم", "صفر", "ربيع الأول", "ربيع الآخر", "جمادى الأولى", "جمادى الآخرة",
           "رجب", "شعبان", "رمضان", "شوال", "ذو القعدة", "ذو الحجة"]
_EPOCH = 1948439          # chosen so that 1 محرم 1 هـ is JDN 1948440
_ORD_TO_JDN = 1721425     # date.toordinal() + this = Julian day number


def _to_jdn(year, month, day):
    return day + _math.ceil(29.5 * (month - 1)) + (year - 1) * 354 + (3 + 11 * year) // 30 + _EPOCH


def _from_jdn(jdn):
    year = (30 * (jdn - _EPOCH) + 10646) // 10631
    while _to_jdn(year, 1, 1) > jdn:        # the estimate can be one year off at a boundary
        year -= 1
    while _to_jdn(year + 1, 1, 1) <= jdn:
        year += 1
    month = 12
    while month > 1 and _to_jdn(year, month, 1) > jdn:
        month -= 1
    return year, month, jdn - _to_jdn(year, month, 1) + 1


def _check(year, month, day):
    if not (1 <= month <= 12):
        raise ValueError("رقم الشهر الهجري من 1 لـ 12")
    if not (1 <= day <= عدد_ايام_شهر_هجري(year, month)):
        raise ValueError("اليوم %d مش موجود في الشهر %d من سنة %d هـ" % (day, month, year))


def عدد_ايام_شهر_هجري(سنة, شهر):
    """29 أو 30 يوم."""
    if not (1 <= شهر <= 12):
        raise ValueError("رقم الشهر الهجري من 1 لـ 12")
    return _to_jdn(سنة + (شهر == 12), 1 if شهر == 12 else شهر + 1, 1) - _to_jdn(سنة, شهر, 1)


def هجري_من_ميلادي(سنة, شهر=None, يوم=None):
    """(سنة, شهر, يوم) هجري. ممكن تدّيها تاريخ جاهز: هجري_من_ميلادي(تاريخ)."""
    if isinstance(سنة, _dt.date):
        day = سنة
    else:
        day = _dt.date(سنة, شهر, يوم)
    return _from_jdn(day.toordinal() + _ORD_TO_JDN)


def ميلادي_من_هجري(سنة, شهر, يوم):
    """التاريخ الميلادي (datetime.date)."""
    _check(سنة, شهر, يوم)
    return _dt.date.fromordinal(_to_jdn(سنة, شهر, يوم) - _ORD_TO_JDN)


def هجري_اليوم():
    return هجري_من_ميلادي(_dt.date.today())


def اسم_شهر_هجري(رقم):
    if not (1 <= رقم <= 12):
        raise ValueError("رقم الشهر الهجري من 1 لـ 12")
    return _MONTHS[رقم - 1]


def نسّق_هجري(سنة, شهر=None, يوم=None):
    """"19 جمادى الآخرة 1448 هـ". ممكن تدّيها الثلاثية اللي رجعت من هجري_من_ميلادي."""
    if isinstance(سنة, tuple):
        سنة, شهر, يوم = سنة
    _check(سنة, شهر, يوم)
    return "%d %s %d هـ" % (يوم, _MONTHS[شهر - 1], سنة)


HIJRI_FUNCS = {n: "_apl_hijri." + n for n in (
    "عدد_ايام_شهر_هجري", "هجري_من_ميلادي", "ميلادي_من_هجري", "هجري_اليوم", "اسم_شهر_هجري", "نسّق_هجري")}
HIJRI_PATTERN = r"(?<![\w.\u0600-\u06FF])(" + "|".join(sorted(HIJRI_FUNCS, key=len, reverse=True)) + r")\s*\("

HIJRI_HELP = [
    "# hijri - التاريخ الهجري",
    "هجري_اليوم()                       - (سنة, شهر, يوم) هجري",
    "هجري_من_ميلادي(2026, 11, 30)       - تحويل ميلادي لهجري",
    "ميلادي_من_هجري(1445, 9, 1)         - تحويل هجري لميلادي",
    "نسّق_هجري(1448, 6, 19)             - نص التاريخ",
    "اسم_شهر_هجري(9) / عدد_ايام_شهر_هجري(سنة, شهر)",
]

IMPORT_CHECK = r"_apl_hijri\."
IMPORT_STATEMENT = ("from core.libraries import registry as _apl_reg; "
                    "_apl_hijri = _apl_reg.module(next(e for e in _apl_reg.entries() if e['module'] == 'hijri_funcs'))")
