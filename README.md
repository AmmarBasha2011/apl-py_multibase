# مكتبة py_multibase للغة APL

مكتبة multibase للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `multibase`.

## التثبيت

```
عمار مكتبة تحميل py_multibase
```

أو من داخل مشروعك:

```apl
استورد multibase
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `multibase`، فلازم تكون متسطبة:

```
pip install py-multibase
```

## الكلمات اللي بتضيفها

**46 عنصراً عربياً** (الدوال: 42، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مولتيباس_كونفيرتيرس_أساس_16_نص_كونفيرتير` | `multibase.converters.Base16StringConverter` | دالة |
| `مولتيباس_كونفيرتيرس_أساس_16_نص_كونفيرتير_ديكود` | `multibase.converters.Base16StringConverter.decode` | دالة |
| `مولتيباس_كونفيرتيرس_أساس_16_نص_كونفيرتير_ينكود` | `multibase.converters.Base16StringConverter.encode` | دالة |
| `مولتيباس_كونفيرتيرس_أساس_256_يموجي_كونفيرتير` | `multibase.converters.Base256EmojiConverter` | دالة |
| `مولتيباس_كونفيرتيرس_أساس_256_يموجي_كونفيرتير_ديكود` | `multibase.converters.Base256EmojiConverter.decode` | دالة |
| `مولتيباس_كونفيرتيرس_أساس_256_يموجي_كونفيرتير_ينكود` | `multibase.converters.Base256EmojiConverter.encode` | دالة |
| `مولتيباس_كونفيرتيرس_أساس_32_نص_كونفيرتير` | `multibase.converters.Base32StringConverter` | دالة |
| `مولتيباس_كونفيرتيرس_أساس_32_نص_كونفيرتير_ديكود` | `multibase.converters.Base32StringConverter.decode` | دالة |
| `مولتيباس_كونفيرتيرس_أساس_32_نص_كونفيرتير_ينكود` | `multibase.converters.Base32StringConverter.encode` | دالة |
| `مولتيباس_كونفيرتيرس_أساس_64_نص_كونفيرتير` | `multibase.converters.Base64StringConverter` | دالة |
| `مولتيباس_كونفيرتيرس_أساس_64_نص_كونفيرتير_ديكود` | `multibase.converters.Base64StringConverter.decode` | دالة |
| `مولتيباس_كونفيرتيرس_أساس_64_نص_كونفيرتير_ينكود` | `multibase.converters.Base64StringConverter.encode` | دالة |
| `مولتيباس_كونفيرتيرس_أساس_بيت_نص_كونفيرتير` | `multibase.converters.BaseByteStringConverter` | دالة |
| `مولتيباس_كونفيرتيرس_أساس_بيت_نص_كونفيرتير_ديكود` | `multibase.converters.BaseByteStringConverter.decode` | دالة |
| `مولتيباس_كونفيرتيرس_أساس_بيت_نص_كونفيرتير_ينكود` | `multibase.converters.BaseByteStringConverter.encode` | دالة |
| `مولتيباس_كونفيرتيرس_أساس_نص_كونفيرتير` | `multibase.converters.BaseStringConverter` | دالة |
| `مولتيباس_كونفيرتيرس_أساس_نص_كونفيرتير_بايتات_إلى_صحيح` | `multibase.converters.BaseStringConverter.bytes_to_int` | دالة |
| `مولتيباس_كونفيرتيرس_أساس_نص_كونفيرتير_ديكود` | `multibase.converters.BaseStringConverter.decode` | دالة |
| `مولتيباس_كونفيرتيرس_أساس_نص_كونفيرتير_ينكود` | `multibase.converters.BaseStringConverter.encode` | دالة |
| `مولتيباس_كونفيرتيرس_يدينتيتي_كونفيرتير` | `multibase.converters.IdentityConverter` | دالة |
| `مولتيباس_كونفيرتيرس_يدينتيتي_كونفيرتير_ديكود` | `multibase.converters.IdentityConverter.decode` | دالة |
| `مولتيباس_كونفيرتيرس_يدينتيتي_كونفيرتير_ينكود` | `multibase.converters.IdentityConverter.encode` | دالة |
| `مولتيباس_مولتيباس_جلب_كوديك` | `multibase.multibase.get_codec` | دالة |
| `مولتيباس_مولتيباس_جلب_ينكودينج_معلومات` | `multibase.multibase.get_encoding_info` | دالة |
| `مولتيباس_مولتيباس_ديكود` | `multibase.multibase.decode` | دالة |
| `مولتيباس_مولتيباس_ديكودير` | `multibase.multibase.Decoder` | دالة |
| `مولتيباس_مولتيباس_ديكودير_ديكود` | `multibase.multibase.Decoder.decode` | دالة |
| `مولتيباس_مولتيباس_ديكودير_ور` | `multibase.multibase.Decoder.or_` | دالة |
| `مولتيباس_مولتيباس_قائمة_ينكودينجس` | `multibase.multibase.list_encodings` | دالة |
| `مولتيباس_مولتيباس_كومبوسيد_ديكودير` | `multibase.multibase.ComposedDecoder` | دالة |
| `مولتيباس_مولتيباس_كومبوسيد_ديكودير_ديكود` | `multibase.multibase.ComposedDecoder.decode` | دالة |
| `مولتيباس_مولتيباس_هل_ينكوديد` | `multibase.multibase.is_encoded` | دالة |
| `مولتيباس_مولتيباس_هل_ينكودينج_سوبورتيد` | `multibase.multibase.is_encoding_supported` | دالة |
| `مولتيباس_مولتيباس_ينكود` | `multibase.multibase.encode` | دالة |
| `مولتيباس_مولتيباس_ينكودير` | `multibase.multibase.Encoder` | دالة |
| `مولتيباس_مولتيباس_ينكودير_حسب_اسم` | `multibase.multibase.encoder_by_name` | دالة |
| `مولتيباس_مولتيباس_ينكودير_ينكود` | `multibase.multibase.Encoder.encode` | دالة |
| `مولتيباس_مولتيباس_ينكودينج` | `multibase.multibase.Encoding` | دالة |
| `مولتيباس_يكسيبتيونس_ديكودينج_خطأ` | `multibase.exceptions.DecodingError` | دالة |
| `مولتيباس_يكسيبتيونس_مولتيباس_خطأ` | `multibase.exceptions.MultibaseError` | دالة |
| `مولتيباس_يكسيبتيونس_ونسوبورتيد_ينكودينج_خطأ` | `multibase.exceptions.UnsupportedEncodingError` | دالة |
| `مولتيباس_يكسيبتيونس_ينفاليد_مولتيباس_نص_خطأ` | `multibase.exceptions.InvalidMultibaseStringError` | دالة |
| `مولتيباس_كونفيرتيرس_أساس_بيت_نص_كونفيرتير_ديكودينج_BITS` | `multibase.converters.BaseByteStringConverter.DECODING_BITS` | ثابت |
| `مولتيباس_كونفيرتيرس_أساس_بيت_نص_كونفيرتير_ينكود_GROUP_BYTES` | `multibase.converters.BaseByteStringConverter.ENCODE_GROUP_BYTES` | ثابت |
| `مولتيباس_كونفيرتيرس_أساس_بيت_نص_كونفيرتير_ينكودينج_BITS` | `multibase.converters.BaseByteStringConverter.ENCODING_BITS` | ثابت |
| `مولتيباس_مولتيباس_CODE_طول` | `multibase.multibase.CODE_LENGTH` | ثابت |
