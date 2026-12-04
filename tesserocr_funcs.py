"""مولّد تلقائياً — مكتبة tesserocr لـ APL.

مكتبة tesserocr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tesserocr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TESSEROCR_FUNCS = {
    "تيسيروكر_تيسيروكر_DIR": "tesserocr.tesserocr.DIR",
    "تيسيروكر_تيسيروكر_OEM": "tesserocr.tesserocr.OEM",
    "تيسيروكر_تيسيروكر_PSM": "tesserocr.tesserocr.PSM",
    "تيسيروكر_تيسيروكر_PT": "tesserocr.tesserocr.PT",
    "تيسيروكر_تيسيروكر_RIL": "tesserocr.tesserocr.RIL",
    "تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر": "tesserocr.tesserocr.PyLTRResultIterator",
    "تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_بلانكس_قبل_كلمة": "tesserocr.tesserocr.PyLTRResultIterator.BlanksBeforeWord",
    "تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_جلب_UTF_8_نص": "tesserocr.tesserocr.PyLTRResultIterator.GetUTF8Text",
    "تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_جلب_بلامير_ديبوج": "tesserocr.tesserocr.PyLTRResultIterator.GetBlamerDebug",
    "تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_جلب_بلامير_ميسادابتيون_ديبوج": "tesserocr.tesserocr.PyLTRResultIterator.GetBlamerMisadaptionDebug",
    "تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_جلب_تشويك_مكرر": "tesserocr.tesserocr.PyLTRResultIterator.GetChoiceIterator",
    "تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_رو_اتريبوتيس": "tesserocr.tesserocr.PyLTRResultIterator.RowAttributes",
    "تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_سيمبول_هل_دروبكاب": "tesserocr.tesserocr.PyLTRResultIterator.SymbolIsDropcap",
    "تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_سيمبول_هل_سوبسكريبت": "tesserocr.tesserocr.PyLTRResultIterator.SymbolIsSubscript",
    "تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_سيمبول_هل_سوبيرسكريبت": "tesserocr.tesserocr.PyLTRResultIterator.SymbolIsSuperscript",
    "تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_ضبط_باراجراف_سيباراتور": "tesserocr.tesserocr.PyLTRResultIterator.SetParagraphSeparator",
    "تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_ضبط_سطر_سيباراتور": "tesserocr.tesserocr.PyLTRResultIterator.SetLineSeparator",
    "تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_كلمة_تروث_UTF_8_نص": "tesserocr.tesserocr.PyLTRResultIterator.WordTruthUTF8Text",
    "تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_كلمة_ديريكتيون": "tesserocr.tesserocr.PyLTRResultIterator.WordDirection",
    "تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_كلمة_ريكوجنيتيون_لانجواج": "tesserocr.tesserocr.PyLTRResultIterator.WordRecognitionLanguage",
    "تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_كلمة_فونت_اتريبوتيس": "tesserocr.tesserocr.PyLTRResultIterator.WordFontAttributes",
    "تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_كلمة_لاتيك": "tesserocr.tesserocr.PyLTRResultIterator.WordLattice",
    "تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_كلمة_نورميد_UTF_8_نص": "tesserocr.tesserocr.PyLTRResultIterator.WordNormedUTF8Text",
    "تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_كلمة_هل_فروم_ديكتيوناري": "tesserocr.tesserocr.PyLTRResultIterator.WordIsFromDictionary",
    "تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_كلمة_هل_نوميريك": "tesserocr.tesserocr.PyLTRResultIterator.WordIsNumeric",
    "تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_كونفيدينك": "tesserocr.tesserocr.PyLTRResultIterator.Confidence",
    "تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_يكويفالينت_إلى_تروث": "tesserocr.tesserocr.PyLTRResultIterator.EquivalentToTruth",
    "تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_يملك_بلامير_معلومات": "tesserocr.tesserocr.PyLTRResultIterator.HasBlamerInfo",
    "تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_يملك_تروث_نص": "tesserocr.tesserocr.PyLTRResultIterator.HasTruthString",
    "تيسيروكر_تيسيروكر_بي_باج_مكرر": "tesserocr.tesserocr.PyPageIterator",
    "تيسيروكر_تيسيروكر_بي_باج_مكرر_التالي": "tesserocr.tesserocr.PyPageIterator.Next",
    "تيسيروكر_تيسيروكر_بي_باج_مكرر_باراجراف_معلومات": "tesserocr.tesserocr.PyPageIterator.ParagraphInfo",
    "تيسيروكر_تيسيروكر_بي_باج_مكرر_باسيلين": "tesserocr.tesserocr.PyPageIterator.Baseline",
    "تيسيروكر_تيسيروكر_بي_باج_مكرر_باوندينج_بوكس": "tesserocr.tesserocr.PyPageIterator.BoundingBox",
    "تيسيروكر_تيسيروكر_بي_باج_مكرر_باوندينج_بوكس_ينتيرنال": "tesserocr.tesserocr.PyPageIterator.BoundingBoxInternal",
    "تيسيروكر_تيسيروكر_بي_باج_مكرر_بداية": "tesserocr.tesserocr.PyPageIterator.Begin",
    "تيسيروكر_تيسيروكر_بي_باج_مكرر_بلوك_بوليجون": "tesserocr.tesserocr.PyPageIterator.BlockPolygon",
    "تيسيروكر_تيسيروكر_بي_باج_مكرر_بلوك_نوع": "tesserocr.tesserocr.PyPageIterator.BlockType",
    "تيسيروكر_تيسيروكر_بي_باج_مكرر_جلب_بيناري_يماج": "tesserocr.tesserocr.PyPageIterator.GetBinaryImage",
    "تيسيروكر_تيسيروكر_بي_باج_مكرر_جلب_يماج": "tesserocr.tesserocr.PyPageIterator.GetImage",
    "تيسيروكر_تيسيروكر_بي_باج_مكرر_ريستارت_باراجراف": "tesserocr.tesserocr.PyPageIterator.RestartParagraph",
    "تيسيروكر_تيسيروكر_بي_باج_مكرر_ريستارت_رو": "tesserocr.tesserocr.PyPageIterator.RestartRow",
    "تيسيروكر_تيسيروكر_بي_باج_مكرر_ضبط_باوندينج_بوكس_كومبونينتس": "tesserocr.tesserocr.PyPageIterator.SetBoundingBoxComponents",
    "تيسيروكر_تيسيروكر_بي_باج_مكرر_هل_عند_بيجينينج_من": "tesserocr.tesserocr.PyPageIterator.IsAtBeginningOf",
    "تيسيروكر_تيسيروكر_بي_باج_مكرر_هل_عند_فينال_يليمينت": "tesserocr.tesserocr.PyPageIterator.IsAtFinalElement",
    "تيسيروكر_تيسيروكر_بي_باج_مكرر_هل_ويثين_أول_تيكستلين_من_باراجراف": "tesserocr.tesserocr.PyPageIterator.IsWithinFirstTextlineOfParagraph",
    "تيسيروكر_تيسيروكر_بي_باج_مكرر_ورينتاتيون": "tesserocr.tesserocr.PyPageIterator.Orientation",
    "تيسيروكر_تيسيروكر_بي_باج_مكرر_يمبتي": "tesserocr.tesserocr.PyPageIterator.Empty",
    "تيسيروكر_تيسيروكر_بي_تشويك_مكرر": "tesserocr.tesserocr.PyChoiceIterator",
    "تيسيروكر_تيسيروكر_بي_تشويك_مكرر_التالي": "tesserocr.tesserocr.PyChoiceIterator.Next",
    "تيسيروكر_تيسيروكر_بي_تشويك_مكرر_جلب_UTF_8_نص": "tesserocr.tesserocr.PyChoiceIterator.GetUTF8Text",
    "تيسيروكر_تيسيروكر_بي_تشويك_مكرر_كونفيدينك": "tesserocr.tesserocr.PyChoiceIterator.Confidence",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API": "tesserocr.tesserocr.PyTessBaseAPI",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ادابت_إلى_كلمة_نص": "tesserocr.tesserocr.PyTessBaseAPI.AdaptToWordStr",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_اقرأ_إعداد_ملف": "tesserocr.tesserocr.PyTessBaseAPI.ReadConfigFile",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_امسح": "tesserocr.tesserocr.PyTessBaseAPI.Clear",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_امسح_ادابتيف_كلاسيفير": "tesserocr.tesserocr.PyTessBaseAPI.ClearAdaptiveClassifier",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_امسح_بيرسيستينت_ذاكرة_مؤقتة": "tesserocr.tesserocr.PyTessBaseAPI.ClearPersistentCache",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_اناليس_لياوت": "tesserocr.tesserocr.PyTessBaseAPI.AnalyseLayout",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_بروسيس_باج": "tesserocr.tesserocr.PyTessBaseAPI.ProcessPage",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_بروسيس_باجيس": "tesserocr.tesserocr.PyTessBaseAPI.ProcessPages",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_تيسيراكت_ريكت": "tesserocr.tesserocr.PyTessBaseAPI.TesseractRect",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_HOCR_نص": "tesserocr.tesserocr.PyTessBaseAPI.GetHOCRText",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_TSV_نص": "tesserocr.tesserocr.PyTessBaseAPI.GetTSVText",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_UNLV_نص": "tesserocr.tesserocr.PyTessBaseAPI.GetUNLVText",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_UTF_8_نص": "tesserocr.tesserocr.PyTessBaseAPI.GetUTF8Text",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_افيلابل_لانجواجيس": "tesserocr.tesserocr.PyTessBaseAPI.GetAvailableLanguages",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_باج_سيج_نمط": "tesserocr.tesserocr.PyTessBaseAPI.GetPageSegMode",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_بوكس_نص": "tesserocr.tesserocr.PyTessBaseAPI.GetBoxText",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_بيست_LSTM_سيمبول_تشويسيس": "tesserocr.tesserocr.PyTessBaseAPI.GetBestLSTMSymbolChoices",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_تيكستلينيس": "tesserocr.tesserocr.PyTessBaseAPI.GetTextlines",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_ثريشولديد_يماج": "tesserocr.tesserocr.PyTessBaseAPI.GetThresholdedImage",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_ثريشولديد_يماج_سكال_عامل": "tesserocr.tesserocr.PyTessBaseAPI.GetThresholdedImageScaleFactor",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_داتاباث": "tesserocr.tesserocr.PyTessBaseAPI.GetDatapath",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_داوبل_فاريابل": "tesserocr.tesserocr.PyTessBaseAPI.GetDoubleVariable",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_ريجيونس": "tesserocr.tesserocr.PyTessBaseAPI.GetRegions",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_ستريبس": "tesserocr.tesserocr.PyTessBaseAPI.GetStrips",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_صحيح_فاريابل": "tesserocr.tesserocr.PyTessBaseAPI.GetIntVariable",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_فاريابل_اس_نص": "tesserocr.tesserocr.PyTessBaseAPI.GetVariableAsString",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_كلمات": "tesserocr.tesserocr.PyTessBaseAPI.GetWords",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_كومبونينت_يماجيس": "tesserocr.tesserocr.PyTessBaseAPI.GetComponentImages",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_كونيكتيد_كومبونينتس": "tesserocr.tesserocr.PyTessBaseAPI.GetConnectedComponents",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_لوديد_لانجواجيس": "tesserocr.tesserocr.PyTessBaseAPI.GetLoadedLanguages",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_مكرر": "tesserocr.tesserocr.PyTessBaseAPI.GetIterator",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_منطقي_فاريابل": "tesserocr.tesserocr.PyTessBaseAPI.GetBoolVariable",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_نص_ديريكتيون": "tesserocr.tesserocr.PyTessBaseAPI.GetTextDirection",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_نص_فاريابل": "tesserocr.tesserocr.PyTessBaseAPI.GetStringVariable",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_ونيتشار": "tesserocr.tesserocr.PyTessBaseAPI.GetUnichar",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_ينيت_لانجواجيس_اس_نص": "tesserocr.tesserocr.PyTessBaseAPI.GetInitLanguagesAsString",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ديتيكت_OS": "tesserocr.tesserocr.PyTessBaseAPI.DetectOS",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ديتيكت_ورينتاتيون_سكريبت": "tesserocr.tesserocr.PyTessBaseAPI.DetectOrientationScript",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ريكوجنيز": "tesserocr.tesserocr.PyTessBaseAPI.Recognize",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ضبط_أدنى_ورينتاتيون_مارجين": "tesserocr.tesserocr.PyTessBaseAPI.set_min_orientation_margin",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ضبط_اوتبوت_اسم": "tesserocr.tesserocr.PyTessBaseAPI.SetOutputName",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ضبط_باج_سيج_نمط": "tesserocr.tesserocr.PyTessBaseAPI.SetPageSegMode",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ضبط_ديبوج_فاريابل": "tesserocr.tesserocr.PyTessBaseAPI.SetDebugVariable",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ضبط_ريكتانجل": "tesserocr.tesserocr.PyTessBaseAPI.SetRectangle",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ضبط_ساورك_ريسولوتيون": "tesserocr.tesserocr.PyTessBaseAPI.SetSourceResolution",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ضبط_فاريابل": "tesserocr.tesserocr.PyTessBaseAPI.SetVariable",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ضبط_يماج": "tesserocr.tesserocr.PyTessBaseAPI.SetImage",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ضبط_يماج_بايتات": "tesserocr.tesserocr.PyTessBaseAPI.SetImageBytes",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ضبط_يماج_بايتات_بمب": "tesserocr.tesserocr.PyTessBaseAPI.SetImageBytesBmp",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ضبط_يماج_ملف": "tesserocr.tesserocr.PyTessBaseAPI.SetImageFile",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_طبّق_كلمة_كونفيدينسيس": "tesserocr.tesserocr.PyTessBaseAPI.MapWordConfidences",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_فيرسيون": "tesserocr.tesserocr.PyTessBaseAPI.Version",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_كل_كلمات": "tesserocr.tesserocr.PyTessBaseAPI.AllWords",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_كل_كلمة_كونفيدينسيس": "tesserocr.tesserocr.PyTessBaseAPI.AllWordConfidences",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_متوسط_نص_كونف": "tesserocr.tesserocr.PyTessBaseAPI.MeanTextConf",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_نهاية": "tesserocr.tesserocr.PyTessBaseAPI.End",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_هل_فاليد_تشاراكتير": "tesserocr.tesserocr.PyTessBaseAPI.IsValidCharacter",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ويم": "tesserocr.tesserocr.PyTessBaseAPI.oem",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ينيت": "tesserocr.tesserocr.PyTessBaseAPI.Init",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ينيت_فور_اناليس_باج": "tesserocr.tesserocr.PyTessBaseAPI.InitForAnalysePage",
    "تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ينيت_فول": "tesserocr.tesserocr.PyTessBaseAPI.InitFull",
    "تيسيروكر_تيسيروكر_بي_نتيجة_مكرر": "tesserocr.tesserocr.PyResultIterator",
    "تيسيروكر_تيسيروكر_بي_نتيجة_مكرر_باراجراف_هل_لتر": "tesserocr.tesserocr.PyResultIterator.ParagraphIsLtr",
    "تيسيروكر_تيسيروكر_بي_نتيجة_مكرر_جلب_بيست_LSTM_سيمبول_تشويسيس": "tesserocr.tesserocr.PyResultIterator.GetBestLSTMSymbolChoices",
    "تيسيروكر_تيسيروكر_بي_نتيجة_مكرر_هل_عند_بيجينينج_من": "tesserocr.tesserocr.PyResultIterator.IsAtBeginningOf",
    "تيسيروكر_تيسيروكر_تيكستلين_وردير": "tesserocr.tesserocr.TextlineOrder",
    "تيسيروكر_تيسيروكر_جوستيفيكاتيون": "tesserocr.tesserocr.Justification",
    "تيسيروكر_تيسيروكر_ليبت_سجل_ليفيل": "tesserocr.tesserocr.LeptLogLevel",
    "تيسيروكر_تيسيروكر_وريتينج_ديريكتيون": "tesserocr.tesserocr.WritingDirection",
    "تيسيروكر_تيسيروكر_ورينتاتيون": "tesserocr.tesserocr.Orientation",
}

TESSEROCR_CONSTS = {
    "تيسيروكر_تيسيروكر_DIR_LEFT_TO_RIGHT": "tesserocr.tesserocr.DIR.LEFT_TO_RIGHT",
    "تيسيروكر_تيسيروكر_DIR_MIX": "tesserocr.tesserocr.DIR.MIX",
    "تيسيروكر_تيسيروكر_DIR_RIGHT_TO_LEFT": "tesserocr.tesserocr.DIR.RIGHT_TO_LEFT",
    "تيسيروكر_تيسيروكر_DIR_نيوترال": "tesserocr.tesserocr.DIR.NEUTRAL",
    "تيسيروكر_تيسيروكر_OEM_LSTM_ONLY": "tesserocr.tesserocr.OEM.LSTM_ONLY",
    "تيسيروكر_تيسيروكر_OEM_افتراضي": "tesserocr.tesserocr.OEM.DEFAULT",
    "تيسيروكر_تيسيروكر_OEM_تيسيراكت_LSTM_كومبينيد": "tesserocr.tesserocr.OEM.TESSERACT_LSTM_COMBINED",
    "تيسيروكر_تيسيروكر_OEM_تيسيراكت_ONLY": "tesserocr.tesserocr.OEM.TESSERACT_ONLY",
    "تيسيروكر_تيسيروكر_PSM_AUTO": "tesserocr.tesserocr.PSM.AUTO",
    "تيسيروكر_تيسيروكر_PSM_AUTO_ONLY": "tesserocr.tesserocr.PSM.AUTO_ONLY",
    "تيسيروكر_تيسيروكر_PSM_AUTO_OSD": "tesserocr.tesserocr.PSM.AUTO_OSD",
    "تيسيروكر_تيسيروكر_PSM_COUNT": "tesserocr.tesserocr.PSM.COUNT",
    "تيسيروكر_تيسيروكر_PSM_OSD_ONLY": "tesserocr.tesserocr.PSM.OSD_ONLY",
    "تيسيروكر_تيسيروكر_PSM_RAW_LINE": "tesserocr.tesserocr.PSM.RAW_LINE",
    "تيسيروكر_تيسيروكر_PSM_سبارس_TEXT": "tesserocr.tesserocr.PSM.SPARSE_TEXT",
    "تيسيروكر_تيسيروكر_PSM_سبارس_TEXT_OSD": "tesserocr.tesserocr.PSM.SPARSE_TEXT_OSD",
    "تيسيروكر_تيسيروكر_PSM_سيركل_WORD": "tesserocr.tesserocr.PSM.CIRCLE_WORD",
    "تيسيروكر_تيسيروكر_PSM_سينجل_BLOCK": "tesserocr.tesserocr.PSM.SINGLE_BLOCK",
    "تيسيروكر_تيسيروكر_PSM_سينجل_BLOCK_VERT_TEXT": "tesserocr.tesserocr.PSM.SINGLE_BLOCK_VERT_TEXT",
    "تيسيروكر_تيسيروكر_PSM_سينجل_CHAR": "tesserocr.tesserocr.PSM.SINGLE_CHAR",
    "تيسيروكر_تيسيروكر_PSM_سينجل_LINE": "tesserocr.tesserocr.PSM.SINGLE_LINE",
    "تيسيروكر_تيسيروكر_PSM_سينجل_WORD": "tesserocr.tesserocr.PSM.SINGLE_WORD",
    "تيسيروكر_تيسيروكر_PSM_سينجل_كولومن": "tesserocr.tesserocr.PSM.SINGLE_COLUMN",
    "تيسيروكر_تيسيروكر_PT_COUNT": "tesserocr.tesserocr.PT.COUNT",
    "تيسيروكر_تيسيروكر_PT_HORZ_LINE": "tesserocr.tesserocr.PT.HORZ_LINE",
    "تيسيروكر_تيسيروكر_PT_NOISE": "tesserocr.tesserocr.PT.NOISE",
    "تيسيروكر_تيسيروكر_PT_TABLE": "tesserocr.tesserocr.PT.TABLE",
    "تيسيروكر_تيسيروكر_PT_VERT_LINE": "tesserocr.tesserocr.PT.VERT_LINE",
    "تيسيروكر_تيسيروكر_PT_بولاوت_IMAGE": "tesserocr.tesserocr.PT.PULLOUT_IMAGE",
    "تيسيروكر_تيسيروكر_PT_بولاوت_TEXT": "tesserocr.tesserocr.PT.PULLOUT_TEXT",
    "تيسيروكر_تيسيروكر_PT_فلوينج_IMAGE": "tesserocr.tesserocr.PT.FLOWING_IMAGE",
    "تيسيروكر_تيسيروكر_PT_فلوينج_TEXT": "tesserocr.tesserocr.PT.FLOWING_TEXT",
    "تيسيروكر_تيسيروكر_PT_فيرتيكال_TEXT": "tesserocr.tesserocr.PT.VERTICAL_TEXT",
    "تيسيروكر_تيسيروكر_PT_كابتيون_TEXT": "tesserocr.tesserocr.PT.CAPTION_TEXT",
    "تيسيروكر_تيسيروكر_PT_هيدينج_IMAGE": "tesserocr.tesserocr.PT.HEADING_IMAGE",
    "تيسيروكر_تيسيروكر_PT_هيدينج_TEXT": "tesserocr.tesserocr.PT.HEADING_TEXT",
    "تيسيروكر_تيسيروكر_PT_ونكنون": "tesserocr.tesserocr.PT.UNKNOWN",
    "تيسيروكر_تيسيروكر_PT_يكواتيون": "tesserocr.tesserocr.PT.EQUATION",
    "تيسيروكر_تيسيروكر_PT_ينلين_يكواتيون": "tesserocr.tesserocr.PT.INLINE_EQUATION",
    "تيسيروكر_تيسيروكر_RIL_BLOCK": "tesserocr.tesserocr.RIL.BLOCK",
    "تيسيروكر_تيسيروكر_RIL_PARA": "tesserocr.tesserocr.RIL.PARA",
    "تيسيروكر_تيسيروكر_RIL_WORD": "tesserocr.tesserocr.RIL.WORD",
    "تيسيروكر_تيسيروكر_RIL_تيكستلين": "tesserocr.tesserocr.RIL.TEXTLINE",
    "تيسيروكر_تيسيروكر_RIL_سيمبول": "tesserocr.tesserocr.RIL.SYMBOL",
    "تيسيروكر_تيسيروكر_تيكستلين_وردير_LEFT_TO_RIGHT": "tesserocr.tesserocr.TextlineOrder.LEFT_TO_RIGHT",
    "تيسيروكر_تيسيروكر_تيكستلين_وردير_RIGHT_TO_LEFT": "tesserocr.tesserocr.TextlineOrder.RIGHT_TO_LEFT",
    "تيسيروكر_تيسيروكر_تيكستلين_وردير_TOP_TO_بوتوم": "tesserocr.tesserocr.TextlineOrder.TOP_TO_BOTTOM",
    "تيسيروكر_تيسيروكر_جوستيفيكاتيون_LEFT": "tesserocr.tesserocr.Justification.LEFT",
    "تيسيروكر_تيسيروكر_جوستيفيكاتيون_RIGHT": "tesserocr.tesserocr.Justification.RIGHT",
    "تيسيروكر_تيسيروكر_جوستيفيكاتيون_سينتير": "tesserocr.tesserocr.Justification.CENTER",
    "تيسيروكر_تيسيروكر_جوستيفيكاتيون_ونكنون": "tesserocr.tesserocr.Justification.UNKNOWN",
    "تيسيروكر_تيسيروكر_ليبت_سجل_ليفيل_ALL": "tesserocr.tesserocr.LeptLogLevel.ALL",
    "تيسيروكر_تيسيروكر_ليبت_سجل_ليفيل_DEBUG": "tesserocr.tesserocr.LeptLogLevel.DEBUG",
    "تيسيروكر_تيسيروكر_ليبت_سجل_ليفيل_ERROR": "tesserocr.tesserocr.LeptLogLevel.ERROR",
    "تيسيروكر_تيسيروكر_ليبت_سجل_ليفيل_INFO": "tesserocr.tesserocr.LeptLogLevel.INFO",
    "تيسيروكر_تيسيروكر_ليبت_سجل_ليفيل_NONE": "tesserocr.tesserocr.LeptLogLevel.NONE",
    "تيسيروكر_تيسيروكر_ليبت_سجل_ليفيل_وارنينج": "tesserocr.tesserocr.LeptLogLevel.WARNING",
    "تيسيروكر_تيسيروكر_ليبت_سجل_ليفيل_يكستيرنال": "tesserocr.tesserocr.LeptLogLevel.EXTERNAL",
    "تيسيروكر_تيسيروكر_وريتينج_ديريكتيون_LEFT_TO_RIGHT": "tesserocr.tesserocr.WritingDirection.LEFT_TO_RIGHT",
    "تيسيروكر_تيسيروكر_وريتينج_ديريكتيون_RIGHT_TO_LEFT": "tesserocr.tesserocr.WritingDirection.RIGHT_TO_LEFT",
    "تيسيروكر_تيسيروكر_وريتينج_ديريكتيون_TOP_TO_بوتوم": "tesserocr.tesserocr.WritingDirection.TOP_TO_BOTTOM",
    "تيسيروكر_تيسيروكر_ورينتاتيون_PAGE_DOWN": "tesserocr.tesserocr.Orientation.PAGE_DOWN",
    "تيسيروكر_تيسيروكر_ورينتاتيون_PAGE_LEFT": "tesserocr.tesserocr.Orientation.PAGE_LEFT",
    "تيسيروكر_تيسيروكر_ورينتاتيون_PAGE_RIGHT": "tesserocr.tesserocr.Orientation.PAGE_RIGHT",
    "تيسيروكر_تيسيروكر_ورينتاتيون_PAGE_UP": "tesserocr.tesserocr.Orientation.PAGE_UP",
}

IMPORT_MODULES = ['tesserocr', 'tesserocr.tesserocr']
IMPORT_CHECK = r"(?<![\w.])(?:tesserocr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TESSEROCR_HELP = [
    "# tesserocr - مكتبة tesserocr للغة APL",
]

_TESSEROCR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tesserocr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TESSEROCR_CONSTS:
        return TESSEROCR_CONSTS[word]
    if word in TESSEROCR_FUNCS:
        return TESSEROCR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TESSEROCR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TESSEROCR_TOKEN.sub(_tesserocr_replace, text)
