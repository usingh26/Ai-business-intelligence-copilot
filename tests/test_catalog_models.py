import pytest

from catalog.models import Column, Table, Join, Metric, AccessRule, QueryResult


# test column model 
def test_create_valid_column():
    column = Column(
        name="order_id",
        data_type="integer",
        description="Unique order identifier",
        nullable=False,
        is_primary_key=True,
    )

    assert column.name == "order_id"
    assert column.data_type == "integer"
    assert column.nullable is False
    assert column.is_primary_key is True


def test_column_name_cannot_be_empty():
    with pytest.raises(ValueError, match="Column name"):
        Column(
            name=" ",
            data_type="integer",
            description="Unique order identifier",
        )


def test_column_data_type_cannot_be_empty():
    with pytest.raises(ValueError, match="data type"):
        Column(
            name="order_id",
            data_type=" ",
            description="Unique order identifier",
        )


def test_primary_key_cannot_be_nullable():
    with pytest.raises(ValueError, match="Primary key"):
        Column(
            name="order_id",
            data_type="integer",
            description="Unique order identifier",
            nullable=True,
            is_primary_key=True,
        )


# test table model 
def test_create_valid_table():
    columns = [
        Column(
            name="order_id",
            data_type="integer",
            description="Unique order identifier",
            nullable=False,
            is_primary_key=True,
        ),
        Column(
            name="customer_id",
            data_type="integer",
            description="Customer identifier",
            nullable=False,
        ),
    ]

    table = Table(
        name="orders",
        schema="sales",
        description="Stores customer orders",
        grain="One row represents one customer order",
        columns=columns,
    )

    assert table.name == "orders"
    assert table.schema == "sales"
    assert table.grain == "One row represents one customer order"
    assert len(table.columns) == 2


def test_table_requires_grain():
    with pytest.raises(ValueError, match="grain"):
        Table(
            name="orders",
            schema="sales",
            description="Stores customer orders",
            grain=" ",
            columns=[
                Column(
                    name="order_id",
                    data_type="integer",
                    description="Unique order identifier",
                )
            ],
        )


def test_table_requires_columns():
    with pytest.raises(ValueError, match="at least one column"):
        Table(
            name="orders",
            schema="sales",
            description="Stores customer orders",
            grain="One row represents one order",
            columns=[],
        )


def test_table_rejects_duplicate_columns():
    column = Column(
        name="order_id",
        data_type="integer",
        description="Unique order identifier",
    )

    with pytest.raises(ValueError, match="duplicate"):
        Table(
            name="orders",
            schema="sales",
            description="Stores customer orders",
            grain="One row represents one order",
            columns=[column, column],
        )


# test joins 

def test_create_valid_join():
    join = Join(
        left_table="sales.orders",
        right_table="core.customers",
        left_column="customer_id",
        right_column="customer_id",
        join_type="many_to_one",
        description="Many orders belong to one customer",
    )

    assert join.left_table == "sales.orders"
    assert join.right_table == "core.customers"
    assert join.join_type == "many_to_one"


def test_join_requires_left_table():
    with pytest.raises(ValueError, match="Left table"):
        Join(
            left_table=" ",
            right_table="core.customers",
            left_column="customer_id",
            right_column="customer_id",
            join_type="many_to_one",
            description="Orders belong to customers",
        )


def test_join_rejects_same_table():
    with pytest.raises(ValueError, match="itself"):
        Join(
            left_table="sales.orders",
            right_table="sales.orders",
            left_column="customer_id",
            right_column="customer_id",
            join_type="many_to_one",
            description="Invalid self join",
        )


def test_join_rejects_invalid_join_type():
    with pytest.raises(ValueError, match="Invalid join type"):
        Join(
            left_table="sales.orders",
            right_table="core.customers",
            left_column="customer_id",
            right_column="customer_id",
            join_type="many_to_many",
            description="Orders belong to customers",
        )


# test metric model 
def test_create_valid_metric():
    metric = Metric(
        name="total_revenue",
        description="Total revenue from orders",
        formula="SUM(order_amount)",
        data_type="decimal",
        format="currency",
    )

    assert metric.name == "total_revenue"
    assert metric.data_type == "decimal"
    assert metric.format == "currency"


def test_metric_name_cannot_be_empty():
    with pytest.raises(ValueError, match="Metric name"):
        Metric(
            name=" ",
            description="Total revenue",
            formula="SUM(order_amount)",
            data_type="decimal",
            format="currency",
        )


def test_metric_description_cannot_be_empty():
    with pytest.raises(ValueError, match="Metric description"):
        Metric(
            name="total_revenue",
            description=" ",
            formula="SUM(order_amount)",
            data_type="decimal",
            format="currency",
        )


def test_metric_formula_cannot_be_empty():
    with pytest.raises(ValueError, match="Metric formula"):
        Metric(
            name="total_revenue",
            description="Total revenue",
            formula=" ",
            data_type="decimal",
            format="currency",
        )


# test accessRule model 
def test_create_valid_access_rule():
    rule = AccessRule(
        role="analyst",
        resource="sales.orders",
        permission="read",
        description="Analysts can read order data",
    )

    assert rule.role == "analyst"
    assert rule.resource == "sales.orders"
    assert rule.permission == "read"


def test_access_rule_requires_role():
    with pytest.raises(ValueError, match="role"):
        AccessRule(
            role=" ",
            resource="sales.orders",
            permission="read",
            description="Analyst access",
        )


def test_access_rule_requires_resource():
    with pytest.raises(ValueError, match="resource"):
        AccessRule(
            role="analyst",
            resource=" ",
            permission="read",
            description="Analyst access",
        )


def test_access_rule_rejects_invalid_permission():
    with pytest.raises(ValueError, match="Invalid access permission"):
        AccessRule(
            role="analyst",
            resource="sales.orders",
            permission="delete",
            description="Invalid permission",
        )


# test QueryResult model 
def test_create_valid_query_result():
    result = QueryResult(
        columns=["order_id", "total_amount"],
        rows=[(101, 500), (102, 750)],
        row_count=2,
    )

    assert result.row_count == 2
    assert len(result.rows) == 2


def test_query_result_requires_columns():
    with pytest.raises(ValueError, match="must contain columns"):
        QueryResult(columns=[], rows=[], row_count=0)


def test_query_result_rejects_duplicate_columns():
    with pytest.raises(ValueError, match="duplicate columns"):
        QueryResult(
            columns=["order_id", "order_id"],
            rows=[(101, 500)],
            row_count=1,
        )


def test_query_result_rejects_negative_row_count():
    with pytest.raises(ValueError, match="cannot be negative"):
        QueryResult(
            columns=["order_id"],
            rows=[],
            row_count=-1,
        )


def test_query_result_checks_row_count():
    with pytest.raises(ValueError, match="must match"):
        QueryResult(
            columns=["order_id"],
            rows=[(101,)],
            row_count=2,
        )


def test_query_result_checks_row_length():
    with pytest.raises(ValueError, match="match the number of columns"):
        QueryResult(
            columns=["order_id", "total_amount"],
            rows=[(101,)],
            row_count=1,
        )