"""Compliance report status tool - check status of required compliance reports."""

from core.server import mcp


@mcp.tool()
def compliance_report_status(
    report_type: str = "ALL",
    status: str = "ALL",
    time_range_days: int = 30,
) -> dict:
    """Check status of required compliance reports and filing obligations.

    Args:
        report_type: PERIODIC_REPORT, TRANSACTION_REPORT, LARGE_EXPOSURE_REPORT, HOLDINGS_REPORT, OTC_REPORT, ALL (default: ALL)
        status: PENDING, SUBMITTED, OVERDUE, ACKNOWLEDGED, ALL (default: ALL)
        time_range_days: Lookback window in days (default: 30)

    Returns:
        Dictionary containing report statuses and counts
    """
    all_reports = [
        {
            "report_id": "FIL-2026-0389",
            "report_type": "LARGE_EXPOSURE_REPORT",
            "subject": "Subject-A",
            "status": "PENDING",
            "due_date": "2026-04-15",
            "description": "Large allocation report — Subject-A forward exposure exceeds reporting threshold",
            "days_until_due": 2,
            "auto_generated": True,
        },
        {
            "report_id": "FIL-2026-0385",
            "report_type": "PERIODIC_REPORT",
            "subject": "Subject-C",
            "status": "SUBMITTED",
            "due_date": "2026-04-08",
            "description": "Weekly allocation report for Subject-C forwards and options",
            "days_until_due": -5,
            "auto_generated": True,
        },
        {
            "report_id": "FIL-2026-0391",
            "report_type": "OTC_REPORT",
            "subject": "Subject-A",
            "status": "ACKNOWLEDGED",
            "due_date": "2026-04-11",
            "description": "OTC transaction reporting for Subject-A derivatives",
            "days_until_due": -2,
            "auto_generated": True,
        },
    ]

    reports = all_reports
    if report_type != "ALL":
        reports = [r for r in reports if r["report_type"] == report_type]
    if status != "ALL":
        reports = [r for r in reports if r["status"] == status]

    pending = [r for r in reports if r["status"] == "PENDING"]
    overdue = [r for r in reports if r["status"] == "OVERDUE"]

    return {
        "reports": reports,
        "total_pending": len(pending),
        "total_overdue": len(overdue),
    }
