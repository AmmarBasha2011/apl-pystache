"""مولّد تلقائياً — مكتبة pystache لـ APL.

مكتبة pystache للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pystache، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSTACHE_FUNCS = {
    "بيستاتش_بارسيد_بارسيد_تيمبلات": "pystache.parsed.ParsedTemplate",
    "بيستاتش_بارسيد_بارسيد_تيمبلات_أضف": "pystache.parsed.ParsedTemplate.add",
    "بيستاتش_بارسيد_بارسيد_تيمبلات_ريندير": "pystache.parsed.ParsedTemplate.render",
    "بيستاتش_بارسير_بارس": "pystache.parser.parse",
    "بيستاتش_بارسير_بارسينج_خطأ": "pystache.parser.ParsingError",
    "بيستاتش_بارسير_بارسينج_خطأ_ديتيلس": "pystache.parser.ParsingErrorDetails",
    "بيستاتش_تيمبلات_سبيك_تيمبلات_سبيك": "pystache.template_spec.TemplateSpec",
    "بيستاتش_رينديرير_رينديرير": "pystache.renderer.Renderer",
    "بيستاتش_رينديرير_رينديرير_حمّل_تيمبلات": "pystache.renderer.Renderer.load_template",
    "بيستاتش_رينديرير_رينديرير_ريندير": "pystache.renderer.Renderer.render",
    "بيستاتش_رينديرير_رينديرير_ريندير_اسم": "pystache.renderer.Renderer.render_name",
    "بيستاتش_رينديرير_رينديرير_ريندير_مسار": "pystache.renderer.Renderer.render_path",
    "بيستاتش_رينديرير_رينديرير_نص": "pystache.renderer.Renderer.str",
    "بيستاتش_رينديرير_رينديرير_نص_كويرك": "pystache.renderer.Renderer.str_coerce",
    "بيستاتش_رينديرينجين_ريندير_ينجين": "pystache.renderengine.RenderEngine",
    "بيستاتش_رينديرينجين_ريندير_ينجين_ريندير": "pystache.renderengine.RenderEngine.render",
    "بيستاتش_رينديرينجين_ريندير_ينجين_فيتش_سيكتيون_بيانات": "pystache.renderengine.RenderEngine.fetch_section_data",
    "بيستاتش_رينديرينجين_ريندير_ينجين_فيتش_نص": "pystache.renderengine.RenderEngine.fetch_string",
    "بيستاتش_رينديرينجين_كونتيكست_جلب": "pystache.renderengine.context_get",
    "بيستاتش_سبيكلودير_سبيك_لودير": "pystache.specloader.SpecLoader",
    "بيستاتش_سبيكلودير_سبيك_لودير_حمّل": "pystache.specloader.SpecLoader.load",
    "بيستاتش_كوماندس_ريندير_بارس_ارجس": "pystache.commands.render.parse_args",
    "بيستاتش_كوماندس_ريندير_مين": "pystache.commands.render.main",
    "بيستاتش_كومون_اقرأ": "pystache.common.read",
    "بيستاتش_كومون_بيستاتش_خطأ": "pystache.common.PystacheError",
    "بيستاتش_كومون_تيمبلات_نوت_فاوند_خطأ": "pystache.common.TemplateNotFoundError",
    "بيستاتش_كومون_ميسينج_تاجس": "pystache.common.MissingTags",
    "بيستاتش_كومون_هل_نص": "pystache.common.is_string",
    "بيستاتش_كونتيكست_كونتيكست_ستاك": "pystache.context.ContextStack",
    "بيستاتش_كونتيكست_كونتيكست_ستاك_إنشاء": "pystache.context.ContextStack.create",
    "بيستاتش_كونتيكست_كونتيكست_ستاك_اسحب": "pystache.context.ContextStack.pop",
    "بيستاتش_كونتيكست_كونتيكست_ستاك_انسخ": "pystache.context.ContextStack.copy",
    "بيستاتش_كونتيكست_كونتيكست_ستاك_بوش": "pystache.context.ContextStack.push",
    "بيستاتش_كونتيكست_كونتيكست_ستاك_توب": "pystache.context.ContextStack.top",
    "بيستاتش_كونتيكست_كونتيكست_ستاك_جلب": "pystache.context.ContextStack.get",
    "بيستاتش_كونتيكست_مفتاح_نوت_فاوند_خطأ": "pystache.context.KeyNotFoundError",
    "بيستاتش_كونتيكست_نوت_فاوند": "pystache.context.NotFound",
    "بيستاتش_لودير_لودير": "pystache.loader.Loader",
    "بيستاتش_لودير_لودير_اقرأ": "pystache.loader.Loader.read",
    "بيستاتش_لودير_لودير_حمّل_اسم": "pystache.loader.Loader.load_name",
    "بيستاتش_لودير_لودير_حمّل_ملف": "pystache.loader.Loader.load_file",
    "بيستاتش_لودير_لودير_حمّل_وبجيكت": "pystache.loader.Loader.load_object",
    "بيستاتش_لودير_لودير_نص": "pystache.loader.Loader.str",
    "بيستاتش_لوكاتور_لوكاتور": "pystache.locator.Locator",
    "بيستاتش_لوكاتور_لوكاتور_جد_اسم": "pystache.locator.Locator.find_name",
    "بيستاتش_لوكاتور_لوكاتور_جد_ملف": "pystache.locator.Locator.find_file",
    "بيستاتش_لوكاتور_لوكاتور_جد_وبجيكت": "pystache.locator.Locator.find_object",
    "بيستاتش_لوكاتور_لوكاتور_جلب_وبجيكت_ديريكتوري": "pystache.locator.Locator.get_object_directory",
    "بيستاتش_لوكاتور_لوكاتور_ماك_تيمبلات_اسم": "pystache.locator.Locator.make_template_name",
    "بيستاتش_لوكاتور_لوكاتور_ماك_ملف_اسم": "pystache.locator.Locator.make_file_name",
    "بيستاتش_ينيت_ريندير": "pystache.init.render",
}

PYSTACHE_CONSTS = {
    "بيستاتش_ديفاولتس_FILE_ينكودينج": "pystache.defaults.FILE_ENCODING",
    "بيستاتش_ديفاولتس_تيمبلات_يكستينسيون": "pystache.defaults.TEMPLATE_EXTENSION",
    "بيستاتش_ديفاولتس_ديكود_يرورس": "pystache.defaults.DECODE_ERRORS",
    "بيستاتش_ديفاولتس_ميسينج_TAGS": "pystache.defaults.MISSING_TAGS",
    "بيستاتش_ديفاولتس_نص_ينكودينج": "pystache.defaults.STRING_ENCODING",
    "بيستاتش_كوماندس_ريندير_USAGE": "pystache.commands.render.USAGE",
}

IMPORT_MODULES = ['pystache', 'pystache.commands.render', 'pystache.common', 'pystache.context', 'pystache.defaults', 'pystache.init', 'pystache.loader', 'pystache.locator', 'pystache.parsed', 'pystache.parser', 'pystache.renderengine', 'pystache.renderer', 'pystache.specloader', 'pystache.template_spec']
IMPORT_CHECK = r"(?<![\w.])(?:pystache)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSTACHE_HELP = [
    "# pystache - مكتبة pystache للغة APL",
]

_PYSTACHE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pystache_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSTACHE_CONSTS:
        return PYSTACHE_CONSTS[word]
    if word in PYSTACHE_FUNCS:
        return PYSTACHE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSTACHE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSTACHE_TOKEN.sub(_pystache_replace, text)
