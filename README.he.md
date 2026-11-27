# 🎭 ComfyUI אוטומציה מקומית להחלפת פנים

**עברית | [English](README.md)**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/downloads/)
[![Platform: Windows](https://img.shields.io/badge/Platform-Windows-0078D4?logo=windows)](https://www.microsoft.com/windows)
[![GPU: NVIDIA](https://img.shields.io/badge/GPU-NVIDIA-76B900?logo=nvidia)](https://www.nvidia.com)
[![Status: Stable](https://img.shields.io/badge/Status-Stable-brightgreen)](https://github.com/Avielzi/ComfyUI-Local-FaceSwap-Automation/releases)
[![Version: 1.0.0](https://img.shields.io/badge/Version-1.0.0-blue)](https://github.com/Avielzi/ComfyUI-Local-FaceSwap-Automation/releases/tag/v1.0.0)
[![Local Execution](https://img.shields.io/badge/Execution-Local%20%28Privacy%20First%29-green)](https://github.com/Avielzi/ComfyUI-Local-FaceSwap-Automation)

---

## 🌟 סקירה כללית

**ComfyUI Local Face Swap Automation** היא פתרון אוטומציה בטוח, פרטי וערוך לפריסה של **סביבת ComfyUI מקומית מבודדת (Sandboxed)** ב-Windows עם יכולות מובנות של החלפת פנים (ReActor) ועיבוד וידאו (VHS).

### 🚀 תכונות עיקריות

| תכונה | תיאור |
| :--- | :--- |
| **🔒 ביצוע מקומי** | כל העיבוד מתרחש במחשב שלך, ללא תלות בענן וללא עלויות API. |
| **🛡️ סביבה מבודדת** | סביבת Python וירטואלית (venv) המונעת פגיעה בהגדרות מערכת ההפעלה. |
| **⚡ התקנה בקליק** | סקריפט PowerShell שמטפל בכל התנאים המקדימים וההגדרות באופן אוטומטי. |
| **🎭 מוכן להחלפת פנים** | צומת ReActor מוגדר מראש עם ניהול אוטומטי של המודלים הנדרשים. |
| **🎬 תמיכה בוידאו** | שילוב מלא של VideoHelperSuite (VHS) לזרימות עבודה מתקדמות בוידאו. |
| **🚀 מותאם ל-NVIDIA** | ניצול מלא של CUDA להסקה מואצת (סדרות RTX/GTX). |

---

## 🛡️ למה סביבה מבודדת (Sandboxed)?

הפרויקט נבנה בגישת **Security-First** תוך שימוש בסביבת Python מבודדת. כברירת מחדל השרת מאזין מקומית בלבד בכתובת `127.0.0.1:8188` כך שאף מכשיר ברשת אינו ניגש אליו ללא אישור מפורש.

> ### 💡 מה זה אומר "Sandboxed"?
> כל ההתקנה **כלואה בתוך התיקייה שלה**. היא לא נוגעת בהגדרות ה-Python הכלליות של המחשב, לא מתקינה קבצי מערכת, וניתן להסיר אותה לחלוטין על ידי מחיקת התיקייה.

| יתרון | למה זה חשוב? |
| :--- | :--- |
| **מערכת נקייה** | התקנת ה-Python הראשית של Windows נשארת ללא שינוי. |
| **אפס התנגשויות** | מונע בעיות עם כלי AI אחרים או פרויקטים אחרים שיש לך על המחשב. |
| **ניקוי קל ומהיר** | רוצה להסיר? פשוט מחק את התיקייה. אין שאריות במערכת. |
| **יציבות מקסימלית** | שימוש בספריות מבודדות המבטיחות שהכלי יעבוד בצורה עקבית. |

---

## 🎬 עיבוד וידאו מתקדם

המערכת מגיעה עם אינטגרציה מובנית של **VideoHelperSuite (VHS)**, המאפשרת לבצע החלפת פנים באיכות גבוהה על קבצי וידאו שלמים:

*   **עיבוד פריים-אחרי-פריים**: החלפת פנים חלקה על פני אלפי פריימים.
*   **שימור אודיו**: שמירה על פס הקול המקורי של סרטון המקור.
*   **ביצועים גבוהים**: אופטימיזציה לכרטיסי מסך NVIDIA לעיבוד וידאו יעיל.

---

## ⚡ התחלה מהירה

### 📋 דרישות מקדימות

*   **מערכת הפעלה**: Windows 10/11
*   **חומרה**: כרטיס מסך NVIDIA (מומלץ לביצועים מיטביים)
*   **כלים**: Git ו-Python 3.10+ ([Git](https://git-scm.com/download/win) | [Python](https://www.python.org/downloads/))

### 🛠️ התקנה והפעלה

```powershell
# 1. שכפול המאגר
git clone https://github.com/Avielzi/ComfyUI-Local-FaceSwap-Automation.git
cd ComfyUI-Local-FaceSwap-Automation

# 2. הפעלת ההתקנה המאובטחת (מומלץ כמנהל; מאזין מקומית ב-127.0.0.1:8188 כברירת מחדל; הוסף -BindLan רק אם ברצונך בגישה מהרשת המקומית)
.\scripts\setup_safe.ps1

# 3. הפעלת ComfyUI (פרמטרים אופציונליים: [InstallPath] [--lan], ברירת מחדל 127.0.0.1:8188)
.\scripts\run_ui.bat
```

---

## 📂 זרימות עבודה ודוגמאות

ניתן למצוא זרימות עבודה מוגדרות מראש בתיקיית `workflows/`:

*   🖼️ **[החלפת פנים בסיסית](workflows/basic_faceswap.json)**: זרימת עבודה פשוטה של תמונה לתמונה.
*   🎞️ **[החלפת פנים בוידאו](workflows/video_faceswap.json)**: זרימת עבודה מתקדמת לעיבוד וידאו.

## 🎨 מציג זרימות עבודה אינטראקטיבי

חקור, בדוק וערוך את זרימות העבודה של ComfyUI באמצעות המציג האינטראקטיבי המובנה:

*   **זום וגרירה**: ניווט נוח בגרפים מורכבים של צמתים.
*   **עריכה בזמן אמת**: התאמת הגדרות JSON בזמן אמת.
*   **זרימה חזותית**: חיבורי נתונים מקודדים בצבע להבנה מהירה.

👉 **[פתיחת המציג האינטראקטיבי](https://avielzi.github.io/ComfyUI-Local-FaceSwap-Automation/)**

---

## 🔗 קישורים ומשאבים

*   📚 [תיעוד ComfyUI](https://github.com/comfyanonymous/ComfyUI)
*   🎭 [ReActor Face Swap](https://github.com/Gourieff/comfyui-reactor-node)
*   🎬 [VideoHelperSuite](https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite)
*   🎨 [Workflow Visualizer](https://avielzi.github.io/ComfyUI-Local-FaceSwap-Automation/)

---

## ⚖️ שימוש אחראי

הפרויקט מיועד לשימוש מקומי, יצירתי ומחקרי, המבוסס על הסכמה. יש לעבד רק תמונות ווידאו של עצמך או של אנשים שנתנו הסכמה מפורשת. אין להשתמש בו כדי להתחזות, להטעות, להטריד או ליצור תוכן מיני או מכפיש. יש לסמן בבירור מדיה סינתטית כשמפיצים אותה, ולפעול לפי החוק וכללי הפלטפורמות. הכותב אינו אחראי לשימוש לרעה.

---

**נבנה על ידי Aviel.AI ❤️ לחובבי AI מקומיים ותומכי פרטיות.**
