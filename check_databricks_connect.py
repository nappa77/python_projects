import os

from databricks.connect import DatabricksSession


def main() -> None:
    profile = os.getenv("DATABRICKS_CONFIG_PROFILE", "DEFAULT")
    cluster_id = os.getenv("DATABRICKS_CLUSTER_ID")

    if not cluster_id:
        raise RuntimeError(
            "DATABRICKS_CLUSTER_ID is not set. Configure it in the terminal or VS Code settings."
        )

    spark = DatabricksSession.builder.getOrCreate()
    row = spark.sql(
        """
        SELECT
          current_user() AS current_user,
          current_catalog() AS current_catalog,
          current_schema() AS current_schema
        """
    ).first()

    print("Databricks Connect verification succeeded")
    print(f"profile={profile}")
    print(f"cluster_id={cluster_id}")
    print(f"current_user={row['current_user']}")
    print(f"current_catalog={row['current_catalog']}")
    print(f"current_schema={row['current_schema']}")


if __name__ == "__main__":
    main()