## Statistics

### Overview

| | |
|---|---|
| Cases (orders) | 400 |
| Events | 5,228 |
| Activities | 21 |
| Variants (different paths) | 63 |
| Time span | March - July 2025 |

### Happy Path

The happy path is the normal case where nothing goes wrong: the payment works, all items are in stock, the order is shipped with standard shipping and the customer keeps it:
"Order Received" → "Verify Payment" → "Check Stock" → "Reserve Items" → "Pick Items" → "Pack Order" / "Send Invoice" → "Create Shipping Label" → "Ship Standard" → "Deliver Package" → "Confirm Receipt" → "Close Order"

"Pack Order" and "Send Invoice" happen at the same time, so "Pack Order" can be logged before or after "Send Invoice". 122 orders (30.5%) follow the happy path.

### Most Frequent Variants

A variant is one exact sequence of steps. These five variants cover more than half of all orders.

| Orders | Variant |
|---|---|
| 82 | Happy path |
| 40 | Happy path, but "Send Invoice" is logged before "Pack Order" |
| 36 | Happy path, but with "Ship Express" instead of "Ship Standard" |
| 29 | Like the one above, but "Send Invoice" is logged before "Pack Order" |
| 27 | Happy path, but the items are ordered from a supplier instead of being reserved |

### Special Cases

These paths are less frequent than the happy path, but they are a correct part of the process.

| Case | Orders | What happens |
|---|---|---|
| Payment failed, details updated | 18 | Customer Service contacts the customer, the customer updates the payment details and the payment is verified again |
| Payment failed, order cancelled | 9 | Customer Service contacts the customer and cancels the order. The order ends here |
| Items not in stock | 137 | The items are ordered from a supplier, received and inspected before they can be picked |
| Incomplete delivery | 26 | The supplier did not deliver everything, so the items are ordered again |
| Return | 74 | The customer sends the order back and gets a refund |

### Noise

Noise means errors in the log, like they can happen in real systems. 25 orders (6.25%) contain one such error.

| Noise | Orders | What happens | Example |
|---|---|---|---|
| Duplicate event | 9 | A step is logged twice | "Create Shipping Label" twice in ORD-1121, ORD-1190 and ORD-1293 |
| Missing event | 10 | A step was done, but not logged | "Deliver Package" missing in ORD-1092 and ORD-1399 |
| Swapped events | 6 | Two steps are logged in the wrong order | "Ship Standard" before "Create Shipping Label" in ORD-1318 and ORD-1350 |

### Bias

The data contains two hidden patterns that can be found by filtering the log.

| Bias | Data |
|---|---|
| "Premium" customers choose express shipping more often | Orders shipped express: Premium 74.8%, Business 36.4%, Standard 17.1% |
| "Courier Team South" delivers slower than "Courier Team North" | Average time from shipping to delivery: North 24.6 hours, South 52.1 hours |
