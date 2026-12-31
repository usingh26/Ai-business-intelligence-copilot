from dataclasses import dataclass
from typing import ClassVar

# column model 
@dataclass
class Column:
    name: str
    data_type: str
    description: str
    nullable: bool = True
    is_primary_key: bool = False
    
    def __post_init__(self):
        if not self.name.strip():
            raise ValueError("Column name cannot be empty")

        if not self.data_type.strip():
            raise ValueError("Column data type cannot be empty")

        if not self.description.strip():
            raise ValueError("Column description cannot be empty")

        if self.is_primary_key and self.nullable:
            raise ValueError("Primary key column cannot be nullable")




# Table model 
@dataclass
class Table:
    name: str
    schema: str
    description: str
    grain: str
    columns: list[Column]

    def __post_init__(self):
        if not self.name.strip():
            raise ValueError("Table name cannot be empty")

        if not self.schema.strip():
            raise ValueError("Table schema cannot be empty")

        if not self.description.strip():
            raise ValueError("Table description cannot be empty")

        if not self.grain.strip():
            raise ValueError("Table grain cannot be empty")

        if not self.columns:
            raise ValueError("Table must contain at least one column")

        column_names = [column.name for column in self.columns]

        if len(column_names) != len(set(column_names)):
            raise ValueError("Table cannot contain duplicate column names")


# describe how warehouse tables are connected 

@dataclass
class Join:
    left_table: str
    right_table: str
    left_column: str
    right_column: str
    join_type: str
    description: str

    VALID_JOIN_TYPES: ClassVar[frozenset[str]] = frozenset({  
        "one_to_one",
        "one_to_many",
        "many_to_one",
    })

    def __post_init__(self):
        if not self.left_table.strip():
            raise ValueError("Left table cannot be empty")

        if not self.right_table.strip():
            raise ValueError("Right table cannot be empty")

        if self.left_table == self.right_table:
            raise ValueError("Cannot join a table with itself")

        if not self.left_column.strip():
            raise ValueError("Left column cannot be empty")

        if not self.right_column.strip():
            raise ValueError("Right column cannot be empty")

        if self.join_type not in self.VALID_JOIN_TYPES:
            raise ValueError("Invalid join type")

        if not self.description.strip():
            raise ValueError("Join description cannot be empty")


# Metric model 
@dataclass
class Metric:
    name: str
    description: str
    formula: str
    data_type: str
    format: str

    def __post_init__(self):
        if not self.name.strip():
            raise ValueError("Metric name cannot be empty")

        if not self.description.strip():
            raise ValueError("Metric description cannot be empty")

        if not self.formula.strip():
            raise ValueError("Metric formula cannot be empty")

        if not self.data_type.strip():
            raise ValueError("Metric data type cannot be empty")

        if not self.format.strip():
            raise ValueError("Metric format cannot be empty")


# AccessRule model 
@dataclass
class AccessRule:
    role: str
    resource: str
    permission: str
    description: str

    VALID_PERMISSIONS: ClassVar[tuple[str, ...]] = ("read", "deny")

    def __post_init__(self):
        if not self.role.strip():
            raise ValueError("Access rule role cannot be empty")

        if not self.resource.strip():
            raise ValueError("Access rule resource cannot be empty")

        if self.permission not in self.VALID_PERMISSIONS:
            raise ValueError("Invalid access permission")

        if not self.description.strip():
            raise ValueError("Access rule description cannot be empty")


# QueryResult model 
@dataclass
class QueryResult:
    columns: list[str]
    rows: list[tuple]
    row_count: int

    def __post_init__(self):
        if not self.columns:
            raise ValueError("Query result must contain columns")

        if len(self.columns) != len(set(self.columns)):
            raise ValueError("Query result cannot contain duplicate columns")

        if self.row_count < 0:
            raise ValueError("Row count cannot be negative")

        if self.row_count != len(self.rows):
            raise ValueError("Row count must match the number of rows")

        for row in self.rows:
            if len(row) != len(self.columns):
                raise ValueError("Each row must match the number of columns")