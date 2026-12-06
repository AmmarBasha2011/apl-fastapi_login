# مكتبة fastapi_login للغة APL

مكتبة fastapi_login للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fastapi_login`.

## التثبيت

```
عمار مكتبة تحميل fastapi_login
```

أو من داخل مشروعك:

```apl
استورد fastapi_login
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fastapi_login`، فلازم تكون متسطبة:

```
pip install fastapi-login
```

## الكلمات اللي بتضيفها

**18 عنصراً عربياً** (الدوال: 16، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فاستابي_لوجين_سيكريتس_إلى_سيكريت` | `fastapi_login.secrets.to_secret` | دالة |
| `فاستابي_لوجين_سيكريتس_اسيميتريك_زوج_مفتاح` | `fastapi_login.secrets.AsymmetricPairKey` | دالة |
| `فاستابي_لوجين_سيكريتس_اسيميتريك_سيكريت` | `fastapi_login.secrets.AsymmetricSecret` | دالة |
| `فاستابي_لوجين_سيكريتس_اسيميتريك_سيكريت_سيكريت_موست_بي_اسيميتريك_بريفات_مفتاح` | `fastapi_login.secrets.AsymmetricSecret.secret_must_be_asymmetric_private_key` | دالة |
| `فاستابي_لوجين_سيكريتس_اسيميتريك_سيكريت_ين` | `fastapi_login.secrets.AsymmetricSecretIn` | دالة |
| `فاستابي_لوجين_سيكريتس_راو_بريفات_سيكريت` | `fastapi_login.secrets.RawPrivateSecret` | دالة |
| `فاستابي_لوجين_سيكريتس_متماثل_سيكريت` | `fastapi_login.secrets.SymmetricSecret` | دالة |
| `فاستابي_لوجين_فاستابي_لوجين_لوجين_ماناجير` | `fastapi_login.fastapi_login.LoginManager` | دالة |
| `فاستابي_لوجين_فاستابي_لوجين_لوجين_ماناجير_إنشاء_اكسيس_توكين` | `fastapi_login.fastapi_login.LoginManager.create_access_token` | دالة |
| `فاستابي_لوجين_فاستابي_لوجين_لوجين_ماناجير_اتاتش_ميدليوار` | `fastapi_login.fastapi_login.LoginManager.attach_middleware` | دالة |
| `فاستابي_لوجين_فاستابي_لوجين_لوجين_ماناجير_جلب_كورينت_وسير` | `fastapi_login.fastapi_login.LoginManager.get_current_user` | دالة |
| `فاستابي_لوجين_فاستابي_لوجين_لوجين_ماناجير_ضبط_كوكي` | `fastapi_login.fastapi_login.LoginManager.set_cookie` | دالة |
| `فاستابي_لوجين_فاستابي_لوجين_لوجين_ماناجير_وبتيونال` | `fastapi_login.fastapi_login.LoginManager.optional` | دالة |
| `فاستابي_لوجين_فاستابي_لوجين_لوجين_ماناجير_وسير_لودير` | `fastapi_login.fastapi_login.LoginManager.user_loader` | دالة |
| `فاستابي_لوجين_فاستابي_لوجين_لوجين_ماناجير_يملك_سكوبيس` | `fastapi_login.fastapi_login.LoginManager.has_scopes` | دالة |
| `فاستابي_لوجين_وتيلس_ورديريد_بارتيال` | `fastapi_login.utils.ordered_partial` | دالة |
| `فاستابي_لوجين_يكسيبتيونس_HTTP_400_BAD_ريكويست` | `fastapi_login.exceptions.HTTP_400_BAD_REQUEST` | ثابت |
| `فاستابي_لوجين_يكسيبتيونس_HTTP_401_وناوثوريزيد` | `fastapi_login.exceptions.HTTP_401_UNAUTHORIZED` | ثابت |
