import yaml

def load_config(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = yaml.safe_load(file)

            if content is None:
                raise ValueError(f"YAML configuration file is empty: {file_path}")
            
            if not isinstance(content, dict):
                raise ValueError(f"Expected a YAML dictionary: {file_path}")
            
            return content
    
    except yaml.YAMLError as e:
        raise ValueError(f"Invalid YAML configuration: {file_path}") from e
    
    except FileNotFoundError as e:
        raise ValueError(f"File not found: {file_path}") from e

# print(load_config("/home/supersanzy/Glynac-AI/airflow-dag-configs/intern-project/ifeoma_sandra_orji/project-DHAP-34/customer_care_emails/schema.yaml"))