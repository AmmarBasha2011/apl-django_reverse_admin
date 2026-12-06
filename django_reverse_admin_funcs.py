"""مولّد تلقائياً — مكتبة django_reverse_admin لـ APL.

مكتبة django_reverse_admin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_reverse_admin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_REVERSE_ADMIN_FUNCS = {
    "دجانجو_اعكس_ادمين_اعكس_موديل_ادمين": "django_reverse_admin.ReverseModelAdmin",
    "دجانجو_اعكس_ادمين_اعكس_موديل_ادمين_أضف_عرض": "django_reverse_admin.ReverseModelAdmin.add_view",
    "دجانجو_اعكس_ادمين_اعكس_موديل_ادمين_تشانج_عرض": "django_reverse_admin.ReverseModelAdmin.change_view",
    "دجانجو_اعكس_ادمين_اعكس_موديل_ادمين_جلب_ينلين_ينستانسيس": "django_reverse_admin.ReverseModelAdmin.get_inline_instances",
    "دجانجو_اعكس_ادمين_اعكس_ينلين_فورم_ضبط": "django_reverse_admin.ReverseInlineFormSet",
    "دجانجو_اعكس_ادمين_اعكس_ينلين_موديل_ادمين": "django_reverse_admin.ReverseInlineModelAdmin",
    "دجانجو_اعكس_ادمين_اعكس_ينلين_موديل_ادمين_جلب_فورمسيت": "django_reverse_admin.ReverseInlineModelAdmin.get_formset",
    "دجانجو_اعكس_ادمين_اعكس_ينلينيفورمسيت_فاكتوري": "django_reverse_admin.reverse_inlineformset_factory",
}

DJANGO_REVERSE_ADMIN_CONSTS = {
}

IMPORT_MODULES = ['django_reverse_admin']
IMPORT_CHECK = r"(?<![\w.])(?:django_reverse_admin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_REVERSE_ADMIN_HELP = [
    "# django_reverse_admin - مكتبة django_reverse_admin للغة APL",
]

_DJANGO_REVERSE_ADMIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_reverse_admin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_REVERSE_ADMIN_CONSTS:
        return DJANGO_REVERSE_ADMIN_CONSTS[word]
    if word in DJANGO_REVERSE_ADMIN_FUNCS:
        return DJANGO_REVERSE_ADMIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_REVERSE_ADMIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_REVERSE_ADMIN_TOKEN.sub(_django_reverse_admin_replace, text)
