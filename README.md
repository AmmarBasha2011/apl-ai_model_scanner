# مكتبة ai_model_scanner للغة APL

مكتبة ai_model_scanner للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ai_model_scanner`.

## التثبيت

```
عمار مكتبة تحميل ai_model_scanner
```

أو من داخل مشروعك:

```apl
استورد ai_model_scanner
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ai_model_scanner`، فلازم تكون متسطبة:

```
pip install ai-model-scanner
```

## الكلمات اللي بتضيفها

**47 عنصراً عربياً** (الدوال: 41، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ي_موديل_سكانير_إعداد_إعداد` | `ai_model_scanner.config.Config` | دالة |
| `ي_موديل_سكانير_إعداد_إعداد_أضف_ديسكوفيريد_مسار` | `ai_model_scanner.config.Config.add_discovered_path` | دالة |
| `ي_موديل_سكانير_إعداد_إعداد_جلب` | `ai_model_scanner.config.Config.get` | دالة |
| `ي_موديل_سكانير_إعداد_إعداد_جلب_كل_كنون_باثس` | `ai_model_scanner.config.Config.get_all_known_paths` | دالة |
| `ي_موديل_سكانير_إعداد_إعداد_حمّل_إعداد` | `ai_model_scanner.config.Config.load_config` | دالة |
| `ي_موديل_سكانير_إعداد_إعداد_ساف_إعداد` | `ai_model_scanner.config.Config.save_config` | دالة |
| `ي_موديل_سكانير_تول_ديتيكتور_ديتيكت_تول` | `ai_model_scanner.tool_detector.detect_tool` | دالة |
| `ي_موديل_سكانير_دوبليكات_ديتيكتور_جد_دوبليكاتيس` | `ai_model_scanner.duplicate_detector.find_duplicates` | دالة |
| `ي_موديل_سكانير_دوبليكات_ديتيكتور_جلب_دوبليكات_إحصاءات` | `ai_model_scanner.duplicate_detector.get_duplicate_stats` | دالة |
| `ي_موديل_سكانير_ريفيرينك_فيندير_جد_ريفيرينسيس` | `ai_model_scanner.reference_finder.find_references` | دالة |
| `ي_موديل_سكانير_فورماتيرس_فورماتير` | `ai_model_scanner.formatters.Formatter` | دالة |
| `ي_موديل_سكانير_فورماتيرس_فورماتير_فورمات_تابل` | `ai_model_scanner.formatters.Formatter.format_table` | دالة |
| `ي_موديل_سكانير_فورماتيرس_فورماتير_يكسبورت_تكست` | `ai_model_scanner.formatters.Formatter.export_txt` | دالة |
| `ي_موديل_سكانير_فورماتيرس_فورماتير_يكسبورت_جسون` | `ai_model_scanner.formatters.Formatter.export_json` | دالة |
| `ي_موديل_سكانير_فورماتيرس_فورماتير_يكسبورت_كسف` | `ai_model_scanner.formatters.Formatter.export_csv` | دالة |
| `ي_موديل_سكانير_مسار_ديتيكتور_جلب_بلاتفورم_كومون_باثس` | `ai_model_scanner.path_detector.get_platform_common_paths` | دالة |
| `ي_موديل_سكانير_مسار_ديتيكتور_ديتيكت_كومفيوي_باثس` | `ai_model_scanner.path_detector.detect_comfyui_paths` | دالة |
| `ي_موديل_سكانير_مسار_ديتيكتور_ديتيكت_لم_ستوديو_باثس` | `ai_model_scanner.path_detector.detect_lm_studio_paths` | دالة |
| `ي_موديل_سكانير_مسار_ديتيكتور_ديتيكت_ملكس_باثس` | `ai_model_scanner.path_detector.detect_mlx_paths` | دالة |
| `ي_موديل_سكانير_مسار_ديتيكتور_ديتيكت_هوجينجفاك_باثس` | `ai_model_scanner.path_detector.detect_huggingface_paths` | دالة |
| `ي_موديل_سكانير_مسار_ديتيكتور_ديتيكت_ولاما_باثس` | `ai_model_scanner.path_detector.detect_ollama_paths` | دالة |
| `ي_موديل_سكانير_موديل_اناليزير_اناليز_موديل_ملف` | `ai_model_scanner.model_analyzer.analyze_model_file` | دالة |
| `ي_موديل_سكانير_موديل_اناليزير_بارس_موديل_اسم` | `ai_model_scanner.model_analyzer.parse_model_name` | دالة |
| `ي_موديل_سكانير_موديل_اناليزير_كومبوت_هاش` | `ai_model_scanner.model_analyzer.compute_hash` | دالة |
| `ي_موديل_سكانير_موديل_اناليزير_موديل_معلومات` | `ai_model_scanner.model_analyzer.ModelInfo` | دالة |
| `ي_موديل_سكانير_موديل_اناليزير_موديل_معلومات_إلى_قاموس` | `ai_model_scanner.model_analyzer.ModelInfo.to_dict` | دالة |
| `ي_موديل_سكانير_واتشير_سيند_نوتيفيكاتيون` | `ai_model_scanner.watcher.send_notification` | دالة |
| `ي_موديل_سكانير_واتشير_موديل_ملف_هاندلير` | `ai_model_scanner.watcher.ModelFileHandler` | دالة |
| `ي_موديل_سكانير_واتشير_موديل_ملف_هاندلير_عند_كريتيد` | `ai_model_scanner.watcher.ModelFileHandler.on_created` | دالة |
| `ي_موديل_سكانير_واتشير_موديل_واتشير` | `ai_model_scanner.watcher.ModelWatcher` | دالة |
| `ي_موديل_سكانير_واتشير_موديل_واتشير_إيقاف` | `ai_model_scanner.watcher.ModelWatcher.stop` | دالة |
| `ي_موديل_سكانير_واتشير_موديل_واتشير_بدء` | `ai_model_scanner.watcher.ModelWatcher.start` | دالة |
| `ي_موديل_سكانير_واتشير_موديل_واتشير_شغّل` | `ai_model_scanner.watcher.ModelWatcher.run` | دالة |
| `ي_موديل_سكانير_واتشير_موديل_واتشير_واتش_باثس` | `ai_model_scanner.watcher.ModelWatcher.watch_paths` | دالة |
| `ي_موديل_سكانير_وتيلس_بارس_حجم` | `ai_model_scanner.utils.parse_size` | دالة |
| `ي_موديل_سكانير_وتيلس_تشيك_كوماند_افيلابل` | `ai_model_scanner.utils.check_command_available` | دالة |
| `ي_موديل_سكانير_وتيلس_جلب_موديل_يكستينسيونس` | `ai_model_scanner.utils.get_model_extensions` | دالة |
| `ي_موديل_سكانير_وتيلس_فورمات_حجم` | `ai_model_scanner.utils.format_size` | دالة |
| `ي_موديل_سكانير_وتيلس_هل_ريسينت_ملف` | `ai_model_scanner.utils.is_recent_file` | دالة |
| `ي_موديل_سكانير_وتيلس_هل_موديل_يكستينسيون` | `ai_model_scanner.utils.is_model_extension` | دالة |
| `ي_موديل_سكانير_وتيلس_يكسباند_مسار` | `ai_model_scanner.utils.expand_path` | دالة |
| `ي_موديل_سكانير_إعداد_TOML_افيلابل` | `ai_model_scanner.config.TOML_AVAILABLE` | ثابت |
| `ي_موديل_سكانير_مسار_ديتيكتور_IS_LINUX` | `ai_model_scanner.path_detector.IS_LINUX` | ثابت |
| `ي_موديل_سكانير_مسار_ديتيكتور_IS_MACOS` | `ai_model_scanner.path_detector.IS_MACOS` | ثابت |
| `ي_موديل_سكانير_مسار_ديتيكتور_IS_نوافذ` | `ai_model_scanner.path_detector.IS_WINDOWS` | ثابت |
| `ي_موديل_سكانير_واتشير_PLYER_افيلابل` | `ai_model_scanner.watcher.PLYER_AVAILABLE` | ثابت |
| `ي_موديل_سكانير_واتشير_واتشدوج_افيلابل` | `ai_model_scanner.watcher.WATCHDOG_AVAILABLE` | ثابت |
