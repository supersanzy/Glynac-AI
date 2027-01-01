from read_csv import read_csv
from config_loader import load_config

config = load_config("/home/supersanzy/Glynac-AI/airflow-dag-configs/intern-project/ifeoma_sandra_orji/project-DHAP-34/customer_care_emails/schema.yaml")
# columns = config.get("columns", [])
# # print(columns)
# for col in columns:
#     if col["name"] == 
#     print(column_name)
# # if columns:
#     col_names = list(columns[0].keys())
# print(col_names)

def validate_and_transform_df():
    df = read_csv("customer_care_emails.csv")
    columns = config.get("columns", [])
    cols = df.columns.tolist()

    for column in columns:
        column_name = column.get("name")
        if column_name not in cols:
            print(f"Column '{column_name}' does not exist in the Dataframe.")
        else:
            print(f"Column '{column_name}' exists in the Dataframe.")



        # if column_name not in cols:
        #             print(f"Column '{column_name}' exists in the Dataframe.")
        #         else:
        #             print(f"Column '{column_name}' does not exist in the Dataframe.")
    # print(columns.get("name"))
    # print(cols)
        # for col in cols:
        #     print(col)
        # for cols in columns:
        #     print(cols, col)
            # if col["name"] == col:
            #     print("Match successful")
            
    # print(cols)
    # print(df.head(5))






transform_df()
