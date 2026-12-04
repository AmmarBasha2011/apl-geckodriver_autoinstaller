"""مولّد تلقائياً — مكتبة geckodriver_autoinstaller لـ APL.

مكتبة geckodriver_autoinstaller للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية geckodriver_autoinstaller، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GECKODRIVER_AUTOINSTALLER_FUNCS = {
    "جيكودريفير_اوتوينستالير_جلب_فيريفوكس_فيرسيون": "geckodriver_autoinstaller.get_firefox_version",
    "جيكودريفير_اوتوينستالير_وتيلس_برينت_جيكودريفير_مسار": "geckodriver_autoinstaller.utils.print_geckodriver_path",
    "جيكودريفير_اوتوينستالير_وتيلس_جد_بيناري_ين_مسار": "geckodriver_autoinstaller.utils.find_binary_in_path",
    "جيكودريفير_اوتوينستالير_وتيلس_جلب_بلاتفورم_ارتشيتيكتور": "geckodriver_autoinstaller.utils.get_platform_architecture",
    "جيكودريفير_اوتوينستالير_وتيلس_جلب_جيكودريفير_فيلينام": "geckodriver_autoinstaller.utils.get_geckodriver_filename",
    "جيكودريفير_اوتوينستالير_وتيلس_جلب_جيكودريفير_مسار": "geckodriver_autoinstaller.utils.get_geckodriver_path",
    "جيكودريفير_اوتوينستالير_وتيلس_جلب_جيكودريفير_ورل": "geckodriver_autoinstaller.utils.get_geckodriver_url",
    "جيكودريفير_اوتوينستالير_وتيلس_جلب_فاريابل_سيباراتور": "geckodriver_autoinstaller.utils.get_variable_separator",
    "جيكودريفير_اوتوينستالير_وتيلس_جلب_فيريفوكس_فيرسيون": "geckodriver_autoinstaller.utils.get_firefox_version",
    "جيكودريفير_اوتوينستالير_وتيلس_جلب_لاتيست_جيكودريفير_فيرسيون": "geckodriver_autoinstaller.utils.get_latest_geckodriver_version",
    "جيكودريفير_اوتوينستالير_وتيلس_جلب_ماجور_فيرسيون": "geckodriver_autoinstaller.utils.get_major_version",
    "جيكودريفير_اوتوينستالير_وتيلس_دونلود_جيكودريفير": "geckodriver_autoinstaller.utils.download_geckodriver",
    "جيكودريفير_اوتوينستالير_ينستال": "geckodriver_autoinstaller.install",
}

GECKODRIVER_AUTOINSTALLER_CONSTS = {
}

IMPORT_MODULES = ['geckodriver_autoinstaller', 'geckodriver_autoinstaller.utils']
IMPORT_CHECK = r"(?<![\w.])(?:geckodriver_autoinstaller)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GECKODRIVER_AUTOINSTALLER_HELP = [
    "# geckodriver_autoinstaller - مكتبة geckodriver_autoinstaller للغة APL",
]

_GECKODRIVER_AUTOINSTALLER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _geckodriver_autoinstaller_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GECKODRIVER_AUTOINSTALLER_CONSTS:
        return GECKODRIVER_AUTOINSTALLER_CONSTS[word]
    if word in GECKODRIVER_AUTOINSTALLER_FUNCS:
        return GECKODRIVER_AUTOINSTALLER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GECKODRIVER_AUTOINSTALLER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GECKODRIVER_AUTOINSTALLER_TOKEN.sub(_geckodriver_autoinstaller_replace, text)
