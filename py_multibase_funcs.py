"""مولّد تلقائياً — مكتبة py_multibase لـ APL.

مكتبة multibase للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية multibase، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY_MULTIBASE_FUNCS = {
    "مولتيباس_كونفيرتيرس_أساس_16_نص_كونفيرتير": "multibase.converters.Base16StringConverter",
    "مولتيباس_كونفيرتيرس_أساس_16_نص_كونفيرتير_ديكود": "multibase.converters.Base16StringConverter.decode",
    "مولتيباس_كونفيرتيرس_أساس_16_نص_كونفيرتير_ينكود": "multibase.converters.Base16StringConverter.encode",
    "مولتيباس_كونفيرتيرس_أساس_256_يموجي_كونفيرتير": "multibase.converters.Base256EmojiConverter",
    "مولتيباس_كونفيرتيرس_أساس_256_يموجي_كونفيرتير_ديكود": "multibase.converters.Base256EmojiConverter.decode",
    "مولتيباس_كونفيرتيرس_أساس_256_يموجي_كونفيرتير_ينكود": "multibase.converters.Base256EmojiConverter.encode",
    "مولتيباس_كونفيرتيرس_أساس_32_نص_كونفيرتير": "multibase.converters.Base32StringConverter",
    "مولتيباس_كونفيرتيرس_أساس_32_نص_كونفيرتير_ديكود": "multibase.converters.Base32StringConverter.decode",
    "مولتيباس_كونفيرتيرس_أساس_32_نص_كونفيرتير_ينكود": "multibase.converters.Base32StringConverter.encode",
    "مولتيباس_كونفيرتيرس_أساس_64_نص_كونفيرتير": "multibase.converters.Base64StringConverter",
    "مولتيباس_كونفيرتيرس_أساس_64_نص_كونفيرتير_ديكود": "multibase.converters.Base64StringConverter.decode",
    "مولتيباس_كونفيرتيرس_أساس_64_نص_كونفيرتير_ينكود": "multibase.converters.Base64StringConverter.encode",
    "مولتيباس_كونفيرتيرس_أساس_بيت_نص_كونفيرتير": "multibase.converters.BaseByteStringConverter",
    "مولتيباس_كونفيرتيرس_أساس_بيت_نص_كونفيرتير_ديكود": "multibase.converters.BaseByteStringConverter.decode",
    "مولتيباس_كونفيرتيرس_أساس_بيت_نص_كونفيرتير_ينكود": "multibase.converters.BaseByteStringConverter.encode",
    "مولتيباس_كونفيرتيرس_أساس_نص_كونفيرتير": "multibase.converters.BaseStringConverter",
    "مولتيباس_كونفيرتيرس_أساس_نص_كونفيرتير_بايتات_إلى_صحيح": "multibase.converters.BaseStringConverter.bytes_to_int",
    "مولتيباس_كونفيرتيرس_أساس_نص_كونفيرتير_ديكود": "multibase.converters.BaseStringConverter.decode",
    "مولتيباس_كونفيرتيرس_أساس_نص_كونفيرتير_ينكود": "multibase.converters.BaseStringConverter.encode",
    "مولتيباس_كونفيرتيرس_يدينتيتي_كونفيرتير": "multibase.converters.IdentityConverter",
    "مولتيباس_كونفيرتيرس_يدينتيتي_كونفيرتير_ديكود": "multibase.converters.IdentityConverter.decode",
    "مولتيباس_كونفيرتيرس_يدينتيتي_كونفيرتير_ينكود": "multibase.converters.IdentityConverter.encode",
    "مولتيباس_مولتيباس_جلب_كوديك": "multibase.multibase.get_codec",
    "مولتيباس_مولتيباس_جلب_ينكودينج_معلومات": "multibase.multibase.get_encoding_info",
    "مولتيباس_مولتيباس_ديكود": "multibase.multibase.decode",
    "مولتيباس_مولتيباس_ديكودير": "multibase.multibase.Decoder",
    "مولتيباس_مولتيباس_ديكودير_ديكود": "multibase.multibase.Decoder.decode",
    "مولتيباس_مولتيباس_ديكودير_ور": "multibase.multibase.Decoder.or_",
    "مولتيباس_مولتيباس_قائمة_ينكودينجس": "multibase.multibase.list_encodings",
    "مولتيباس_مولتيباس_كومبوسيد_ديكودير": "multibase.multibase.ComposedDecoder",
    "مولتيباس_مولتيباس_كومبوسيد_ديكودير_ديكود": "multibase.multibase.ComposedDecoder.decode",
    "مولتيباس_مولتيباس_هل_ينكوديد": "multibase.multibase.is_encoded",
    "مولتيباس_مولتيباس_هل_ينكودينج_سوبورتيد": "multibase.multibase.is_encoding_supported",
    "مولتيباس_مولتيباس_ينكود": "multibase.multibase.encode",
    "مولتيباس_مولتيباس_ينكودير": "multibase.multibase.Encoder",
    "مولتيباس_مولتيباس_ينكودير_حسب_اسم": "multibase.multibase.encoder_by_name",
    "مولتيباس_مولتيباس_ينكودير_ينكود": "multibase.multibase.Encoder.encode",
    "مولتيباس_مولتيباس_ينكودينج": "multibase.multibase.Encoding",
    "مولتيباس_يكسيبتيونس_ديكودينج_خطأ": "multibase.exceptions.DecodingError",
    "مولتيباس_يكسيبتيونس_مولتيباس_خطأ": "multibase.exceptions.MultibaseError",
    "مولتيباس_يكسيبتيونس_ونسوبورتيد_ينكودينج_خطأ": "multibase.exceptions.UnsupportedEncodingError",
    "مولتيباس_يكسيبتيونس_ينفاليد_مولتيباس_نص_خطأ": "multibase.exceptions.InvalidMultibaseStringError",
}

PY_MULTIBASE_CONSTS = {
    "مولتيباس_كونفيرتيرس_أساس_بيت_نص_كونفيرتير_ديكودينج_BITS": "multibase.converters.BaseByteStringConverter.DECODING_BITS",
    "مولتيباس_كونفيرتيرس_أساس_بيت_نص_كونفيرتير_ينكود_GROUP_BYTES": "multibase.converters.BaseByteStringConverter.ENCODE_GROUP_BYTES",
    "مولتيباس_كونفيرتيرس_أساس_بيت_نص_كونفيرتير_ينكودينج_BITS": "multibase.converters.BaseByteStringConverter.ENCODING_BITS",
    "مولتيباس_مولتيباس_CODE_طول": "multibase.multibase.CODE_LENGTH",
}

IMPORT_MODULES = ['multibase', 'multibase.converters', 'multibase.exceptions', 'multibase.multibase']
IMPORT_CHECK = r"(?<![\w.])(?:multibase)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY_MULTIBASE_HELP = [
    "# py_multibase - مكتبة multibase للغة APL",
]

_PY_MULTIBASE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py_multibase_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY_MULTIBASE_CONSTS:
        return PY_MULTIBASE_CONSTS[word]
    if word in PY_MULTIBASE_FUNCS:
        return PY_MULTIBASE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY_MULTIBASE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY_MULTIBASE_TOKEN.sub(_py_multibase_replace, text)
