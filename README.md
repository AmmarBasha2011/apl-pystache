# مكتبة pystache للغة APL

مكتبة pystache للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pystache`.

## التثبيت

```
عمار مكتبة تحميل pystache
```

أو من داخل مشروعك:

```apl
استورد pystache
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pystache`، فلازم تكون متسطبة:

```
pip install pystache
```

## الكلمات اللي بتضيفها

**57 عنصراً عربياً** (الدوال: 51، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيستاتش_بارسيد_بارسيد_تيمبلات` | `pystache.parsed.ParsedTemplate` | دالة |
| `بيستاتش_بارسيد_بارسيد_تيمبلات_أضف` | `pystache.parsed.ParsedTemplate.add` | دالة |
| `بيستاتش_بارسيد_بارسيد_تيمبلات_ريندير` | `pystache.parsed.ParsedTemplate.render` | دالة |
| `بيستاتش_بارسير_بارس` | `pystache.parser.parse` | دالة |
| `بيستاتش_بارسير_بارسينج_خطأ` | `pystache.parser.ParsingError` | دالة |
| `بيستاتش_بارسير_بارسينج_خطأ_ديتيلس` | `pystache.parser.ParsingErrorDetails` | دالة |
| `بيستاتش_تيمبلات_سبيك_تيمبلات_سبيك` | `pystache.template_spec.TemplateSpec` | دالة |
| `بيستاتش_رينديرير_رينديرير` | `pystache.renderer.Renderer` | دالة |
| `بيستاتش_رينديرير_رينديرير_حمّل_تيمبلات` | `pystache.renderer.Renderer.load_template` | دالة |
| `بيستاتش_رينديرير_رينديرير_ريندير` | `pystache.renderer.Renderer.render` | دالة |
| `بيستاتش_رينديرير_رينديرير_ريندير_اسم` | `pystache.renderer.Renderer.render_name` | دالة |
| `بيستاتش_رينديرير_رينديرير_ريندير_مسار` | `pystache.renderer.Renderer.render_path` | دالة |
| `بيستاتش_رينديرير_رينديرير_نص` | `pystache.renderer.Renderer.str` | دالة |
| `بيستاتش_رينديرير_رينديرير_نص_كويرك` | `pystache.renderer.Renderer.str_coerce` | دالة |
| `بيستاتش_رينديرينجين_ريندير_ينجين` | `pystache.renderengine.RenderEngine` | دالة |
| `بيستاتش_رينديرينجين_ريندير_ينجين_ريندير` | `pystache.renderengine.RenderEngine.render` | دالة |
| `بيستاتش_رينديرينجين_ريندير_ينجين_فيتش_سيكتيون_بيانات` | `pystache.renderengine.RenderEngine.fetch_section_data` | دالة |
| `بيستاتش_رينديرينجين_ريندير_ينجين_فيتش_نص` | `pystache.renderengine.RenderEngine.fetch_string` | دالة |
| `بيستاتش_رينديرينجين_كونتيكست_جلب` | `pystache.renderengine.context_get` | دالة |
| `بيستاتش_سبيكلودير_سبيك_لودير` | `pystache.specloader.SpecLoader` | دالة |
| `بيستاتش_سبيكلودير_سبيك_لودير_حمّل` | `pystache.specloader.SpecLoader.load` | دالة |
| `بيستاتش_كوماندس_ريندير_بارس_ارجس` | `pystache.commands.render.parse_args` | دالة |
| `بيستاتش_كوماندس_ريندير_مين` | `pystache.commands.render.main` | دالة |
| `بيستاتش_كومون_اقرأ` | `pystache.common.read` | دالة |
| `بيستاتش_كومون_بيستاتش_خطأ` | `pystache.common.PystacheError` | دالة |
| `بيستاتش_كومون_تيمبلات_نوت_فاوند_خطأ` | `pystache.common.TemplateNotFoundError` | دالة |
| `بيستاتش_كومون_ميسينج_تاجس` | `pystache.common.MissingTags` | دالة |
| `بيستاتش_كومون_هل_نص` | `pystache.common.is_string` | دالة |
| `بيستاتش_كونتيكست_كونتيكست_ستاك` | `pystache.context.ContextStack` | دالة |
| `بيستاتش_كونتيكست_كونتيكست_ستاك_إنشاء` | `pystache.context.ContextStack.create` | دالة |
| `بيستاتش_كونتيكست_كونتيكست_ستاك_اسحب` | `pystache.context.ContextStack.pop` | دالة |
| `بيستاتش_كونتيكست_كونتيكست_ستاك_انسخ` | `pystache.context.ContextStack.copy` | دالة |
| `بيستاتش_كونتيكست_كونتيكست_ستاك_بوش` | `pystache.context.ContextStack.push` | دالة |
| `بيستاتش_كونتيكست_كونتيكست_ستاك_توب` | `pystache.context.ContextStack.top` | دالة |
| `بيستاتش_كونتيكست_كونتيكست_ستاك_جلب` | `pystache.context.ContextStack.get` | دالة |
| `بيستاتش_كونتيكست_مفتاح_نوت_فاوند_خطأ` | `pystache.context.KeyNotFoundError` | دالة |
| `بيستاتش_كونتيكست_نوت_فاوند` | `pystache.context.NotFound` | دالة |
| `بيستاتش_لودير_لودير` | `pystache.loader.Loader` | دالة |
| `بيستاتش_لودير_لودير_اقرأ` | `pystache.loader.Loader.read` | دالة |
| `بيستاتش_لودير_لودير_حمّل_اسم` | `pystache.loader.Loader.load_name` | دالة |
| `بيستاتش_لودير_لودير_حمّل_ملف` | `pystache.loader.Loader.load_file` | دالة |
| `بيستاتش_لودير_لودير_حمّل_وبجيكت` | `pystache.loader.Loader.load_object` | دالة |
| `بيستاتش_لودير_لودير_نص` | `pystache.loader.Loader.str` | دالة |
| `بيستاتش_لوكاتور_لوكاتور` | `pystache.locator.Locator` | دالة |
| `بيستاتش_لوكاتور_لوكاتور_جد_اسم` | `pystache.locator.Locator.find_name` | دالة |
| `بيستاتش_لوكاتور_لوكاتور_جد_ملف` | `pystache.locator.Locator.find_file` | دالة |
| `بيستاتش_لوكاتور_لوكاتور_جد_وبجيكت` | `pystache.locator.Locator.find_object` | دالة |
| `بيستاتش_لوكاتور_لوكاتور_جلب_وبجيكت_ديريكتوري` | `pystache.locator.Locator.get_object_directory` | دالة |
| `بيستاتش_لوكاتور_لوكاتور_ماك_تيمبلات_اسم` | `pystache.locator.Locator.make_template_name` | دالة |
| `بيستاتش_لوكاتور_لوكاتور_ماك_ملف_اسم` | `pystache.locator.Locator.make_file_name` | دالة |
| `بيستاتش_ينيت_ريندير` | `pystache.init.render` | دالة |
| `بيستاتش_ديفاولتس_FILE_ينكودينج` | `pystache.defaults.FILE_ENCODING` | ثابت |
| `بيستاتش_ديفاولتس_تيمبلات_يكستينسيون` | `pystache.defaults.TEMPLATE_EXTENSION` | ثابت |
| `بيستاتش_ديفاولتس_ديكود_يرورس` | `pystache.defaults.DECODE_ERRORS` | ثابت |
| `بيستاتش_ديفاولتس_ميسينج_TAGS` | `pystache.defaults.MISSING_TAGS` | ثابت |
| `بيستاتش_ديفاولتس_نص_ينكودينج` | `pystache.defaults.STRING_ENCODING` | ثابت |
| `بيستاتش_كوماندس_ريندير_USAGE` | `pystache.commands.render.USAGE` | ثابت |
