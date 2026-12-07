"""مولّد تلقائياً — مكتبة mkdocs_with_pdf لـ APL.

مكتبة mkdocs_with_pdf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mkdocs_with_pdf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOCS_WITH_PDF_FUNCS = {
    "مكدوكس_ويث_بدف_بريبروسيسور_جلب_سيبارات": "mkdocs_with_pdf.preprocessor.get_separate",
    "مكدوكس_ويث_بدف_بريبروسيسور_جلب_كومبينيد": "mkdocs_with_pdf.preprocessor.get_combined",
    "مكدوكس_ويث_بدف_بريبروسيسور_لينكس_ترانسفورم_ترانسفورم_هريف": "mkdocs_with_pdf.preprocessor.links.transform.transform_href",
    "مكدوكس_ويث_بدف_بريبروسيسور_لينكس_ترانسفورم_ترانسفورم_يد": "mkdocs_with_pdf.preprocessor.links.transform.transform_id",
    "مكدوكس_ويث_بدف_بريبروسيسور_لينكس_وتيل_ابس_اسيت_هريف": "mkdocs_with_pdf.preprocessor.links.util.abs_asset_href",
    "مكدوكس_ويث_بدف_بريبروسيسور_لينكس_وتيل_جلب_بودي_يد": "mkdocs_with_pdf.preprocessor.links.util.get_body_id",
    "مكدوكس_ويث_بدف_بريبروسيسور_لينكس_وتيل_ريبلاك_اسيت_هريفس": "mkdocs_with_pdf.preprocessor.links.util.replace_asset_hrefs",
    "مكدوكس_ويث_بدف_بريبروسيسور_لينكس_وتيل_ريل_بدف_هريف": "mkdocs_with_pdf.preprocessor.links.util.rel_pdf_href",
    "مكدوكس_ويث_بدف_بريبروسيسور_لينكس_وتيل_هل_دوك": "mkdocs_with_pdf.preprocessor.links.util.is_doc",
    "مكدوكس_ويث_بدف_بلوجين_ويث_بدف_بلوجين": "mkdocs_with_pdf.plugin.WithPdfPlugin",
    "مكدوكس_ويث_بدف_بلوجين_ويث_بدف_بلوجين_عند_إعداد": "mkdocs_with_pdf.plugin.WithPdfPlugin.on_config",
    "مكدوكس_ويث_بدف_بلوجين_ويث_بدف_بلوجين_عند_بوست_باج": "mkdocs_with_pdf.plugin.WithPdfPlugin.on_post_page",
    "مكدوكس_ويث_بدف_بلوجين_ويث_بدف_بلوجين_عند_بوست_بويلد": "mkdocs_with_pdf.plugin.WithPdfPlugin.on_post_build",
    "مكدوكس_ويث_بدف_بلوجين_ويث_بدف_بلوجين_عند_سيرف": "mkdocs_with_pdf.plugin.WithPdfPlugin.on_serve",
    "مكدوكس_ويث_بدف_بلوجين_ويث_بدف_بلوجين_عند_ناف": "mkdocs_with_pdf.plugin.WithPdfPlugin.on_nav",
    "مكدوكس_ويث_بدف_توك_ماك_ينديكسيس": "mkdocs_with_pdf.toc.make_indexes",
    "مكدوكس_ويث_بدف_تيمبلاتيس_تيمبلات_تيمبلات": "mkdocs_with_pdf.templates.template.Template",
    "مكدوكس_ويث_بدف_تيمبلاتيس_تيمبلات_تيمبلات_سيليكت": "mkdocs_with_pdf.templates.template.Template.select",
    "مكدوكس_ويث_بدف_تيمبلاتيس_فيلتيرس_تاريخ_ووقت_ستربتيم": "mkdocs_with_pdf.templates.filters.datetime.strptime",
    "مكدوكس_ويث_بدف_تيمبلاتيس_فيلتيرس_تاريخ_ووقت_سترفتيم": "mkdocs_with_pdf.templates.filters.datetime.strftime",
    "مكدوكس_ويث_بدف_تيمبلاتيس_فيلتيرس_ورل_URL_صفّي": "mkdocs_with_pdf.templates.filters.url.URLFilter",
    "مكدوكس_ويث_بدف_ثيميس_جينيريك_جلب_ستيليشيت": "mkdocs_with_pdf.themes.generic.get_stylesheet",
    "مكدوكس_ويث_بدف_ثيميس_جينيريك_جلب_سكريبت_ساورسيس": "mkdocs_with_pdf.themes.generic.get_script_sources",
    "مكدوكس_ويث_بدف_ثيميس_جينيريك_ينجيكت_لينك": "mkdocs_with_pdf.themes.generic.inject_link",
    "مكدوكس_ويث_بدف_ثيميس_ماتيريال_جلب_ستيليشيت": "mkdocs_with_pdf.themes.material.get_stylesheet",
    "مكدوكس_ويث_بدف_ثيميس_ماتيريال_جلب_سكريبت_ساورسيس": "mkdocs_with_pdf.themes.material.get_script_sources",
    "مكدوكس_ويث_بدف_ثيميس_ماتيريال_ينجيكت_لينك": "mkdocs_with_pdf.themes.material.inject_link",
    "مكدوكس_ويث_بدف_ثيميس_مكدوكس_جلب_ستيليشيت": "mkdocs_with_pdf.themes.mkdocs.get_stylesheet",
    "مكدوكس_ويث_بدف_ثيميس_مكدوكس_جلب_سكريبت_ساورسيس": "mkdocs_with_pdf.themes.mkdocs.get_script_sources",
    "مكدوكس_ويث_بدف_ثيميس_مكدوكس_ينجيكت_لينك": "mkdocs_with_pdf.themes.mkdocs.inject_link",
    "مكدوكس_ويث_بدف_جينيراتور_جينيراتور": "mkdocs_with_pdf.generator.Generator",
    "مكدوكس_ويث_بدف_جينيراتور_جينيراتور_عند_بوست_باج": "mkdocs_with_pdf.generator.Generator.on_post_page",
    "مكدوكس_ويث_بدف_جينيراتور_جينيراتور_عند_بوست_بويلد": "mkdocs_with_pdf.generator.Generator.on_post_build",
    "مكدوكس_ويث_بدف_جينيراتور_جينيراتور_عند_ناف": "mkdocs_with_pdf.generator.Generator.on_nav",
    "مكدوكس_ويث_بدف_خيارات_خيارات": "mkdocs_with_pdf.options.Options",
    "مكدوكس_ويث_بدف_دريفيرس_هيدليس_تشروم_هيدليس_تشروم_دريفير": "mkdocs_with_pdf.drivers.headless_chrome.HeadlessChromeDriver",
    "مكدوكس_ويث_بدف_دريفيرس_هيدليس_تشروم_هيدليس_تشروم_دريفير_ريندير": "mkdocs_with_pdf.drivers.headless_chrome.HeadlessChromeDriver.render",
    "مكدوكس_ويث_بدف_دريفيرس_هيدليس_تشروم_هيدليس_تشروم_دريفير_سيتوب": "mkdocs_with_pdf.drivers.headless_chrome.HeadlessChromeDriver.setup",
    "مكدوكس_ويث_بدف_دريفيرس_يفينت_هوك_يفينت_هوك_هاندلير": "mkdocs_with_pdf.drivers.event_hook.EventHookHandler",
    "مكدوكس_ويث_بدف_دريفيرس_يفينت_هوك_يفينت_هوك_هاندلير_بر_بدف_ريندير": "mkdocs_with_pdf.drivers.event_hook.EventHookHandler.pre_pdf_render",
    "مكدوكس_ويث_بدف_دريفيرس_يفينت_هوك_يفينت_هوك_هاندلير_بر_جس_ريندير": "mkdocs_with_pdf.drivers.event_hook.EventHookHandler.pre_js_render",
    "مكدوكس_ويث_بدف_دريفيرس_يفينت_هوك_يفينت_هوك_هاندلير_عند_سيرف": "mkdocs_with_pdf.drivers.event_hook.EventHookHandler.on_serve",
    "مكدوكس_ويث_بدف_دريفيرس_يفينت_هوك_يفينت_هوك_هاندلير_ينجيكت_لينك": "mkdocs_with_pdf.drivers.event_hook.EventHookHandler.inject_link",
    "مكدوكس_ويث_بدف_ستيليس_ستيل_فور_برينت": "mkdocs_with_pdf.styles.style_for_print",
    "مكدوكس_ويث_بدف_كوفير_ماك_كوفير": "mkdocs_with_pdf.cover.make_cover",
    "مكدوكس_ويث_بدف_وتيلس_تابيد_ضبط_وتيل_وراب_تابيد_ضبط_كونتينت": "mkdocs_with_pdf.utils.tabbed_set_util.wrap_tabbed_set_content",
    "مكدوكس_ويث_بدف_وتيلس_ساوب_وتيل_كلون_يليمينت": "mkdocs_with_pdf.utils.soup_util.clone_element",
    "مكدوكس_ويث_بدف_وتيلس_سيكتيون_جلب_سيكتيون_مسار": "mkdocs_with_pdf.utils.section.get_section_path",
    "مكدوكس_ويث_بدف_وتيلس_لياوت_وتيل_كونفيرت_فور_تو_كولومنس": "mkdocs_with_pdf.utils.layout_util.convert_for_two_columns",
    "مكدوكس_ويث_بدف_وتيلس_يفرام_وتيل_كونفيرت_يفرام": "mkdocs_with_pdf.utils.iframe_util.convert_iframe",
    "مكدوكس_ويث_بدف_وتيلس_يماج_وتيل_فيكس_يماج_اليجنمينت": "mkdocs_with_pdf.utils.image_util.fix_image_alignment",
    "مكدوكس_ويث_بدف_وتيلس_يماج_وتيل_يماجيس_حجم_إلى_هالف_ين": "mkdocs_with_pdf.utils.image_util.images_size_to_half_in",
    "مكدوكس_ويث_بدف_وتيلس_يموجي_وتيل_فيكس_تويموجي": "mkdocs_with_pdf.utils.emoji_util.fix_twemoji",
}

MKDOCS_WITH_PDF_CONSTS = {
    "مكدوكس_ويث_بدف_دريفيرس_هيدليس_تشروم_PIPE": "mkdocs_with_pdf.drivers.headless_chrome.PIPE",
}

IMPORT_MODULES = ['mkdocs_with_pdf', 'mkdocs_with_pdf.cover', 'mkdocs_with_pdf.drivers.event_hook', 'mkdocs_with_pdf.drivers.headless_chrome', 'mkdocs_with_pdf.generator', 'mkdocs_with_pdf.options', 'mkdocs_with_pdf.plugin', 'mkdocs_with_pdf.preprocessor', 'mkdocs_with_pdf.preprocessor.links.transform', 'mkdocs_with_pdf.preprocessor.links.util', 'mkdocs_with_pdf.styles', 'mkdocs_with_pdf.templates.filters.datetime', 'mkdocs_with_pdf.templates.filters.url', 'mkdocs_with_pdf.templates.template', 'mkdocs_with_pdf.themes.generic', 'mkdocs_with_pdf.themes.material', 'mkdocs_with_pdf.themes.mkdocs', 'mkdocs_with_pdf.toc', 'mkdocs_with_pdf.utils.emoji_util', 'mkdocs_with_pdf.utils.iframe_util', 'mkdocs_with_pdf.utils.image_util', 'mkdocs_with_pdf.utils.layout_util', 'mkdocs_with_pdf.utils.section', 'mkdocs_with_pdf.utils.soup_util', 'mkdocs_with_pdf.utils.tabbed_set_util']
IMPORT_CHECK = r"(?<![\w.])(?:mkdocs_with_pdf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOCS_WITH_PDF_HELP = [
    "# mkdocs_with_pdf - مكتبة mkdocs_with_pdf للغة APL",
]

_MKDOCS_WITH_PDF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkdocs_with_pdf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKDOCS_WITH_PDF_CONSTS:
        return MKDOCS_WITH_PDF_CONSTS[word]
    if word in MKDOCS_WITH_PDF_FUNCS:
        return MKDOCS_WITH_PDF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKDOCS_WITH_PDF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKDOCS_WITH_PDF_TOKEN.sub(_mkdocs_with_pdf_replace, text)
