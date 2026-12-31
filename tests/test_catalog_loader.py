from dataclasses import replace

import pytest

from catalog import loader
from catalog.loader import (
    load_catalog,
    load_yaml_file,
    validate_catalog,
)


def test_load_catalog_successfully():
    catalog = load_catalog()

    assert len(catalog.tables) == 3
    assert len(catalog.joins) == 2
    assert len(catalog.metrics) == 5
    assert len(catalog.access_rules) == 5


def test_reject_unknown_table_in_join():
    catalog = load_catalog()

    invalid_join = replace(
        catalog.joins[0],
        right_table="sales.unknown_table",
    )
    catalog.joins = [invalid_join]

    with pytest.raises(ValueError, match="Unknown table"):
        validate_catalog(catalog)


def test_reject_unknown_column_in_join():
    catalog = load_catalog()

    invalid_join = replace(
        catalog.joins[0],
        right_column="unknown_column",
    )
    catalog.joins = [invalid_join]

    with pytest.raises(ValueError, match="Unknown column"):
        validate_catalog(catalog)



def test_reject_duplicate_table_definitions():
    catalog = load_catalog()

    duplicate_table = replace(catalog.tables[0])
    catalog.tables.append(duplicate_table)

    with pytest.raises(
        ValueError,
        match="duplicate table definitions",
    ):
        validate_catalog(catalog)


def test_reject_duplicate_metric_definitions():
    catalog = load_catalog()

    duplicate_metric = replace(catalog.metrics[0])
    catalog.metrics.append(duplicate_metric)

    with pytest.raises(ValueError, match="duplicate metric definitions"):
        validate_catalog(catalog)


def test_missing_configuration_file(monkeypatch, tmp_path):
    monkeypatch.setattr(loader, "CONFIG_DIR", tmp_path)

    with pytest.raises(FileNotFoundError):
        load_yaml_file("missing.yaml", "tables")


def test_invalid_yaml_structure(monkeypatch, tmp_path):
    config_file = tmp_path / "invalid.yaml"
    config_file.write_text("- item\n", encoding="utf-8")

    monkeypatch.setattr(loader, "CONFIG_DIR", tmp_path)

    with pytest.raises(TypeError, match="Invalid YAML structure"):
        load_yaml_file("invalid.yaml", "tables")


def test_reject_non_mapping_configuration_entry(monkeypatch, tmp_path):
    config_file = tmp_path / "invalid.yaml"
    config_file.write_text(
        "tables:\n  - invalid_entry\n",
        encoding="utf-8",
    )

    monkeypatch.setattr(loader, "CONFIG_DIR", tmp_path)

    with pytest.raises(TypeError, match="must be a mapping"):
        load_yaml_file("invalid.yaml", "tables")