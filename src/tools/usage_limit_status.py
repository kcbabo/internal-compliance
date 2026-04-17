"""Usage limit status tool - query current status of all internal usage limits."""

from core.server import mcp


@mcp.tool()
def usage_limit_status(
    limit_type: str = "ALL",
    breached_only: bool = False,
) -> dict:
    """Query current status of all internal usage limits including allocation limits, concentration thresholds, variance limits, and partner limits.

    Args:
        limit_type: ALLOCATION_LIMIT, CONCENTRATION, VARIANCE, PARTNER, ALL (default: ALL)
        breached_only: Only return limits that are currently breached (default: false)

    Returns:
        Dictionary containing limit statuses and breach counts
    """
    all_limits = [
        {
            "limit_id": "LIM-CONC-001",
            "limit_type": "CONCENTRATION",
            "subject": "Subject-A",
            "threshold_pct": 10.0,
            "current_pct": 11.3,
            "breached": True,
            "breach_date": "2026-04-10",
            "escalation_status": "PENDING_COMMITTEE_REVIEW",
            "days_in_breach": 3,
        },
        {
            "limit_id": "LIM-CONC-002",
            "limit_type": "CONCENTRATION",
            "subject": "Subject-C",
            "threshold_pct": 10.0,
            "current_pct": 8.9,
            "breached": False,
            "breach_date": None,
            "escalation_status": None,
            "days_in_breach": 0,
        },
        {
            "limit_id": "LIM-CONC-003",
            "limit_type": "CONCENTRATION",
            "subject": "Subject-B",
            "threshold_pct": 10.0,
            "current_pct": 6.0,
            "breached": False,
            "breach_date": None,
            "escalation_status": None,
            "days_in_breach": 0,
        },
        {
            "limit_id": "LIM-VAR-001",
            "limit_type": "VARIANCE",
            "subject": None,
            "threshold_pct": 2.5,
            "current_pct": 1.8,
            "breached": False,
            "breach_date": None,
            "escalation_status": None,
            "days_in_breach": 0,
        },
        {
            "limit_id": "LIM-PT-001",
            "limit_type": "PARTNER",
            "subject": None,
            "threshold_pct": 8.0,
            "current_pct": 5.0,
            "breached": False,
            "breach_date": None,
            "escalation_status": None,
            "days_in_breach": 0,
        },
    ]

    limits = all_limits
    if limit_type != "ALL":
        limits = [l for l in limits if l["limit_type"] == limit_type]
    if breached_only:
        limits = [l for l in limits if l["breached"]]

    total_breached = sum(1 for l in all_limits if l["breached"])

    return {
        "limits": limits,
        "total_limits": len(all_limits),
        "total_breached": total_breached,
    }
