Last updated: 2026-12-08

# مكتبة patcher_trex للغة APL

مكتبة patchtool للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `patchtool`.

## التثبيت

```
عمار مكتبة تحميل patcher_trex
```

أو من داخل مشروعك:

```apl
استورد patchtool
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `patchtool`، فلازم تكون متسطبة:

```
pip install patcher-trex
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 27، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باتشتول_أضف_كومينتس` | `patchtool.addComments` | دالة |
| `باتشتول_اكلم_أضف_كومينتس` | `patchtool.acllm.AddComments` | دالة |
| `باتشتول_اكلم_اكتب_ين_ملف` | `patchtool.acllm.writeInFile` | دالة |
| `باتشتول_اكلم_جلب_تيست_كود` | `patchtool.acllm.get_test_code` | دالة |
| `باتشتول_اكلم_فول_ملف` | `patchtool.acllm.full_file` | دالة |
| `باتشتول_اكلم_كويري` | `patchtool.acllm.Query` | دالة |
| `باتشتول_اكلم_موديف` | `patchtool.acllm.modif` | دالة |
| `باتشتول_اكلم_يكستراكت_راو_كود` | `patchtool.acllm.extract_raw_code` | دالة |
| `باتشتول_اكلم_يكسيكوت_اند_ريتورن` | `patchtool.acllm.execute_and_return` | دالة |
| `باتشتول_سوس_جلب_تيست_كود` | `patchtool.sos.get_test_code` | دالة |
| `باتشتول_سوس_جلب_ورلس` | `patchtool.sos.get_urls` | دالة |
| `باتشتول_سوس_سو` | `patchtool.sos.sso` | دالة |
| `باتشتول_سوس_ماك_ريكويست` | `patchtool.sos.make_request` | دالة |
| `باتشتول_سوس_مين` | `patchtool.sos.main` | دالة |
| `باتشتول_سوس_يكستراكت_اري_فروم_نص` | `patchtool.sos.extract_array_from_string` | دالة |
| `باتشتول_سوس_يكستراكت_اوتبوت_ميساج` | `patchtool.sos.extract_output_message` | دالة |
| `باتشتول_سوس_يكستراكت_خطأ_ميساج` | `patchtool.sos.extract_error_message` | دالة |
| `باتشتول_سوس_يكسيكوت_اند_ريتورن` | `patchtool.sos.execute_and_return` | دالة |
| `باتشتول_سيرتشير` | `patchtool.searcherr` | دالة |
| `باتشتول_فونك_إنشاء_اند_اكتب_ملف` | `patchtool.func.create_and_write_file` | دالة |
| `باتشتول_فونك_جلب_كومبيلير` | `patchtool.func.get_compiler` | دالة |
| `باتشتول_فونك_نوع_من_ملف` | `patchtool.func.typeOfFile` | دالة |
| `باتشتول_فيكس` | `patchtool.fix` | دالة |
| `باتشتول_كويري` | `patchtool.query` | دالة |
| `باتشتول_لم_اوتو_كوريكت_كويري` | `patchtool.llm.autoCorrect_query` | دالة |
| `باتشتول_لم_ماك_كويري` | `patchtool.llm.make_query` | دالة |
| `باتشتول_موديفي` | `patchtool.modify` | دالة |
| `باتشتول_اكلم_PIPE` | `patchtool.acllm.PIPE` | ثابت |
| `باتشتول_سوس_PIPE` | `patchtool.sos.PIPE` | ثابت |
| `باتشتول_لم_جوجل_API_KEY` | `patchtool.llm.GOOGLE_API_KEY` | ثابت |
