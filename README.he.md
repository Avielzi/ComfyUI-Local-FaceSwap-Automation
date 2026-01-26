# ComfyUI אוטומציה מקומית להחלפת פנים

**עברית | [English](README.md)**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/downloads/)
[![Platform: Windows](https://img.shields.io/badge/Platform-Windows-0078D4?logo=windows)](https://www.microsoft.com/windows)
[![GPU: NVIDIA](https://img.shields.io/badge/GPU-NVIDIA-76B900?logo=nvidia)](https://www.nvidia.com)
[![Status: Stable](https://img.shields.io/badge/Status-Stable-brightgreen)](https://github.com/yourusername/ComfyUI-Local-FaceSwap-Automation/releases)
[![Version: 1.0.0](https://img.shields.io/badge/Version-1.0.0-blue)](https://github.com/yourusername/ComfyUI-Local-FaceSwap-Automation/releases/tag/v1.0.0)
[![Local Execution](https://img.shields.io/badge/Execution-Local%20%28Privacy%20First%29-green)](https://github.com/yourusername/ComfyUI-Local-FaceSwap-Automation)

---

## סקירה כללית

**ComfyUI Local Face Swap Automation** היא פתרון אוטומציה מוכן לייצור, בטוח וערוך לפריסה של **סביבת ComfyUI מקומית מבודדת** ב-Windows עם יכולות מובנות של החלפת פנים (ReActor) ועיבוד וידאו (VHS).

### תכונות עיקריות

- **🔒 ביצוע מקומי ללא עלויות**: כל העיבוד מתרחש במכונה שלך — ללא תלות בענן, ללא עלויות API
- **🛡️ סביבה מבודדת**: סביבת Python וירטואלית מבודדת (venv) מונעת זיהום בכל המערכת
- **⚡ הגדרה בלחיצה אחת**: סקריפט אוטומציה של PowerShell מטפל בכל התנאים המקדימים, התלויות וההגדרות
- **🎭 מוכן להחלפת פנים**: צומת ReActor מוגדר מראש עם הורדה אוטומטית של מודל `inswapper_128.onnx`
- **🎬 תמיכה בוידאו**: ComfyUI-VideoHelperSuite (VHS) לזרימות עיבוד וידאו מתקדמות
- **🔍 שקוף וניתן לביקורת**: כל הסקריפטים נקיים, מתועדים היטב ומעוצבים למנהלי מערכות
- **📋 טיפול בשגיאות בדרגת ייצור**: אימות מקיף, דיווח סטטוס והדרכה בפתרון בעיות
- **🚀 מותאם ל-NVIDIA GPU**: מנצל CUDA להסקה מואצת (סדרות RTX/GTX)

---

## התחלה מהירה

### דרישות מקדימות

לפני הפעלת סקריפט ההגדרה, ודא שלמכונת Windows שלך יש:

- **Git** (v2.0+) — [הורדה](https://git-scm.com/download/win)
- **Python 3.10+** — [הורדה](https://www.python.org/downloads/)
- **הרשאות מנהל** — נדרש להגדרת סביבה וירטואלית
- **NVIDIA GPU** (אופציונלי אך מומלץ) — לעיבוד מואץ של החלפת פנים

### התקנה

1. **הורדת סקריפט ההגדרה**:
   - בקר בדף [Releases](https://github.com/yourusername/ComfyUI-Local-FaceSwap-Automation/releases)
   - הורד את `setup_safe.ps1` ו-`run_ui.bat`
   - או שיבוט מאגר זה:
     ```powershell
     git clone https://github.com/yourusername/ComfyUI-Local-FaceSwap-Automation.git
     cd ComfyUI-Local-FaceSwap-Automation
     ```

2. **הפעל את סקריפט ההגדרה** (כמנהל):
   ```powershell
   # לחץ בעכבר ימני על PowerShell → הפעל כמנהל
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   .\setup_safe.ps1
   ```

3. **חכה להתקנה** (~10-15 דקות בהתאם למהירות האינטרנט):
   - Git משיבוט מאגרי ComfyUI, ReActor ו-VHS
   - יוצר סביבה וירטואלית מבודדת של Python
   - מתקין את כל התלויות
   - מוריד את מודל החלפת הפנים `inswapper_128.onnx`

4. **הפעל את ComfyUI**:
   ```powershell
   .\run_ui.bat
   ```
   - הדפדפן נפתח באופן אוטומטי ל-`http://127.0.0.1:8188`
   - ממשק אינטרנט של ComfyUI מוכן לשימוש

---

## מבנה קבצים

```
ComfyUI-Local-FaceSwap-Automation/
├── setup_safe.ps1              # סקריפט התקנה ראשי (PowerShell)
├── run_ui.bat                  # סקריפט משגר ממשק (Batch)
├── README.md                   # תיעוד באנגלית
├── README.he.md                # תיעוד בעברית
├── LICENSE                     # רישיון MIT
├── CONTRIBUTING.md             # הנחיות תרומה
├── CHANGELOG.md                # היסטוריית גרסאות
├── docs/
│   ├── TROUBLESHOOTING.md      # בעיות נפוצות וסולוציות
│   ├── ADVANCED_CONFIG.md      # הגדרות מותאמות אישית
│   └── ARCHITECTURE.md         # צלילה טכנית עמוקה
└── scripts/
    ├── setup_safe.ps1          # סקריפט מקור
    └── run_ui.bat              # סקריפט מקור
```

---

## פרטי סקריפט

### `setup_safe.ps1` — סקריפט התקנה

**מטרה**: אוטומציה של ההגדרה המלאה של סביבת ComfyUI מקומית ומבודדת.

**מה הוא עושה**:
1. מאמת הרשאות מנהל
2. בודק התקנה של Git ו-Python 3.10+
3. משיבוט את מאגר ComfyUI הרשמי
4. יוצר סביבה וירטואלית מבודדת של Python (`venv`)
5. מתקין תלויות בסיס של ComfyUI
6. משיבוט ומגדיר את ReActor (צומת החלפת פנים)
7. משיבוט ומגדיר את VideoHelperSuite (עיבוד וידאו)
8. מוריד את מודל `inswapper_128.onnx` מ-HuggingFace
9. יוצר סקריפט משגר באצווה להפעלה קלה של ממשק

**פרמטרים**:
```powershell
.\setup_safe.ps1 `
  -InstallPath "C:\ComfyUI-Setup" `
  -PythonVersion "3.10" `
  -EnableVideoSupport $true `
  -EnableFaceSwap $true `
  -ModelSource "https://huggingface.co/facefusion/models/resolve/main" `
  -CustomModelUrl ""
```

**טיפול בשגיאות**:
- עוצר בכל שגיאה קריטית עם הודעות ברורות
- מאמת תנאים מקדימים לפני המשך
- מספק הצעות לפתרון בעיות בעת כשל

### `run_ui.bat` — סקריפט משגר ממשק

**מטרה**: הפעלה בטוחה של הסביבה הוירטואלית והפעלה של ComfyUI עם הגדרות אופטימליות.

**מה הוא עושה**:
1. מאמת שלמות התקנה
2. מפעיל את הסביבה הוירטואלית של Python
3. משגר את ComfyUI עם דגלי `--listen` ו-`--preview-method auto`
4. פותח את דפדפן האינטרנט ל-`http://127.0.0.1:8188`

**שימוש**:
```batch
run_ui.bat
```

---

## אפשרויות הגדרה

### נתיב התקנה מותאם אישית

כברירת מחדל, ComfyUI מותקן ל-`C:\ComfyUI-Setup`. להשתמש במיקום אחר:

```powershell
.\setup_safe.ps1 -InstallPath "D:\MyComfyUI"
```

### השבתת תכונות אופציונליות

להתקנת ComfyUI ללא תמיכה בוידאו או החלפת פנים:

```powershell
.\setup_safe.ps1 -EnableVideoSupport $false -EnableFaceSwap $false
```

### מקור מודל מותאם אישית

להשתמש במאגר מודל שונה:

```powershell
.\setup_safe.ps1 -CustomModelUrl "https://your-cdn.com/inswapper_128.onnx"
```

---

## פתרון בעיות

### בעיות נפוצות

**ש: שגיאת "נדרשות הרשאות מנהל"**
- **פתרון**: לחץ בעכבר ימני על PowerShell → "הפעל כמנהל"

**ש: שגיאת "Git לא מותקן או לא ב-PATH"**
- **פתרון**: התקן Git מ-[git-scm.com](https://git-scm.com/download/win) והפעל מחדש את PowerShell

**ש: "Python 3.10+ נדרש"**
- **פתרון**: התקן Python 3.10+ מ-[python.org](https://www.python.org/downloads/). במהלך ההתקנה, סמן "הוסף Python ל-PATH"

**ש: יציאה 8188 כבר בשימוש**
- **פתרון**: סגור את היישום האחר המשתמש ביציאה 8188, או שנה את `run_ui.bat` להשתמש ביציאה אחרת

**ש: הורדת מודל נכשלת**
- **פתרון**: בדוק חיבור אינטרנט. אם HuggingFace איטי, השתמש ב-`--CustomModelUrl` עם CDN חלופי

לפתרון בעיות נוסף, ראה [TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md).

---

## ארכיטקטורה וביטחון

### בידוד

כל התלויות מותקנות בסביבה וירטואלית מבודדת של Python (`venv`). זה מבטיח:
- **אין זיהום בכל המערכת** — התקנת Python של Windows שלך נשארת ללא נגיעה
- **ניקוי קל** — פשוט מחק את תיקיית ההתקנה כדי להסיר הכל
- **בידוד גרסה** — פרויקטים שונים יכולים להשתמש בגרסאות Python שונות

### פרטיות וביצוע מקומי

- **אין תלויות בענן** — כל העיבוד מתרחש באופן מקומי ב-GPU שלך
- **אין צורך במפתחות API** — אין שירותים חיצוניים, אין העברת נתונים
- **קוד ניתן לביקורת** — כל הסקריפטים הם PowerShell/Batch רגיל עם לוגיקה ברורה
- **תמיכה ב-NVIDIA GPU** — הסקה מואצת באמצעות CUDA (אם זמין)

### טיפול בשגיאות ואימות

הסקריפטים כוללים:
- בדיקות טרום-טיסה עבור Git, Python והרשאות מנהל
- הודעות שגיאה מקיפות עם שלבי תיקון
- דיווח סטטוס בכל שלב התקנה
- הדרכה לחזרה אחורה אם מתרחשות בעיות

לפרטים טכניים, ראה [ARCHITECTURE.md](docs/ARCHITECTURE.md).

---

## דוגמאות שימוש

### זרימת עבודה בסיסית של החלפת פנים

1. הפעל את ComfyUI: `.\run_ui.bat`
2. בממשק האינטרנט:
   - טען תמונה (פנים מקור)
   - טען תמונה או וידאו יעד
   - השתמש בצומת ReActor לביצוע החלפת פנים
   - שמור את הפלט

### עיבוד וידאו עם VHS

1. טען קובץ וידאו באמצעות צומתי VHS
2. החל החלפת פנים באמצעות ReActor
3. ייצא את הוידאו המעובד

לזרימות עבודה מפורטות, ראה [docs/](docs/).

---

## תרומה

אנחנו מרחיבים תרומות! אנא ראה [CONTRIBUTING.md](CONTRIBUTING.md) להנחיות.

### תחומים לתרומה

- דיווחי באגים ותיקונים
- שיפורי תיעוד
- אופטימיזציות ביצועים
- תמיכה בדגמים נוספים
- זרימות עבודה וודוגמאות קהילתיות

---

## רישיון

פרויקט זה מורשה תחת **רישיון MIT** — ראה [LICENSE](LICENSE) לפרטים.

### רישיונות צד שלישי

- **ComfyUI**: GPL-3.0
- **ReActor**: MIT
- **VideoHelperSuite**: MIT
- **inswapper_128.onnx**: מותאם אישית (ראה מאגר מודל)

---

## יומן שינויים

ראה [CHANGELOG.md](CHANGELOG.md) להיסטוריית גרסאות ועדכונים.

### גרסה אחרונה: v1.0.0

- שחרור יציב ראשוני
- אוטומציה מלאה של PowerShell ל-Windows
- שילוב ReActor ו-VHS
- טיפול בשגיאות מקיף ותיעוד

---

## תמיכה וקהילה

- **בעיות**: [GitHub Issues](https://github.com/yourusername/ComfyUI-Local-FaceSwap-Automation/issues)
- **דיונים**: [GitHub Discussions](https://github.com/yourusername/ComfyUI-Local-FaceSwap-Automation/discussions)
- **תיעוד**: [docs/](docs/)

---

## הצהרה חוקית

כלי זה מסופק **לשימוש לגיטימי ולא מסחרי בלבד**. משתמשים אחראים על:
- ציות לחוקים מקומיים בנוגע למדיה סינתטית
- קבלת הסכמה ראויה לפני שימוש בהחלפת פנים בתמונות של אחרים
- כיבוד זכויות יוצרים וזכויות פרטיות
- אי-שימוש בכלי זה ל-deepfakes, הונאה או הטרדה

---

## הכרות

- **ComfyUI** — [comfyanonymous/ComfyUI](https://github.com/comfyanonymous/ComfyUI)
- **ReActor** — [Gourieff/comfyui-reactor-node](https://github.com/Gourieff/comfyui-reactor-node)
- **VideoHelperSuite** — [Kosinkadink/ComfyUI-VideoHelperSuite](https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite)

---

**עשוי בעם ❤️ לחובבי AI מקומיים ותומכי פרטיות.**

עדכון אחרון: ינואר 2026
