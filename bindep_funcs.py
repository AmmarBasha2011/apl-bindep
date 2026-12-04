"""مولّد تلقائياً — مكتبة bindep لـ APL.

مكتبة bindep للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bindep، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BINDEP_FUNCS = {
    "بينديب_ديبيندس_ابك": "bindep.depends.Apk",
    "بينديب_ديبيندس_ابك_جلب_بكج_فيرسيون": "bindep.depends.Apk.get_pkg_version",
    "بينديب_ديبيندس_باكمان": "bindep.depends.Pacman",
    "بينديب_ديبيندس_باكمان_جلب_بكج_فيرسيون": "bindep.depends.Pacman.get_pkg_version",
    "بينديب_ديبيندس_بريو": "bindep.depends.Brew",
    "بينديب_ديبيندس_بريو_جلب_بكج_فيرسيون": "bindep.depends.Brew.get_pkg_version",
    "بينديب_ديبيندس_بلاتفورم": "bindep.depends.Platform",
    "بينديب_ديبيندس_بلاتفورم_جلب_بكج_فيرسيون": "bindep.depends.Platform.get_pkg_version",
    "بينديب_ديبيندس_جلب_ديبيندس": "bindep.depends.get_depends",
    "بينديب_ديبيندس_جلب_ديبيندس_ملف": "bindep.depends.get_depends_file",
    "بينديب_ديبيندس_دبكج": "bindep.depends.Dpkg",
    "بينديب_ديبيندس_دبكج_جلب_بكج_فيرسيون": "bindep.depends.Dpkg.get_pkg_version",
    "بينديب_ديبيندس_ديبيندس": "bindep.depends.Depends",
    "بينديب_ديبيندس_ديبيندس_استثناء": "bindep.depends.DependsException",
    "بينديب_ديبيندس_ديبيندس_اكتيف_روليس": "bindep.depends.Depends.active_rules",
    "بينديب_ديبيندس_ديبيندس_بروفيليس": "bindep.depends.Depends.profiles",
    "بينديب_ديبيندس_ديبيندس_بلاتفورم_بروفيليس": "bindep.depends.Depends.platform_profiles",
    "بينديب_ديبيندس_ديبيندس_تشيك_روليس": "bindep.depends.Depends.check_rules",
    "بينديب_ديبيندس_ديبيندس_ريليسيبيتس": "bindep.depends.Depends.releasebits",
    "بينديب_ديبيندس_ديبيندس_قائمة_كل_باكاجيس": "bindep.depends.Depends.list_all_packages",
    "بينديب_ديبيندس_ديبيندس_كوديناميبيتس": "bindep.depends.Depends.codenamebits",
    "بينديب_ديبيندس_ربم": "bindep.depends.Rpm",
    "بينديب_ديبيندس_ربم_جلب_بكج_فيرسيون": "bindep.depends.Rpm.get_pkg_version",
    "بينديب_ديبيندس_ونكنون": "bindep.depends.Unknown",
    "بينديب_ديبيندس_ونكنون_جلب_بكج_فيرسيون": "bindep.depends.Unknown.get_pkg_version",
    "بينديب_ديبيندس_يميرج": "bindep.depends.Emerge",
    "بينديب_ديبيندس_يميرج_جلب_بكج_فيرسيون": "bindep.depends.Emerge.get_pkg_version",
}

BINDEP_CONSTS = {
    "بينديب_ديبيندس_PY2": "bindep.depends.PY2",
    "بينديب_ديبيندس_PY3": "bindep.depends.PY3",
}

IMPORT_MODULES = ['bindep', 'bindep.depends']
IMPORT_CHECK = r"(?<![\w.])(?:bindep)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BINDEP_HELP = [
    "# bindep - مكتبة bindep للغة APL",
]

_BINDEP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bindep_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BINDEP_CONSTS:
        return BINDEP_CONSTS[word]
    if word in BINDEP_FUNCS:
        return BINDEP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BINDEP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BINDEP_TOKEN.sub(_bindep_replace, text)
