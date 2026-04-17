"""Activity anomaly query tool - query activity-monitoring alerts and flagged operations."""

from core.server import mcp


@mcp.tool()
def activity_anomaly_query(
    subject: str | None = None,
    alert_type: str = "ALL",
    severity: str = "ALL",
    time_range_days: int = 30,
    status: str = "ALL",
) -> dict:
    """Query activity-monitoring alerts and flagged operations for potential misuse, unusual patterns, or anomalous behavior.

    Args:
        subject: Filter by subject (optional)
        alert_type: Filter by type: UNUSUAL_VOLUME, VALUE_MANIPULATION, CIRCULAR_ACTIVITY, FRONT_RUNNING, ALLOCATION_LIMIT, ALL (default: ALL)
        severity: CRITICAL, HIGH, MEDIUM, LOW, ALL (default: ALL)
        time_range_days: Lookback window in days (default: 30)
        status: OPEN, UNDER_REVIEW, RESOLVED, ESCALATED, ALL (default: ALL)

    Returns:
        Dictionary containing alerts and counts
    """
    all_alerts = [
        {
            "alert_id": "SUR-2026-1247",
            "alert_type": "ALLOCATION_LIMIT",
            "severity": "HIGH",
            "status": "OPEN",
            "subject": "Subject-A",
            "description": "Subject-A allocation at 11.3% of total holdings exceeds internal 10% concentration limit",
            "triggered": "2026-04-10",
            "desk": "Primary Operations",
            "operator": None,
            "recommended_action": "Committee review required within 5 business days",
        },
        {
            "alert_id": "SUR-2026-1251",
            "alert_type": "UNUSUAL_VOLUME",
            "severity": "MEDIUM",
            "status": "OPEN",
            "subject": "Subject-C",
            "description": "Subject-C forward volume 2.4x average on day of external inventory report release",
            "triggered": "2026-04-07",
            "desk": "Primary Operations",
            "operator": None,
            "recommended_action": "Routine review, likely signal-driven",
        },
        {
            "alert_id": "SUR-2026-1238",
            "alert_type": "UNUSUAL_VOLUME",
            "severity": "LOW",
            "status": "RESOLVED",
            "subject": "Subject-B",
            "description": "Elevated Subject-B options volume ahead of regional report",
            "triggered": "2026-03-27",
            "desk": "Primary Operations",
            "operator": None,
            "recommended_action": "No action required — resolved as signal-driven",
        },
    ]

    alerts = all_alerts
    if subject:
        alerts = [a for a in alerts if a["subject"].lower() == subject.lower()]
    if alert_type != "ALL":
        alerts = [a for a in alerts if a["alert_type"] == alert_type]
    if severity != "ALL":
        alerts = [a for a in alerts if a["severity"] == severity]
    if status != "ALL":
        alerts = [a for a in alerts if a["status"] == status]

    open_alerts = [a for a in alerts if a["status"] == "OPEN"]

    return {
        "alerts": alerts,
        "total_open": len(open_alerts),
        "total_period": len(all_alerts),
    }
