# مكتبة bindep للغة APL

مكتبة bindep للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bindep`.

## التثبيت

```
عمار مكتبة تحميل bindep
```

أو من داخل مشروعك:

```apl
استورد bindep
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bindep`، فلازم تكون متسطبة:

```
pip install bindep
```

## الكلمات اللي بتضيفها

**29 عنصراً عربياً** (الدوال: 27، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بينديب_ديبيندس_ابك` | `bindep.depends.Apk` | دالة |
| `بينديب_ديبيندس_ابك_جلب_بكج_فيرسيون` | `bindep.depends.Apk.get_pkg_version` | دالة |
| `بينديب_ديبيندس_باكمان` | `bindep.depends.Pacman` | دالة |
| `بينديب_ديبيندس_باكمان_جلب_بكج_فيرسيون` | `bindep.depends.Pacman.get_pkg_version` | دالة |
| `بينديب_ديبيندس_بريو` | `bindep.depends.Brew` | دالة |
| `بينديب_ديبيندس_بريو_جلب_بكج_فيرسيون` | `bindep.depends.Brew.get_pkg_version` | دالة |
| `بينديب_ديبيندس_بلاتفورم` | `bindep.depends.Platform` | دالة |
| `بينديب_ديبيندس_بلاتفورم_جلب_بكج_فيرسيون` | `bindep.depends.Platform.get_pkg_version` | دالة |
| `بينديب_ديبيندس_جلب_ديبيندس` | `bindep.depends.get_depends` | دالة |
| `بينديب_ديبيندس_جلب_ديبيندس_ملف` | `bindep.depends.get_depends_file` | دالة |
| `بينديب_ديبيندس_دبكج` | `bindep.depends.Dpkg` | دالة |
| `بينديب_ديبيندس_دبكج_جلب_بكج_فيرسيون` | `bindep.depends.Dpkg.get_pkg_version` | دالة |
| `بينديب_ديبيندس_ديبيندس` | `bindep.depends.Depends` | دالة |
| `بينديب_ديبيندس_ديبيندس_استثناء` | `bindep.depends.DependsException` | دالة |
| `بينديب_ديبيندس_ديبيندس_اكتيف_روليس` | `bindep.depends.Depends.active_rules` | دالة |
| `بينديب_ديبيندس_ديبيندس_بروفيليس` | `bindep.depends.Depends.profiles` | دالة |
| `بينديب_ديبيندس_ديبيندس_بلاتفورم_بروفيليس` | `bindep.depends.Depends.platform_profiles` | دالة |
| `بينديب_ديبيندس_ديبيندس_تشيك_روليس` | `bindep.depends.Depends.check_rules` | دالة |
| `بينديب_ديبيندس_ديبيندس_ريليسيبيتس` | `bindep.depends.Depends.releasebits` | دالة |
| `بينديب_ديبيندس_ديبيندس_قائمة_كل_باكاجيس` | `bindep.depends.Depends.list_all_packages` | دالة |
| `بينديب_ديبيندس_ديبيندس_كوديناميبيتس` | `bindep.depends.Depends.codenamebits` | دالة |
| `بينديب_ديبيندس_ربم` | `bindep.depends.Rpm` | دالة |
| `بينديب_ديبيندس_ربم_جلب_بكج_فيرسيون` | `bindep.depends.Rpm.get_pkg_version` | دالة |
| `بينديب_ديبيندس_ونكنون` | `bindep.depends.Unknown` | دالة |
| `بينديب_ديبيندس_ونكنون_جلب_بكج_فيرسيون` | `bindep.depends.Unknown.get_pkg_version` | دالة |
| `بينديب_ديبيندس_يميرج` | `bindep.depends.Emerge` | دالة |
| `بينديب_ديبيندس_يميرج_جلب_بكج_فيرسيون` | `bindep.depends.Emerge.get_pkg_version` | دالة |
| `بينديب_ديبيندس_PY2` | `bindep.depends.PY2` | ثابت |
| `بينديب_ديبيندس_PY3` | `bindep.depends.PY3` | ثابت |
