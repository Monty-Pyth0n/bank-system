# ======================================
# ------------ Bank System -------------
# ======================================

from src.services import (
    AuditLog,
    RiskAnalyzer,
)

from .demos import (
    day1_bank_account,
    day2_advanced_accounts,
    day3_bank_system,
    day4_transactions,
    day5_risk_analysis,
    day6_demo,
    day7_reporting_visualization,
)


def main() -> None:

    # Basic Banking Account Model
    day1_bank_account()

    # Advanced Types of Bank Accounts
    day2_advanced_accounts()

    # Bank System
    bank = day3_bank_system()

    # Create audit log and risk analyzer
    audit_log = AuditLog()
    analyzer = RiskAnalyzer(audit_log=audit_log)

    # Transaction System
    day4_transactions(bank, analyzer)

    # Audit and Risk Analysis
    day5_risk_analysis(bank, analyzer)

    # Demo Program
    bank, analyzer = day6_demo()

    # Reporting and Data Visualization System
    day7_reporting_visualization(bank, analyzer)


if __name__ == "__main__":
    main()

