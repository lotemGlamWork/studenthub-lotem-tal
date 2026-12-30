# StudentHub — Course Search CLI

נקודת ההתחלה של **תרגיל 4** (הנדסת פיתוח מערכות, אריאל תשפ"ז).
זה הקוד שבו סיימנו את המעבדה: STU-201 (תיקון הקריסה) ו-STU-202 (מחיר לכל קורס).

## הרצה
```bash
uv venv
.venv\Scripts\activate        # Windows  (Linux/Mac: source .venv/bin/activate)
uv pip install -r requirements.txt
python main.py
pytest -q                      # 32 passed
```

## מבנה
| קובץ | אחריות |
|---|---|
| `data.py` | הנתונים (קורסים, מחירים, דרישות קדם) |
| `services.py` | `CourseService`: קטלוג הקורסים |
| `strategies.py` | אסטרטגיות תמחור (Strategy Pattern) |
| `exporters.py` | ייצוא CSV/HTML (Template Method Pattern) |
| `student.py` | מחלקת `Student` |
| `main.py` | ממשק שורת פקודה |
| `test_*.py` | בדיקות PyTest |

## תהליך העבודה
- **ענפים ו-PR**: כל משימה מפותחת בענף נפרד הכולל את מפתח הכרטיס ב-Jira (`feature/SCRUM-6-shopping-cart`). גם הודעות ה-Commit כוללות את מפתח הכרטיס ונכתבות בפורמט Conventional Commits. המיזוג ל-`main` מתבצע דרך Pull Request.
- **תבנית PR**: כל PR נפתח לפי `.github/pull_request_template.md` — קישור לכרטיס ב-Jira, תיאור מה בוצע, תיעוד הפרומפט והשינויים בעקבות Review, וצ'קליסט של Definition of Done.
- **CI אוטומטי**: GitHub Actions (`.github/workflows/ci.yml`) מריץ `pytest` בכל `push` ובכל `pull_request` ללא הגבלת ענפים, עם Python 3.11 והתקנת `requirements.txt`. מיזוג מתבצע רק כשה-CI ירוק.
- **Definition of Done**: הקוד עבר Review של בן/בת הזוג, הפרומפט ותהליך העבודה מתועדים ב-PR, וכל קריטריון קבלה מכוסה בבדיקה כש-`pytest` ירוק.

## מה נשאר בספרינט
- **STU-203**: עגלת קניות (`ShoppingService`)

הפרטים בקובץ התרגיל.


## Working Agreement & Definition of Done (DoD)
- לא עובדים ישירות על `main` — כל כרטיס ממומש בענף נפרד (`feature/<KEY>-short-name`).
- כל שינוי נכנס דרך Pull Request עם תבנית מסודרת וקישור לכרטיס ב-Jira.
- לפני מיזוג ל-`main`:
  - כל קריטריוני הקבלה מכוסים בבדיקות `pytest`.
  - ה-CI ב-GitHub Actions ירוק.
  - בוצע Code Review של בת הזוג (כולל לפחות הערה מהותית ותיקון) ואישור (`Approve`).
