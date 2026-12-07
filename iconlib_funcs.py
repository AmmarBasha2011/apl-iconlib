"""مولّد تلقائياً — مكتبة iconlib لـ APL.

مكتبة Iconlib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية Iconlib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ICONLIB_FUNCS = {
    "يكونليب_جلب_ارتيكل": "Iconlib.get_article",
    "يكونليب_جلب_ارتيكل_سوماري": "Iconlib.get_article_summary",
    "يكونليب_جلب_بريمبل": "Iconlib.get_preamble",
    "يكونليب_سيرتش_حسب_تيتل": "Iconlib.search_by_title",
    "يكونليب_سيرتش_كيورد": "Iconlib.search_keyword",
    "يكونليب_عدد_إجمالي_ارتيكليس": "Iconlib.count_total_articles",
    "يكونليب_قائمة_ارتيكليس": "Iconlib.list_articles",
    "يكونليب_يكونليب_يكون_ليب": "Iconlib.Iconlib.IconLib",
    "يكونليب_يكونليب_يكون_ليب_ارتيكل_سوماري": "Iconlib.Iconlib.IconLib.article_summary",
    "يكونليب_يكونليب_يكون_ليب_ارتيكليس_قائمة": "Iconlib.Iconlib.IconLib.articles_list",
    "يكونليب_يكونليب_يكون_ليب_بريمبل": "Iconlib.Iconlib.IconLib.preamble",
    "يكونليب_يكونليب_يكون_ليب_جلب_ارتيكل": "Iconlib.Iconlib.IconLib.get_article",
    "يكونليب_يكونليب_يكون_ليب_سيرتش_حسب_تيتل": "Iconlib.Iconlib.IconLib.search_by_title",
    "يكونليب_يكونليب_يكون_ليب_سيرتش_كيورد": "Iconlib.Iconlib.IconLib.search_keyword",
    "يكونليب_يكونليب_يكون_ليب_عدد_ارتيكليس": "Iconlib.Iconlib.IconLib.count_articles",
}

ICONLIB_CONSTS = {
}

IMPORT_MODULES = ['Iconlib', 'Iconlib.Iconlib']
IMPORT_CHECK = r"(?<![\w.])(?:Iconlib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ICONLIB_HELP = [
    "# iconlib - مكتبة Iconlib للغة APL",
]

_ICONLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _iconlib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ICONLIB_CONSTS:
        return ICONLIB_CONSTS[word]
    if word in ICONLIB_FUNCS:
        return ICONLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ICONLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ICONLIB_TOKEN.sub(_iconlib_replace, text)
