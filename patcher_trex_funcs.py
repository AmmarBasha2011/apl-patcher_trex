"""مولّد تلقائياً — مكتبة patcher_trex لـ APL.

مكتبة patchtool للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية patchtool، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PATCHER_TREX_FUNCS = {
    "باتشتول_أضف_كومينتس": "patchtool.addComments",
    "باتشتول_اكلم_أضف_كومينتس": "patchtool.acllm.AddComments",
    "باتشتول_اكلم_اكتب_ين_ملف": "patchtool.acllm.writeInFile",
    "باتشتول_اكلم_جلب_تيست_كود": "patchtool.acllm.get_test_code",
    "باتشتول_اكلم_فول_ملف": "patchtool.acllm.full_file",
    "باتشتول_اكلم_كويري": "patchtool.acllm.Query",
    "باتشتول_اكلم_موديف": "patchtool.acllm.modif",
    "باتشتول_اكلم_يكستراكت_راو_كود": "patchtool.acllm.extract_raw_code",
    "باتشتول_اكلم_يكسيكوت_اند_ريتورن": "patchtool.acllm.execute_and_return",
    "باتشتول_سوس_جلب_تيست_كود": "patchtool.sos.get_test_code",
    "باتشتول_سوس_جلب_ورلس": "patchtool.sos.get_urls",
    "باتشتول_سوس_سو": "patchtool.sos.sso",
    "باتشتول_سوس_ماك_ريكويست": "patchtool.sos.make_request",
    "باتشتول_سوس_مين": "patchtool.sos.main",
    "باتشتول_سوس_يكستراكت_اري_فروم_نص": "patchtool.sos.extract_array_from_string",
    "باتشتول_سوس_يكستراكت_اوتبوت_ميساج": "patchtool.sos.extract_output_message",
    "باتشتول_سوس_يكستراكت_خطأ_ميساج": "patchtool.sos.extract_error_message",
    "باتشتول_سوس_يكسيكوت_اند_ريتورن": "patchtool.sos.execute_and_return",
    "باتشتول_سيرتشير": "patchtool.searcherr",
    "باتشتول_فونك_إنشاء_اند_اكتب_ملف": "patchtool.func.create_and_write_file",
    "باتشتول_فونك_جلب_كومبيلير": "patchtool.func.get_compiler",
    "باتشتول_فونك_نوع_من_ملف": "patchtool.func.typeOfFile",
    "باتشتول_فيكس": "patchtool.fix",
    "باتشتول_كويري": "patchtool.query",
    "باتشتول_لم_اوتو_كوريكت_كويري": "patchtool.llm.autoCorrect_query",
    "باتشتول_لم_ماك_كويري": "patchtool.llm.make_query",
    "باتشتول_موديفي": "patchtool.modify",
}

PATCHER_TREX_CONSTS = {
    "باتشتول_اكلم_PIPE": "patchtool.acllm.PIPE",
    "باتشتول_سوس_PIPE": "patchtool.sos.PIPE",
    "باتشتول_لم_جوجل_API_KEY": "patchtool.llm.GOOGLE_API_KEY",
}

IMPORT_MODULES = ['patchtool', 'patchtool.acllm', 'patchtool.func', 'patchtool.llm', 'patchtool.sos']
IMPORT_CHECK = r"(?<![\w.])(?:patchtool)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PATCHER_TREX_HELP = [
    "# patcher_trex - مكتبة patchtool للغة APL",
]

_PATCHER_TREX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _patcher_trex_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PATCHER_TREX_CONSTS:
        return PATCHER_TREX_CONSTS[word]
    if word in PATCHER_TREX_FUNCS:
        return PATCHER_TREX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PATCHER_TREX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PATCHER_TREX_TOKEN.sub(_patcher_trex_replace, text)
