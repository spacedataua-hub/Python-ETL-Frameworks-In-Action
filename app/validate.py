import pandas as pd
import great_expectations as ge

def validate_data(df: pd.DataFrame):
    ge_df = ge.from_pandas(df)

    # Проверка: ID не пустой
    ge_df.expect_column_values_to_not_be_null("id")

    # Проверка: Email соответствует формату
    ge_df.expect_column_values_to_match_regex("email", r".+@.+\..+")

    # Проверка: created_at соответствует формату YYYY-MM-DD
    ge_df.expect_column_values_to_match_regex("created_at", r"\d{4}-\d{2}-\d{2}")

    # Выполняем валидацию
    results = ge_df.validate()
    return results