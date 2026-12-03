"""Generates the demo dataset of a fictional webshop.

The process, the special cases, the noise and the bias of the dataset are defined by the configurations below.
The random generator uses a fixed seed, so the script always generates the same dataset.
The dataset is written to demo_webshop_orders.csv in the same directory as this script.
"""

import csv
import os
import random
from collections import Counter
from datetime import datetime, timedelta

random.seed(13)

# GENERAL CONFIGURATIONS
# ------------------------

# The number of orders in the dataset.
NUMBER_OF_ORDERS = 400
# The first and the last day an order can be received.
START_DATE = datetime(2025, 3, 3)
END_DATE = datetime(2025, 6, 30)

# The customer segments and how often they occur.
SEGMENTS = ["Standard", "Premium", "Business"]
SEGMENT_WEIGHTS = [0.55, 0.30, 0.15]
# The order value of each segment is drawn from a log-normal distribution (mu, sigma).
ORDER_VALUE = {"Standard": (4.3, 0.6), "Premium": (4.7, 0.6), "Business": (5.3, 0.5)}

# PROCESS CONFIGURATIONS
# ------------------------

# The probability that the payment of an order fails.
PAYMENT_FAILED = 0.06
# The probability that the customer updates the payment details after a failed payment. Otherwise the order is cancelled.
PAYMENT_UPDATED = 0.6
# The probability that all items of an order are in stock. Otherwise they are ordered from a supplier.
IN_STOCK = 0.65
# The probability that a delivery of the supplier is incomplete and the items have to be ordered again.
INCOMPLETE_DELIVERY = 0.25
# The maximum number of orders from the supplier for one order. The last delivery is always complete.
MAX_SUPPLIER_ORDERS = 3
# The probability that the customer returns the order.
RETURNED = 0.2

# BIAS CONFIGURATIONS
# ------------------------

# The probability of express shipping for each segment. Premium customers choose express shipping more often.
EXPRESS = {"Standard": 0.2, "Premium": 0.7, "Business": 0.4}
# The time in hours each courier team needs to deliver a package (min, max). Courier Team South is slower.
# Express packages are delivered in half of the time.
DELIVERY_HOURS = {"Courier Team North": (18, 30), "Courier Team South": (40, 72)}

# NOISE CONFIGURATIONS

# The probabilities that an order contains noise. An order contains at most one kind of noise.
# A duplicate event is logged twice with the same timestamp.
DUPLICATE_EVENT = 0.02
# A missing event is not logged at all.
MISSING_EVENT = 0.02
# Swapped events are two following events that are logged in the wrong order.
SWAPPED_EVENTS = 0.01

# RESOURCE AND ACTIVITY CONFIGURATIONS
# ------------------------

# The resources of each department.
RESOURCES = {
    "Sales": ["Webshop System"],
    "Finance": ["Anna Huber", "Markus Berger"],
    "Customer Service": ["Laura Steiner", "David Hofer"],
    "Warehouse": ["Jonas Bauer", "Lukas Gruber", "Sophie Wagner"],
    "Procurement": ["Elena Novak", "Thomas Leitner"],
    "Logistics": ["Courier Team North", "Courier Team South"],
}

# Maps the activities to their department and to the time in minutes since the previous event (min, max).
# Order Received and Deliver Package are not included, as their times are calculated separately.
ACTIVITIES = {
    "Verify Payment": ("Finance", 10, 120),
    "Contact Customer": ("Customer Service", 60, 480),
    "Update Payment Details": ("Sales", 60, 2880),
    "Cancel Order": ("Customer Service", 1440, 2880),
    "Check Stock": ("Warehouse", 15, 90),
    "Reserve Items": ("Warehouse", 10, 45),
    "Order from Supplier": ("Procurement", 30, 180),
    "Receive Goods": ("Warehouse", 1440, 5760),
    "Inspect Goods": ("Warehouse", 30, 240),
    "Pick Items": ("Warehouse", 30, 180),
    "Pack Order": ("Warehouse", 20, 90),
    "Send Invoice": ("Finance", 10, 120),
    "Create Shipping Label": ("Logistics", 15, 60),
    "Ship Standard": ("Logistics", 60, 360),
    "Ship Express": ("Logistics", 30, 120),
    "Confirm Receipt": ("Customer Service", 1440, 4320),
    "Request Return": ("Customer Service", 2880, 10080),
    "Issue Refund": ("Finance", 1440, 4320),
    "Close Order": ("Sales", 60, 1440),
}

