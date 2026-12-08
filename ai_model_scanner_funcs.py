"""مولّد تلقائياً — مكتبة ai_model_scanner لـ APL.

مكتبة ai_model_scanner للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ai_model_scanner، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AI_MODEL_SCANNER_FUNCS = {
    "ي_موديل_سكانير_إعداد_إعداد": "ai_model_scanner.config.Config",
    "ي_موديل_سكانير_إعداد_إعداد_أضف_ديسكوفيريد_مسار": "ai_model_scanner.config.Config.add_discovered_path",
    "ي_موديل_سكانير_إعداد_إعداد_جلب": "ai_model_scanner.config.Config.get",
    "ي_موديل_سكانير_إعداد_إعداد_جلب_كل_كنون_باثس": "ai_model_scanner.config.Config.get_all_known_paths",
    "ي_موديل_سكانير_إعداد_إعداد_حمّل_إعداد": "ai_model_scanner.config.Config.load_config",
    "ي_موديل_سكانير_إعداد_إعداد_ساف_إعداد": "ai_model_scanner.config.Config.save_config",
    "ي_موديل_سكانير_تول_ديتيكتور_ديتيكت_تول": "ai_model_scanner.tool_detector.detect_tool",
    "ي_موديل_سكانير_دوبليكات_ديتيكتور_جد_دوبليكاتيس": "ai_model_scanner.duplicate_detector.find_duplicates",
    "ي_موديل_سكانير_دوبليكات_ديتيكتور_جلب_دوبليكات_إحصاءات": "ai_model_scanner.duplicate_detector.get_duplicate_stats",
    "ي_موديل_سكانير_ريفيرينك_فيندير_جد_ريفيرينسيس": "ai_model_scanner.reference_finder.find_references",
    "ي_موديل_سكانير_فورماتيرس_فورماتير": "ai_model_scanner.formatters.Formatter",
    "ي_موديل_سكانير_فورماتيرس_فورماتير_فورمات_تابل": "ai_model_scanner.formatters.Formatter.format_table",
    "ي_موديل_سكانير_فورماتيرس_فورماتير_يكسبورت_تكست": "ai_model_scanner.formatters.Formatter.export_txt",
    "ي_موديل_سكانير_فورماتيرس_فورماتير_يكسبورت_جسون": "ai_model_scanner.formatters.Formatter.export_json",
    "ي_موديل_سكانير_فورماتيرس_فورماتير_يكسبورت_كسف": "ai_model_scanner.formatters.Formatter.export_csv",
    "ي_موديل_سكانير_مسار_ديتيكتور_جلب_بلاتفورم_كومون_باثس": "ai_model_scanner.path_detector.get_platform_common_paths",
    "ي_موديل_سكانير_مسار_ديتيكتور_ديتيكت_كومفيوي_باثس": "ai_model_scanner.path_detector.detect_comfyui_paths",
    "ي_موديل_سكانير_مسار_ديتيكتور_ديتيكت_لم_ستوديو_باثس": "ai_model_scanner.path_detector.detect_lm_studio_paths",
    "ي_موديل_سكانير_مسار_ديتيكتور_ديتيكت_ملكس_باثس": "ai_model_scanner.path_detector.detect_mlx_paths",
    "ي_موديل_سكانير_مسار_ديتيكتور_ديتيكت_هوجينجفاك_باثس": "ai_model_scanner.path_detector.detect_huggingface_paths",
    "ي_موديل_سكانير_مسار_ديتيكتور_ديتيكت_ولاما_باثس": "ai_model_scanner.path_detector.detect_ollama_paths",
    "ي_موديل_سكانير_موديل_اناليزير_اناليز_موديل_ملف": "ai_model_scanner.model_analyzer.analyze_model_file",
    "ي_موديل_سكانير_موديل_اناليزير_بارس_موديل_اسم": "ai_model_scanner.model_analyzer.parse_model_name",
    "ي_موديل_سكانير_موديل_اناليزير_كومبوت_هاش": "ai_model_scanner.model_analyzer.compute_hash",
    "ي_موديل_سكانير_موديل_اناليزير_موديل_معلومات": "ai_model_scanner.model_analyzer.ModelInfo",
    "ي_موديل_سكانير_موديل_اناليزير_موديل_معلومات_إلى_قاموس": "ai_model_scanner.model_analyzer.ModelInfo.to_dict",
    "ي_موديل_سكانير_واتشير_سيند_نوتيفيكاتيون": "ai_model_scanner.watcher.send_notification",
    "ي_موديل_سكانير_واتشير_موديل_ملف_هاندلير": "ai_model_scanner.watcher.ModelFileHandler",
    "ي_موديل_سكانير_واتشير_موديل_ملف_هاندلير_عند_كريتيد": "ai_model_scanner.watcher.ModelFileHandler.on_created",
    "ي_موديل_سكانير_واتشير_موديل_واتشير": "ai_model_scanner.watcher.ModelWatcher",
    "ي_موديل_سكانير_واتشير_موديل_واتشير_إيقاف": "ai_model_scanner.watcher.ModelWatcher.stop",
    "ي_موديل_سكانير_واتشير_موديل_واتشير_بدء": "ai_model_scanner.watcher.ModelWatcher.start",
    "ي_موديل_سكانير_واتشير_موديل_واتشير_شغّل": "ai_model_scanner.watcher.ModelWatcher.run",
    "ي_موديل_سكانير_واتشير_موديل_واتشير_واتش_باثس": "ai_model_scanner.watcher.ModelWatcher.watch_paths",
    "ي_موديل_سكانير_وتيلس_بارس_حجم": "ai_model_scanner.utils.parse_size",
    "ي_موديل_سكانير_وتيلس_تشيك_كوماند_افيلابل": "ai_model_scanner.utils.check_command_available",
    "ي_موديل_سكانير_وتيلس_جلب_موديل_يكستينسيونس": "ai_model_scanner.utils.get_model_extensions",
    "ي_موديل_سكانير_وتيلس_فورمات_حجم": "ai_model_scanner.utils.format_size",
    "ي_موديل_سكانير_وتيلس_هل_ريسينت_ملف": "ai_model_scanner.utils.is_recent_file",
    "ي_موديل_سكانير_وتيلس_هل_موديل_يكستينسيون": "ai_model_scanner.utils.is_model_extension",
    "ي_موديل_سكانير_وتيلس_يكسباند_مسار": "ai_model_scanner.utils.expand_path",
}

AI_MODEL_SCANNER_CONSTS = {
    "ي_موديل_سكانير_إعداد_TOML_افيلابل": "ai_model_scanner.config.TOML_AVAILABLE",
    "ي_موديل_سكانير_مسار_ديتيكتور_IS_LINUX": "ai_model_scanner.path_detector.IS_LINUX",
    "ي_موديل_سكانير_مسار_ديتيكتور_IS_MACOS": "ai_model_scanner.path_detector.IS_MACOS",
    "ي_موديل_سكانير_مسار_ديتيكتور_IS_نوافذ": "ai_model_scanner.path_detector.IS_WINDOWS",
    "ي_موديل_سكانير_واتشير_PLYER_افيلابل": "ai_model_scanner.watcher.PLYER_AVAILABLE",
    "ي_موديل_سكانير_واتشير_واتشدوج_افيلابل": "ai_model_scanner.watcher.WATCHDOG_AVAILABLE",
}

IMPORT_MODULES = ['ai_model_scanner', 'ai_model_scanner.config', 'ai_model_scanner.duplicate_detector', 'ai_model_scanner.formatters', 'ai_model_scanner.model_analyzer', 'ai_model_scanner.path_detector', 'ai_model_scanner.reference_finder', 'ai_model_scanner.tool_detector', 'ai_model_scanner.utils', 'ai_model_scanner.watcher']
IMPORT_CHECK = r"(?<![\w.])(?:ai_model_scanner)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AI_MODEL_SCANNER_HELP = [
    "# ai_model_scanner - مكتبة ai_model_scanner للغة APL",
]

_AI_MODEL_SCANNER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ai_model_scanner_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AI_MODEL_SCANNER_CONSTS:
        return AI_MODEL_SCANNER_CONSTS[word]
    if word in AI_MODEL_SCANNER_FUNCS:
        return AI_MODEL_SCANNER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AI_MODEL_SCANNER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AI_MODEL_SCANNER_TOKEN.sub(_ai_model_scanner_replace, text)
