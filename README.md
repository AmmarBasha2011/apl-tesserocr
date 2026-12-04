# مكتبة tesserocr للغة APL

مكتبة tesserocr للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tesserocr`.

## التثبيت

```
عمار مكتبة تحميل tesserocr
```

أو من داخل مشروعك:

```apl
استورد tesserocr
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tesserocr`، فلازم تكون متسطبة:

```
pip install tesserocr
```

## الكلمات اللي بتضيفها

**188 عنصراً عربياً** (الدوال: 123، الثوابت: 65).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تيسيروكر_تيسيروكر_DIR` | `tesserocr.tesserocr.DIR` | دالة |
| `تيسيروكر_تيسيروكر_OEM` | `tesserocr.tesserocr.OEM` | دالة |
| `تيسيروكر_تيسيروكر_PSM` | `tesserocr.tesserocr.PSM` | دالة |
| `تيسيروكر_تيسيروكر_PT` | `tesserocr.tesserocr.PT` | دالة |
| `تيسيروكر_تيسيروكر_RIL` | `tesserocr.tesserocr.RIL` | دالة |
| `تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر` | `tesserocr.tesserocr.PyLTRResultIterator` | دالة |
| `تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_بلانكس_قبل_كلمة` | `tesserocr.tesserocr.PyLTRResultIterator.BlanksBeforeWord` | دالة |
| `تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_جلب_UTF_8_نص` | `tesserocr.tesserocr.PyLTRResultIterator.GetUTF8Text` | دالة |
| `تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_جلب_بلامير_ديبوج` | `tesserocr.tesserocr.PyLTRResultIterator.GetBlamerDebug` | دالة |
| `تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_جلب_بلامير_ميسادابتيون_ديبوج` | `tesserocr.tesserocr.PyLTRResultIterator.GetBlamerMisadaptionDebug` | دالة |
| `تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_جلب_تشويك_مكرر` | `tesserocr.tesserocr.PyLTRResultIterator.GetChoiceIterator` | دالة |
| `تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_رو_اتريبوتيس` | `tesserocr.tesserocr.PyLTRResultIterator.RowAttributes` | دالة |
| `تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_سيمبول_هل_دروبكاب` | `tesserocr.tesserocr.PyLTRResultIterator.SymbolIsDropcap` | دالة |
| `تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_سيمبول_هل_سوبسكريبت` | `tesserocr.tesserocr.PyLTRResultIterator.SymbolIsSubscript` | دالة |
| `تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_سيمبول_هل_سوبيرسكريبت` | `tesserocr.tesserocr.PyLTRResultIterator.SymbolIsSuperscript` | دالة |
| `تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_ضبط_باراجراف_سيباراتور` | `tesserocr.tesserocr.PyLTRResultIterator.SetParagraphSeparator` | دالة |
| `تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_ضبط_سطر_سيباراتور` | `tesserocr.tesserocr.PyLTRResultIterator.SetLineSeparator` | دالة |
| `تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_كلمة_تروث_UTF_8_نص` | `tesserocr.tesserocr.PyLTRResultIterator.WordTruthUTF8Text` | دالة |
| `تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_كلمة_ديريكتيون` | `tesserocr.tesserocr.PyLTRResultIterator.WordDirection` | دالة |
| `تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_كلمة_ريكوجنيتيون_لانجواج` | `tesserocr.tesserocr.PyLTRResultIterator.WordRecognitionLanguage` | دالة |
| `تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_كلمة_فونت_اتريبوتيس` | `tesserocr.tesserocr.PyLTRResultIterator.WordFontAttributes` | دالة |
| `تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_كلمة_لاتيك` | `tesserocr.tesserocr.PyLTRResultIterator.WordLattice` | دالة |
| `تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_كلمة_نورميد_UTF_8_نص` | `tesserocr.tesserocr.PyLTRResultIterator.WordNormedUTF8Text` | دالة |
| `تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_كلمة_هل_فروم_ديكتيوناري` | `tesserocr.tesserocr.PyLTRResultIterator.WordIsFromDictionary` | دالة |
| `تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_كلمة_هل_نوميريك` | `tesserocr.tesserocr.PyLTRResultIterator.WordIsNumeric` | دالة |
| `تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_كونفيدينك` | `tesserocr.tesserocr.PyLTRResultIterator.Confidence` | دالة |
| `تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_يكويفالينت_إلى_تروث` | `tesserocr.tesserocr.PyLTRResultIterator.EquivalentToTruth` | دالة |
| `تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_يملك_بلامير_معلومات` | `tesserocr.tesserocr.PyLTRResultIterator.HasBlamerInfo` | دالة |
| `تيسيروكر_تيسيروكر_بي_LTR_نتيجة_مكرر_يملك_تروث_نص` | `tesserocr.tesserocr.PyLTRResultIterator.HasTruthString` | دالة |
| `تيسيروكر_تيسيروكر_بي_باج_مكرر` | `tesserocr.tesserocr.PyPageIterator` | دالة |
| `تيسيروكر_تيسيروكر_بي_باج_مكرر_التالي` | `tesserocr.tesserocr.PyPageIterator.Next` | دالة |
| `تيسيروكر_تيسيروكر_بي_باج_مكرر_باراجراف_معلومات` | `tesserocr.tesserocr.PyPageIterator.ParagraphInfo` | دالة |
| `تيسيروكر_تيسيروكر_بي_باج_مكرر_باسيلين` | `tesserocr.tesserocr.PyPageIterator.Baseline` | دالة |
| `تيسيروكر_تيسيروكر_بي_باج_مكرر_باوندينج_بوكس` | `tesserocr.tesserocr.PyPageIterator.BoundingBox` | دالة |
| `تيسيروكر_تيسيروكر_بي_باج_مكرر_باوندينج_بوكس_ينتيرنال` | `tesserocr.tesserocr.PyPageIterator.BoundingBoxInternal` | دالة |
| `تيسيروكر_تيسيروكر_بي_باج_مكرر_بداية` | `tesserocr.tesserocr.PyPageIterator.Begin` | دالة |
| `تيسيروكر_تيسيروكر_بي_باج_مكرر_بلوك_بوليجون` | `tesserocr.tesserocr.PyPageIterator.BlockPolygon` | دالة |
| `تيسيروكر_تيسيروكر_بي_باج_مكرر_بلوك_نوع` | `tesserocr.tesserocr.PyPageIterator.BlockType` | دالة |
| `تيسيروكر_تيسيروكر_بي_باج_مكرر_جلب_بيناري_يماج` | `tesserocr.tesserocr.PyPageIterator.GetBinaryImage` | دالة |
| `تيسيروكر_تيسيروكر_بي_باج_مكرر_جلب_يماج` | `tesserocr.tesserocr.PyPageIterator.GetImage` | دالة |
| `تيسيروكر_تيسيروكر_بي_باج_مكرر_ريستارت_باراجراف` | `tesserocr.tesserocr.PyPageIterator.RestartParagraph` | دالة |
| `تيسيروكر_تيسيروكر_بي_باج_مكرر_ريستارت_رو` | `tesserocr.tesserocr.PyPageIterator.RestartRow` | دالة |
| `تيسيروكر_تيسيروكر_بي_باج_مكرر_ضبط_باوندينج_بوكس_كومبونينتس` | `tesserocr.tesserocr.PyPageIterator.SetBoundingBoxComponents` | دالة |
| `تيسيروكر_تيسيروكر_بي_باج_مكرر_هل_عند_بيجينينج_من` | `tesserocr.tesserocr.PyPageIterator.IsAtBeginningOf` | دالة |
| `تيسيروكر_تيسيروكر_بي_باج_مكرر_هل_عند_فينال_يليمينت` | `tesserocr.tesserocr.PyPageIterator.IsAtFinalElement` | دالة |
| `تيسيروكر_تيسيروكر_بي_باج_مكرر_هل_ويثين_أول_تيكستلين_من_باراجراف` | `tesserocr.tesserocr.PyPageIterator.IsWithinFirstTextlineOfParagraph` | دالة |
| `تيسيروكر_تيسيروكر_بي_باج_مكرر_ورينتاتيون` | `tesserocr.tesserocr.PyPageIterator.Orientation` | دالة |
| `تيسيروكر_تيسيروكر_بي_باج_مكرر_يمبتي` | `tesserocr.tesserocr.PyPageIterator.Empty` | دالة |
| `تيسيروكر_تيسيروكر_بي_تشويك_مكرر` | `tesserocr.tesserocr.PyChoiceIterator` | دالة |
| `تيسيروكر_تيسيروكر_بي_تشويك_مكرر_التالي` | `tesserocr.tesserocr.PyChoiceIterator.Next` | دالة |
| `تيسيروكر_تيسيروكر_بي_تشويك_مكرر_جلب_UTF_8_نص` | `tesserocr.tesserocr.PyChoiceIterator.GetUTF8Text` | دالة |
| `تيسيروكر_تيسيروكر_بي_تشويك_مكرر_كونفيدينك` | `tesserocr.tesserocr.PyChoiceIterator.Confidence` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API` | `tesserocr.tesserocr.PyTessBaseAPI` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ادابت_إلى_كلمة_نص` | `tesserocr.tesserocr.PyTessBaseAPI.AdaptToWordStr` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_اقرأ_إعداد_ملف` | `tesserocr.tesserocr.PyTessBaseAPI.ReadConfigFile` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_امسح` | `tesserocr.tesserocr.PyTessBaseAPI.Clear` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_امسح_ادابتيف_كلاسيفير` | `tesserocr.tesserocr.PyTessBaseAPI.ClearAdaptiveClassifier` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_امسح_بيرسيستينت_ذاكرة_مؤقتة` | `tesserocr.tesserocr.PyTessBaseAPI.ClearPersistentCache` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_اناليس_لياوت` | `tesserocr.tesserocr.PyTessBaseAPI.AnalyseLayout` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_بروسيس_باج` | `tesserocr.tesserocr.PyTessBaseAPI.ProcessPage` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_بروسيس_باجيس` | `tesserocr.tesserocr.PyTessBaseAPI.ProcessPages` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_تيسيراكت_ريكت` | `tesserocr.tesserocr.PyTessBaseAPI.TesseractRect` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_HOCR_نص` | `tesserocr.tesserocr.PyTessBaseAPI.GetHOCRText` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_TSV_نص` | `tesserocr.tesserocr.PyTessBaseAPI.GetTSVText` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_UNLV_نص` | `tesserocr.tesserocr.PyTessBaseAPI.GetUNLVText` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_UTF_8_نص` | `tesserocr.tesserocr.PyTessBaseAPI.GetUTF8Text` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_افيلابل_لانجواجيس` | `tesserocr.tesserocr.PyTessBaseAPI.GetAvailableLanguages` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_باج_سيج_نمط` | `tesserocr.tesserocr.PyTessBaseAPI.GetPageSegMode` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_بوكس_نص` | `tesserocr.tesserocr.PyTessBaseAPI.GetBoxText` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_بيست_LSTM_سيمبول_تشويسيس` | `tesserocr.tesserocr.PyTessBaseAPI.GetBestLSTMSymbolChoices` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_تيكستلينيس` | `tesserocr.tesserocr.PyTessBaseAPI.GetTextlines` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_ثريشولديد_يماج` | `tesserocr.tesserocr.PyTessBaseAPI.GetThresholdedImage` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_ثريشولديد_يماج_سكال_عامل` | `tesserocr.tesserocr.PyTessBaseAPI.GetThresholdedImageScaleFactor` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_داتاباث` | `tesserocr.tesserocr.PyTessBaseAPI.GetDatapath` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_داوبل_فاريابل` | `tesserocr.tesserocr.PyTessBaseAPI.GetDoubleVariable` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_ريجيونس` | `tesserocr.tesserocr.PyTessBaseAPI.GetRegions` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_ستريبس` | `tesserocr.tesserocr.PyTessBaseAPI.GetStrips` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_صحيح_فاريابل` | `tesserocr.tesserocr.PyTessBaseAPI.GetIntVariable` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_فاريابل_اس_نص` | `tesserocr.tesserocr.PyTessBaseAPI.GetVariableAsString` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_كلمات` | `tesserocr.tesserocr.PyTessBaseAPI.GetWords` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_كومبونينت_يماجيس` | `tesserocr.tesserocr.PyTessBaseAPI.GetComponentImages` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_كونيكتيد_كومبونينتس` | `tesserocr.tesserocr.PyTessBaseAPI.GetConnectedComponents` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_لوديد_لانجواجيس` | `tesserocr.tesserocr.PyTessBaseAPI.GetLoadedLanguages` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_مكرر` | `tesserocr.tesserocr.PyTessBaseAPI.GetIterator` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_منطقي_فاريابل` | `tesserocr.tesserocr.PyTessBaseAPI.GetBoolVariable` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_نص_ديريكتيون` | `tesserocr.tesserocr.PyTessBaseAPI.GetTextDirection` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_نص_فاريابل` | `tesserocr.tesserocr.PyTessBaseAPI.GetStringVariable` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_ونيتشار` | `tesserocr.tesserocr.PyTessBaseAPI.GetUnichar` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_جلب_ينيت_لانجواجيس_اس_نص` | `tesserocr.tesserocr.PyTessBaseAPI.GetInitLanguagesAsString` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ديتيكت_OS` | `tesserocr.tesserocr.PyTessBaseAPI.DetectOS` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ديتيكت_ورينتاتيون_سكريبت` | `tesserocr.tesserocr.PyTessBaseAPI.DetectOrientationScript` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ريكوجنيز` | `tesserocr.tesserocr.PyTessBaseAPI.Recognize` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ضبط_أدنى_ورينتاتيون_مارجين` | `tesserocr.tesserocr.PyTessBaseAPI.set_min_orientation_margin` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ضبط_اوتبوت_اسم` | `tesserocr.tesserocr.PyTessBaseAPI.SetOutputName` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ضبط_باج_سيج_نمط` | `tesserocr.tesserocr.PyTessBaseAPI.SetPageSegMode` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ضبط_ديبوج_فاريابل` | `tesserocr.tesserocr.PyTessBaseAPI.SetDebugVariable` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ضبط_ريكتانجل` | `tesserocr.tesserocr.PyTessBaseAPI.SetRectangle` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ضبط_ساورك_ريسولوتيون` | `tesserocr.tesserocr.PyTessBaseAPI.SetSourceResolution` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ضبط_فاريابل` | `tesserocr.tesserocr.PyTessBaseAPI.SetVariable` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ضبط_يماج` | `tesserocr.tesserocr.PyTessBaseAPI.SetImage` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ضبط_يماج_بايتات` | `tesserocr.tesserocr.PyTessBaseAPI.SetImageBytes` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ضبط_يماج_بايتات_بمب` | `tesserocr.tesserocr.PyTessBaseAPI.SetImageBytesBmp` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ضبط_يماج_ملف` | `tesserocr.tesserocr.PyTessBaseAPI.SetImageFile` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_طبّق_كلمة_كونفيدينسيس` | `tesserocr.tesserocr.PyTessBaseAPI.MapWordConfidences` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_فيرسيون` | `tesserocr.tesserocr.PyTessBaseAPI.Version` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_كل_كلمات` | `tesserocr.tesserocr.PyTessBaseAPI.AllWords` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_كل_كلمة_كونفيدينسيس` | `tesserocr.tesserocr.PyTessBaseAPI.AllWordConfidences` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_متوسط_نص_كونف` | `tesserocr.tesserocr.PyTessBaseAPI.MeanTextConf` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_نهاية` | `tesserocr.tesserocr.PyTessBaseAPI.End` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_هل_فاليد_تشاراكتير` | `tesserocr.tesserocr.PyTessBaseAPI.IsValidCharacter` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ويم` | `tesserocr.tesserocr.PyTessBaseAPI.oem` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ينيت` | `tesserocr.tesserocr.PyTessBaseAPI.Init` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ينيت_فور_اناليس_باج` | `tesserocr.tesserocr.PyTessBaseAPI.InitForAnalysePage` | دالة |
| `تيسيروكر_تيسيروكر_بي_تيس_أساس_API_ينيت_فول` | `tesserocr.tesserocr.PyTessBaseAPI.InitFull` | دالة |
| `تيسيروكر_تيسيروكر_بي_نتيجة_مكرر` | `tesserocr.tesserocr.PyResultIterator` | دالة |
| `تيسيروكر_تيسيروكر_بي_نتيجة_مكرر_باراجراف_هل_لتر` | `tesserocr.tesserocr.PyResultIterator.ParagraphIsLtr` | دالة |
| `تيسيروكر_تيسيروكر_بي_نتيجة_مكرر_جلب_بيست_LSTM_سيمبول_تشويسيس` | `tesserocr.tesserocr.PyResultIterator.GetBestLSTMSymbolChoices` | دالة |
| `تيسيروكر_تيسيروكر_بي_نتيجة_مكرر_هل_عند_بيجينينج_من` | `tesserocr.tesserocr.PyResultIterator.IsAtBeginningOf` | دالة |
| `تيسيروكر_تيسيروكر_تيكستلين_وردير` | `tesserocr.tesserocr.TextlineOrder` | دالة |
| `تيسيروكر_تيسيروكر_جوستيفيكاتيون` | `tesserocr.tesserocr.Justification` | دالة |
| `تيسيروكر_تيسيروكر_ليبت_سجل_ليفيل` | `tesserocr.tesserocr.LeptLogLevel` | دالة |
| `تيسيروكر_تيسيروكر_وريتينج_ديريكتيون` | `tesserocr.tesserocr.WritingDirection` | دالة |
| `تيسيروكر_تيسيروكر_ورينتاتيون` | `tesserocr.tesserocr.Orientation` | دالة |
| `تيسيروكر_تيسيروكر_DIR_LEFT_TO_RIGHT` | `tesserocr.tesserocr.DIR.LEFT_TO_RIGHT` | ثابت |
| `تيسيروكر_تيسيروكر_DIR_MIX` | `tesserocr.tesserocr.DIR.MIX` | ثابت |
| `تيسيروكر_تيسيروكر_DIR_RIGHT_TO_LEFT` | `tesserocr.tesserocr.DIR.RIGHT_TO_LEFT` | ثابت |
| `تيسيروكر_تيسيروكر_DIR_نيوترال` | `tesserocr.tesserocr.DIR.NEUTRAL` | ثابت |
| `تيسيروكر_تيسيروكر_OEM_LSTM_ONLY` | `tesserocr.tesserocr.OEM.LSTM_ONLY` | ثابت |
| `تيسيروكر_تيسيروكر_OEM_افتراضي` | `tesserocr.tesserocr.OEM.DEFAULT` | ثابت |
| `تيسيروكر_تيسيروكر_OEM_تيسيراكت_LSTM_كومبينيد` | `tesserocr.tesserocr.OEM.TESSERACT_LSTM_COMBINED` | ثابت |
| `تيسيروكر_تيسيروكر_OEM_تيسيراكت_ONLY` | `tesserocr.tesserocr.OEM.TESSERACT_ONLY` | ثابت |
| `تيسيروكر_تيسيروكر_PSM_AUTO` | `tesserocr.tesserocr.PSM.AUTO` | ثابت |
| `تيسيروكر_تيسيروكر_PSM_AUTO_ONLY` | `tesserocr.tesserocr.PSM.AUTO_ONLY` | ثابت |
| `تيسيروكر_تيسيروكر_PSM_AUTO_OSD` | `tesserocr.tesserocr.PSM.AUTO_OSD` | ثابت |
| `تيسيروكر_تيسيروكر_PSM_COUNT` | `tesserocr.tesserocr.PSM.COUNT` | ثابت |
| `تيسيروكر_تيسيروكر_PSM_OSD_ONLY` | `tesserocr.tesserocr.PSM.OSD_ONLY` | ثابت |
| `تيسيروكر_تيسيروكر_PSM_RAW_LINE` | `tesserocr.tesserocr.PSM.RAW_LINE` | ثابت |
| `تيسيروكر_تيسيروكر_PSM_سبارس_TEXT` | `tesserocr.tesserocr.PSM.SPARSE_TEXT` | ثابت |
| `تيسيروكر_تيسيروكر_PSM_سبارس_TEXT_OSD` | `tesserocr.tesserocr.PSM.SPARSE_TEXT_OSD` | ثابت |
| `تيسيروكر_تيسيروكر_PSM_سيركل_WORD` | `tesserocr.tesserocr.PSM.CIRCLE_WORD` | ثابت |
| `تيسيروكر_تيسيروكر_PSM_سينجل_BLOCK` | `tesserocr.tesserocr.PSM.SINGLE_BLOCK` | ثابت |
| `تيسيروكر_تيسيروكر_PSM_سينجل_BLOCK_VERT_TEXT` | `tesserocr.tesserocr.PSM.SINGLE_BLOCK_VERT_TEXT` | ثابت |
| `تيسيروكر_تيسيروكر_PSM_سينجل_CHAR` | `tesserocr.tesserocr.PSM.SINGLE_CHAR` | ثابت |
| `تيسيروكر_تيسيروكر_PSM_سينجل_LINE` | `tesserocr.tesserocr.PSM.SINGLE_LINE` | ثابت |
| `تيسيروكر_تيسيروكر_PSM_سينجل_WORD` | `tesserocr.tesserocr.PSM.SINGLE_WORD` | ثابت |
| `تيسيروكر_تيسيروكر_PSM_سينجل_كولومن` | `tesserocr.tesserocr.PSM.SINGLE_COLUMN` | ثابت |
| `تيسيروكر_تيسيروكر_PT_COUNT` | `tesserocr.tesserocr.PT.COUNT` | ثابت |
| `تيسيروكر_تيسيروكر_PT_HORZ_LINE` | `tesserocr.tesserocr.PT.HORZ_LINE` | ثابت |
| `تيسيروكر_تيسيروكر_PT_NOISE` | `tesserocr.tesserocr.PT.NOISE` | ثابت |
| `تيسيروكر_تيسيروكر_PT_TABLE` | `tesserocr.tesserocr.PT.TABLE` | ثابت |
| `تيسيروكر_تيسيروكر_PT_VERT_LINE` | `tesserocr.tesserocr.PT.VERT_LINE` | ثابت |
| `تيسيروكر_تيسيروكر_PT_بولاوت_IMAGE` | `tesserocr.tesserocr.PT.PULLOUT_IMAGE` | ثابت |
| `تيسيروكر_تيسيروكر_PT_بولاوت_TEXT` | `tesserocr.tesserocr.PT.PULLOUT_TEXT` | ثابت |
| `تيسيروكر_تيسيروكر_PT_فلوينج_IMAGE` | `tesserocr.tesserocr.PT.FLOWING_IMAGE` | ثابت |
| `تيسيروكر_تيسيروكر_PT_فلوينج_TEXT` | `tesserocr.tesserocr.PT.FLOWING_TEXT` | ثابت |
| `تيسيروكر_تيسيروكر_PT_فيرتيكال_TEXT` | `tesserocr.tesserocr.PT.VERTICAL_TEXT` | ثابت |
| `تيسيروكر_تيسيروكر_PT_كابتيون_TEXT` | `tesserocr.tesserocr.PT.CAPTION_TEXT` | ثابت |
| `تيسيروكر_تيسيروكر_PT_هيدينج_IMAGE` | `tesserocr.tesserocr.PT.HEADING_IMAGE` | ثابت |
| `تيسيروكر_تيسيروكر_PT_هيدينج_TEXT` | `tesserocr.tesserocr.PT.HEADING_TEXT` | ثابت |
| `تيسيروكر_تيسيروكر_PT_ونكنون` | `tesserocr.tesserocr.PT.UNKNOWN` | ثابت |
| `تيسيروكر_تيسيروكر_PT_يكواتيون` | `tesserocr.tesserocr.PT.EQUATION` | ثابت |
| `تيسيروكر_تيسيروكر_PT_ينلين_يكواتيون` | `tesserocr.tesserocr.PT.INLINE_EQUATION` | ثابت |
| `تيسيروكر_تيسيروكر_RIL_BLOCK` | `tesserocr.tesserocr.RIL.BLOCK` | ثابت |
| `تيسيروكر_تيسيروكر_RIL_PARA` | `tesserocr.tesserocr.RIL.PARA` | ثابت |
| `تيسيروكر_تيسيروكر_RIL_WORD` | `tesserocr.tesserocr.RIL.WORD` | ثابت |
| `تيسيروكر_تيسيروكر_RIL_تيكستلين` | `tesserocr.tesserocr.RIL.TEXTLINE` | ثابت |
| `تيسيروكر_تيسيروكر_RIL_سيمبول` | `tesserocr.tesserocr.RIL.SYMBOL` | ثابت |
| `تيسيروكر_تيسيروكر_تيكستلين_وردير_LEFT_TO_RIGHT` | `tesserocr.tesserocr.TextlineOrder.LEFT_TO_RIGHT` | ثابت |
| `تيسيروكر_تيسيروكر_تيكستلين_وردير_RIGHT_TO_LEFT` | `tesserocr.tesserocr.TextlineOrder.RIGHT_TO_LEFT` | ثابت |
| `تيسيروكر_تيسيروكر_تيكستلين_وردير_TOP_TO_بوتوم` | `tesserocr.tesserocr.TextlineOrder.TOP_TO_BOTTOM` | ثابت |
| `تيسيروكر_تيسيروكر_جوستيفيكاتيون_LEFT` | `tesserocr.tesserocr.Justification.LEFT` | ثابت |
| `تيسيروكر_تيسيروكر_جوستيفيكاتيون_RIGHT` | `tesserocr.tesserocr.Justification.RIGHT` | ثابت |
| `تيسيروكر_تيسيروكر_جوستيفيكاتيون_سينتير` | `tesserocr.tesserocr.Justification.CENTER` | ثابت |
| `تيسيروكر_تيسيروكر_جوستيفيكاتيون_ونكنون` | `tesserocr.tesserocr.Justification.UNKNOWN` | ثابت |
| `تيسيروكر_تيسيروكر_ليبت_سجل_ليفيل_ALL` | `tesserocr.tesserocr.LeptLogLevel.ALL` | ثابت |
| `تيسيروكر_تيسيروكر_ليبت_سجل_ليفيل_DEBUG` | `tesserocr.tesserocr.LeptLogLevel.DEBUG` | ثابت |
| `تيسيروكر_تيسيروكر_ليبت_سجل_ليفيل_ERROR` | `tesserocr.tesserocr.LeptLogLevel.ERROR` | ثابت |
| `تيسيروكر_تيسيروكر_ليبت_سجل_ليفيل_INFO` | `tesserocr.tesserocr.LeptLogLevel.INFO` | ثابت |
| `تيسيروكر_تيسيروكر_ليبت_سجل_ليفيل_NONE` | `tesserocr.tesserocr.LeptLogLevel.NONE` | ثابت |
| `تيسيروكر_تيسيروكر_ليبت_سجل_ليفيل_وارنينج` | `tesserocr.tesserocr.LeptLogLevel.WARNING` | ثابت |
| `تيسيروكر_تيسيروكر_ليبت_سجل_ليفيل_يكستيرنال` | `tesserocr.tesserocr.LeptLogLevel.EXTERNAL` | ثابت |
| `تيسيروكر_تيسيروكر_وريتينج_ديريكتيون_LEFT_TO_RIGHT` | `tesserocr.tesserocr.WritingDirection.LEFT_TO_RIGHT` | ثابت |
| `تيسيروكر_تيسيروكر_وريتينج_ديريكتيون_RIGHT_TO_LEFT` | `tesserocr.tesserocr.WritingDirection.RIGHT_TO_LEFT` | ثابت |
| `تيسيروكر_تيسيروكر_وريتينج_ديريكتيون_TOP_TO_بوتوم` | `tesserocr.tesserocr.WritingDirection.TOP_TO_BOTTOM` | ثابت |
| `تيسيروكر_تيسيروكر_ورينتاتيون_PAGE_DOWN` | `tesserocr.tesserocr.Orientation.PAGE_DOWN` | ثابت |
| `تيسيروكر_تيسيروكر_ورينتاتيون_PAGE_LEFT` | `tesserocr.tesserocr.Orientation.PAGE_LEFT` | ثابت |
| `تيسيروكر_تيسيروكر_ورينتاتيون_PAGE_RIGHT` | `tesserocr.tesserocr.Orientation.PAGE_RIGHT` | ثابت |
| `تيسيروكر_تيسيروكر_ورينتاتيون_PAGE_UP` | `tesserocr.tesserocr.Orientation.PAGE_UP` | ثابت |
