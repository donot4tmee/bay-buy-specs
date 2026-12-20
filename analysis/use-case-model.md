# Use Case Model

TITLE: Development of a Web and Android local grocery marketplace using React, Kotlin, and Supabase for people and local businesses in Baybay City
TEAM: Baybay Local Commerce Team

## Diagram

```
# Use case diagram

## Use cases
A. Sign up or sign in with Google
B. Sign out
C. Manage user accounts and roles
D. Browse and search stores and products
E. Manage a business storefront
    e. Check business verification
    f. Show access error
F. Create and submit a single-business order
G. Choose order fulfillment
H. Process customer orders
I. View personal order status and history
J. Report a product listing
K. Review listing reports
L. Verify businesses
M. Manage product categories
N. View thresholded marketplace aggregates

## Actors
1. Customer
2. Guest
3. Local Business
4. System Administrator
5. Platform Administrator
6. Google Sign-In Service

## Generalizations

## Communications
1 -> {A, B, D, F, G, I, J}
2 -> D
3 -> {A, B, E, H, J}
4 -> {A, B, C}
A <- 6
5 -> {A, B, K, L, M, N}

## Relationships
E -> e
f <- E
F -> G

## Specifications
A:
- pre-condition: The customer or local business has started account access.
- post-condition: The user is signed in with an authenticated account.
- exception: If Google Sign-In does not authenticate the user, then show an authentication error on the account-access screen.
B:
- pre-condition: The user has an active account session.
- post-condition: The user's account session has ended.
- exception: If the session cannot be ended, then show a sign-out error on the account screen.
C:
- pre-condition: The system administrator is signed in and has account-management access.
- post-condition: The selected user account or role has been updated.
- exception: If an account change is not permitted, then show an access error on the account-management screen.
D:
- pre-condition: The customer or guest can access the public marketplace.
- post-condition: Matching public stores and products are displayed.
- exception: If no marketplace results match, then show an empty-results message on the discovery screen.
E:
- pre-condition: The local business is signed in.
- post-condition: The verified business's profile, product listings, or availability are updated.
- exception: If the business is not verified, then show an access error on the storefront-management screen.
F:
- pre-condition: The customer has selected products from one local business.
- post-condition: The submitted basket is recorded as an order for that business.
- exception: If the basket cannot be submitted, then show an order-submission error on the basket screen.
G:
- pre-condition: The customer is preparing an order.
- post-condition: The order has a pickup or supported delivery selection.
- exception: If the delivery area is unsupported, then show an unavailable-area message on the fulfillment screen.
H:
- pre-condition: The local business has an order to process.
- post-condition: The order reflects the business's selected processing status.
- exception: If the order cannot be updated, then show an order-update error on the business order screen.
I:
- pre-condition: The customer is signed in.
- post-condition: The customer sees the status and history of their own orders.
- exception: If the customer has no orders, then show an empty-order message on the order-history screen.
J:
- pre-condition: The customer or local business can view the product listing.
- post-condition: A report about the selected listing is available for administrator review.
- exception: If the report cannot be submitted, then show a report-submission error on the listing screen.
K:
- pre-condition: The platform administrator is signed in and reports are available.
- post-condition: The selected listing report has been reviewed.
- exception: If reports cannot be loaded, then show a report-loading error on the administration screen.
L:
- pre-condition: The platform administrator is signed in and a business is awaiting verification.
- post-condition: The business's verification status is recorded.
- exception: If the verification status cannot be saved, then show a verification error on the business-administration screen.
M:
- pre-condition: The platform administrator is signed in.
- post-condition: The product categories reflect the administrator's changes.
- exception: If a category change cannot be saved, then show a category-management error on the administration screen.
N:
- pre-condition: The platform administrator is signed in and aggregate data is available.
- post-condition: Only aggregates meeting the minimum-group threshold are displayed.
- exception: If the threshold is not met, then show no aggregate for that group on the analytics screen.

## Basic flow
A:
1. The customer or local business requests account access. -> The system opens Google Sign-In.
2. The user authenticates with Google. -> The system validates the identity and opens the account session.
B:
1. The user requests sign-out. -> The system ends the active account session.
C:
1. The system administrator opens account management. -> The system displays manageable user accounts.
2. The system administrator selects an account and changes its account status or role. -> The system saves the permitted change.
D:
1. The customer or guest opens marketplace discovery. -> The system displays public stores and products.
2. The user searches or selects a category or service area. -> The system displays matching results and public service areas.
E:
1. The local business opens storefront management. -> The system checks the business verification status.
2. The verified business changes its profile, product listings, or availability. -> The system saves the changes without publishing an exact address.
F:
1. The customer selects products from one local business. -> The system displays the basket.
2. The customer requests basket submission. -> The system validates the basket and starts order fulfillment selection.
3. The customer confirms the order. -> The system records it and displays an order confirmation.
G:
1. The customer chooses pickup or delivery. -> The system records the fulfillment choice.
2. The customer choosing delivery selects a supported service area. -> The system keeps any exact address private to the order.
H:
1. The local business opens an order. -> The system displays its order details and current status.
2. The business accepts, rejects, prepares, or completes the order. -> The system records the selected status.
3. The customer opens the order. -> The system displays the updated status.
I:
1. The customer opens order history. -> The system displays only that customer's orders and their statuses.
J:
1. The customer or local business selects a product listing and submits a report. -> The system records the report for administrator review.
K:
1. The platform administrator opens listing reports. -> The system displays reports for review.
2. The administrator reviews a report. -> The system records that the report was reviewed.
L:
1. The platform administrator opens a business record. -> The system displays its verification status.
2. The administrator records a verification decision. -> The system saves the business's verification status.
M:
1. The platform administrator opens category management. -> The system displays product categories.
2. The administrator changes the categories. -> The system saves the category changes.
N:
1. The platform administrator requests marketplace analytics. -> The system checks the minimum-group threshold and displays only qualifying aggregates.
```
