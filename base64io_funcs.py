"""مولّد تلقائياً — مكتبة base64io لـ APL.

مكتبة base64io للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية base64io، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BASE64IO_FUNCS = {
    "أساس_64_يو_أساس_64_IO": "base64io.Base64IO",
    "أساس_64_يو_أساس_64_IO_أغلق": "base64io.Base64IO.close",
    "أساس_64_يو_أساس_64_IO_اقرأ": "base64io.Base64IO.read",
    "أساس_64_يو_أساس_64_IO_اكتب": "base64io.Base64IO.write",
    "أساس_64_يو_أساس_64_IO_التالي": "base64io.Base64IO.next",
    "أساس_64_يو_أساس_64_IO_ريدابل": "base64io.Base64IO.readable",
    "أساس_64_يو_أساس_64_IO_ريدلين": "base64io.Base64IO.readline",
    "أساس_64_يو_أساس_64_IO_ريدلينيس": "base64io.Base64IO.readlines",
    "أساس_64_يو_أساس_64_IO_فلوش": "base64io.Base64IO.flush",
    "أساس_64_يو_أساس_64_IO_وريتابل": "base64io.Base64IO.writable",
    "أساس_64_يو_أساس_64_IO_وريتيلينيس": "base64io.Base64IO.writelines",
}

BASE64IO_CONSTS = {
    "أساس_64_يو_لوجير_NAME": "base64io.LOGGER_NAME",
}

IMPORT_MODULES = ['base64io']
IMPORT_CHECK = r"(?<![\w.])(?:base64io)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BASE64IO_HELP = [
    "# base64io - مكتبة base64io للغة APL",
]

_BASE64IO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _base64io_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BASE64IO_CONSTS:
        return BASE64IO_CONSTS[word]
    if word in BASE64IO_FUNCS:
        return BASE64IO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BASE64IO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BASE64IO_TOKEN.sub(_base64io_replace, text)
