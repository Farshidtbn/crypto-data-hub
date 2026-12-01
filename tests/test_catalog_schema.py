
"""
Crypto Data Hub
Catalog and Source Schema Validation Tests

Run:
    python -m pytest -v

Requirements:
    jsonschema
    pytest
"""

import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[1]

SCHEMA_PATH = ROOT / "schemas" / "source.schema.json"
CATALOG_PATH = ROOT / "catalog" / "source_catalog.json"


@pytest.fixture(scope="session")
def schema():
    with SCHEMA_PATH.open("r", encoding="utf-8") as file:
        data = json.load(file)

    Draft202012Validator.check_schema(data)

    return data


@pytest.fixture(scope="session")
def catalog():
    with CATALOG_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)


@pytest.fixture(scope="session")
def validator(schema):
    return Draft202012Validator(
        schema,
        format_checker=FormatChecker()
    )


def test_schema_is_valid_json_schema(schema):
    Draft202012Validator.check_schema(schema)


def test_catalog_is_valid_json(catalog):
    assert isinstance(catalog, dict)


def test_schema_and_catalog_versions_match(schema, catalog):
    assert schema["version"] == catalog["schema_version"]
    assert schema["version"] == catalog["catalog_version"]


def test_catalog_has_required_top_level_fields(catalog):
    required = [
        "catalog_name",
        "catalog_version",
        "schema_version",
        "discovery_policy",
        "status_definitions",
        "authentication_types",
        "access_methods",
        "source_categories",
        "sources",
        "catalog_metadata"
    ]

    for field in required:
        assert field in catalog, f"Missing catalog field: {field}"


def test_source_categories_match_schema(schema, catalog):
    assert (
        schema["$defs"]["sourceCategory"]["enum"]
        == catalog["source_categories"]
    )


def test_status_definitions_match_schema(schema, catalog):
    assert (
        schema["$defs"]["sourceStatus"]["enum"]
        == list(catalog["status_definitions"].keys())
    )


def test_access_methods_match_schema(schema, catalog):
    assert (
        schema["$defs"]["accessMethod"]["enum"]
        == catalog["access_methods"]
    )


def test_authentication_types_match_schema(schema, catalog):
    assert (
        schema["$defs"]["authenticationType"]["enum"]
        == catalog["authentication_types"]
    )


def test_permission_statuses_match_schema(schema, catalog):
    assert (
        schema["$defs"]["permissionStatus"]["enum"]
        == catalog["permission_statuses"]
    )


def test_evidence_types_match_schema(schema, catalog):
    schema_values = (
        schema["$defs"]["evidenceItem"]
        ["properties"]["evidence_type"]["enum"]
    )

    assert schema_values == catalog["evidence_types"]


def test_source_types_match_schema(schema, catalog):
    schema_values = (
        schema["properties"]["source_type"]["enum"]
    )

    schema_values = [
        value for value in schema_values
        if value is not None
    ]

    assert schema_values == catalog["source_types"]


def test_dataset_types_match_schema(schema, catalog):
    schema_values = (
        schema["properties"]["datasets"]
        ["items"]["properties"]["dataset_type"]["enum"]
    )

    schema_values = [
        value for value in schema_values
        if value is not None
    ]

    assert schema_values == catalog["dataset_types"]


def test_pricing_models_match_schema(schema, catalog):
    schema_values = (
        schema["properties"]["pricing"]
        ["properties"]["model"]["enum"]
    )

    assert schema_values == catalog["pricing_models"]


def test_collection_modes_match_schema(schema, catalog):
    schema_values = (
        schema["properties"]["collection"]
        ["properties"]["supported_modes"]
        ["items"]["enum"]
    )

    assert schema_values == catalog["collection_modes"]


def test_catalog_sources_is_a_list(catalog):
    assert isinstance(catalog["sources"], list)


def test_all_sources_match_schema(validator, catalog):
    errors = []

    for index, source in enumerate(catalog["sources"]):
        for error in validator.iter_errors(source):
            path = ".".join(
                str(part) for part in error.absolute_path
            )

            errors.append(
                f"sources[{index}]"
                f"{'.' + path if path else ''}: "
                f"{error.message}"
            )

    assert not errors, "\n".join(errors)


