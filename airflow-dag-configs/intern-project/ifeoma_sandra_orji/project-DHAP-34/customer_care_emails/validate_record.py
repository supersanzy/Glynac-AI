from read_csv import read_csv
from config_loader import load_config

config = load_config("/home/supersanzy/Glynac-AI/airflow-dag-configs/intern-project/ifeoma_sandra_orji/project-DHAP-34/customer_care_emails/schema.yaml")
df = read_csv("customer_care_emails.csv")


def validate_df(df, config):
    """Validating the DataFrame columns and datatype against the schema defined in the config file."""   
    errors = []

    for rule in config["columns"]:
        column = rule["name"]
        expected_type = rule["data_type"]
        nullable = rule["nullable"]

        """Checks if the column exists in the DataFrame"""
        if column not in df.columns:
            errors.append(f"Missing columns: {column}")
            continue

        """Checks if the column's datatype matches the expected datatype"""
        actual_type = str(df[column].dtype)
        if actual_type != expected_type:
            errors.append(f"{column}: expected {expected_type}")

        if nullable and df[column].isna().any():
            errors.append(f"{column}: contains null values")

    """Checks for unexpected columns in the DataFrame"""
    expected_cols = [rule["name"] for rule in config["columns"]]
    for col in df.columns:
        if col not in expected_cols:
            errors.append(f"Unexpected column: {col}")

    print(f"Errors encountered: {errors}")
        

validate_df(df, config=config)
