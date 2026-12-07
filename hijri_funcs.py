"""مولّد تلقائياً — مكتبة hijri لـ APL.

مكتبة hijri: التاريخ الهجري والميلادي بالعربي.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hijridate، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HIJRI_FUNCS = {
    "hijri_كونفيرت_جريجوريان": "hijridate.convert.Gregorian",
    "hijri_كونفيرت_جريجوريان_إلى_جوليان": "hijridate.convert.Gregorian.to_julian",
    "hijri_كونفيرت_جريجوريان_إلى_هيجري": "hijridate.convert.Gregorian.to_hijri",
    "hijri_كونفيرت_جريجوريان_داتيتوبل": "hijridate.convert.Gregorian.datetuple",
    "hijri_كونفيرت_جريجوريان_دميفورمات": "hijridate.convert.Gregorian.dmyformat",
    "hijri_كونفيرت_جريجوريان_شهر_اسم": "hijridate.convert.Gregorian.month_name",
    "hijri_كونفيرت_جريجوريان_فرومدات": "hijridate.convert.Gregorian.fromdate",
    "hijri_كونفيرت_جريجوريان_نوتاتيون": "hijridate.convert.Gregorian.notation",
    "hijri_كونفيرت_جريجوريان_يوم_اسم": "hijridate.convert.Gregorian.day_name",
    "hijri_كونفيرت_هيجري": "hijridate.convert.Hijri",
    "hijri_كونفيرت_هيجري_إلى_جريجوريان": "hijridate.convert.Hijri.to_gregorian",
    "hijri_كونفيرت_هيجري_إلى_جوليان": "hijridate.convert.Hijri.to_julian",
    "hijri_كونفيرت_هيجري_تودي": "hijridate.convert.Hijri.today",
    "hijri_كونفيرت_هيجري_داتيتوبل": "hijridate.convert.Hijri.datetuple",
    "hijri_كونفيرت_هيجري_دميفورمات": "hijridate.convert.Hijri.dmyformat",
    "hijri_كونفيرت_هيجري_سنة_طول": "hijridate.convert.Hijri.year_length",
    "hijri_كونفيرت_هيجري_شهر_اسم": "hijridate.convert.Hijri.month_name",
    "hijri_كونفيرت_هيجري_شهر_طول": "hijridate.convert.Hijri.month_length",
    "hijri_كونفيرت_هيجري_فروميسوفورمات": "hijridate.convert.Hijri.fromisoformat",
    "hijri_كونفيرت_هيجري_نوتاتيون": "hijridate.convert.Hijri.notation",
    "hijri_كونفيرت_هيجري_ويكدي": "hijridate.convert.Hijri.weekday",
    "hijri_كونفيرت_هيجري_يسوفورمات": "hijridate.convert.Hijri.isoformat",
    "hijri_كونفيرت_هيجري_يسويكدي": "hijridate.convert.Hijri.isoweekday",
    "hijri_كونفيرت_هيجري_يوم_اسم": "hijridate.convert.Hijri.day_name",
    "hijri_لوكاليس_ارابيك_لغة": "hijridate.locales.ArabicLocale",
    "hijri_لوكاليس_بينجالي_لغة": "hijridate.locales.BengaliLocale",
    "hijri_لوكاليس_توركيش_لغة": "hijridate.locales.TurkishLocale",
    "hijri_لوكاليس_جلب_لغة": "hijridate.locales.get_locale",
    "hijri_لوكاليس_لغة": "hijridate.locales.Locale",
    "hijri_لوكاليس_لغة_جريجوريان_شهر_اسم": "hijridate.locales.Locale.gregorian_month_name",
    "hijri_لوكاليس_لغة_شهر_اسم": "hijridate.locales.Locale.month_name",
    "hijri_لوكاليس_لغة_يوم_اسم": "hijridate.locales.Locale.day_name",
    "hijri_لوكاليس_ينجليش_لغة": "hijridate.locales.EnglishLocale",
    "hijri_هيلبيرس_ترتيبي_إلى_جدن": "hijridate.helpers.ordinal_to_jdn",
    "hijri_هيلبيرس_جدن_إلى_ترتيبي": "hijridate.helpers.jdn_to_ordinal",
    "hijri_هيلبيرس_جدن_إلى_رجد": "hijridate.helpers.jdn_to_rjd",
    "hijri_هيلبيرس_رجد_إلى_جدن": "hijridate.helpers.rjd_to_jdn",
}

HIJRI_CONSTS = {
    "hijri_ومالكورا_HIJRI_وفسيت": "hijridate.ummalqura.HIJRI_OFFSET",
}

IMPORT_MODULES = ['hijridate', 'hijridate.convert', 'hijridate.helpers', 'hijridate.locales', 'hijridate.ummalqura']
IMPORT_CHECK = r"(?<![\w.])(?:hijridate)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HIJRI_HELP = [
    "# hijri - مكتبة hijri: التاريخ الهجري والميلادي بالعربي",
]

_HIJRI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hijri_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HIJRI_CONSTS:
        return HIJRI_CONSTS[word]
    if word in HIJRI_FUNCS:
        return HIJRI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HIJRI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HIJRI_TOKEN.sub(_hijri_replace, text)
