from sqlalchemy import create_engine
engine = create_engine("postgresql+psycopg2://postgres:fatimaezzahra2004@localhost:5432/superstore_db")
try:
    conn = engine.connect()
    print("Connexion OK ✅")
    conn.close()
except Exception as e:
    print("Erreur de connexion:", e)

    