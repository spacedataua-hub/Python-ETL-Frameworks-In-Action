import pandas as pd

def load_to_bigquery(df: pd.DataFrame, table_id: str):
    # Демонстрационная загрузка: никаких реальных ключей и токенов
    print(f"[DEMO] Загружаем {len(df)} строк в таблицу {table_id}")
    return {"status": "success", "rows": len(df)}