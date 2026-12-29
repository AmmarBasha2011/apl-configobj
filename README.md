Last updated: 2026-12-01

# مكتبة configobj للغة APL

ملفات الإعداد. كلمات عربية للغة APL تلف حزمة Python الحقيقية `configobj`.

## التثبيت

```
عمار مكتبة تحميل configobj
```

أو من داخل مشروعك:

```apl
استورد configobj
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `configobj`، فلازم تكون متسطبة:

```
pip install configobj
```

## الكلمات اللي بتضيفها

**99 عنصراً عربياً** (الدوال: 92، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كونفج_اوبج_إعداد_بارسير_ينتيربولاتيون` | `configobj.ConfigParserInterpolation` | دالة |
| `كونفج_اوبج_إعداد_وبج` | `configobj.ConfigObj` | دالة |
| `كونفج_اوبج_إعداد_وبج_اكتب` | `configobj.ConfigObj.write` | دالة |
| `كونفج_اوبج_إعداد_وبج_خطأ` | `configobj.ConfigObjError` | دالة |
| `كونفج_اوبج_إعداد_وبج_ريسيت` | `configobj.ConfigObj.reset` | دالة |
| `كونفج_اوبج_إعداد_وبج_ريلود` | `configobj.ConfigObj.reload` | دالة |
| `كونفج_اوبج_إعداد_وبج_فاليدات` | `configobj.ConfigObj.validate` | دالة |
| `كونفج_اوبج_بارس_خطأ` | `configobj.ParseError` | دالة |
| `كونفج_اوبج_بويلدير` | `configobj.Builder` | دالة |
| `كونفج_اوبج_بويلدير_بويلد` | `configobj.Builder.build` | دالة |
| `كونفج_اوبج_بويلدير_بويلد_أضف` | `configobj.Builder.build_Add` | دالة |
| `كونفج_اوبج_بويلدير_بويلد_اسم` | `configobj.Builder.build_Name` | دالة |
| `كونفج_اوبج_بويلدير_بويلد_جيتاتر` | `configobj.Builder.build_Getattr` | دالة |
| `كونفج_اوبج_بويلدير_بويلد_صف` | `configobj.Builder.build_Tuple` | دالة |
| `كونفج_اوبج_بويلدير_بويلد_قائمة` | `configobj.Builder.build_List` | دالة |
| `كونفج_اوبج_بويلدير_بويلد_قاموس` | `configobj.Builder.build_Dict` | دالة |
| `كونفج_اوبج_بويلدير_بويلد_كونست` | `configobj.Builder.build_Const` | دالة |
| `كونفج_اوبج_بويلدير_بويلد_وناري_أضف` | `configobj.Builder.build_UnaryAdd` | دالة |
| `كونفج_اوبج_بويلدير_بويلد_وناري_سوب` | `configobj.Builder.build_UnarySub` | دالة |
| `كونفج_اوبج_تيمبلات_ينتيربولاتيون` | `configobj.TemplateInterpolation` | دالة |
| `كونفج_اوبج_جلب_وبج` | `configobj.getObj` | دالة |
| `كونفج_اوبج_جلب_يكسترا_قيم` | `configobj.get_extra_values` | دالة |
| `كونفج_اوبج_دوبليكات_خطأ` | `configobj.DuplicateError` | دالة |
| `كونفج_اوبج_ريلود_خطأ` | `configobj.ReloadError` | دالة |
| `كونفج_اوبج_سطّح_يرورس` | `configobj.flatten_errors` | دالة |
| `كونفج_اوبج_سيكتيون` | `configobj.Section` | دالة |
| `كونفج_اوبج_سيكتيون_اس_صحيح` | `configobj.Section.as_int` | دالة |
| `كونفج_اوبج_سيكتيون_اس_عشري` | `configobj.Section.as_float` | دالة |
| `كونفج_اوبج_سيكتيون_اس_قائمة` | `configobj.Section.as_list` | دالة |
| `كونفج_اوبج_سيكتيون_اس_منطقي` | `configobj.Section.as_bool` | دالة |
| `كونفج_اوبج_سيكتيون_اسحب` | `configobj.Section.pop` | دالة |
| `كونفج_اوبج_سيكتيون_اسحب_عنصراً` | `configobj.Section.popitem` | دالة |
| `كونفج_اوبج_سيكتيون_امسح` | `configobj.Section.clear` | دالة |
| `كونفج_اوبج_سيكتيون_جلب` | `configobj.Section.get` | دالة |
| `كونفج_اوبج_سيكتيون_حدّث` | `configobj.Section.update` | دالة |
| `كونفج_اوبج_سيكتيون_ريستور_افتراضي` | `configobj.Section.restore_default` | دالة |
| `كونفج_اوبج_سيكتيون_ريستور_ديفاولتس` | `configobj.Section.restore_defaults` | دالة |
| `كونفج_اوبج_سيكتيون_رينام` | `configobj.Section.rename` | دالة |
| `كونفج_اوبج_سيكتيون_ضبط_افتراضي` | `configobj.Section.setdefault` | دالة |
| `كونفج_اوبج_سيكتيون_عناصر` | `configobj.Section.items` | دالة |
| `كونفج_اوبج_سيكتيون_قاموس` | `configobj.Section.dict` | دالة |
| `كونفج_اوبج_سيكتيون_قيم` | `configobj.Section.values` | دالة |
| `كونفج_اوبج_سيكتيون_مفاتيح` | `configobj.Section.keys` | دالة |
| `كونفج_اوبج_سيكتيون_ميرج` | `configobj.Section.merge` | دالة |
| `كونفج_اوبج_سيكتيون_والك` | `configobj.Section.walk` | دالة |
| `كونفج_اوبج_سيكتيون_يتيرفالويس` | `configobj.Section.itervalues` | دالة |
| `كونفج_اوبج_سيكتيون_يتيركيس` | `configobj.Section.iterkeys` | دالة |
| `كونفج_اوبج_سيكتيون_يتيريتيمس` | `configobj.Section.iteritems` | دالة |
| `كونفج_اوبج_سيمبل_فال` | `configobj.SimpleVal` | دالة |
| `كونفج_اوبج_سيمبل_فال_تشيك` | `configobj.SimpleVal.check` | دالة |
| `كونفج_اوبج_طابق_وتف_8` | `configobj.match_utf8` | دالة |
| `كونفج_اوبج_فاليدات_دوتيد_كواد_إلى_نوم` | `configobj.validate.dottedQuadToNum` | دالة |
| `كونفج_اوبج_فاليدات_فاليدات_خطأ` | `configobj.validate.ValidateError` | دالة |
| `كونفج_اوبج_فاليدات_فاليداتور` | `configobj.validate.Validator` | دالة |
| `كونفج_اوبج_فاليدات_فاليداتور_تشيك` | `configobj.validate.Validator.check` | دالة |
| `كونفج_اوبج_فاليدات_فاليداتور_جلب_افتراضي_قيمة` | `configobj.validate.Validator.get_default_value` | دالة |
| `كونفج_اوبج_فاليدات_فدت_بارام_خطأ` | `configobj.validate.VdtParamError` | دالة |
| `كونفج_اوبج_فاليدات_فدت_قيمة_تو_بيج_خطأ` | `configobj.validate.VdtValueTooBigError` | دالة |
| `كونفج_اوبج_فاليدات_فدت_قيمة_تو_سمال_خطأ` | `configobj.validate.VdtValueTooSmallError` | دالة |
| `كونفج_اوبج_فاليدات_فدت_قيمة_تو_شورت_خطأ` | `configobj.validate.VdtValueTooShortError` | دالة |
| `كونفج_اوبج_فاليدات_فدت_قيمة_تو_لونج_خطأ` | `configobj.validate.VdtValueTooLongError` | دالة |
| `كونفج_اوبج_فاليدات_فدت_قيمة_خطأ` | `configobj.validate.VdtValueError` | دالة |
| `كونفج_اوبج_فاليدات_فدت_ميسينج_قيمة` | `configobj.validate.VdtMissingValue` | دالة |
| `كونفج_اوبج_فاليدات_فدت_نوع_خطأ` | `configobj.validate.VdtTypeError` | دالة |
| `كونفج_اوبج_فاليدات_فدت_ونكنون_تشيك_خطأ` | `configobj.validate.VdtUnknownCheckError` | دالة |
| `كونفج_اوبج_فاليدات_فورك_قائمة` | `configobj.validate.force_list` | دالة |
| `كونفج_اوبج_فاليدات_نوم_إلى_دوتيد_كواد` | `configobj.validate.numToDottedQuad` | دالة |
| `كونفج_اوبج_فاليدات_هل_بولين` | `configobj.validate.is_boolean` | دالة |
| `كونفج_اوبج_فاليدات_هل_خيار` | `configobj.validate.is_option` | دالة |
| `كونفج_اوبج_فاليدات_هل_صحيح_قائمة` | `configobj.validate.is_int_list` | دالة |
| `كونفج_اوبج_فاليدات_هل_صف` | `configobj.validate.is_tuple` | دالة |
| `كونفج_اوبج_فاليدات_هل_عشري` | `configobj.validate.is_float` | دالة |
| `كونفج_اوبج_فاليدات_هل_عشري_قائمة` | `configobj.validate.is_float_list` | دالة |
| `كونفج_اوبج_فاليدات_هل_قائمة` | `configobj.validate.is_list` | دالة |
| `كونفج_اوبج_فاليدات_هل_منطقي_قائمة` | `configobj.validate.is_bool_list` | دالة |
| `كونفج_اوبج_فاليدات_هل_ميكسيد_قائمة` | `configobj.validate.is_mixed_list` | دالة |
| `كونفج_اوبج_فاليدات_هل_نص` | `configobj.validate.is_string` | دالة |
| `كونفج_اوبج_فاليدات_هل_نص_قائمة` | `configobj.validate.is_string_list` | دالة |
| `كونفج_اوبج_فاليدات_هل_يب_ادر` | `configobj.validate.is_ip_addr` | دالة |
| `كونفج_اوبج_فاليدات_هل_يب_ادر_قائمة` | `configobj.validate.is_ip_addr_list` | دالة |
| `كونفج_اوبج_فاليدات_هل_ينتيجير` | `configobj.validate.is_integer` | دالة |
| `كونفج_اوبج_كرر_سيكتيون_خطأ` | `configobj.RepeatSectionError` | دالة |
| `كونفج_اوبج_كونفيجسبيك_خطأ` | `configobj.ConfigspecError` | دالة |
| `كونفج_اوبج_ميسينج_ينتيربولاتيون_خيار` | `configobj.MissingInterpolationOption` | دالة |
| `كونفج_اوبج_نيستينج_خطأ` | `configobj.NestingError` | دالة |
| `كونفج_اوبج_ونريبر` | `configobj.unrepr` | دالة |
| `كونفج_اوبج_ونريبر_خطأ` | `configobj.UnreprError` | دالة |
| `كونفج_اوبج_ونكنون_نوع` | `configobj.UnknownType` | دالة |
| `كونفج_اوبج_ينتيربولاتيون_خطأ` | `configobj.InterpolationError` | دالة |
| `كونفج_اوبج_ينتيربولاتيون_لوب_خطأ` | `configobj.InterpolationLoopError` | دالة |
| `كونفج_اوبج_ينتيربولاتيون_ينجين` | `configobj.InterpolationEngine` | دالة |
| `كونفج_اوبج_ينتيربولاتيون_ينجين_ينتيربولات` | `configobj.InterpolationEngine.interpolate` | دالة |
| `كونفج_اوبج_BOM_UTF16` | `configobj.BOM_UTF16` | ثابت |
| `كونفج_اوبج_BOM_UTF16_BE` | `configobj.BOM_UTF16_BE` | ثابت |
| `كونفج_اوبج_BOM_UTF16_LE` | `configobj.BOM_UTF16_LE` | ثابت |
| `كونفج_اوبج_BOM_UTF8` | `configobj.BOM_UTF8` | ثابت |
| `كونفج_اوبج_MAX_ينتيربول_DEPTH` | `configobj.MAX_INTERPOL_DEPTH` | ثابت |
| `كونفج_اوبج_افتراضي_ينتيربولاتيون` | `configobj.DEFAULT_INTERPOLATION` | ثابت |
| `كونفج_اوبج_افتراضي_يندينت_TYPE` | `configobj.DEFAULT_INDENT_TYPE` | ثابت |
