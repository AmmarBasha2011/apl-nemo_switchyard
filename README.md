Last updated: 2026-12-05

# مكتبة nemo_switchyard للغة APL

مكتبة switchyard للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `switchyard`.

## التثبيت

```
عمار مكتبة تحميل nemo_switchyard
```

أو من داخل مشروعك:

```apl
استورد switchyard
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `switchyard`، فلازم تكون متسطبة:

```
pip install nemo-switchyard
```

## الكلمات اللي بتضيفها

**40 عنصراً عربياً** (الدوال: 40، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سويتشيارد_ترجمة_ترجمة_خطأ` | `switchyard.translation.TranslationError` | دالة |
| `سويتشيارد_ترجمة_ترجمة_ينجين` | `switchyard.translation.TranslationEngine` | دالة |
| `سويتشيارد_ترجمة_ترجمة_ينجين_ترانسلات_تدفق` | `switchyard.translation.TranslationEngine.translate_stream` | دالة |
| `سويتشيارد_ترجمة_ترجمة_ينجين_ترانسلات_ريسبونس` | `switchyard.translation.TranslationEngine.translate_response` | دالة |
| `سويتشيارد_ترجمة_ترجمة_ينجين_ترانسلات_ريكويست` | `switchyard.translation.TranslationEngine.translate_request` | دالة |
| `سويتشيارد_ترجمة_ترجمة_ينجين_ديكود_تدفق` | `switchyard.translation.TranslationEngine.decode_stream` | دالة |
| `سويتشيارد_ترجمة_ترجمة_ينجين_ديكود_ريسبونس` | `switchyard.translation.TranslationEngine.decode_response` | دالة |
| `سويتشيارد_ترجمة_ترجمة_ينجين_ديكود_ريكويست` | `switchyard.translation.TranslationEngine.decode_request` | دالة |
| `سويتشيارد_ترجمة_ترجمة_ينجين_ينكود_تدفق` | `switchyard.translation.TranslationEngine.encode_stream` | دالة |
| `سويتشيارد_ترجمة_ترجمة_ينجين_ينكود_ريسبونس` | `switchyard.translation.TranslationEngine.encode_response` | دالة |
| `سويتشيارد_ترجمة_ترجمة_ينجين_ينكود_ريكويست` | `switchyard.translation.TranslationEngine.encode_request` | دالة |
| `سويتشيارد_ليبسي_الجوريثم` | `switchyard.libsy.Algorithm` | دالة |
| `سويتشيارد_ليبسي_الجوريثم_شغّل_تدفق` | `switchyard.libsy.Algorithm.run_stream` | دالة |
| `سويتشيارد_ليبسي_الجوريثم_فاكتوري` | `switchyard.libsy.AlgorithmFactory` | دالة |
| `سويتشيارد_ليبسي_الجوريثم_فاكتوري_بويلد` | `switchyard.libsy.AlgorithmFactory.build` | دالة |
| `سويتشيارد_ليبسي_الجوريثم_فاكتوري_بويلد_كونفيجوريد` | `switchyard.libsy.AlgorithmFactory.build_configured` | دالة |
| `سويتشيارد_ليبسي_الجوريثم_فاكتوري_فروم_تومل` | `switchyard.libsy.AlgorithmFactory.from_toml` | دالة |
| `سويتشيارد_ليبسي_اوتكوم_ميتاداتا` | `switchyard.libsy.OutcomeMetadata` | دالة |
| `سويتشيارد_ليبسي_تاسك_كلاسيفير_إعداد` | `switchyard.libsy.TaskClassifierConfig` | دالة |
| `سويتشيارد_ليبسي_تاسك_كلاسيفير_إعداد_ديسيسيون` | `switchyard.libsy.TaskClassifierConfig.decision` | دالة |
| `سويتشيارد_ليبسي_ديسكالاتيون_إعداد` | `switchyard.libsy.DeescalationConfig` | دالة |
| `سويتشيارد_ليبسي_ديسيسيون_استدعاء` | `switchyard.libsy.DecisionCall` | دالة |
| `سويتشيارد_ليبسي_ديسيسيون_استدعاء_ريسبوند` | `switchyard.libsy.DecisionCall.respond` | دالة |
| `سويتشيارد_ليبسي_ديسيسيون_استدعاء_فيل` | `switchyard.libsy.DecisionCall.fail` | دالة |
| `سويتشيارد_ليبسي_راوتينج_اوتكوم` | `switchyard.libsy.RoutingOutcome` | دالة |
| `سويتشيارد_ليبسي_ستيب` | `switchyard.libsy.Step` | دالة |
| `سويتشيارد_ليبسي_كوستوم_كلاسيفير_إعداد` | `switchyard.libsy.CustomClassifierConfig` | دالة |
| `سويتشيارد_ليبسي_كونفيجوريد_الجوريثم` | `switchyard.libsy.ConfiguredAlgorithm` | دالة |
| `سويتشيارد_ليبسي_كونفيجوريد_الجوريثم_تارجيت_موديلس` | `switchyard.libsy.ConfiguredAlgorithm.target_models` | دالة |
| `سويتشيارد_ليبسي_كونفيجوريد_الجوريثم_شغّل_تدفق` | `switchyard.libsy.ConfiguredAlgorithm.run_stream` | دالة |
| `سويتشيارد_ليبسي_لم_ريسبونس` | `switchyard.libsy.LlmResponse` | دالة |
| `سويتشيارد_ليبسي_لم_فالباك` | `switchyard.libsy.LlmFallback` | دالة |
| `سويتشيارد_ليبسي_لم_كلاسيفير_إعداد` | `switchyard.libsy.LlmClassifierConfig` | دالة |
| `سويتشيارد_ليبسي_لم_كلاسيفير_إعداد_كابابيليتي` | `switchyard.libsy.LlmClassifierConfig.capability` | دالة |
| `سويتشيارد_ليبسي_لم_كلاسيفير_إعداد_كوستوم` | `switchyard.libsy.LlmClassifierConfig.custom` | دالة |
| `سويتشيارد_ليبسي_لم_كلاسيفير_إعداد_يسكالاتيون` | `switchyard.libsy.LlmClassifierConfig.escalation` | دالة |
| `سويتشيارد_ليبسي_موديل_استدعاء` | `switchyard.libsy.ModelCall` | دالة |
| `سويتشيارد_ليبسي_موديل_استدعاء_ريسبوند` | `switchyard.libsy.ModelCall.respond` | دالة |
| `سويتشيارد_ليبسي_موديل_استدعاء_فيل` | `switchyard.libsy.ModelCall.fail` | دالة |
| `سويتشيارد_ليبسي_يسكالاتيون_كلاسيفير_إعداد` | `switchyard.libsy.EscalationClassifierConfig` | دالة |
