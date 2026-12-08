"""مولّد تلقائياً — مكتبة loguru_wrapper لـ APL.

مكتبة loguru_wrapper للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية loguru_wrapper، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LOGURU_WRAPPER_FUNCS = {
    "لوجورو_غلاف_جلب_فرام_اسم_قائمة": "loguru_wrapper.get_frame_name_list",
    "لوجورو_غلاف_غلاف_لوجورو_غلاف": "loguru_wrapper.wrapper.LoguruWrapper",
    "لوجورو_غلاف_غلاف_لوجورو_غلاف_استثناء": "loguru_wrapper.wrapper.LoguruWrapper.exception",
    "لوجورو_غلاف_غلاف_لوجورو_غلاف_ترانسفورم_ارجس": "loguru_wrapper.wrapper.LoguruWrapper.transform_args",
    "لوجورو_غلاف_غلاف_لوجورو_غلاف_خطأ": "loguru_wrapper.wrapper.LoguruWrapper.error",
    "لوجورو_غلاف_غلاف_لوجورو_غلاف_دو_سجل": "loguru_wrapper.wrapper.LoguruWrapper.do_log",
    "لوجورو_غلاف_غلاف_لوجورو_غلاف_ديبوج": "loguru_wrapper.wrapper.LoguruWrapper.debug",
    "لوجورو_غلاف_غلاف_لوجورو_غلاف_ستروكتوريد": "loguru_wrapper.wrapper.LoguruWrapper.structured",
    "لوجورو_غلاف_غلاف_لوجورو_غلاف_سوكسيس": "loguru_wrapper.wrapper.LoguruWrapper.success",
    "لوجورو_غلاف_غلاف_لوجورو_غلاف_كالير_اسم": "loguru_wrapper.wrapper.LoguruWrapper.caller_name",
    "لوجورو_غلاف_غلاف_لوجورو_غلاف_كالير_سطر": "loguru_wrapper.wrapper.LoguruWrapper.caller_line",
    "لوجورو_غلاف_غلاف_لوجورو_غلاف_كريتيكال": "loguru_wrapper.wrapper.LoguruWrapper.critical",
    "لوجورو_غلاف_غلاف_لوجورو_غلاف_كسول_لوجير": "loguru_wrapper.wrapper.LoguruWrapper.lazy_logger",
    "لوجورو_غلاف_غلاف_لوجورو_غلاف_ماك_لامبدا": "loguru_wrapper.wrapper.LoguruWrapper.make_lambda",
    "لوجورو_غلاف_غلاف_لوجورو_غلاف_معلومات": "loguru_wrapper.wrapper.LoguruWrapper.info",
    "لوجورو_غلاف_غلاف_لوجورو_غلاف_مودول_اسم": "loguru_wrapper.wrapper.LoguruWrapper.module_name",
    "لوجورو_غلاف_غلاف_لوجورو_غلاف_وارنينج": "loguru_wrapper.wrapper.LoguruWrapper.warning",
    "لوجورو_غلاف_لوجورو": "loguru_wrapper.loguru",
    "لوجورو_غلاف_لوجورو_إعداد_لوجورو_إعداد": "loguru_wrapper.loguru_config.LoguruConfig",
}

LOGURU_WRAPPER_CONSTS = {
    "لوجورو_غلاف_TYPE_تشيكينج": "loguru_wrapper.TYPE_CHECKING",
    "لوجورو_غلاف_غلاف_TYPE_تشيكينج": "loguru_wrapper.wrapper.TYPE_CHECKING",
}

IMPORT_MODULES = ['loguru_wrapper', 'loguru_wrapper.loguru_config', 'loguru_wrapper.wrapper']
IMPORT_CHECK = r"(?<![\w.])(?:loguru_wrapper)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LOGURU_WRAPPER_HELP = [
    "# loguru_wrapper - مكتبة loguru_wrapper للغة APL",
]

_LOGURU_WRAPPER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _loguru_wrapper_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LOGURU_WRAPPER_CONSTS:
        return LOGURU_WRAPPER_CONSTS[word]
    if word in LOGURU_WRAPPER_FUNCS:
        return LOGURU_WRAPPER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LOGURU_WRAPPER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LOGURU_WRAPPER_TOKEN.sub(_loguru_wrapper_replace, text)
