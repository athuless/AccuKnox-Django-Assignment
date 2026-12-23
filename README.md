# AccuKnox Django Trainee Assignment

This project uses Django's `post_save` signal to create a profile whenever a new user is saved. It also includes a Python `Rectangle` class that you can loop over.

## Setup

Open PowerShell in the folder containing `manage.py` and run these commands.

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
```

## Django signals

Run the four tests in `core/tests.py` with this command.

```powershell
python manage.py test core
```

1. **Execution time** — The receiver in `core/signals.py` pauses for three seconds. The call to `User.objects.create()` waits for it to finish.
2. **Thread ID** — The caller and the receiver both use `threading.get_ident()`. Their IDs match, showing that this synchronous receiver runs in the caller's thread.
3. **Database transactions** — Inside `transaction.atomic()`, an error rolls back both the user and the profile. With default autocommit, both records remain because the error occurs after both inserts have committed.

## Rectangle

Run the example with this command.

```powershell
python core/rectangle.py
```

The `__iter__` method uses `yield` to give the loop one dictionary at a time. For `Rectangle(10, 5)`, it prints length first, then width.

```text
{'length': 10}
{'width': 5}
```
