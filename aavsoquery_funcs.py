"""مولّد تلقائياً — مكتبة aavsoquery لـ APL.

مكتبة aavsoquery للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aavsoquery، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AAVSOQUERY_FUNCS = {
    "افسوكويري_افسو_كويري_AAVSO_بيانات_فيتشير": "aavsoquery.aavso_query.AAVSODataFetcher",
    "افسوكويري_افسو_كويري_AAVSO_بيانات_فيتشير_ساف_إلى_كسف": "aavsoquery.aavso_query.AAVSODataFetcher.save_to_csv",
    "افسوكويري_افسو_كويري_AAVSO_بيانات_فيتشير_فيتش_اند_بارس_بيانات": "aavsoquery.aavso_query.AAVSODataFetcher.fetch_and_parse_data",
    "افسوكويري_بلوتير_بلوتير": "aavsoquery.plotter.Plotter",
    "افسوكويري_بلوتير_بلوتير_بلوت_ليغت_كورف": "aavsoquery.plotter.Plotter.plot_light_curve",
    "افسوكويري_بلوتير_بلوتير_فيت_جاوسيان_موديل": "aavsoquery.plotter.Plotter.fit_gaussian_model",
    "افسوكويري_بلوتير_بلوتير_متوسط_ماجنيتوديس": "aavsoquery.plotter.Plotter.mean_magnitudes",
}

AAVSOQUERY_CONSTS = {
}

IMPORT_MODULES = ['aavsoquery', 'aavsoquery.aavso_query', 'aavsoquery.plotter']
IMPORT_CHECK = r"(?<![\w.])(?:aavsoquery)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AAVSOQUERY_HELP = [
    "# aavsoquery - مكتبة aavsoquery للغة APL",
]

_AAVSOQUERY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aavsoquery_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AAVSOQUERY_CONSTS:
        return AAVSOQUERY_CONSTS[word]
    if word in AAVSOQUERY_FUNCS:
        return AAVSOQUERY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AAVSOQUERY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AAVSOQUERY_TOKEN.sub(_aavsoquery_replace, text)
