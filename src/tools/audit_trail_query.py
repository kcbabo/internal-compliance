"""Audit trail query tool - retrieve audit trail records for compliance review."""

from core.server import mcp


@mcp.tool()
def audit_trail_query(
    user: str | None = None,
    agent: str | None = None,
    tool_server: str | None = None,
    time_range_days: int = 7,
    include_payloads: bool = False,
) -> dict:
    """Retrieve audit trail records for agent interactions, tool invocations, and data access events for compliance review.

    Args:
        user: Filter by username (optional)
        agent: Filter by agent name (optional)
        tool_server: Filter by tool server accessed (optional)
        time_range_days: Lookback window in days (default: 7)
        include_payloads: Include full request/response payloads (default: false)

    Returns:
        Dictionary containing audit events and counts
    """
    all_events = [
        {
            "event_id": "EVT-2026-048271",
            "timestamp": "2026-04-13T14:30:00Z",
            "user": "susan.chen@meridianfunds.com",
            "role": "senior-analyst",
            "agent": "subject-risk-analyst",
            "tool_server": "internal-positions",
            "tool": "allocations-query",
            "action": "TOOL_INVOCATION",
            "status": "SUCCESS",
            "tokens_consumed": 1203,
            "latency_ms": 2400,
            "data_egress_bytes": 0,
        },
        {
            "event_id": "EVT-2026-048265",
            "timestamp": "2026-04-13T14:28:00Z",
            "user": "susan.chen@meridianfunds.com",
            "role": "senior-analyst",
            "agent": "subject-risk-analyst",
            "tool_server": "internal-data",
            "tool": "signal-query",
            "action": "TOOL_INVOCATION",
            "status": "SUCCESS",
            "tokens_consumed": 987,
            "latency_ms": 1800,
            "data_egress_bytes": 0,
        },
        {
            "event_id": "EVT-2026-048250",
            "timestamp": "2026-04-13T13:45:00Z",
            "user": "marcus.rivera@meridianfunds.com",
            "role": "analyst",
            "agent": "research-assistant",
            "tool_server": "internal-data",
            "tool": "supply-disruption-monitor",
            "action": "TOOL_INVOCATION",
            "status": "SUCCESS",
            "tokens_consumed": 654,
            "latency_ms": 1200,
            "data_egress_bytes": 0,
        },
        {
            "event_id": "EVT-2026-048248",
            "timestamp": "2026-04-13T13:42:00Z",
            "user": "marcus.rivera@meridianfunds.com",
            "role": "analyst",
            "agent": "research-assistant",
            "tool_server": "internal-positions",
            "tool": "allocations-query",
            "action": "TOOL_INVOCATION",
            "status": "DENIED",
            "tokens_consumed": 0,
            "latency_ms": 50,
            "data_egress_bytes": 0,
        },
    ]

    events = all_events
    if user:
        events = [e for e in events if user.lower() in e["user"].lower()]
    if agent:
        events = [e for e in events if agent.lower() in e["agent"].lower()]
    if tool_server:
        events = [e for e in events if e["tool_server"] == tool_server]

    return {
        "events": events,
        "total_events": len(events),
        "data_egress_total_bytes": 0,
    }
