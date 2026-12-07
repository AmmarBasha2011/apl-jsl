"""مولّد تلقائياً — مكتبة jsl لـ APL.

مكتبة jsl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSL_FUNCS = {
    "جسل_دوكومينت_خيارات": "jsl.document.Options",
    "جسل_دوكومينت_دوكومينت": "jsl.document.Document",
    "جسل_دوكومينت_دوكومينت_باكيند": "jsl.document.DocumentBackend",
    "جسل_دوكومينت_دوكومينت_باكيند_ريسولف_اند_تكرار_بروبيرتيس": "jsl.document.DocumentBackend.resolve_and_iter_properties",
    "جسل_دوكومينت_دوكومينت_تكرار_فيلدس": "jsl.document.Document.iter_fields",
    "جسل_دوكومينت_دوكومينت_جلب_ديفينيتيون_يد": "jsl.document.Document.get_definition_id",
    "جسل_دوكومينت_دوكومينت_جلب_ديفينيتيونس_اند_ستشيما": "jsl.document.Document.get_definitions_and_schema",
    "جسل_دوكومينت_دوكومينت_جلب_ستشيما": "jsl.document.Document.get_schema",
    "جسل_دوكومينت_دوكومينت_ريسولف_اند_تكرار_فيلدس": "jsl.document.Document.resolve_and_iter_fields",
    "جسل_دوكومينت_دوكومينت_ريسولف_اند_والك": "jsl.document.Document.resolve_and_walk",
    "جسل_دوكومينت_دوكومينت_ريسولف_فيلد": "jsl.document.Document.resolve_field",
    "جسل_دوكومينت_دوكومينت_ميتا": "jsl.document.DocumentMeta",
    "جسل_دوكومينت_دوكومينت_ميتا_إنشاء_خيارات": "jsl.document.DocumentMeta.create_options",
    "جسل_دوكومينت_دوكومينت_ميتا_كوليكت_خيارات": "jsl.document.DocumentMeta.collect_options",
    "جسل_دوكومينت_دوكومينت_ميتا_كوليكت_فيلدس": "jsl.document.DocumentMeta.collect_fields",
    "جسل_دوكومينت_دوكومينت_هل_ريكورسيف": "jsl.document.Document.is_recursive",
    "جسل_دوكومينت_دوكومينت_والك": "jsl.document.Document.walk",
    "جسل_روليس_ريسولفابل": "jsl.roles.Resolvable",
    "جسل_روليس_ريسولفابل_تكرار_بوسيبل_قيم": "jsl.roles.Resolvable.iter_possible_values",
    "جسل_روليس_ريسولفابل_ريسولف": "jsl.roles.Resolvable.resolve",
    "جسل_روليس_ريسولوتيون": "jsl.roles.Resolution",
    "جسل_روليس_سكوب": "jsl.roles.Scope",
    "جسل_روليس_فار": "jsl.roles.Var",
    "جسل_روليس_فار_تكرار_بوسيبل_قيم": "jsl.roles.Var.iter_possible_values",
    "جسل_روليس_فار_ريسولف": "jsl.roles.Var.resolve",
    "جسل_روليس_كل": "jsl.roles.all_",
    "جسل_روليس_كونستروكت_ماتشير": "jsl.roles.construct_matcher",
    "جسل_روليس_نوت": "jsl.roles.not_",
    "جسل_ريجيستري_احذف_دوكومينت": "jsl.registry.remove_document",
    "جسل_ريجيستري_امسح": "jsl.registry.clear",
    "جسل_ريجيستري_بوت_دوكومينت": "jsl.registry.put_document",
    "جسل_ريجيستري_تكرار_دوكومينتس": "jsl.registry.iter_documents",
    "جسل_ريجيستري_جلب_دوكومينت": "jsl.registry.get_document",
    "جسل_ريسولوتيونسكوب_ريسولوتيون_سكوب": "jsl.resolutionscope.ResolutionScope",
    "جسل_ريسولوتيونسكوب_ريسولوتيون_سكوب_إنشاء_ريف": "jsl.resolutionscope.ResolutionScope.create_ref",
    "جسل_ريسولوتيونسكوب_ريسولوتيون_سكوب_التير": "jsl.resolutionscope.ResolutionScope.alter",
    "جسل_ريسولوتيونسكوب_ريسولوتيون_سكوب_ريبلاك": "jsl.resolutionscope.ResolutionScope.replace",
    "جسل_فيلدس_أساس_أساس_ستشيما_فيلد": "jsl.fields.base.BaseSchemaField",
    "جسل_فيلدس_أساس_أساس_ستشيما_فيلد_جلب_افتراضي": "jsl.fields.base.BaseSchemaField.get_default",
    "جسل_فيلدس_أساس_أساس_ستشيما_فيلد_جلب_ينوم": "jsl.fields.base.BaseSchemaField.get_enum",
    "جسل_فيلدس_أساس_أساس_فيلد": "jsl.fields.base.BaseField",
    "جسل_فيلدس_أساس_أساس_فيلد_تكرار_بوسيبل_قيم": "jsl.fields.base.BaseField.iter_possible_values",
    "جسل_فيلدس_أساس_أساس_فيلد_تكرار_فيلدس": "jsl.fields.base.BaseField.iter_fields",
    "جسل_فيلدس_أساس_أساس_فيلد_جلب_ديفينيتيونس_اند_ستشيما": "jsl.fields.base.BaseField.get_definitions_and_schema",
    "جسل_فيلدس_أساس_أساس_فيلد_جلب_ستشيما": "jsl.fields.base.BaseField.get_schema",
    "جسل_فيلدس_أساس_أساس_فيلد_ريسولف": "jsl.fields.base.BaseField.resolve",
    "جسل_فيلدس_أساس_أساس_فيلد_ريسولف_اتر": "jsl.fields.base.BaseField.resolve_attr",
    "جسل_فيلدس_أساس_أساس_فيلد_ريسولف_اند_تكرار_فيلدس": "jsl.fields.base.BaseField.resolve_and_iter_fields",
    "جسل_فيلدس_أساس_أساس_فيلد_ريسولف_اند_والك": "jsl.fields.base.BaseField.resolve_and_walk",
    "جسل_فيلدس_أساس_أساس_فيلد_والك": "jsl.fields.base.BaseField.walk",
    "جسل_فيلدس_أساس_نول_سينتينيل": "jsl.fields.base.NullSentinel",
    "جسل_فيلدس_بريميتيف_I_بف_4_فيلد": "jsl.fields.primitive.IPv4Field",
    "جسل_فيلدس_بريميتيف_بولين_فيلد": "jsl.fields.primitive.BooleanField",
    "جسل_فيلدس_بريميتيف_تاريخ_وقت_فيلد": "jsl.fields.primitive.DateTimeField",
    "جسل_فيلدس_بريميتيف_رقم_فيلد": "jsl.fields.primitive.NumberField",
    "جسل_فيلدس_بريميتيف_صحيح_فيلد": "jsl.fields.primitive.IntField",
    "جسل_فيلدس_بريميتيف_نص_فيلد": "jsl.fields.primitive.StringField",
    "جسل_فيلدس_بريميتيف_نول_فيلد": "jsl.fields.primitive.NullField",
    "جسل_فيلدس_بريميتيف_وري_فيلد": "jsl.fields.primitive.UriField",
    "جسل_فيلدس_بريميتيف_يميل_فيلد": "jsl.fields.primitive.EmailField",
    "جسل_فيلدس_كومباوند_أساس_من_فيلد": "jsl.fields.compound.BaseOfField",
    "جسل_فيلدس_كومباوند_أساس_من_فيلد_تكرار_فيلدس": "jsl.fields.compound.BaseOfField.iter_fields",
    "جسل_فيلدس_كومباوند_أساس_من_فيلد_ريسولف_اند_تكرار_فيلدس": "jsl.fields.compound.BaseOfField.resolve_and_iter_fields",
    "جسل_فيلدس_كومباوند_أي_من_فيلد": "jsl.fields.compound.AnyOfField",
    "جسل_فيلدس_كومباوند_اري_فيلد": "jsl.fields.compound.ArrayField",
    "جسل_فيلدس_كومباوند_اري_فيلد_تكرار_فيلدس": "jsl.fields.compound.ArrayField.iter_fields",
    "جسل_فيلدس_كومباوند_اري_فيلد_ريسولف_اند_تكرار_فيلدس": "jsl.fields.compound.ArrayField.resolve_and_iter_fields",
    "جسل_فيلدس_كومباوند_دوكومينت_فيلد": "jsl.fields.compound.DocumentField",
    "جسل_فيلدس_كومباوند_دوكومينت_فيلد_تكرار_فيلدس": "jsl.fields.compound.DocumentField.iter_fields",
    "جسل_فيلدس_كومباوند_دوكومينت_فيلد_ريسولف_اند_والك": "jsl.fields.compound.DocumentField.resolve_and_walk",
    "جسل_فيلدس_كومباوند_دوكومينت_فيلد_والك": "jsl.fields.compound.DocumentField.walk",
    "جسل_فيلدس_كومباوند_ريف_فيلد": "jsl.fields.compound.RefField",
    "جسل_فيلدس_كومباوند_ريف_فيلد_والك": "jsl.fields.compound.RefField.walk",
    "جسل_فيلدس_كومباوند_قاموس_فيلد": "jsl.fields.compound.DictField",
    "جسل_فيلدس_كومباوند_قاموس_فيلد_تكرار_فيلدس": "jsl.fields.compound.DictField.iter_fields",
    "جسل_فيلدس_كومباوند_قاموس_فيلد_ريسولف_اند_تكرار_فيلدس": "jsl.fields.compound.DictField.resolve_and_iter_fields",
    "جسل_فيلدس_كومباوند_كل_من_فيلد": "jsl.fields.compound.AllOfField",
    "جسل_فيلدس_كومباوند_نوت_فيلد": "jsl.fields.compound.NotField",
    "جسل_فيلدس_كومباوند_نوت_فيلد_تكرار_فيلدس": "jsl.fields.compound.NotField.iter_fields",
    "جسل_فيلدس_كومباوند_نوت_فيلد_ريسولف_اند_تكرار_فيلدس": "jsl.fields.compound.NotField.resolve_and_iter_fields",
    "جسل_فيلدس_كومباوند_واحد_من_فيلد": "jsl.fields.compound.OneOfField",
    "جسل_فيلدس_وتيل_فاليدات": "jsl.fields.util.validate",
    "جسل_فيلدس_وتيل_فاليدات_ريجيكس": "jsl.fields.util.validate_regex",
    "جسل_يكسيبتيونس_اتريبوت_ستيب": "jsl.exceptions.AttributeStep",
    "جسل_يكسيبتيونس_بروسيسينج": "jsl.exceptions.processing",
    "جسل_يكسيبتيونس_دوكومينت_ستيب": "jsl.exceptions.DocumentStep",
    "جسل_يكسيبتيونس_ستشيما_جينيراتيون_استثناء": "jsl.exceptions.SchemaGenerationException",
    "جسل_يكسيبتيونس_ستيب": "jsl.exceptions.Step",
    "جسل_يكسيبتيونس_عنصر_ستيب": "jsl.exceptions.ItemStep",
    "جسل_يكسيبتيونس_فيلد_ستيب": "jsl.exceptions.FieldStep",
}

JSL_CONSTS = {
    "جسل_ALL_OF": "jsl.ALL_OF",
    "جسل_ANY_OF": "jsl.ANY_OF",
    "جسل_ONE_OF": "jsl.ONE_OF",
    "جسل_افتراضي_ROLE": "jsl.DEFAULT_ROLE",
    "جسل_دوكومينت_ALL_OF": "jsl.document.ALL_OF",
    "جسل_دوكومينت_ANY_OF": "jsl.document.ANY_OF",
    "جسل_دوكومينت_ONE_OF": "jsl.document.ONE_OF",
    "جسل_دوكومينت_افتراضي_ROLE": "jsl.document.DEFAULT_ROLE",
    "جسل_دوكومينت_ينلين": "jsl.document.INLINE",
    "جسل_روليس_افتراضي_ROLE": "jsl.roles.DEFAULT_ROLE",
    "جسل_ريكورسيف_ريفيرينك_كونستانت": "jsl.RECURSIVE_REFERENCE_CONSTANT",
    "جسل_فيلدس_أساس_افتراضي_ROLE": "jsl.fields.base.DEFAULT_ROLE",
    "جسل_فيلدس_بريميتيف_افتراضي_ROLE": "jsl.fields.primitive.DEFAULT_ROLE",
    "جسل_فيلدس_ريكورسيف_ريفيرينك_كونستانت": "jsl.fields.RECURSIVE_REFERENCE_CONSTANT",
    "جسل_فيلدس_كومباوند_افتراضي_ROLE": "jsl.fields.compound.DEFAULT_ROLE",
    "جسل_فيلدس_كومباوند_ريكورسيف_ريفيرينك_كونستانت": "jsl.fields.compound.RECURSIVE_REFERENCE_CONSTANT",
    "جسل_يكسيبتيونس_افتراضي_ROLE": "jsl.exceptions.DEFAULT_ROLE",
    "جسل_ينلين": "jsl.INLINE",
}

IMPORT_MODULES = ['jsl', 'jsl.document', 'jsl.exceptions', 'jsl.fields', 'jsl.fields.base', 'jsl.fields.compound', 'jsl.fields.primitive', 'jsl.fields.util', 'jsl.registry', 'jsl.resolutionscope', 'jsl.roles']
IMPORT_CHECK = r"(?<![\w.])(?:jsl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSL_HELP = [
    "# jsl - مكتبة jsl للغة APL",
]

_JSL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSL_CONSTS:
        return JSL_CONSTS[word]
    if word in JSL_FUNCS:
        return JSL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSL_TOKEN.sub(_jsl_replace, text)
