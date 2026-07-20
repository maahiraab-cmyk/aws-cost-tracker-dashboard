import boto3
from decimal import Decimal
from collections import defaultdict

dynamodb = boto3.resource("dynamodb")
TABLE_NAME = "CostTrackerHistory"


def get_all_cost_records():
    """Return every row from CostTrackerHistory as a list of dicts."""
    try:
        table = dynamodb.Table(TABLE_NAME)
        response = table.scan()
        items = response.get("Items", [])

        # handle pagination for larger tables down the line
        while "LastEvaluatedKey" in response:
            response = table.scan(ExclusiveStartKey=response["LastEvaluatedKey"])
            items.extend(response.get("Items", []))

        for item in items:
            item["Cost"] = float(item["Cost"])

        return items
    except Exception as e:
        print(f"Could not fetch cost records: {e}")
        return []


def get_dashboard_data():
    """Shapes raw DynamoDB rows into everything the dashboard template needs."""
    records = get_all_cost_records()

    if not records:
        return {
            "total_spend": 0.0,
            "today_spend": 0.0,
            "yesterday_spend": 0.0,
            "percent_change": 0.0,
            "trend_dates": [],
            "trend_totals": [],
            "service_labels": [],
            "service_totals": [],
            "recent_records": [],
            "has_data": False,
        }

    # total spend across all recorded history
    total_spend = sum(r["Cost"] for r in records)

    # group by date -> total that day
    daily_totals = defaultdict(float)
    for r in records:
        daily_totals[r["Date"]] += r["Cost"]

    sorted_dates = sorted(daily_totals.keys())
    trend_dates = sorted_dates
    trend_totals = [round(daily_totals[d], 4) for d in sorted_dates]

    today_spend = trend_totals[-1] if trend_totals else 0.0
    yesterday_spend = trend_totals[-2] if len(trend_totals) > 1 else 0.0

    if yesterday_spend > 0:
        percent_change = round(((today_spend - yesterday_spend) / yesterday_spend) * 100, 1)
    else:
        percent_change = 0.0

    # group by service -> total across all time
    service_totals_map = defaultdict(float)
    for r in records:
        service_totals_map[r["Service"]] += r["Cost"]

    sorted_services = sorted(service_totals_map.items(), key=lambda x: x[1], reverse=True)
    service_labels = [s[0] for s in sorted_services]
    service_totals = [round(s[1], 4) for s in sorted_services]

    # most recent records for the ledger table, newest first
    recent_records = sorted(records, key=lambda r: r["Date"], reverse=True)[:15]

    return {
        "total_spend": round(total_spend, 4),
        "today_spend": round(today_spend, 4),
        "yesterday_spend": round(yesterday_spend, 4),
        "percent_change": percent_change,
        "trend_dates": trend_dates,
        "trend_totals": trend_totals,
        "service_labels": service_labels,
        "service_totals": service_totals,
        "recent_records": recent_records,
        "has_data": True,
    }
