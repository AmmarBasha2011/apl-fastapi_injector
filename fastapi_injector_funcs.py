"""مولّد تلقائياً — مكتبة fastapi_injector لـ APL.

مكتبة fastapi_injector للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastapi_injector، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTAPI_INJECTOR_FUNCS = {
    "فاستابي_ينجيكتور_اتاتش_اتاتش_ينجيكتور": "fastapi_injector.attach.attach_injector",
    "فاستابي_ينجيكتور_اتاتش_جلب_ينجيكتور_ينستانك": "fastapi_injector.attach.get_injector_instance",
    "فاستابي_ينجيكتور_يكسيبتيونس_ريكويست_سكوب_خطأ": "fastapi_injector.exceptions.RequestScopeError",
    "فاستابي_ينجيكتور_يكسيبتيونس_ينجيكتور_نوت_اتاتشيد": "fastapi_injector.exceptions.InjectorNotAttached",
    "فاستابي_ينجيكتور_ينجيكتيد_تزامن_ينجيكتيد": "fastapi_injector.injected.SyncInjected",
    "فاستابي_ينجيكتور_ينجيكتيد_ينجيكتيد": "fastapi_injector.injected.Injected",
}

FASTAPI_INJECTOR_CONSTS = {
}

IMPORT_MODULES = ['fastapi_injector', 'fastapi_injector.attach', 'fastapi_injector.exceptions', 'fastapi_injector.injected', 'fastapi_injector.request_scope']
IMPORT_CHECK = r"(?<![\w.])(?:fastapi_injector)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTAPI_INJECTOR_HELP = [
    "# fastapi_injector - مكتبة fastapi_injector للغة APL",
]

_FASTAPI_INJECTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastapi_injector_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTAPI_INJECTOR_CONSTS:
        return FASTAPI_INJECTOR_CONSTS[word]
    if word in FASTAPI_INJECTOR_FUNCS:
        return FASTAPI_INJECTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTAPI_INJECTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTAPI_INJECTOR_TOKEN.sub(_fastapi_injector_replace, text)
