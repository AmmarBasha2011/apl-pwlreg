"""مولّد تلقائياً — مكتبة pwlreg لـ APL.

مكتبة pwlreg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pwlreg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PWLREG_FUNCS = {
    "بولريج_بولريج_اوتو_بيسيويس_ريجريسيون": "pwlreg.pwlreg.AutoPiecewiseRegression",
    "بولريج_بولريج_اوتو_بيسيويس_ريجريسيون_بريديكت": "pwlreg.pwlreg.AutoPiecewiseRegression.predict",
    "بولريج_بولريج_اوتو_بيسيويس_ريجريسيون_ضبط_سكور_ريكويست": "pwlreg.pwlreg.AutoPiecewiseRegression.set_score_request",
    "بولريج_بولريج_اوتو_بيسيويس_ريجريسيون_ضبط_فيت_ريكويست": "pwlreg.pwlreg.AutoPiecewiseRegression.set_fit_request",
    "بولريج_بولريج_اوتو_بيسيويس_ريجريسيون_فيت": "pwlreg.pwlreg.AutoPiecewiseRegression.fit",
    "بولريج_بولريج_بيسيويس_لينير_ريجريسيون": "pwlreg.pwlreg.PiecewiseLinearRegression",
    "بولريج_بولريج_بيسيويس_لينير_ريجريسيون_بريديكت": "pwlreg.pwlreg.PiecewiseLinearRegression.predict",
    "بولريج_بولريج_بيسيويس_لينير_ريجريسيون_ضبط_سكور_ريكويست": "pwlreg.pwlreg.PiecewiseLinearRegression.set_score_request",
    "بولريج_بولريج_بيسيويس_لينير_ريجريسيون_ضبط_فيت_ريكويست": "pwlreg.pwlreg.PiecewiseLinearRegression.set_fit_request",
    "بولريج_بولريج_بيسيويس_لينير_ريجريسيون_فيت": "pwlreg.pwlreg.PiecewiseLinearRegression.fit",
}

PWLREG_CONSTS = {
}

IMPORT_MODULES = ['pwlreg', 'pwlreg.pwlreg']
IMPORT_CHECK = r"(?<![\w.])(?:pwlreg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PWLREG_HELP = [
    "# pwlreg - مكتبة pwlreg للغة APL",
]

_PWLREG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pwlreg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PWLREG_CONSTS:
        return PWLREG_CONSTS[word]
    if word in PWLREG_FUNCS:
        return PWLREG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PWLREG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PWLREG_TOKEN.sub(_pwlreg_replace, text)
