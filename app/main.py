from fastapi import FastAPI, Request
from app.transform import transform_data
from app.validate import validate_data
from app.load import load_to_bigquery

app = FastAPI()

@app.post("/crm-data")
async def receive_data(request: Request):
    # 1. Приём данных
    payload = await request.json()

    # 2. Трансформация
    df = transform_data(payload)

    # 3. Валидация
    validation_results = validate_data(df)

    if not validation_results["success"]:
        # Если данные не прошли проверку — возвращаем отчёт
        return {
            "status": "error",
            "details": validation_results
        }

    # 4. Загрузка (mock BigQuery)
    result = load_to_bigquery(df, "demo_project.demo_dataset.crm_data")
    return result