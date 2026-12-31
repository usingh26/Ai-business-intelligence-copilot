from dataclasses import dataclass
from pathlib import Path

import yaml

from catalog.models import (
    AccessRule,
    Column,
    Join,
    Metric,
    Table,
)

CONFIG_DIR = Path(__file__).parent / "config"


def load_yaml_file(filename: str, section: str) -> list[dict]:
    """Load and validate a YAML configuration file."""
    file_path = CONFIG_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(f"Configuration file not found: {filename}")

    with file_path.open(encoding="utf-8") as file:
        data = yaml.safe_load(file)

    if not isinstance(data, dict):
        raise TypeError(f"Invalid YAML structure in {filename}: expected a mapping")

    if section not in data:
        raise ValueError(f"Missing required section '{section}' in {filename}")

    if not isinstance(data[section], list):
        raise TypeError(f"Section '{section}' in {filename} must be a list")

    for item in data[section]:
        if not isinstance(item, dict):
            raise TypeError(
                f"Each entry in section '{section}' in {filename} must be a mapping"
            )

    return data[section]


def load_tables() -> list[Table]:
    """Load table and column definitions from YAML."""
    data = load_yaml_file("tables.yaml", "tables")

    tables = []

    for table_data in data:
        columns = [Column(**column_data) for column_data in table_data["columns"]]

        table_data = {
            **table_data,
            "columns": columns,
        }

        tables.append(Table(**table_data))

    return tables


def load_joins() -> list[Join]:
    """Load join definitions from YAML."""
    data = load_yaml_file("joins.yaml", "joins")
    return [Join(**join_data) for join_data in data]


def load_metrics() -> list[Metric]:
    """Load business metric definitions from YAML."""
    data = load_yaml_file("metrics.yaml", "metrics")
    return [Metric(**metric_data) for metric_data in data]


def load_access_rules() -> list[AccessRule]:
    """Load access rules from YAML."""
    data = load_yaml_file("access_rules.yaml", "access_rules")
    return [AccessRule(**rule_data) for rule_data in data]


@dataclass
class Catalog:
    tables: list[Table]
    joins: list[Join]
    metrics: list[Metric]
    access_rules: list[AccessRule]


def load_catalog() -> Catalog:
    """Load and validate all catalog configurations."""
    catalog = Catalog(
        tables=load_tables(),
        joins=load_joins(),
        metrics=load_metrics(),
        access_rules=load_access_rules(),
    )

    validate_catalog(catalog)

    return catalog


def validate_catalog(catalog: Catalog) -> None:
    """Validate references between catalog definitions."""
    table_names = [f"{table.schema}.{table.name}" for table in catalog.tables]

    if len(table_names) != len(set(table_names)):
        raise ValueError("Catalog cannot contain duplicate table definitions")

    metric_names = [metric.name for metric in catalog.metrics]

    if len(metric_names) != len(set(metric_names)):
        raise ValueError("Catalog cannot contain duplicate metric definitions")

    # Create a lookup of tables and their columns.
    table_columns = {
        f"{table.schema}.{table.name}": {column.name for column in table.columns}
        for table in catalog.tables
    }

    # Validate join table and column references.
    for join in catalog.joins:
        if join.left_table not in table_columns:
            raise ValueError(f"Unknown table in join: {join.left_table}")

        if join.right_table not in table_columns:
            raise ValueError(f"Unknown table in join: {join.right_table}")

        if join.left_column not in table_columns[join.left_table]:
            raise ValueError(f"Unknown column in {join.left_table}: {join.left_column}")

        if join.right_column not in table_columns[join.right_table]:
            raise ValueError(
                f"Unknown column in {join.right_table}: {join.right_column}"
            )
