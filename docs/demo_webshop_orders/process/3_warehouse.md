### 3. Warehouse

The warehouse checks if all items are in stock ("Check Stock"). If they are, they are reserved for the order ("Reserve Items"). Then the items are picked ("Pick Items"). After that, the warehouse packs the order ("Pack Order") and Finance sends the invoice ("Send Invoice"). These two steps happen at the same time, so "Pack Order" can be logged before or after "Send Invoice".

Special cases: if items are missing, Procurement orders them from a supplier ("Order from Supplier"). The warehouse receives the goods ("Receive Goods") and inspects them ("Inspect Goods"). If the delivery is incomplete, the items are ordered again.