# The happy path of an order. Pack Order and Send Invoice happen in parallel, so they can also be swapped.
HAPPY_PATH = [
    "Order Received",
    "Verify Payment",
    "Check Stock",
    "Reserve Items",
    "Pick Items",
    "Pack Order",
    "Send Invoice",
    "Create Shipping Label",
    "Ship Standard",
    "Deliver Package",
    "Confirm Receipt",
    "Close Order",
]

# Counts the special cases, the bias and the noise while generating the dataset.
stats = Counter()


def working_time(time: datetime, department: str) -> datetime:
    """Moves the time into the working hours of the department. The webshop works all the time,
    the couriers from Monday to Saturday between 7 and 19 o'clock and all other departments
    from Monday to Friday between 8 and 17 o'clock.

    Parameters
    ----------
    time : datetime
        The earliest time the event can happen.
    department : str
        The department that performs the event.

    Returns
    -------
    datetime
        The time of the event within the working hours.
    """
    if department == "Sales":
        return time
    if department == "Logistics":
        start, end, last_day = 7, 19, 5
    else:
        start, end, last_day = 8, 17, 4
    while True:
        if time.weekday() <= last_day and start <= time.hour < end:
            return time
        if time.weekday() <= last_day and time.hour < start:
            time = time.replace(hour=start, minute=random.randint(0, 30))
        else:
            time = (time + timedelta(days=1)).replace(hour=0, minute=0)


def add_event(
    events: list, activity: str, resource: str = None, after: datetime = None
) -> datetime:
    """Adds the next event of an order to the list of events.

    Parameters
    ----------
    events : list
        The events of the order. Each event is a tuple of activity, time, resource and department.
    activity : str
        The activity of the event.
    resource : str, optional
        The resource of the event. If None is passed, a random resource of the department is chosen, by default None
    after : datetime, optional
        The time after which the event happens. If None is passed, the time of the last event is used, by default None

    Returns
    -------
    datetime
        The time of the added event.
    """
    department, min_minutes, max_minutes = ACTIVITIES[activity]
    if after is None:
        after = events[-1][1]
    time = after + timedelta(minutes=random.randint(min_minutes, max_minutes))
    time = working_time(time, department)
    if resource is None:
        resource = random.choice(RESOURCES[department])
    events.append((activity, time, resource, department))
    return time


def create_order(segment: str) -> list:
    """Creates all events of one order according to the process configurations.

    Parameters
    ----------
    segment : str
        The customer segment of the order.

    Returns
    -------
    list
        The events of the order. Each event is a tuple of activity, time, resource and department.
    """
    day = START_DATE + timedelta(days=random.randint(0, (END_DATE - START_DATE).days))
    order_time = day.replace(hour=random.randint(6, 22), minute=random.randint(0, 59))
    events = [("Order Received", order_time, "Webshop System", "Sales")]

    add_event(events, "Verify Payment")
    if random.random() < PAYMENT_FAILED:
        stats["payment failed"] += 1
        add_event(events, "Contact Customer")
        if random.random() > PAYMENT_UPDATED:
            stats["cancelled"] += 1
            add_event(events, "Cancel Order")
            return events
        add_event(events, "Update Payment Details")
        add_event(events, "Verify Payment")

    add_event(events, "Check Stock")
    if random.random() < IN_STOCK:
        add_event(events, "Reserve Items")
    else:
        stats["not in stock"] += 1
        for i in range(MAX_SUPPLIER_ORDERS):
            add_event(events, "Order from Supplier")
            add_event(events, "Receive Goods")
            add_event(events, "Inspect Goods")
            if i == MAX_SUPPLIER_ORDERS - 1 or random.random() > INCOMPLETE_DELIVERY:
                break
            stats["incomplete delivery"] += 1

    # pack order and send invoice happen at the same time
    pick_time = add_event(events, "Pick Items")
    parallel = []
    add_event(parallel, "Pack Order", after=pick_time)
    add_event(parallel, "Send Invoice", after=pick_time)
    parallel.sort(key=lambda event: event[1])
    events += parallel

    # the same courier team creates the label, ships and delivers the package
    courier = random.choice(RESOURCES["Logistics"])
    add_event(events, "Create Shipping Label", courier)
    hours = random.uniform(*DELIVERY_HOURS[courier])
    if random.random() < EXPRESS[segment]:
        stats["express " + segment] += 1
        ship_time = add_event(events, "Ship Express", courier)
        hours = hours / 2
    else:
        ship_time = add_event(events, "Ship Standard", courier)
    delivery_time = ship_time + timedelta(minutes=round(hours * 60))
    delivery_time = working_time(delivery_time, "Logistics")
    events.append(("Deliver Package", delivery_time, courier, "Logistics"))
    stats["hours " + courier] += (delivery_time - ship_time).total_seconds() / 3600
    stats["deliveries " + courier] += 1

    if random.random() < RETURNED:
        stats["returned"] += 1
        add_event(events, "Request Return")
        add_event(events, "Issue Refund")
    else:
        add_event(events, "Confirm Receipt")
    add_event(events, "Close Order")
    return events


