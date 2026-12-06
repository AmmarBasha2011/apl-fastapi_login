"""مولّد تلقائياً — مكتبة fastapi_login لـ APL.

مكتبة fastapi_login للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastapi_login، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTAPI_LOGIN_FUNCS = {
    "فاستابي_لوجين_سيكريتس_إلى_سيكريت": "fastapi_login.secrets.to_secret",
    "فاستابي_لوجين_سيكريتس_اسيميتريك_زوج_مفتاح": "fastapi_login.secrets.AsymmetricPairKey",
    "فاستابي_لوجين_سيكريتس_اسيميتريك_سيكريت": "fastapi_login.secrets.AsymmetricSecret",
    "فاستابي_لوجين_سيكريتس_اسيميتريك_سيكريت_سيكريت_موست_بي_اسيميتريك_بريفات_مفتاح": "fastapi_login.secrets.AsymmetricSecret.secret_must_be_asymmetric_private_key",
    "فاستابي_لوجين_سيكريتس_اسيميتريك_سيكريت_ين": "fastapi_login.secrets.AsymmetricSecretIn",
    "فاستابي_لوجين_سيكريتس_راو_بريفات_سيكريت": "fastapi_login.secrets.RawPrivateSecret",
    "فاستابي_لوجين_سيكريتس_متماثل_سيكريت": "fastapi_login.secrets.SymmetricSecret",
    "فاستابي_لوجين_فاستابي_لوجين_لوجين_ماناجير": "fastapi_login.fastapi_login.LoginManager",
    "فاستابي_لوجين_فاستابي_لوجين_لوجين_ماناجير_إنشاء_اكسيس_توكين": "fastapi_login.fastapi_login.LoginManager.create_access_token",
    "فاستابي_لوجين_فاستابي_لوجين_لوجين_ماناجير_اتاتش_ميدليوار": "fastapi_login.fastapi_login.LoginManager.attach_middleware",
    "فاستابي_لوجين_فاستابي_لوجين_لوجين_ماناجير_جلب_كورينت_وسير": "fastapi_login.fastapi_login.LoginManager.get_current_user",
    "فاستابي_لوجين_فاستابي_لوجين_لوجين_ماناجير_ضبط_كوكي": "fastapi_login.fastapi_login.LoginManager.set_cookie",
    "فاستابي_لوجين_فاستابي_لوجين_لوجين_ماناجير_وبتيونال": "fastapi_login.fastapi_login.LoginManager.optional",
    "فاستابي_لوجين_فاستابي_لوجين_لوجين_ماناجير_وسير_لودير": "fastapi_login.fastapi_login.LoginManager.user_loader",
    "فاستابي_لوجين_فاستابي_لوجين_لوجين_ماناجير_يملك_سكوبيس": "fastapi_login.fastapi_login.LoginManager.has_scopes",
    "فاستابي_لوجين_وتيلس_ورديريد_بارتيال": "fastapi_login.utils.ordered_partial",
}

FASTAPI_LOGIN_CONSTS = {
    "فاستابي_لوجين_يكسيبتيونس_HTTP_400_BAD_ريكويست": "fastapi_login.exceptions.HTTP_400_BAD_REQUEST",
    "فاستابي_لوجين_يكسيبتيونس_HTTP_401_وناوثوريزيد": "fastapi_login.exceptions.HTTP_401_UNAUTHORIZED",
}

IMPORT_MODULES = ['fastapi_login', 'fastapi_login.exceptions', 'fastapi_login.fastapi_login', 'fastapi_login.secrets', 'fastapi_login.utils']
IMPORT_CHECK = r"(?<![\w.])(?:fastapi_login)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTAPI_LOGIN_HELP = [
    "# fastapi_login - مكتبة fastapi_login للغة APL",
]

_FASTAPI_LOGIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastapi_login_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTAPI_LOGIN_CONSTS:
        return FASTAPI_LOGIN_CONSTS[word]
    if word in FASTAPI_LOGIN_FUNCS:
        return FASTAPI_LOGIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTAPI_LOGIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTAPI_LOGIN_TOKEN.sub(_fastapi_login_replace, text)
