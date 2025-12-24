import pandas as pd
import pytest
from app.transform import transform_data
from app.validate import validate_data
from app.load import load_to_bigquery

# Пример валидного JSON
valid_payload = {
    "id": 1,
    "email": "user@example.com",
    "created_at": "2025-12-24"
}

# Пример невалидного JSON (email без @)
invalid_payload = {
    "id": 2,
    "email": "userexample.com",
    "created_at": "2025-12-24"
}


def test_transform_data():
    df = transform_data(valid_payload)
    # Проверяем, что DataFrame создан
    assert isinstance(df, pd.DataFrame)
    # Проверяем, что колонка id есть
    assert "id" in df.columns


def test_validate_data_success():
    df = transform_data(valid_payload)
    results = validate_data(df)
    # Проверка прошла успешно
    assert results["success"] is True


def test_validate_data_failure():
    df = transform_data(invalid_payload)
    results = validate_data(df)
    # Проверка не прошла
    assert results["success"] is False


def test_load_to_bigquery_mock():
    df = transform_data(valid_payload)
    result = load_to_bigquery(df, "demo_project.demo_dataset.crm_data")
    # Проверяем, что mock возвращает статус success
    assert result["status"] == "success"
    assert result["rows"] == len(df)