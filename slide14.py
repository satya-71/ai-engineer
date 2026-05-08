python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install requests pandas
pip freeze > requirements.txt
pip install -r requirements.txt