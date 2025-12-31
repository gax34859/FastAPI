Komendy:
//instalacja bibliotek
pip install fastapi uvicorn sqlalchemy pymysql

//aktywacja venv
cd .venv
cd scripts
.\activate

//uruchomienie serwera
uvicorn main:app --reload


http://127.0.0.1:8000/docs
