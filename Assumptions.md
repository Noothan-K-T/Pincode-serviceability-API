# Assumptions

1. Duplicate pincode:
   Pincode 411001 contains conflicting COD permissions. I decided to reject this pincode as ambiguous and return HTTP 409 rather than arbitrarily selecting a record.

2. Missing max_cod:
   Pincode 411045 (CSV row 29) has no maximum COD value. I decided to deny COD because the maximum permitted amount
   cannot be verified.

3. Serviceability and COD conflict:
   Pincode 560999 (CSV row 30) is marked unserviceable even though COD is marked Y. I decided that serviceability
   takes priority, so COD will also be false.

4. COD amount boundary:
   I decided that an order amount equal to max_cod is allowed.Therefore, the comparison uses less than or equal to.

5. Unknown pincode:
   I decided to return HTTP 404 when a pincode is not found in the supplied CSV.

6. Input validation:
   I decided to accept only six-digit pincodes and non-negative numeric COD amounts. Invalid inputs return HTTP 400.
