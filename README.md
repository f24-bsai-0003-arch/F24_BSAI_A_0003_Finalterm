# CampusFix — CS3633 Web Programming Finalterm Lab Assessment

This Django project implements Tasks 1–4 from the assessment.

## Run on Windows 10 / VS Code (PowerShell)

Open this folder in VS Code, then open Terminal → New Terminal.

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

If PowerShell blocks activation, run this once in the same terminal and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Open:
- Website: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

## Create assessment sample data

After creating the superuser, sign in at `/admin/`:
1. Add Categories: Network and Hardware.
2. Add normal users: `staff1` and `student1` (do not make them superusers).
3. Add three Tickets using these example values:
   - WiFi Not Working — High — Network — staff1
   - Projector Broken — Medium — Hardware — student1
   - Slow Internet — High — Network — staff1

Then test ORM queries in the shell:

```powershell
python manage.py shell
```

```python
from tickets.models import Ticket, Category
Ticket.objects.filter(priority="High")
Category.objects.get(name="Network").tickets.count()
```

The same statements are saved in `queries.txt`.

## Git Task 4

The `.gitignore` file is included. After installing Django, create `requirements.txt` using:

```powershell
pip freeze > requirements.txt
```

This supplied project folder already contains a Git repository with four clear coursework commits (one for each task). To inspect them, run:

```powershell
git log --oneline
```

For your own changes, use `git add .` and `git commit -m "Describe your change"`.

If you start from a fresh copy without the `.git` folder, initialize Git with `git init`, then stage and commit your work as you complete each task.

If Git asks for identity, configure your own name and email:

```powershell
git config user.name "Your Name"
git config user.email "you@example.com"
```

Do not include `.venv` in the final ZIP. The `.git` folder can be kept in your working project; submit the source ZIP without `.venv`.

## Important
- Replace the example project folder name with your Student ID folder name if required by your instructor.
- The included `SECRET_KEY` is for local coursework only, not production.
- Bootstrap is loaded from its CDN, so an internet connection is needed for Bootstrap styling.
# F24_BSAI_A_0003_Finalterm
