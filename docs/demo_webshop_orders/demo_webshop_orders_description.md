# Data Set Explanation

The demo data set is a synthetic event log of a fictional webshop. It contains 400 orders, from the moment an order is received until it is closed. All names and values are invented. The log also contains some errors and hidden patterns, see Noise and Bias in the statistics below.

## Columns

| Column | Description |
|---|---|
| case_id | Order number, e.g. ORD-1001. All events of one order have the same number |
| activity | Name of the step |
| timestamp | Date and time of the step |
| resource | Employee, team or system who did the step |
| department | Department of the resource |
| customer_segment | Type of customer: Standard, Premium or Business |
| order_value_eur | Value of the order in euros |

## The Webshop

Customers place their orders in the webshop, and the employees of the shop process them in the back office. Every time a step is finished, an event is written into the log. Steps done by the customer and automatic steps of the shop are logged with the resource "Webshop System".

| Department | Resource | Activities |
|---|---|---|
| Sales | Webshop System | Order Received, Update Payment Details, Close Order |
| Finance | Anna Huber, Markus Berger | Verify Payment, Send Invoice, Issue Refund |
| Warehouse | Jonas Bauer, Lukas Gruber, Sophie Wagner | Check Stock, Reserve Items, Receive Goods, Inspect Goods, Pick Items, Pack Order |
| Procurement | Elena Novak, Thomas Leitner | Order from Supplier |
| Logistics | Courier Team North, Courier Team South | Create Shipping Label, Ship Standard, Ship Express, Deliver Package |
| Customer Service | Laura Steiner, David Hofer | Contact Customer, Cancel Order, Confirm Receipt, Request Return |

## How an Order is Processed

The following steps show what happens to the orders, from the moment an order is placed until it is closed. The screens show where in the shop each event is created. All steps show the resulting rows of the example order ORD-1018.

The steps only show the general workflow and the most important special cases, not every possible path. The log contains 63 different paths, see the statistics below.
