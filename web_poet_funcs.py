"""مولّد تلقائياً — مكتبة web_poet لـ APL.

مكتبة web_poet للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية web_poet، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WEB_POET_FUNCS = {
    "ويب_بويت_انوتاتيد_انوتاتيد_ينستانك": "web_poet.annotated.AnnotatedInstance",
    "ويب_بويت_انوتاتيد_انوتاتيد_ينستانك_جلب_انوتاتيد_كلس": "web_poet.annotated.AnnotatedInstance.get_annotated_cls",
    "ويب_بويت_انوتاتيد_انوتاتيون_ديكود": "web_poet.annotated.annotation_decode",
    "ويب_بويت_انوتاتيد_انوتاتيون_ينكود": "web_poet.annotated.annotation_encode",
    "ويب_بويت_باج_ينبوتس_إحصاءات_إحصاءات": "web_poet.page_inputs.stats.Stats",
    "ويب_بويت_باج_ينبوتس_إحصاءات_إحصاءات_ضبط": "web_poet.page_inputs.stats.Stats.set",
    "ويب_بويت_باج_ينبوتس_إحصاءات_إحصاءات_ينك": "web_poet.page_inputs.stats.Stats.inc",
    "ويب_بويت_باج_ينبوتس_إحصاءات_حالة_كوليكتور": "web_poet.page_inputs.stats.StatCollector",
    "ويب_بويت_باج_ينبوتس_إحصاءات_حالة_كوليكتور_ضبط": "web_poet.page_inputs.stats.StatCollector.set",
    "ويب_بويت_باج_ينبوتس_إحصاءات_حالة_كوليكتور_ينك": "web_poet.page_inputs.stats.StatCollector.inc",
    "ويب_بويت_باج_ينبوتس_إحصاءات_دومي_حالة_كوليكتور": "web_poet.page_inputs.stats.DummyStatCollector",
    "ويب_بويت_باج_ينبوتس_إحصاءات_دومي_حالة_كوليكتور_ضبط": "web_poet.page_inputs.stats.DummyStatCollector.set",
    "ويب_بويت_باج_ينبوتس_إحصاءات_دومي_حالة_كوليكتور_ينك": "web_poet.page_inputs.stats.DummyStatCollector.inc",
    "ويب_بويت_باج_ينبوتس_إحصاءات_قاموس_حالة_كوليكتور": "web_poet.page_inputs.stats.DictStatCollector",
    "ويب_بويت_باج_ينبوتس_باج_بارامس_باج_بارامس": "web_poet.page_inputs.page_params.PageParams",
    "ويب_بويت_باج_ينبوتس_بروسير_بروسير_ريسبونس": "web_poet.page_inputs.browser.BrowserResponse",
    "ويب_بويت_باج_ينبوتس_بروسير_بروسير_هتمل": "web_poet.page_inputs.browser.BrowserHtml",
    "ويب_بويت_باج_ينبوتس_ريسبونس_أي_ريسبونس": "web_poet.page_inputs.response.AnyResponse",
    "ويب_بويت_باج_ينبوتس_كلينت_هتب_كلينت": "web_poet.page_inputs.client.HttpClient",
    "ويب_بويت_باج_ينبوتس_كلينت_هتب_كلينت_باتش_يكسيكوت": "web_poet.page_inputs.client.HttpClient.batch_execute",
    "ويب_بويت_باج_ينبوتس_كلينت_هتب_كلينت_بوست": "web_poet.page_inputs.client.HttpClient.post",
    "ويب_بويت_باج_ينبوتس_كلينت_هتب_كلينت_جلب": "web_poet.page_inputs.client.HttpClient.get",
    "ويب_بويت_باج_ينبوتس_كلينت_هتب_كلينت_جلب_سافيد_ريسبونسيس": "web_poet.page_inputs.client.HttpClient.get_saved_responses",
    "ويب_بويت_باج_ينبوتس_كلينت_هتب_كلينت_ريكويست": "web_poet.page_inputs.client.HttpClient.request",
    "ويب_بويت_باج_ينبوتس_كلينت_هتب_كلينت_يكسيكوت": "web_poet.page_inputs.client.HttpClient.execute",
    "ويب_بويت_باج_ينبوتس_هتب_ريكويست_فينجيربرينت": "web_poet.page_inputs.http.request_fingerprint",
    "ويب_بويت_باج_ينبوتس_هتب_هتب_ريسبونس": "web_poet.page_inputs.http.HttpResponse",
    "ويب_بويت_باج_ينبوتس_هتب_هتب_ريسبونس_بودي": "web_poet.page_inputs.http.HttpResponseBody",
    "ويب_بويت_باج_ينبوتس_هتب_هتب_ريسبونس_بودي_بوم_ينكودينج": "web_poet.page_inputs.http.HttpResponseBody.bom_encoding",
    "ويب_بويت_باج_ينبوتس_هتب_هتب_ريسبونس_بودي_جسون": "web_poet.page_inputs.http.HttpResponseBody.json",
    "ويب_بويت_باج_ينبوتس_هتب_هتب_ريسبونس_بودي_ديكلاريد_ينكودينج": "web_poet.page_inputs.http.HttpResponseBody.declared_encoding",
    "ويب_بويت_باج_ينبوتس_هتب_هتب_ريسبونس_جسون": "web_poet.page_inputs.http.HttpResponse.json",
    "ويب_بويت_باج_ينبوتس_هتب_هتب_ريسبونس_هيديرس": "web_poet.page_inputs.http.HttpResponseHeaders",
    "ويب_بويت_باج_ينبوتس_هتب_هتب_ريسبونس_هيديرس_ديكلاريد_ينكودينج": "web_poet.page_inputs.http.HttpResponseHeaders.declared_encoding",
    "ويب_بويت_باج_ينبوتس_هتب_هتب_ريكويست": "web_poet.page_inputs.http.HttpRequest",
    "ويب_بويت_باج_ينبوتس_هتب_هتب_ريكويست_بودي": "web_poet.page_inputs.http.HttpRequestBody",
    "ويب_بويت_باج_ينبوتس_هتب_هتب_ريكويست_هيديرس": "web_poet.page_inputs.http.HttpRequestHeaders",
    "ويب_بويت_باج_ينبوتس_هتب_هتب_ريكويست_ورلجوين": "web_poet.page_inputs.http.HttpRequest.urljoin",
    "ويب_بويت_باج_ينبوتس_ورل_ريسبونس_ورل": "web_poet.page_inputs.url.ResponseUrl",
    "ويب_بويت_باج_ينبوتس_ورل_ريكويست_ورل": "web_poet.page_inputs.url.RequestUrl",
    "ويب_بويت_باجيس_بروسير_باج": "web_poet.pages.BrowserPage",
    "ويب_بويت_باجيس_جلب_عنصر_كلس": "web_poet.pages.get_item_cls",
    "ويب_بويت_باجيس_ريتورنس": "web_poet.pages.Returns",
    "ويب_بويت_باجيس_سيليكتور_جمّع": "web_poet.pages.SelectorGroup",
    "ويب_بويت_باجيس_سيليكتور_يكستراكتور": "web_poet.pages.SelectorExtractor",
    "ويب_بويت_باجيس_عنصر_باج": "web_poet.pages.ItemPage",
    "ويب_بويت_باجيس_عنصر_باج_إلى_عنصر": "web_poet.pages.ItemPage.to_item",
    "ويب_بويت_باجيس_فاليداتيس_ينبوت": "web_poet.pages.validates_input",
    "ويب_بويت_باجيس_هل_ينجيكتابل": "web_poet.pages.is_injectable",
    "ويب_بويت_باجيس_ويب_باج": "web_poet.pages.WebPage",
    "ويب_بويت_باجيس_يكستراكتور": "web_poet.pages.Extractor",
    "ويب_بويت_باجيس_يكستراكتور_إلى_عنصر": "web_poet.pages.Extractor.to_item",
    "ويب_بويت_باجيس_ينجيكتابل": "web_poet.pages.Injectable",
    "ويب_بويت_روليس_ابلي_رول": "web_poet.rules.ApplyRule",
    "ويب_بويت_روليس_استهلك_مودوليس": "web_poet.rules.consume_modules",
    "ويب_بويت_روليس_روليس_ريجيستري": "web_poet.rules.RulesRegistry",
    "ويب_بويت_روليس_روليس_ريجيستري_أضف_رول": "web_poet.rules.RulesRegistry.add_rule",
    "ويب_بويت_روليس_روليس_ريجيستري_باج_كلس_فور_عنصر": "web_poet.rules.RulesRegistry.page_cls_for_item",
    "ويب_بويت_روليس_روليس_ريجيستري_توب_روليس_فور_عنصر": "web_poet.rules.RulesRegistry.top_rules_for_item",
    "ويب_بويت_روليس_روليس_ريجيستري_جلب_روليس": "web_poet.rules.RulesRegistry.get_rules",
    "ويب_بويت_روليس_روليس_ريجيستري_سيرتش": "web_poet.rules.RulesRegistry.search",
    "ويب_بويت_روليس_روليس_ريجيستري_هاندل_ورلس": "web_poet.rules.RulesRegistry.handle_urls",
    "ويب_بويت_روليس_روليس_ريجيستري_وفيريديس_فور": "web_poet.rules.RulesRegistry.overrides_for",
    "ويب_بويت_سيرياليزاتيون_ابي_حمّل_كلاس": "web_poet.serialization.api.load_class",
    "ويب_بويت_سيرياليزاتيون_ابي_ديسيرياليز": "web_poet.serialization.api.deserialize",
    "ويب_بويت_سيرياليزاتيون_ابي_ديسيرياليز_ليف": "web_poet.serialization.api.deserialize_leaf",
    "ويب_بويت_سيرياليزاتيون_ابي_ريجيستير_سيرياليزاتيون": "web_poet.serialization.api.register_serialization",
    "ويب_بويت_سيرياليزاتيون_ابي_سيرياليز": "web_poet.serialization.api.serialize",
    "ويب_بويت_سيرياليزاتيون_ابي_سيرياليز_ليف": "web_poet.serialization.api.serialize_leaf",
    "ويب_بويت_سيرياليزاتيون_ابي_سيرياليزيد_بيانات_ملف_ستوراج": "web_poet.serialization.api.SerializedDataFileStorage",
    "ويب_بويت_سيرياليزاتيون_ابي_سيرياليزيد_بيانات_ملف_ستوراج_اقرأ": "web_poet.serialization.api.SerializedDataFileStorage.read",
    "ويب_بويت_سيرياليزاتيون_ابي_سيرياليزيد_بيانات_ملف_ستوراج_اكتب": "web_poet.serialization.api.SerializedDataFileStorage.write",
    "ويب_بويت_فيلدس_جلب_فيلدس_قاموس": "web_poet.fields.get_fields_dict",
    "ويب_بويت_فيلدس_عنصر_فروم_فيلدس": "web_poet.fields.item_from_fields",
    "ويب_بويت_فيلدس_عنصر_فروم_فيلدس_تزامن": "web_poet.fields.item_from_fields_sync",
    "ويب_بويت_فيلدس_فيلد": "web_poet.fields.field",
    "ويب_بويت_فيلدس_فيلد_معلومات": "web_poet.fields.FieldInfo",
    "ويب_بويت_فيلدس_فيلدس_ميكسين": "web_poet.fields.FieldsMixin",
    "ويب_بويت_ميكسينس_ريسبونس_شورتكوتس_ميكسين": "web_poet.mixins.ResponseShortcutsMixin",
    "ويب_بويت_ميكسينس_ريسبونس_شورتكوتس_ميكسين_ورلجوين": "web_poet.mixins.ResponseShortcutsMixin.urljoin",
    "ويب_بويت_ميكسينس_سيليكتابل_ميكسين": "web_poet.mixins.SelectableMixin",
    "ويب_بويت_ميكسينس_سيليكتور_شورتكوتس_ميكسين": "web_poet.mixins.SelectorShortcutsMixin",
    "ويب_بويت_ميكسينس_سيليكتور_شورتكوتس_ميكسين_جميسباث": "web_poet.mixins.SelectorShortcutsMixin.jmespath",
    "ويب_بويت_ميكسينس_سيليكتور_شورتكوتس_ميكسين_كس": "web_poet.mixins.SelectorShortcutsMixin.css",
    "ويب_بويت_ميكسينس_سيليكتور_شورتكوتس_ميكسين_كسباث": "web_poet.mixins.SelectorShortcutsMixin.xpath",
    "ويب_بويت_ميكسينس_ورل_شورتكوتس_ميكسين": "web_poet.mixins.UrlShortcutsMixin",
    "ويب_بويت_ميكسينس_ورل_شورتكوتس_ميكسين_ورلجوين": "web_poet.mixins.UrlShortcutsMixin.urljoin",
    "ويب_بويت_هتمل_ميتاداتا_ميتا_ريفريش": "web_poet.html_metadata.MetaRefresh",
    "ويب_بويت_هتمل_ميتاداتا_هتمل_ميتاداتا": "web_poet.html_metadata.HtmlMetadata",
    "ويب_بويت_وتيلس_اس_قائمة": "web_poet.utils.as_list",
    "ويب_بويت_وتيلس_جلب_جينيريك_بارام": "web_poet.utils.get_generic_param",
    "ويب_بويت_وتيلس_جلب_فق_كلاس_اسم": "web_poet.utils.get_fq_class_name",
    "ويب_بويت_وتيلس_كالابل_يملك_باراميتير": "web_poet.utils.callable_has_parameter",
    "ويب_بويت_وتيلس_مخزّن_ميثود": "web_poet.utils.cached_method",
    "ويب_بويت_وتيلس_ميمويزيميثود_نورجس": "web_poet.utils.memoizemethod_noargs",
    "ويب_بويت_وتيلس_نص_إلى_باتيرن": "web_poet.utils.str_to_pattern",
    "ويب_بويت_وتيلس_ينسور_اويتابل": "web_poet.utils.ensure_awaitable",
    "ويب_بويت_يكسيبتيونس_كور_إعادة_محاولة": "web_poet.exceptions.core.Retry",
    "ويب_بويت_يكسيبتيونس_كور_باج_وبجيكت_اكتيون": "web_poet.exceptions.core.PageObjectAction",
    "ويب_بويت_يكسيبتيونس_كور_ريكويست_دونلودير_فار_خطأ": "web_poet.exceptions.core.RequestDownloaderVarError",
    "ويب_بويت_يكسيبتيونس_كور_نو_سافيد_هتب_ريسبونس": "web_poet.exceptions.core.NoSavedHttpResponse",
    "ويب_بويت_يكسيبتيونس_كور_وس_فالباك": "web_poet.exceptions.core.UseFallback",
    "ويب_بويت_يكسيبتيونس_هتب_هتب_خطأ": "web_poet.exceptions.http.HttpError",
    "ويب_بويت_يكسيبتيونس_هتب_هتب_ريسبونس_خطأ": "web_poet.exceptions.http.HttpResponseError",
    "ويب_بويت_يكسيبتيونس_هتب_هتب_ريكويست_خطأ": "web_poet.exceptions.http.HttpRequestError",
}

WEB_POET_CONSTS = {
    "ويب_بويت_باج_ينبوتس_كلينت_TYPE_تشيكينج": "web_poet.page_inputs.client.TYPE_CHECKING",
    "ويب_بويت_سيرياليزاتيون_ابي_TYPE_تشيكينج": "web_poet.serialization.api.TYPE_CHECKING",
    "ويب_بويت_ميكسينس_TYPE_تشيكينج": "web_poet.mixins.TYPE_CHECKING",
    "ويب_بويت_يكسيبتيونس_كور_TYPE_تشيكينج": "web_poet.exceptions.core.TYPE_CHECKING",
}

IMPORT_MODULES = ['web_poet', 'web_poet.annotated', 'web_poet.exceptions.core', 'web_poet.exceptions.http', 'web_poet.fields', 'web_poet.html_metadata', 'web_poet.mixins', 'web_poet.page_inputs.browser', 'web_poet.page_inputs.client', 'web_poet.page_inputs.http', 'web_poet.page_inputs.page_params', 'web_poet.page_inputs.response', 'web_poet.page_inputs.stats', 'web_poet.page_inputs.url', 'web_poet.pages', 'web_poet.rules', 'web_poet.serialization.api', 'web_poet.utils']
IMPORT_CHECK = r"(?<![\w.])(?:web_poet)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WEB_POET_HELP = [
    "# web_poet - مكتبة web_poet للغة APL",
]

_WEB_POET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _web_poet_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WEB_POET_CONSTS:
        return WEB_POET_CONSTS[word]
    if word in WEB_POET_FUNCS:
        return WEB_POET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WEB_POET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WEB_POET_TOKEN.sub(_web_poet_replace, text)
