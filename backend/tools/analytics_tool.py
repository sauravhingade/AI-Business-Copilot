from langchain_core.tools import tool
import sqlite3
import os
import json

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
DB_PATH = os.path.join(BASE_DIR, "data/db/database.db")
LOGS_PATH = os.path.join(BASE_DIR, "data/logs/complaints.json")


@tool
def analytics_tool(input: str = "") -> str:
    """
    Use this tool when user asks:
    - why sales are falling
    - business insights
    - performance issues
    - problems in orders or complaints

    Input is optional.
    """

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    try:
        insights = {}

        # ─────────────────────────────
        # 1. TOTAL ORDERS
        # ─────────────────────────────
        cursor.execute("SELECT COUNT(*) FROM orders")
        total_orders = cursor.fetchone()[0]
        insights["total_orders"] = total_orders

        # ─────────────────────────────
        # 2. STATUS BREAKDOWN
        # ─────────────────────────────
        cursor.execute("""
            SELECT status, COUNT(*) 
            FROM orders 
            GROUP BY status
        """)
        status_data = cursor.fetchall()
        insights["status_breakdown"] = status_data

        # ─────────────────────────────
        # 3. TOTAL REVENUE
        # ─────────────────────────────
        cursor.execute("SELECT SUM(price) FROM orders")
        revenue = cursor.fetchone()[0] or 0
        insights["total_revenue"] = revenue

        # ─────────────────────────────
        # 4. LOAD LOGS (COMPLAINTS)
        # ─────────────────────────────
        if os.path.exists(LOGS_PATH):
            with open(LOGS_PATH, "r") as f:
                logs = json.load(f)
        else:
            logs = []

        issue_count = {}
        for log in logs:
            issue = log.get("issue", "unknown")
            issue_count[issue] = issue_count.get(issue, 0) + 1

        insights["complaints"] = issue_count

        # ─────────────────────────────
        # 5. INTELLIGENT ANALYSIS 🧠
        # ─────────────────────────────
        analysis = []

        # Demand issue
        if total_orders < 5:
            analysis.append("Low number of orders indicates weak demand")

        # Status issues
        for status, count in status_data:
            if status == "pending" and count > 0:
                analysis.append("Multiple pending orders suggest delays in processing")

            if status in ["cancelled", "returned"] and count > 0:
                analysis.append(
                    f"High {status} orders indicate customer dissatisfaction"
                )

            if status == "shipped" and count > 0:
                analysis.append(
                    "Orders stuck in shipped status may indicate delivery delays"
                )

        # Complaint impact
        if issue_count:
            for issue, count in issue_count.items():
                analysis.append(f"Customer issue detected: {issue} ({count} cases)")
        else:
            analysis.append(
                "No complaints recorded → possible lack of feedback tracking"
            )

        # Revenue insight
        if revenue == 0:
            analysis.append("No revenue generated → critical business issue")

        # ─────────────────────────────
        # 6. RECOMMENDATIONS 💡
        # ─────────────────────────────
        recommendations = []

        if any("pending" in a for a in analysis):
            recommendations.append("Improve order processing speed")

        if any("cancelled" in a or "returned" in a for a in analysis):
            recommendations.append("Investigate cancellation/return reasons")

        if any("shipped" in a for a in analysis):
            recommendations.append("Optimize delivery and logistics")

        if "damaged product" in issue_count:
            recommendations.append("Improve packaging quality")

        if "late delivery" in issue_count:
            recommendations.append("Partner with faster delivery services")

        if not issue_count:
            recommendations.append("Start collecting customer feedback")

        if total_orders < 5:
            recommendations.append("Increase marketing or promotional efforts")

        # ─────────────────────────────
        # 7. FINAL STRUCTURED OUTPUT
        # ─────────────────────────────
        final_output = {
            "summary": "Sales performance analysis",
            "total_orders": total_orders,
            "total_revenue": revenue,
            "key_findings": analysis,
            "recommendations": recommendations,
        }

        return json.dumps(final_output, indent=2)

    except Exception as e:
        return json.dumps({"error": str(e)})

    finally:
        conn.close()