def test_source_ids_are_unique(catalog):
    source_ids = [
        source["source_id"]
        for source in catalog["sources"]
    ]

    assert len(source_ids) == len(set(source_ids))


def test_dataset_ids_are_globally_unique(catalog):
    dataset_ids = []

    for source in catalog["sources"]:
        for dataset in source.get("datasets", []):
            if dataset.get("dataset_id"):
                dataset_ids.append(dataset["dataset_id"])

    assert len(dataset_ids) == len(set(dataset_ids))


def test_access_ids_are_unique_within_each_source(catalog):
    for source in catalog["sources"]:
        access_ids = [
            access["access_id"]
            for access in source.get("access", [])
            if access.get("access_id")
        ]

        assert len(access_ids) == len(set(access_ids)), (
            f"Duplicate access_id in {source['source_id']}"
        )


def test_evidence_ids_are_unique_within_each_source(catalog):
    for source in catalog["sources"]:
        evidence_ids = []

        discovery = source.get("discovery", {})
        evidence_ids.extend(
            item.get("evidence_id")
            for item in discovery.get("evidence_records", [])
            if item.get("evidence_id")
        )

        status = source.get("status", {})
        evidence_ids.extend(
            item.get("evidence_id")
            for item in status.get("evidence_records", [])
            if item.get("evidence_id")
        )

        assert len(evidence_ids) == len(set(evidence_ids)), (
            f"Duplicate evidence_id in {source['source_id']}"
        )


def test_dataset_access_references_exist(catalog):
    for source in catalog["sources"]:
        known_access_ids = {
            item.get("access_id")
            for item in source.get("access", [])
            if item.get("access_id")
        }

        for dataset in source.get("datasets", []):
            for access_id in dataset.get("access_ids", []):
                assert access_id in known_access_ids, (
                    f"Dataset {dataset.get('dataset_id')} "
                    f"references unknown access_id: {access_id}"
                )


def test_related_source_references_exist(catalog):
    known_source_ids = {
        source["source_id"]
        for source in catalog["sources"]
    }

    for source in catalog["sources"]:
        for related_id in source.get("related_source_ids", []):
            assert related_id in known_source_ids, (
                f"{source['source_id']} references "
                f"unknown related source: {related_id}"
            )

        parent_id = source.get("parent_source_id")

        if parent_id:
            assert parent_id in known_source_ids, (
                f"{source['source_id']} references "
                f"unknown parent source: {parent_id}"
            )


def test_discovery_policy_preserves_broad_discovery(catalog):
    policy = catalog["discovery_policy"]

    required_true = [
        "discard_unverified_sources",
        "include_unofficial_sources",
        "include_inactive_sources",
        "include_deprecated_sources",
        "include_paid_sources",
        "include_free_sources",
        "include_authentication_required_sources",
        "include_public_web_sources",
        "include_historical_datasets",
        "include_sources_with_unknown_status",
        "include_sources_with_unknown_permissions",
        "separate_discovery_from_verification",
        "separate_source_from_dataset",
        "preserve_historical_source_records",
        "preserve_evidence_and_verification_history"
    ]

    for key in required_true:
        assert key in policy, f"Missing discovery policy: {key}"

        expected = key != "discard_unverified_sources"

        assert policy[key] is expected, (
            f"Unexpected discovery policy value: {key}"
        )


def test_legal_permission_statuses_are_complete(catalog):
    expected = {
        "allowed",
        "restricted",
        "prohibited",
        "unknown",
        "not_applicable"
    }

    assert set(catalog["permission_statuses"]) == expected


def test_catalog_metadata_counters_are_non_negative(catalog):
    metadata = catalog["catalog_metadata"]

    counter_fields = [
        "total_sources",
        "verified_sources",
        "operational_sources",
        "inactive_sources",
        "deprecated_sources",
        "blocked_sources",
        "unknown_status_sources",
        "total_datasets",
        "total_access_methods",
        "total_evidence_records"
    ]

    for field in counter_fields:
        assert isinstance(metadata[field], int)
        assert metadata[field] >= 0


def test_catalog_source_count_matches_records(catalog):
    metadata = catalog["catalog_metadata"]

    assert metadata["total_sources"] == len(catalog["sources"])
