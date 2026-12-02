"""Checks the object type reference shipped with the package (mantle/object_type_reference.json) - no SIR 3S needed."""
import json
from pathlib import Path

import pytest

REFERENCE = Path(__file__).resolve().parents[2] / "src" / "sir3stoolkit" / "mantle" / "object_type_reference.json"
RESULT_KEYS = {"description", "description_en", "long_description", "long_description_en", "unit", "unit_depends_on_model",
               "unit_placeholder"}


def result_properties():
    reference = json.loads(REFERENCE.read_text(encoding="utf-8"))
    return {(name, prop): value for name, entry in reference["object_types"].items()
            for prop, value in entry["result_properties"].items()}


def test_result_properties_have_german_and_english_descriptions():
    props = result_properties()
    assert all(set(value) == RESULT_KEYS for value in props.values())
    assert props[("Pipe", "DTTR")] == {
        "description": "Fließdauer durch das Rohr", "description_en": "Flow time through the pipe",
        "long_description": "Advektive Transportzeit (Fließdauer) durch das Rohr",
        "long_description_en": "Advective transport time (flow duration) through the pipe",
        "unit": "[h]", "unit_depends_on_model": False, "unit_placeholder": None}
    described = [value for value in props.values() if value["description"]]
    assert len(described) > 700 and all(value["description_en"] for value in described)


def test_wrong_english_titles_of_the_catalog_are_corrected():
    # result_props_descriptions.ipynb corrects wrong translations of SIR 3S's data point catalog, marked as unsure
    props = result_properties()
    assert props[("Pipe", "PVEC")]["description_en"] == "Pressures pipe grid (unsure translation)"
    reference = json.loads(REFERENCE.read_text(encoding="utf-8"))
    assert reference["notice"][0].startswith("The German descriptions always take precedence")
    titles_en = {value["description_en"] for value in props.values()}
    assert not titles_en & {"Print", "Presses pipe grid", "Headroom", "Density forerun", "Fluidalter pipe grid"}


def test_units_depending_on_the_model_are_flagged():
    props = result_properties()
    flow = [value for value in props.values() if value["unit"] == "[m3/h|t/h]"]
    assert flow and all(value["unit_depends_on_model"] for value in flow)
    assert not any("[ID" in (value["unit"] or "") for value in props.values())
    assert all(bool(value["unit_placeholder"]) == bool(value["unit_depends_on_model"]) for value in props.values())


def test_unit_placeholders_resolve_with_the_measured_codes():
    pytest.importorskip("pandas")  # sir3stoolkit.mantle.dataframes needs the mantle dependencies
    from sir3stoolkit.mantle.dataframes import _resolve_unit_placeholder
    # Network 3 (Idqm=5, Idph=5): units as SirCalc wrote them into its result file
    assert _resolve_unit_placeholder("[IDQM]", 5, 5) == "[t/h]"
    assert _resolve_unit_placeholder("[IDPH,4]", 5, 5) == "[bar]"
    assert _resolve_unit_placeholder("[IDPH,6]", 5, 5) == "[bar,B]"
    assert _resolve_unit_placeholder("[IDQM/m]", 2, 3) == "[m3/h/m]"
    assert _resolve_unit_placeholder("[IDPH]", 2, 3) == "[mNN]"
    assert _resolve_unit_placeholder("[IDPH,16]", 2, 11) == "[mbar]"
    # unknown: not measured code, SIR 3S's "alternative unit" (unresolved even in the result file)
    assert _resolve_unit_placeholder("[IDQM]", 9, 3) is None
    assert _resolve_unit_placeholder("[IDQM,5]", 2, 3) is None
    # every placeholder in the reference resolves for every measured code, except [IDQM,5]
    placeholders = {value["unit_placeholder"] for value in result_properties().values() if value["unit_placeholder"]}
    for placeholder in placeholders - {"[IDQM,5]"}:
        for code in (1, 2, 3, 4, 5, 6, 10, 11, 12):
            assert _resolve_unit_placeholder(placeholder, code, code), (placeholder, code)
