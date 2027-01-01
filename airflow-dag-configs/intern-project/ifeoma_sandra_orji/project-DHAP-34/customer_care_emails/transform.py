from read_csv import read_csv
from config_loader import load_config

config = load_config("/home/supersanzy/Glynac-AI/airflow-dag-configs/intern-project/ifeoma_sandra_orji/project-DHAP-34/customer_care_emails/schema.yaml")

def validate_and_transform_df():
    """Validating the DataFrame against the schema defined in the config file."""
    df = read_csv("customer_care_emails.csv")
    columns = config.get("columns", [])
    cols = df.columns.tolist()

    for column in columns:
        column_name = column.get("name")
        if column_name not in cols:
            print(f"Column '{column_name}' does not exist in the Dataframe.")
        else:
            print(f"Column '{column_name}' exists in the Dataframe.")






# validate_and_transform_df()
