import pandas as pd

def transform_data(payload: dict) -> pd.DataFrame:
    # Преобразуем JSON в DataFrame
    df = pd.json_normalize(payload)

    # Приводим названия колонок к нижнему регистру и snake_case
    df.columns = [c.lower().replace(" ", "_") for c in df.columns]

    # Удаляем строки с пустыми ID (пример очистки)
    if "id" in df.columns:
        df = df[df["id"].notna()]

    return df