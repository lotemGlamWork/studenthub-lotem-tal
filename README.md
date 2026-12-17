# StudentHub — Course Search CLI

נקודת ההתחלה של **תרגיל 4** (הנדסת פיתוח מערכות, אריאל תשפ"ז).
זה הקוד שבו סיימנו את המעבדה: STU-201 (תיקון הקריסה) ו-STU-202 (מחיר לכל קורס).

## הרצה
```bash
uv venv
.venv\Scripts\activate        # Windows  (Linux/Mac: source .venv/bin/activate)
uv pip install -r requirements.txt
python main.py
pytest -q                      # 46 passed
```

## מבנה
| קובץ | אחריות |
|---|---|
| `data.py` | הנתונים (קורסים, מחירים, דרישות קדם) |
| `services.py` | `CourseService`: קטלוג הקורסים |
| `shopping_service.py` | `ShoppingService`: עגלת קניות (STU-203) |
| `strategies.py` | אסטרטגיות תמחור (Strategy Pattern) |
| `exporters.py` | ייצוא CSV/HTML (Template Method Pattern) |
| `student.py` | מחלקת `Student` |
| `main.py` | ממשק שורת פקודה |
| `test_*.py` | בדיקות PyTest |

## מה נשאר בספרינט
- **STU-203**: עגלת קניות (`ShoppingService`)
- **STU-204**: CI ב-GitHub Actions, תבנית PR ו-Definition of Done

הפרטים בקובץ התרגיל.


## Working Agreement & Definition of Done (DoD)
- לא עובדים ישירות על `main` — כל כרטיס ממומש בענף נפרד (`feature/<KEY>-short-name`).
- כל שינוי נכנס דרך Pull Request עם תבנית מסודרת וקישור לכרטיס ב-Jira.
- לפני מיזוג ל-`main`:
  - כל קריטריוני הקבלה מכוסים בבדיקות `pytest`.
  - ה-CI ב-GitHub Actions ירוק.
  - בוצע Code Review של בת הזוג (כולל לפחות הערה מהותית ותיקון) ואישור (`Approve`).
