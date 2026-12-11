"""مولّد تلقائياً — مكتبة cua لـ APL.

مكتبة cua للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cua، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CUA_FUNCS = {
    "كوا_اوتو": "cua.auto",
    "كوا_بلان_حد_خطأ": "cua.PlanLimitError",
    "كوا_بلان_حد_خطأ_فروم_خطأ": "cua.PlanLimitError.from_error",
    "كوا_تيليميتري_ديسابل": "cua.telemetry.disable",
    "كوا_تيليميتري_ريسيت_يد": "cua.telemetry.reset_id",
    "كوا_تيليميتري_ستاتوس": "cua.telemetry.status",
    "كوا_تيليميتري_ستشيما": "cua.telemetry.schema",
    "كوا_تيليميتري_شو_آخر": "cua.telemetry.show_last",
    "كوا_تيليميتري_ينابل": "cua.telemetry.enable",
    "كوا_كونيكت": "cua.connect",
    "كوا_يماجيس_يماج": "cua.images.Image",
    "كوا_يماجيس_يماج_ريسولف": "cua.images.Image.resolve",
    "كوا_يماجيس_يماج_فروم_ريجيستري": "cua.images.Image.from_registry",
    "كوا_يماجيس_يماج_لينوكس": "cua.images.Image.linux",
    "كوا_يماجيس_يماج_ماكوس": "cua.images.Image.macos",
    "كوا_يماجيس_يماج_نوافذ": "cua.images.Image.windows",
    "كوا_يماجيس_يماج_ومارتشي": "cua.images.Image.omarchy",
    "كوا_يمبيديد": "cua.embedded",
}

CUA_CONSTS = {
}

IMPORT_MODULES = ['cua', 'cua.images', 'cua.telemetry']
IMPORT_CHECK = r"(?<![\w.])(?:cua)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CUA_HELP = [
    "# cua - مكتبة cua للغة APL",
]

_CUA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cua_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CUA_CONSTS:
        return CUA_CONSTS[word]
    if word in CUA_FUNCS:
        return CUA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CUA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CUA_TOKEN.sub(_cua_replace, text)
