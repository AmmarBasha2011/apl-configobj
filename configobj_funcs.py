"""مولّد تلقائياً — مكتبة configobj لـ APL.

ملفات الإعداد.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية configobj، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONFIGOBJ_FUNCS = {
    "كونفج_اوبج_إعداد_بارسير_ينتيربولاتيون": "configobj.ConfigParserInterpolation",
    "كونفج_اوبج_إعداد_وبج": "configobj.ConfigObj",
    "كونفج_اوبج_إعداد_وبج_اكتب": "configobj.ConfigObj.write",
    "كونفج_اوبج_إعداد_وبج_خطأ": "configobj.ConfigObjError",
    "كونفج_اوبج_إعداد_وبج_ريسيت": "configobj.ConfigObj.reset",
    "كونفج_اوبج_إعداد_وبج_ريلود": "configobj.ConfigObj.reload",
    "كونفج_اوبج_إعداد_وبج_فاليدات": "configobj.ConfigObj.validate",
    "كونفج_اوبج_بارس_خطأ": "configobj.ParseError",
    "كونفج_اوبج_بويلدير": "configobj.Builder",
    "كونفج_اوبج_بويلدير_بويلد": "configobj.Builder.build",
    "كونفج_اوبج_بويلدير_بويلد_أضف": "configobj.Builder.build_Add",
    "كونفج_اوبج_بويلدير_بويلد_اسم": "configobj.Builder.build_Name",
    "كونفج_اوبج_بويلدير_بويلد_جيتاتر": "configobj.Builder.build_Getattr",
    "كونفج_اوبج_بويلدير_بويلد_صف": "configobj.Builder.build_Tuple",
    "كونفج_اوبج_بويلدير_بويلد_قائمة": "configobj.Builder.build_List",
    "كونفج_اوبج_بويلدير_بويلد_قاموس": "configobj.Builder.build_Dict",
    "كونفج_اوبج_بويلدير_بويلد_كونست": "configobj.Builder.build_Const",
    "كونفج_اوبج_بويلدير_بويلد_وناري_أضف": "configobj.Builder.build_UnaryAdd",
    "كونفج_اوبج_بويلدير_بويلد_وناري_سوب": "configobj.Builder.build_UnarySub",
    "كونفج_اوبج_تيمبلات_ينتيربولاتيون": "configobj.TemplateInterpolation",
    "كونفج_اوبج_جلب_وبج": "configobj.getObj",
    "كونفج_اوبج_جلب_يكسترا_قيم": "configobj.get_extra_values",
    "كونفج_اوبج_دوبليكات_خطأ": "configobj.DuplicateError",
    "كونفج_اوبج_ريلود_خطأ": "configobj.ReloadError",
    "كونفج_اوبج_سطّح_يرورس": "configobj.flatten_errors",
    "كونفج_اوبج_سيكتيون": "configobj.Section",
    "كونفج_اوبج_سيكتيون_اس_صحيح": "configobj.Section.as_int",
    "كونفج_اوبج_سيكتيون_اس_عشري": "configobj.Section.as_float",
    "كونفج_اوبج_سيكتيون_اس_قائمة": "configobj.Section.as_list",
    "كونفج_اوبج_سيكتيون_اس_منطقي": "configobj.Section.as_bool",
    "كونفج_اوبج_سيكتيون_اسحب": "configobj.Section.pop",
    "كونفج_اوبج_سيكتيون_اسحب_عنصراً": "configobj.Section.popitem",
    "كونفج_اوبج_سيكتيون_امسح": "configobj.Section.clear",
    "كونفج_اوبج_سيكتيون_جلب": "configobj.Section.get",
    "كونفج_اوبج_سيكتيون_حدّث": "configobj.Section.update",
    "كونفج_اوبج_سيكتيون_ريستور_افتراضي": "configobj.Section.restore_default",
    "كونفج_اوبج_سيكتيون_ريستور_ديفاولتس": "configobj.Section.restore_defaults",
    "كونفج_اوبج_سيكتيون_رينام": "configobj.Section.rename",
    "كونفج_اوبج_سيكتيون_ضبط_افتراضي": "configobj.Section.setdefault",
    "كونفج_اوبج_سيكتيون_عناصر": "configobj.Section.items",
    "كونفج_اوبج_سيكتيون_قاموس": "configobj.Section.dict",
    "كونفج_اوبج_سيكتيون_قيم": "configobj.Section.values",
    "كونفج_اوبج_سيكتيون_مفاتيح": "configobj.Section.keys",
    "كونفج_اوبج_سيكتيون_ميرج": "configobj.Section.merge",
    "كونفج_اوبج_سيكتيون_والك": "configobj.Section.walk",
    "كونفج_اوبج_سيكتيون_يتيرفالويس": "configobj.Section.itervalues",
    "كونفج_اوبج_سيكتيون_يتيركيس": "configobj.Section.iterkeys",
    "كونفج_اوبج_سيكتيون_يتيريتيمس": "configobj.Section.iteritems",
    "كونفج_اوبج_سيمبل_فال": "configobj.SimpleVal",
    "كونفج_اوبج_سيمبل_فال_تشيك": "configobj.SimpleVal.check",
    "كونفج_اوبج_طابق_وتف_8": "configobj.match_utf8",
    "كونفج_اوبج_فاليدات_دوتيد_كواد_إلى_نوم": "configobj.validate.dottedQuadToNum",
    "كونفج_اوبج_فاليدات_فاليدات_خطأ": "configobj.validate.ValidateError",
    "كونفج_اوبج_فاليدات_فاليداتور": "configobj.validate.Validator",
    "كونفج_اوبج_فاليدات_فاليداتور_تشيك": "configobj.validate.Validator.check",
    "كونفج_اوبج_فاليدات_فاليداتور_جلب_افتراضي_قيمة": "configobj.validate.Validator.get_default_value",
    "كونفج_اوبج_فاليدات_فدت_بارام_خطأ": "configobj.validate.VdtParamError",
    "كونفج_اوبج_فاليدات_فدت_قيمة_تو_بيج_خطأ": "configobj.validate.VdtValueTooBigError",
    "كونفج_اوبج_فاليدات_فدت_قيمة_تو_سمال_خطأ": "configobj.validate.VdtValueTooSmallError",
    "كونفج_اوبج_فاليدات_فدت_قيمة_تو_شورت_خطأ": "configobj.validate.VdtValueTooShortError",
    "كونفج_اوبج_فاليدات_فدت_قيمة_تو_لونج_خطأ": "configobj.validate.VdtValueTooLongError",
    "كونفج_اوبج_فاليدات_فدت_قيمة_خطأ": "configobj.validate.VdtValueError",
    "كونفج_اوبج_فاليدات_فدت_ميسينج_قيمة": "configobj.validate.VdtMissingValue",
    "كونفج_اوبج_فاليدات_فدت_نوع_خطأ": "configobj.validate.VdtTypeError",
    "كونفج_اوبج_فاليدات_فدت_ونكنون_تشيك_خطأ": "configobj.validate.VdtUnknownCheckError",
    "كونفج_اوبج_فاليدات_فورك_قائمة": "configobj.validate.force_list",
    "كونفج_اوبج_فاليدات_نوم_إلى_دوتيد_كواد": "configobj.validate.numToDottedQuad",
    "كونفج_اوبج_فاليدات_هل_بولين": "configobj.validate.is_boolean",
    "كونفج_اوبج_فاليدات_هل_خيار": "configobj.validate.is_option",
    "كونفج_اوبج_فاليدات_هل_صحيح_قائمة": "configobj.validate.is_int_list",
    "كونفج_اوبج_فاليدات_هل_صف": "configobj.validate.is_tuple",
    "كونفج_اوبج_فاليدات_هل_عشري": "configobj.validate.is_float",
    "كونفج_اوبج_فاليدات_هل_عشري_قائمة": "configobj.validate.is_float_list",
    "كونفج_اوبج_فاليدات_هل_قائمة": "configobj.validate.is_list",
    "كونفج_اوبج_فاليدات_هل_منطقي_قائمة": "configobj.validate.is_bool_list",
    "كونفج_اوبج_فاليدات_هل_ميكسيد_قائمة": "configobj.validate.is_mixed_list",
    "كونفج_اوبج_فاليدات_هل_نص": "configobj.validate.is_string",
    "كونفج_اوبج_فاليدات_هل_نص_قائمة": "configobj.validate.is_string_list",
    "كونفج_اوبج_فاليدات_هل_يب_ادر": "configobj.validate.is_ip_addr",
    "كونفج_اوبج_فاليدات_هل_يب_ادر_قائمة": "configobj.validate.is_ip_addr_list",
    "كونفج_اوبج_فاليدات_هل_ينتيجير": "configobj.validate.is_integer",
    "كونفج_اوبج_كرر_سيكتيون_خطأ": "configobj.RepeatSectionError",
    "كونفج_اوبج_كونفيجسبيك_خطأ": "configobj.ConfigspecError",
    "كونفج_اوبج_ميسينج_ينتيربولاتيون_خيار": "configobj.MissingInterpolationOption",
    "كونفج_اوبج_نيستينج_خطأ": "configobj.NestingError",
    "كونفج_اوبج_ونريبر": "configobj.unrepr",
    "كونفج_اوبج_ونريبر_خطأ": "configobj.UnreprError",
    "كونفج_اوبج_ونكنون_نوع": "configobj.UnknownType",
    "كونفج_اوبج_ينتيربولاتيون_خطأ": "configobj.InterpolationError",
    "كونفج_اوبج_ينتيربولاتيون_لوب_خطأ": "configobj.InterpolationLoopError",
    "كونفج_اوبج_ينتيربولاتيون_ينجين": "configobj.InterpolationEngine",
    "كونفج_اوبج_ينتيربولاتيون_ينجين_ينتيربولات": "configobj.InterpolationEngine.interpolate",
}

CONFIGOBJ_CONSTS = {
    "كونفج_اوبج_BOM_UTF16": "configobj.BOM_UTF16",
    "كونفج_اوبج_BOM_UTF16_BE": "configobj.BOM_UTF16_BE",
    "كونفج_اوبج_BOM_UTF16_LE": "configobj.BOM_UTF16_LE",
    "كونفج_اوبج_BOM_UTF8": "configobj.BOM_UTF8",
    "كونفج_اوبج_MAX_ينتيربول_DEPTH": "configobj.MAX_INTERPOL_DEPTH",
    "كونفج_اوبج_افتراضي_ينتيربولاتيون": "configobj.DEFAULT_INTERPOLATION",
    "كونفج_اوبج_افتراضي_يندينت_TYPE": "configobj.DEFAULT_INDENT_TYPE",
}

IMPORT_MODULES = ['configobj', 'configobj.validate']
IMPORT_CHECK = r"(?<![\w.])(?:configobj)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONFIGOBJ_HELP = [
    "# configobj - ملفات الإعداد",
]

_CONFIGOBJ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _configobj_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONFIGOBJ_CONSTS:
        return CONFIGOBJ_CONSTS[word]
    if word in CONFIGOBJ_FUNCS:
        return CONFIGOBJ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONFIGOBJ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONFIGOBJ_TOKEN.sub(_configobj_replace, text)
