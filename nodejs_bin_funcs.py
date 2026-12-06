"""مولّد تلقائياً — مكتبة nodejs_bin لـ APL.

مكتبة nodejs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nodejs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NODEJS_BIN_FUNCS = {
    "نوديجس_كوريباك_استدعاء": "nodejs.corepack.call",
    "نوديجس_كوريباك_بوبين": "nodejs.corepack.Popen",
    "نوديجس_كوريباك_شغّل": "nodejs.corepack.run",
    "نوديجس_كوريباك_مين": "nodejs.corepack.main",
    "نوديجس_نبكس_استدعاء": "nodejs.npx.call",
    "نوديجس_نبكس_بوبين": "nodejs.npx.Popen",
    "نوديجس_نبكس_شغّل": "nodejs.npx.run",
    "نوديجس_نبكس_مين": "nodejs.npx.main",
    "نوديجس_نبم_استدعاء": "nodejs.npm.call",
    "نوديجس_نبم_بوبين": "nodejs.npm.Popen",
    "نوديجس_نبم_شغّل": "nodejs.npm.run",
    "نوديجس_نبم_مين": "nodejs.npm.main",
    "نوديجس_نود_استدعاء": "nodejs.node.call",
    "نوديجس_نود_بوبين": "nodejs.node.Popen",
    "نوديجس_نود_شغّل": "nodejs.node.run",
    "نوديجس_نود_مين": "nodejs.node.main",
}

NODEJS_BIN_CONSTS = {
    "نوديجس_كوريباك_TYPE_تشيكينج": "nodejs.corepack.TYPE_CHECKING",
    "نوديجس_نبكس_TYPE_تشيكينج": "nodejs.npx.TYPE_CHECKING",
    "نوديجس_نبم_TYPE_تشيكينج": "nodejs.npm.TYPE_CHECKING",
    "نوديجس_نود_TYPE_تشيكينج": "nodejs.node.TYPE_CHECKING",
}

IMPORT_MODULES = ['nodejs', 'nodejs.corepack', 'nodejs.node', 'nodejs.npm', 'nodejs.npx']
IMPORT_CHECK = r"(?<![\w.])(?:nodejs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NODEJS_BIN_HELP = [
    "# nodejs_bin - مكتبة nodejs للغة APL",
]

_NODEJS_BIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nodejs_bin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NODEJS_BIN_CONSTS:
        return NODEJS_BIN_CONSTS[word]
    if word in NODEJS_BIN_FUNCS:
        return NODEJS_BIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NODEJS_BIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NODEJS_BIN_TOKEN.sub(_nodejs_bin_replace, text)
