# internal-compliance

Policy compliance, activity monitoring, audit logging, and internal usage-limit enforcement MCP tool server for the kagent GDC demo.

## Tools

- **activity-anomaly-query** - Query activity-monitoring alerts and flagged operations for unusual patterns
- **compliance-report-status** - Check status of required compliance reports and filing obligations
- **audit-trail-query** - Retrieve audit trail records for agent interactions and data access events
- **usage-limit-status** - Query current status of all internal usage limits
- **restricted-list-check** - Check entities against restricted lists and denied-party screening

## Usage

```bash
# Stdio mode (default)
python src/main.py

# HTTP mode
python src/main.py --transport http --host 0.0.0.0 --port 3000
```

## Docker

```bash
docker buildx build --platform linux/amd64,linux/arm64 -t docker.io/kcbabo/internal-compliance:0.1.0 --push .
```
