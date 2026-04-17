"""Restricted list check tool - check entities against restricted and sanctions lists."""

from core.server import mcp


@mcp.tool()
def restricted_list_check(
    entity_names: list[str],
    list_types: list[str] | None = None,
) -> dict:
    """Check entities against the firm's restricted list, grey list, and sanctions screening.

    Args:
        entity_names: Entities to check
        list_types: RESTRICTED, GREY_LIST, SANCTIONS, INSIDER, ALL (optional, default: ALL)

    Returns:
        Dictionary containing screening results and timestamp
    """
    # Simulated restricted entities
    restricted_entities = {"blacklisted corp", "restricted party co"}
    grey_list_entities = {"grey area holdings ltd"}
    sanctioned_entities = {"sanctioned entity llc"}

    results = []
    for name in entity_names:
        name_lower = name.lower()
        restricted = name_lower in restricted_entities
        grey_list = name_lower in grey_list_entities
        sanctioned = name_lower in sanctioned_entities
        insider = False

        cleared = not (restricted or grey_list or sanctioned or insider)

        results.append({
            "entity_name": name,
            "restricted": restricted,
            "grey_list": grey_list,
            "sanctioned": sanctioned,
            "insider_flag": insider,
            "cleared": cleared,
            "last_screened": "2026-04-13T08:00:00Z",
        })

    return {
        "results": results,
        "screening_timestamp": "2026-04-13T14:30:00Z",
    }