def add_noise(events: list) -> list:
    """Adds a duplicate, a missing or two swapped events to an order according to the noise configurations.
    The first and the last event of an order are never changed.

    Parameters
    ----------
    events : list
        The events of the order.

    Returns
    -------
    list
        The events of the order with or without noise.
    """
    i = random.randint(1, len(events) - 3)
    r = random.random()
    if r < DUPLICATE_EVENT:
        stats["noise duplicate"] += 1
        events.insert(i, events[i])
    elif r < DUPLICATE_EVENT + MISSING_EVENT:
        stats["noise missing"] += 1
        del events[i]
    elif r < DUPLICATE_EVENT + MISSING_EVENT + SWAPPED_EVENTS:
        stats["noise swapped"] += 1
        # the timestamps stay in order, only the activities and resources are swapped
        a, b = events[i], events[i + 1]
        events[i] = (b[0], a[1], b[2], b[3])
        events[i + 1] = (a[0], b[1], a[2], a[3])
    return events


def main():
    """Generates the orders, writes them to the CSV file and prints the statistics of the dataset."""
    orders = []
    for _ in range(NUMBER_OF_ORDERS):
        segment = random.choices(SEGMENTS, SEGMENT_WEIGHTS)[0]
        value = round(random.lognormvariate(*ORDER_VALUE[segment]), 2)
        orders.append((segment, value, add_noise(create_order(segment))))
    # the order numbers are given by the time the orders are received
    orders.sort(key=lambda order: order[2][0][1])

    rows = []
    for number, (segment, value, events) in enumerate(orders, start=1001):
        for activity, time, resource, department in events:
            time = time.strftime("%Y-%m-%d %H:%M:%S")
            rows.append(
                [f"ORD-{number}", activity, time, resource, department, segment, value]
            )

    file_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "demo_webshop_orders.csv"
    )
    with open(file_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                "case_id",
                "activity",
                "timestamp",
                "resource",
                "department",
                "customer_segment",
                "order_value_eur",
            ]
        )
        writer.writerows(rows)

    variants = Counter(tuple(e[0] for e in events) for _, _, events in orders)
    parallel_happy_path = HAPPY_PATH.copy()
    parallel_happy_path[5], parallel_happy_path[6] = HAPPY_PATH[6], HAPPY_PATH[5]
    happy_paths = variants[tuple(HAPPY_PATH)] + variants[tuple(parallel_happy_path)]

    print("Orders:", len(orders))
    print("Events:", len(rows))
    print("Activities:", len(set(row[1] for row in rows)))
    print("Variants:", len(variants))
    print("Happy path:", happy_paths)
    for courier in RESOURCES["Logistics"]:
        average = stats["hours " + courier] / stats["deliveries " + courier]
        print(courier, "average delivery hours:", round(average, 1))
    for name, count in sorted(stats.items()):
        if not name.startswith(("hours", "deliveries")):
            print(name + ":", count)


if __name__ == "__main__":
    main()
