
def troubleshoot(issue, category):

    issue = issue.lower().strip()

    knowledge_base = {
        "Network / DNS": {
            "cause": "Possible DNS resolution or network connectivity issue.",
            "checks": [
                "Check whether the device has an active network connection.",
                "Verify the configured DNS server addresses.",
                "Test DNS resolution using nslookup.",
                "Check whether other devices experience the same issue.",
                "Review firewall and network connectivity restrictions."
            ]
        },

        "Active Directory": {
            "cause": "Possible Active Directory authentication or domain connectivity issue.",
            "checks": [
                "Confirm the device can reach a domain controller.",
                "Check whether the user account is active.",
                "Verify system date and time synchronization.",
                "Review authentication and system event logs.",
                "Check DNS configuration for domain services."
            ]
        },

        "Group Policy": {
            "cause": "Possible Group Policy configuration or application issue.",
            "checks": [
                "Confirm network or VPN connectivity.",
                "Verify the correct Active Directory organizational unit.",
                "Review applicable Group Policy settings.",
                "Use gpresult to review applied policies.",
                "Check Group Policy event logs."
            ]
        },

        "Endpoint Agent": {
            "cause": "Possible endpoint agent connectivity or service issue.",
            "checks": [
                "Confirm the endpoint is powered on and connected.",
                "Check whether the endpoint management agent is installed.",
                "Verify the agent service status.",
                "Review agent logs for communication errors.",
                "Check firewall and outbound connectivity requirements."
            ]
        },

        "Software Deployment": {
            "cause": "Possible software deployment or installation issue.",
            "checks": [
                "Verify application system requirements.",
                "Check available disk space.",
                "Confirm the deployment package is valid.",
                "Review installation logs and error codes.",
                "Verify deployment permissions and targeting."
            ]
        }
    }

    result = knowledge_base.get(category)

    if result is None:
        result = {
            "cause": "Issue requires further investigation.",
            "checks": [
                "Collect the exact error message.",
                "Identify the affected device.",
                "Confirm the operating system and version.",
                "Determine when the issue started.",
                "Document troubleshooting already performed."
            ]
        }

    return {
        "cause": result["cause"],
        "checks": result["checks"]
    }


def generate_escalation(issue, customer, category, findings):

    report = f"""
TECHNICAL ESCALATION REPORT

Customer: {customer}
Issue Category: {category}

Reported Issue:
{issue}

Initial Assessment:
{findings['cause']}

Recommended Diagnostic Checks:
"""

    for number, check in enumerate(findings["checks"], 1):
        report += f"{number}. {check}\n"

    report += """
Additional Information Required:
- Affected device name
- Operating system and version
- Exact error message
- Date and time of occurrence
- Troubleshooting already performed

Status: Pending technical review by Solutions Engineering.

Note: Preliminary recommendations only.
Root cause has not been confirmed.
"""

    return report
