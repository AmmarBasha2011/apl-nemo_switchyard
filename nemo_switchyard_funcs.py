"""مولّد تلقائياً — مكتبة nemo_switchyard لـ APL.

مكتبة switchyard للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية switchyard، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NEMO_SWITCHYARD_FUNCS = {
    "سويتشيارد_ترجمة_ترجمة_خطأ": "switchyard.translation.TranslationError",
    "سويتشيارد_ترجمة_ترجمة_ينجين": "switchyard.translation.TranslationEngine",
    "سويتشيارد_ترجمة_ترجمة_ينجين_ترانسلات_تدفق": "switchyard.translation.TranslationEngine.translate_stream",
    "سويتشيارد_ترجمة_ترجمة_ينجين_ترانسلات_ريسبونس": "switchyard.translation.TranslationEngine.translate_response",
    "سويتشيارد_ترجمة_ترجمة_ينجين_ترانسلات_ريكويست": "switchyard.translation.TranslationEngine.translate_request",
    "سويتشيارد_ترجمة_ترجمة_ينجين_ديكود_تدفق": "switchyard.translation.TranslationEngine.decode_stream",
    "سويتشيارد_ترجمة_ترجمة_ينجين_ديكود_ريسبونس": "switchyard.translation.TranslationEngine.decode_response",
    "سويتشيارد_ترجمة_ترجمة_ينجين_ديكود_ريكويست": "switchyard.translation.TranslationEngine.decode_request",
    "سويتشيارد_ترجمة_ترجمة_ينجين_ينكود_تدفق": "switchyard.translation.TranslationEngine.encode_stream",
    "سويتشيارد_ترجمة_ترجمة_ينجين_ينكود_ريسبونس": "switchyard.translation.TranslationEngine.encode_response",
    "سويتشيارد_ترجمة_ترجمة_ينجين_ينكود_ريكويست": "switchyard.translation.TranslationEngine.encode_request",
    "سويتشيارد_ليبسي_الجوريثم": "switchyard.libsy.Algorithm",
    "سويتشيارد_ليبسي_الجوريثم_شغّل_تدفق": "switchyard.libsy.Algorithm.run_stream",
    "سويتشيارد_ليبسي_الجوريثم_فاكتوري": "switchyard.libsy.AlgorithmFactory",
    "سويتشيارد_ليبسي_الجوريثم_فاكتوري_بويلد": "switchyard.libsy.AlgorithmFactory.build",
    "سويتشيارد_ليبسي_الجوريثم_فاكتوري_بويلد_كونفيجوريد": "switchyard.libsy.AlgorithmFactory.build_configured",
    "سويتشيارد_ليبسي_الجوريثم_فاكتوري_فروم_تومل": "switchyard.libsy.AlgorithmFactory.from_toml",
    "سويتشيارد_ليبسي_اوتكوم_ميتاداتا": "switchyard.libsy.OutcomeMetadata",
    "سويتشيارد_ليبسي_تاسك_كلاسيفير_إعداد": "switchyard.libsy.TaskClassifierConfig",
    "سويتشيارد_ليبسي_تاسك_كلاسيفير_إعداد_ديسيسيون": "switchyard.libsy.TaskClassifierConfig.decision",
    "سويتشيارد_ليبسي_ديسكالاتيون_إعداد": "switchyard.libsy.DeescalationConfig",
    "سويتشيارد_ليبسي_ديسيسيون_استدعاء": "switchyard.libsy.DecisionCall",
    "سويتشيارد_ليبسي_ديسيسيون_استدعاء_ريسبوند": "switchyard.libsy.DecisionCall.respond",
    "سويتشيارد_ليبسي_ديسيسيون_استدعاء_فيل": "switchyard.libsy.DecisionCall.fail",
    "سويتشيارد_ليبسي_راوتينج_اوتكوم": "switchyard.libsy.RoutingOutcome",
    "سويتشيارد_ليبسي_ستيب": "switchyard.libsy.Step",
    "سويتشيارد_ليبسي_كوستوم_كلاسيفير_إعداد": "switchyard.libsy.CustomClassifierConfig",
    "سويتشيارد_ليبسي_كونفيجوريد_الجوريثم": "switchyard.libsy.ConfiguredAlgorithm",
    "سويتشيارد_ليبسي_كونفيجوريد_الجوريثم_تارجيت_موديلس": "switchyard.libsy.ConfiguredAlgorithm.target_models",
    "سويتشيارد_ليبسي_كونفيجوريد_الجوريثم_شغّل_تدفق": "switchyard.libsy.ConfiguredAlgorithm.run_stream",
    "سويتشيارد_ليبسي_لم_ريسبونس": "switchyard.libsy.LlmResponse",
    "سويتشيارد_ليبسي_لم_فالباك": "switchyard.libsy.LlmFallback",
    "سويتشيارد_ليبسي_لم_كلاسيفير_إعداد": "switchyard.libsy.LlmClassifierConfig",
    "سويتشيارد_ليبسي_لم_كلاسيفير_إعداد_كابابيليتي": "switchyard.libsy.LlmClassifierConfig.capability",
    "سويتشيارد_ليبسي_لم_كلاسيفير_إعداد_كوستوم": "switchyard.libsy.LlmClassifierConfig.custom",
    "سويتشيارد_ليبسي_لم_كلاسيفير_إعداد_يسكالاتيون": "switchyard.libsy.LlmClassifierConfig.escalation",
    "سويتشيارد_ليبسي_موديل_استدعاء": "switchyard.libsy.ModelCall",
    "سويتشيارد_ليبسي_موديل_استدعاء_ريسبوند": "switchyard.libsy.ModelCall.respond",
    "سويتشيارد_ليبسي_موديل_استدعاء_فيل": "switchyard.libsy.ModelCall.fail",
    "سويتشيارد_ليبسي_يسكالاتيون_كلاسيفير_إعداد": "switchyard.libsy.EscalationClassifierConfig",
}

NEMO_SWITCHYARD_CONSTS = {
}

IMPORT_MODULES = ['switchyard', 'switchyard.libsy', 'switchyard.translation']
IMPORT_CHECK = r"(?<![\w.])(?:switchyard)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NEMO_SWITCHYARD_HELP = [
    "# nemo_switchyard - مكتبة switchyard للغة APL",
]

_NEMO_SWITCHYARD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nemo_switchyard_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NEMO_SWITCHYARD_CONSTS:
        return NEMO_SWITCHYARD_CONSTS[word]
    if word in NEMO_SWITCHYARD_FUNCS:
        return NEMO_SWITCHYARD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NEMO_SWITCHYARD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NEMO_SWITCHYARD_TOKEN.sub(_nemo_switchyard_replace, text)
