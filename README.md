Last updated: 2026-12-07

# مكتبة jsl للغة APL

مكتبة jsl للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jsl`.

## التثبيت

```
عمار مكتبة تحميل jsl
```

أو من داخل مشروعك:

```apl
استورد jsl
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jsl`، فلازم تكون متسطبة:

```
pip install jsl
```

## الكلمات اللي بتضيفها

**108 عنصراً عربياً** (الدوال: 90، الثوابت: 18).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جسل_دوكومينت_خيارات` | `jsl.document.Options` | دالة |
| `جسل_دوكومينت_دوكومينت` | `jsl.document.Document` | دالة |
| `جسل_دوكومينت_دوكومينت_باكيند` | `jsl.document.DocumentBackend` | دالة |
| `جسل_دوكومينت_دوكومينت_باكيند_ريسولف_اند_تكرار_بروبيرتيس` | `jsl.document.DocumentBackend.resolve_and_iter_properties` | دالة |
| `جسل_دوكومينت_دوكومينت_تكرار_فيلدس` | `jsl.document.Document.iter_fields` | دالة |
| `جسل_دوكومينت_دوكومينت_جلب_ديفينيتيون_يد` | `jsl.document.Document.get_definition_id` | دالة |
| `جسل_دوكومينت_دوكومينت_جلب_ديفينيتيونس_اند_ستشيما` | `jsl.document.Document.get_definitions_and_schema` | دالة |
| `جسل_دوكومينت_دوكومينت_جلب_ستشيما` | `jsl.document.Document.get_schema` | دالة |
| `جسل_دوكومينت_دوكومينت_ريسولف_اند_تكرار_فيلدس` | `jsl.document.Document.resolve_and_iter_fields` | دالة |
| `جسل_دوكومينت_دوكومينت_ريسولف_اند_والك` | `jsl.document.Document.resolve_and_walk` | دالة |
| `جسل_دوكومينت_دوكومينت_ريسولف_فيلد` | `jsl.document.Document.resolve_field` | دالة |
| `جسل_دوكومينت_دوكومينت_ميتا` | `jsl.document.DocumentMeta` | دالة |
| `جسل_دوكومينت_دوكومينت_ميتا_إنشاء_خيارات` | `jsl.document.DocumentMeta.create_options` | دالة |
| `جسل_دوكومينت_دوكومينت_ميتا_كوليكت_خيارات` | `jsl.document.DocumentMeta.collect_options` | دالة |
| `جسل_دوكومينت_دوكومينت_ميتا_كوليكت_فيلدس` | `jsl.document.DocumentMeta.collect_fields` | دالة |
| `جسل_دوكومينت_دوكومينت_هل_ريكورسيف` | `jsl.document.Document.is_recursive` | دالة |
| `جسل_دوكومينت_دوكومينت_والك` | `jsl.document.Document.walk` | دالة |
| `جسل_روليس_ريسولفابل` | `jsl.roles.Resolvable` | دالة |
| `جسل_روليس_ريسولفابل_تكرار_بوسيبل_قيم` | `jsl.roles.Resolvable.iter_possible_values` | دالة |
| `جسل_روليس_ريسولفابل_ريسولف` | `jsl.roles.Resolvable.resolve` | دالة |
| `جسل_روليس_ريسولوتيون` | `jsl.roles.Resolution` | دالة |
| `جسل_روليس_سكوب` | `jsl.roles.Scope` | دالة |
| `جسل_روليس_فار` | `jsl.roles.Var` | دالة |
| `جسل_روليس_فار_تكرار_بوسيبل_قيم` | `jsl.roles.Var.iter_possible_values` | دالة |
| `جسل_روليس_فار_ريسولف` | `jsl.roles.Var.resolve` | دالة |
| `جسل_روليس_كل` | `jsl.roles.all_` | دالة |
| `جسل_روليس_كونستروكت_ماتشير` | `jsl.roles.construct_matcher` | دالة |
| `جسل_روليس_نوت` | `jsl.roles.not_` | دالة |
| `جسل_ريجيستري_احذف_دوكومينت` | `jsl.registry.remove_document` | دالة |
| `جسل_ريجيستري_امسح` | `jsl.registry.clear` | دالة |
| `جسل_ريجيستري_بوت_دوكومينت` | `jsl.registry.put_document` | دالة |
| `جسل_ريجيستري_تكرار_دوكومينتس` | `jsl.registry.iter_documents` | دالة |
| `جسل_ريجيستري_جلب_دوكومينت` | `jsl.registry.get_document` | دالة |
| `جسل_ريسولوتيونسكوب_ريسولوتيون_سكوب` | `jsl.resolutionscope.ResolutionScope` | دالة |
| `جسل_ريسولوتيونسكوب_ريسولوتيون_سكوب_إنشاء_ريف` | `jsl.resolutionscope.ResolutionScope.create_ref` | دالة |
| `جسل_ريسولوتيونسكوب_ريسولوتيون_سكوب_التير` | `jsl.resolutionscope.ResolutionScope.alter` | دالة |
| `جسل_ريسولوتيونسكوب_ريسولوتيون_سكوب_ريبلاك` | `jsl.resolutionscope.ResolutionScope.replace` | دالة |
| `جسل_فيلدس_أساس_أساس_ستشيما_فيلد` | `jsl.fields.base.BaseSchemaField` | دالة |
| `جسل_فيلدس_أساس_أساس_ستشيما_فيلد_جلب_افتراضي` | `jsl.fields.base.BaseSchemaField.get_default` | دالة |
| `جسل_فيلدس_أساس_أساس_ستشيما_فيلد_جلب_ينوم` | `jsl.fields.base.BaseSchemaField.get_enum` | دالة |
| `جسل_فيلدس_أساس_أساس_فيلد` | `jsl.fields.base.BaseField` | دالة |
| `جسل_فيلدس_أساس_أساس_فيلد_تكرار_بوسيبل_قيم` | `jsl.fields.base.BaseField.iter_possible_values` | دالة |
| `جسل_فيلدس_أساس_أساس_فيلد_تكرار_فيلدس` | `jsl.fields.base.BaseField.iter_fields` | دالة |
| `جسل_فيلدس_أساس_أساس_فيلد_جلب_ديفينيتيونس_اند_ستشيما` | `jsl.fields.base.BaseField.get_definitions_and_schema` | دالة |
| `جسل_فيلدس_أساس_أساس_فيلد_جلب_ستشيما` | `jsl.fields.base.BaseField.get_schema` | دالة |
| `جسل_فيلدس_أساس_أساس_فيلد_ريسولف` | `jsl.fields.base.BaseField.resolve` | دالة |
| `جسل_فيلدس_أساس_أساس_فيلد_ريسولف_اتر` | `jsl.fields.base.BaseField.resolve_attr` | دالة |
| `جسل_فيلدس_أساس_أساس_فيلد_ريسولف_اند_تكرار_فيلدس` | `jsl.fields.base.BaseField.resolve_and_iter_fields` | دالة |
| `جسل_فيلدس_أساس_أساس_فيلد_ريسولف_اند_والك` | `jsl.fields.base.BaseField.resolve_and_walk` | دالة |
| `جسل_فيلدس_أساس_أساس_فيلد_والك` | `jsl.fields.base.BaseField.walk` | دالة |
| `جسل_فيلدس_أساس_نول_سينتينيل` | `jsl.fields.base.NullSentinel` | دالة |
| `جسل_فيلدس_بريميتيف_I_بف_4_فيلد` | `jsl.fields.primitive.IPv4Field` | دالة |
| `جسل_فيلدس_بريميتيف_بولين_فيلد` | `jsl.fields.primitive.BooleanField` | دالة |
| `جسل_فيلدس_بريميتيف_تاريخ_وقت_فيلد` | `jsl.fields.primitive.DateTimeField` | دالة |
| `جسل_فيلدس_بريميتيف_رقم_فيلد` | `jsl.fields.primitive.NumberField` | دالة |
| `جسل_فيلدس_بريميتيف_صحيح_فيلد` | `jsl.fields.primitive.IntField` | دالة |
| `جسل_فيلدس_بريميتيف_نص_فيلد` | `jsl.fields.primitive.StringField` | دالة |
| `جسل_فيلدس_بريميتيف_نول_فيلد` | `jsl.fields.primitive.NullField` | دالة |
| `جسل_فيلدس_بريميتيف_وري_فيلد` | `jsl.fields.primitive.UriField` | دالة |
| `جسل_فيلدس_بريميتيف_يميل_فيلد` | `jsl.fields.primitive.EmailField` | دالة |
| `جسل_فيلدس_كومباوند_أساس_من_فيلد` | `jsl.fields.compound.BaseOfField` | دالة |
| `جسل_فيلدس_كومباوند_أساس_من_فيلد_تكرار_فيلدس` | `jsl.fields.compound.BaseOfField.iter_fields` | دالة |
| `جسل_فيلدس_كومباوند_أساس_من_فيلد_ريسولف_اند_تكرار_فيلدس` | `jsl.fields.compound.BaseOfField.resolve_and_iter_fields` | دالة |
| `جسل_فيلدس_كومباوند_أي_من_فيلد` | `jsl.fields.compound.AnyOfField` | دالة |
| `جسل_فيلدس_كومباوند_اري_فيلد` | `jsl.fields.compound.ArrayField` | دالة |
| `جسل_فيلدس_كومباوند_اري_فيلد_تكرار_فيلدس` | `jsl.fields.compound.ArrayField.iter_fields` | دالة |
| `جسل_فيلدس_كومباوند_اري_فيلد_ريسولف_اند_تكرار_فيلدس` | `jsl.fields.compound.ArrayField.resolve_and_iter_fields` | دالة |
| `جسل_فيلدس_كومباوند_دوكومينت_فيلد` | `jsl.fields.compound.DocumentField` | دالة |
| `جسل_فيلدس_كومباوند_دوكومينت_فيلد_تكرار_فيلدس` | `jsl.fields.compound.DocumentField.iter_fields` | دالة |
| `جسل_فيلدس_كومباوند_دوكومينت_فيلد_ريسولف_اند_والك` | `jsl.fields.compound.DocumentField.resolve_and_walk` | دالة |
| `جسل_فيلدس_كومباوند_دوكومينت_فيلد_والك` | `jsl.fields.compound.DocumentField.walk` | دالة |
| `جسل_فيلدس_كومباوند_ريف_فيلد` | `jsl.fields.compound.RefField` | دالة |
| `جسل_فيلدس_كومباوند_ريف_فيلد_والك` | `jsl.fields.compound.RefField.walk` | دالة |
| `جسل_فيلدس_كومباوند_قاموس_فيلد` | `jsl.fields.compound.DictField` | دالة |
| `جسل_فيلدس_كومباوند_قاموس_فيلد_تكرار_فيلدس` | `jsl.fields.compound.DictField.iter_fields` | دالة |
| `جسل_فيلدس_كومباوند_قاموس_فيلد_ريسولف_اند_تكرار_فيلدس` | `jsl.fields.compound.DictField.resolve_and_iter_fields` | دالة |
| `جسل_فيلدس_كومباوند_كل_من_فيلد` | `jsl.fields.compound.AllOfField` | دالة |
| `جسل_فيلدس_كومباوند_نوت_فيلد` | `jsl.fields.compound.NotField` | دالة |
| `جسل_فيلدس_كومباوند_نوت_فيلد_تكرار_فيلدس` | `jsl.fields.compound.NotField.iter_fields` | دالة |
| `جسل_فيلدس_كومباوند_نوت_فيلد_ريسولف_اند_تكرار_فيلدس` | `jsl.fields.compound.NotField.resolve_and_iter_fields` | دالة |
| `جسل_فيلدس_كومباوند_واحد_من_فيلد` | `jsl.fields.compound.OneOfField` | دالة |
| `جسل_فيلدس_وتيل_فاليدات` | `jsl.fields.util.validate` | دالة |
| `جسل_فيلدس_وتيل_فاليدات_ريجيكس` | `jsl.fields.util.validate_regex` | دالة |
| `جسل_يكسيبتيونس_اتريبوت_ستيب` | `jsl.exceptions.AttributeStep` | دالة |
| `جسل_يكسيبتيونس_بروسيسينج` | `jsl.exceptions.processing` | دالة |
| `جسل_يكسيبتيونس_دوكومينت_ستيب` | `jsl.exceptions.DocumentStep` | دالة |
| `جسل_يكسيبتيونس_ستشيما_جينيراتيون_استثناء` | `jsl.exceptions.SchemaGenerationException` | دالة |
| `جسل_يكسيبتيونس_ستيب` | `jsl.exceptions.Step` | دالة |
| `جسل_يكسيبتيونس_عنصر_ستيب` | `jsl.exceptions.ItemStep` | دالة |
| `جسل_يكسيبتيونس_فيلد_ستيب` | `jsl.exceptions.FieldStep` | دالة |
| `جسل_ALL_OF` | `jsl.ALL_OF` | ثابت |
| `جسل_ANY_OF` | `jsl.ANY_OF` | ثابت |
| `جسل_ONE_OF` | `jsl.ONE_OF` | ثابت |
| `جسل_افتراضي_ROLE` | `jsl.DEFAULT_ROLE` | ثابت |
| `جسل_دوكومينت_ALL_OF` | `jsl.document.ALL_OF` | ثابت |
| `جسل_دوكومينت_ANY_OF` | `jsl.document.ANY_OF` | ثابت |
| `جسل_دوكومينت_ONE_OF` | `jsl.document.ONE_OF` | ثابت |
| `جسل_دوكومينت_افتراضي_ROLE` | `jsl.document.DEFAULT_ROLE` | ثابت |
| `جسل_دوكومينت_ينلين` | `jsl.document.INLINE` | ثابت |
| `جسل_روليس_افتراضي_ROLE` | `jsl.roles.DEFAULT_ROLE` | ثابت |
| `جسل_ريكورسيف_ريفيرينك_كونستانت` | `jsl.RECURSIVE_REFERENCE_CONSTANT` | ثابت |
| `جسل_فيلدس_أساس_افتراضي_ROLE` | `jsl.fields.base.DEFAULT_ROLE` | ثابت |
| `جسل_فيلدس_بريميتيف_افتراضي_ROLE` | `jsl.fields.primitive.DEFAULT_ROLE` | ثابت |
| `جسل_فيلدس_ريكورسيف_ريفيرينك_كونستانت` | `jsl.fields.RECURSIVE_REFERENCE_CONSTANT` | ثابت |
| `جسل_فيلدس_كومباوند_افتراضي_ROLE` | `jsl.fields.compound.DEFAULT_ROLE` | ثابت |
| `جسل_فيلدس_كومباوند_ريكورسيف_ريفيرينك_كونستانت` | `jsl.fields.compound.RECURSIVE_REFERENCE_CONSTANT` | ثابت |
| `جسل_يكسيبتيونس_افتراضي_ROLE` | `jsl.exceptions.DEFAULT_ROLE` | ثابت |
| `جسل_ينلين` | `jsl.INLINE` | ثابت |
