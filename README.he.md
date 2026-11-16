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

**ComfyUI Local Face Swap Automation** היא פתרון אוטומציה מוכן לייצור, בטוח וערוך לפריסה של **סביבת ComfyUI מקומית מבודדת (Sandboxed)** ב-Windows עם יכולות מובנות של החלפת פנים (ReActor) ועיבוד וידאו (VHS).

### 🚀 תכונות עיקריות

| תכונה | תיאור |
| :--- | :--- |
| **🔒 ביצוע מקומי** | כל העיבוד מתרחש במחשב שלך — ללא תלות בענן וללא עלויות API. |
| **🛡️ סביבה מבודדת** | סביבת Python וירטואלית (venv) המונעת "זיהום" של מערכת ההפעלה. |
| **⚡ התקנה בקליק** | סקריפט PowerShell שמטפל בכל התנאים המקדימים וההגדרות באופן אוטומטי. |
| **🎭 מוכן להחלפת פנים** | צומת ReActor מוגדר מראש עם הורדה אוטומטית של המודלים הנדרשים. |
| **🎬 תמיכה בוידאו** | שילוב מלא של VideoHelperSuite (VHS) לזרימות עבודה מתקדמות בוידאו. |
| **🚀 מותאם ל-NVIDIA** | ניצול מלא של CUDA להסקה מואצת (סדרות RTX/GTX). |

---

## 🛡️ למה סביבה מבודדת (Sandboxed)?

הפרויקט נבנה בגישת **Security-First** תוך שימוש בסביבת פייתון מבודדת.

> ### 💡 מה זה אומר "Sandboxed"?
> זה אומר שכל ההתקנה **כלואה בתוך התיקייה שלה**. היא לא נוגעת בהגדרות הפייתון הכלליות של המחשב, לא מתקינה קבצי מערכת, וניתן להסיר אותה לחלוטין פשוט על ידי מחיקת התיקייה.

| יתרון | למה זה חשוב? |
| :--- | :--- |
| **מערכת נקייה** | התקנת ה-Python הראשית של Windows נשארת ללא שינוי. |
| **אפס התנגשויות** | מונע בעיות עם כלי AI אחרים או פרויקטים אחרים שיש לך על המחשב. |
| **ניקוי קל ומהיר** | רוצה להסיר? פשוט מחק את התיקייה. אין "שאריות" במערכת. |
| **יציבות מקסימלית** | שימוש בגרסאות ספריות קבועות שמבטיחות שהכלי יעבוד בכל פעם מחדש. |

---

## 🎬 עיבוד וידאו מתקדם

המערכת מגיעה עם אינטגרציה מובנית של **VideoHelperSuite (VHS)**, המאפשרת לבצע החלפת פנים באיכות גבוהה על קבצי וידאו שלמים.

*   **עיבוד פריים-אחרי-פריים**: החלפת פנים חלקה על פני אלפי פריימים.
*   **שימור אודיו**: שמירה על פס הקול המקורי של סרטון המקור.
*   **ביצועים גבוהים**: אופטימיזציה לכרטיסי מסך NVIDIA לעיבוד וידאו יעיל.

---

## ⚖️ שימוש אחראי

הפרויקט מיועד לשימוש מקומי, יצירתי ומחקרי, המבוסס על הסכמה. יש לעבד רק תמונות ווידאו של עצמך או של אנשים שנתנו הסכמה מפורשת. אין להשתמש בו כדי להתחזות, להטעות, להטריד או ליצור תוכן מיני או מכפיש. יש לסמן בבירור מדיה סינתטית כשמפיצים אותה, ולפעול לפי החוק וכללי הפלטפורמות. הכותב אינו אחראי לשימוש לרעה.

## ⚡ התחלה מהירה

### 📋 דרישות מקדימות

*   **Git** (v2.0+) — [הורדה](https://git-scm.com/download/win)
*   **Python 3.10+** — [הורדה](https://www.python.org/downloads/)
*   **NVIDIA GPU** (מומלץ) — לעיבוד מואץ.

### 🛠️ התקנה

1.  **שיבוט המאגר**:
    ```powershell
    git clone https://github.com/Avielzi/ComfyUI-Local-FaceSwap-Automation.git
    cd ComfyUI-Local-FaceSwap-Automation
    ```

2.  **הפעל את סקריפט ההגדרה** (כמנהל):
    ```powershell
    # קליק ימני על PowerShell ← הפעל כמנהל
    .\setup_safe.ps1
    ```

3.  **הפעל את ComfyUI**:
    ```powershell
    .\run_ui.bat
    ```

---

## 📂 זרימות עבודה ודוגמאות

ניתן למצוא זרימות עבודה מוגדרות מראש בתיקיית `workflows/`:

*   🖼️ **[החלפת פנים בסיסית](workflows/basic_faceswap.json)**: זרימת עבודה פשוטה של תמונה לתמונה.
*   🎞️ **[החלפת פנים בוידאו](workflows/video_faceswap.json)**: זרימת עבודה מתקדמת לעיבוד וידאו.

---

**נבנה על ידי Aviel.AI ❤️ לחובבי AI מקומיים ותומכי פרטיות.**

עדכון אחרון: ינואר 2026
