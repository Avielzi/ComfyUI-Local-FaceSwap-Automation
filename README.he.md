# ComfyUI אוטומציה מקומית להחלפת פנים

**עברית | [English](README.md)**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/downloads/)
[![Platform: Windows](https://img.shields.io/badge/Platform-Windows-0078D4?logo=windows)](https://www.microsoft.com/windows)
[![GPU: NVIDIA](https://img.shields.io/badge/GPU-NVIDIA-76B900?logo=nvidia)](https://www.nvidia.com)
[![Status: Stable](https://img.shields.io/badge/Status-Stable-brightgreen)](https://github.com/Avielzi/ComfyUI-Local-FaceSwap-Automation/releases)
[![Version: 1.0.0](https://img.shields.io/badge/Version-1.0.0-blue)](https://github.com/Avielzi/ComfyUI-Local-FaceSwap-Automation/releases/tag/v1.0.0)
[![Local Execution](https://img.shields.io/badge/Execution-Local%20%28Privacy%20First%29-green)](https://github.com/Avielzi/ComfyUI-Local-FaceSwap-Automation)

---

## סקירה כללית

**ComfyUI Local Face Swap Automation** היא פתרון אוטומציה מוכן לייצור, בטוח וערוך לפריסה של **סביבת ComfyUI מקומית מבודדת** ב-Windows עם יכולות מובנות של החלפת פנים (ReActor) ועיבוד וידאו (VHS).

### תכונות עיקריות

- **🔒 ביצוע מקומי ללא עלויות**: כל העיבוד מתרחש במכונה שלך — ללא תלות בענן, ללא עלויות API.
- **🛡️ סביבה מבודדת**: סביבת Python וירטואלית מבודדת (venv) מונעת זיהום בכל המערכת.
- **⚡ הגדרה בלחיצה אחת**: סקריפט אוטומציה של PowerShell מטפל בכל התנאים המקדימים, התלויות וההגדרות.
- **🎭 מוכן להחלפת פנים**: צומת ReActor מוגדר מראש עם הורדה אוטומטית של מודל `inswapper_128.onnx`.
- **🎬 תמיכה בוידאו**: ComfyUI-VideoHelperSuite (VHS) לזרימות עיבוד וידאו מתקדמות.
- **🔍 שקוף וניתן לביקורת**: כל הסקריפטים נקיים, מתועדים היטב ומעוצבים למנהלי מערכות.
- **📋 טיפול בשגיאות בדרגת ייצור**: אימות מקיף, דיווס סטטוס והדרכה בפתרון בעיות.
- **🚀 מותאם ל-NVIDIA GPU**: מנצל CUDA להסקה מואצת (סדרות RTX/GTX).

---

## הדגמת וידאו

צפה בסרטון הקצר הזה להדרכה מלאה על תהליך ההתקנה והדגמה של זרימת העבודה הבסיסית להחלפת פנים ב-ComfyUI.

> **הערה**: אנא החלף את קישור מציין המקום למטה בקישור הווידאו והתמונה הממוזערת שלך.

[![Video Thumbnail Placeholder](https://img.youtube.com/vi/YOUR_VIDEO_ID/0.jpg)](YOUR_VIDEO_LINK)

---

## למה סביבה מבודדת (Sandboxed)?

פרויקט זה משתמש בסביבה מבודדת (סביבה וירטואלית של Python - `venv`) כדי להבטיח הגדרה נקייה, יציבה ובטוחה:

- **אין זיהום מערכת**: כל התלויות (כולל ספריות AI גדולות) מותקנות רק בתוך תיקיית הפרויקט, ומשאירות את התקנת ה-Python הראשית של Windows שלך ללא נגיעה.
- **ניקוי קל**: כדי להסיר את ההתקנה, פשוט מחק את תיקיית הפרויקט. אין רשומות רישום או קבצי מערכת המושפעים.
- **בידוד גרסאות**: מונע התנגשויות עם פרויקטים אחרים של Python במחשב שלך.

---

## התחלה מהירה

### דרישות מקדימות

לפני הפעלת סקריפט ההגדרה, ודא שלמכונת Windows שלך יש:

- **Git** (v2.0+) — [הורדה](https://git-scm.com/download/win)
- **Python 3.10+** — [הורדה](https://www.python.org/downloads/)
- **הרשאות מנהל** — נדרש להגדרת סביבה וירטואלית.
- **NVIDIA GPU** (אופציונלי אך מומלץ) — לעיבוד מואץ של החלפת פנים.

### התקנה

1. **שיבוט המאגר**:
   ```powershell
   git clone https://github.com/Avielzi/ComfyUI-Local-FaceSwap-Automation.git
   cd ComfyUI-Local-FaceSwap-Automation
   ```

2. **הפעל את סקריפט ההגדרה** (כמנהל):
   ```powershell
   # לחץ בעכבר ימני על PowerShell → הפעל כמנהל
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   .\setup_safe.ps1
   ```

3. **חכה להתקנה** (~10-15 דקות בהתאם למהירות האינטרנט):
   - Git משיבוט מאגרי ComfyUI, ReActor ו-VHS.
   - יוצר סביבה וירטואלית מבודדת של Python.
   - מתקין את כל התלויות.
   - מוריד את מודל החלפת הפנים `inswapper_128.onnx`.

4. **הפעל את ComfyUI**:
   ```powershell
   .\run_ui.bat
   ```
   - הדפדפן נפתח באופן אוטומטי ל-`http://127.0.0.1:8188`.

---

## זרימות עבודה ודוגמאות

כללנו זרימות עבודה מוגדרות מראש כדי לעזור לך להתחיל במהירות. ניתן למצוא אותן בתיקיית `workflows/`:

- **[החלפת פנים בסיסית](workflows/basic_faceswap.json)**: זרימת עבודה פשוטה של תמונה לתמונה.
- **[החלפת פנים בוידאו](workflows/video_faceswap.json)**: זרימת עבודה מתקדמת להחלפת פנים בקבצי וידאו באמצעות VHS.

### איך להשתמש:
1. פתח את ComfyUI.
2. גרור ושחרר את קובץ ה-JSON מתיקיית `workflows/` לתוך ממשק ה-ComfyUI.
3. העלה את פני המקור ותמונת/וידאו היעד.
4. לחץ על **Queue Prompt**.

---

## מבנה קבצים

```
ComfyUI-Local-FaceSwap-Automation/
├── setup_safe.ps1              # סקריפט התקנה ראשי (PowerShell)
├── run_ui.bat                  # סקריפט משגר ממשק (Batch)
├── README.md                   # תיעוד באנגלית
├── README.he.md                # תיעוד בעברית
├── LICENSE                     # רישיון MIT
├── workflows/                  # זרימות עבודה מוגדרות מראש
│   ├── basic_faceswap.json     # זרימת עבודה תמונה לתמונה
│   └── video_faceswap.json     # זרימת עבודה לעיבוד וידאו
└── scripts/
    ├── setup_safe.ps1          # סקריפט מקור
    └── run_ui.bat              # סקריפט מקור
```

---

## פתרון בעיות

### בעיות נפוצות

**ש: שגיאת "נדרשות הרשאות מנהל"**
- **פתרון**: לחץ בעכבר ימני על PowerShell → "הפעל כמנהל".

**ש: שגיאת "Git לא מותקן או לא ב-PATH"**
- **פתרון**: התקן Git מ-[git-scm.com](https://git-scm.com/download/win) והפעל מחדש את PowerShell.

**ש: "Python 3.10+ נדרש"**
- **פתרון**: התקן Python 3.10+ מ-[python.org](https://www.python.org/downloads/). במהלך ההתקנה, סמן "הוסף Python ל-PATH".

---

## רישיון

פרויקט זה מורשה תחת **רישיון MIT** — ראה [LICENSE](LICENSE) לפרטים.

---

**נבנה על ידי Aviel.AI ❤️ לחובבי AI מקומיים ותומכי פרטיות.**

עדכון אחרון: ינואר 2026
