# Business Requirements

TITLE: Development of a Web and Android local grocery marketplace using React, Kotlin, and Supabase for people and local businesses in Baybay City
TEAM: Baybay Local Commerce Team

## Requirements

```
# Requirements Determination

## User Requirements
1. The users can sign up, sign in, and sign out securely using Google Sign-In.
2. Administrators can manage user accounts and assign roles.
3. Customers and guests can browse and search stores and products by category and Baybay service area without seeing per-user activity trails or public reputation scores.
4. Verified local businesses can manage their store profiles, product listings, and inventory availability.
5. Customers can create and submit a basket containing products from one local business.
6. Customers can choose pickup or delivery within a supported service area for an order.
7. Local businesses can accept, reject, prepare, and complete customer orders.
8. Customers can view the status and history of their own orders.
9. Users can report unsafe, misleading, or inappropriate product listings.
10. Platform administrators can review reports, verify businesses, manage categories, and view thresholded aggregate analytics.
---
-1. The system will synchronize client data using UUID identities, soft deletion, dirty-row tracking, and last-write-wins.
-2. The system will retain account and order data only for documented operational and legal periods, which must be defined before implementation.
-3. The system will provide system-administrator controls for configuration, backups, retention, privacy controls, and emergency overrides.
-4. The app will defer online payment processing, driver dispatch, multi-business baskets, coupons, loyalty rewards, public ratings, and route optimization until the core marketplace is validated.

## Functional Requirements
1. Authentication: The system shall allow the users to sign up, sign in, and sign out securely using Google Sign-In, enforce least-privilege access by assigned roles on the server, and not sell personal data without explicit consent, a declared legitimate purpose, and a lawful basis.
2. Account Management: The system shall allow the users to create, edit, deactivate, and assign roles to user accounts through administrator controls.
3. Marketplace Discovery: The system shall allow the users to browse and search public stores and products by category and Baybay service area while showing service areas instead of exact addresses and not exposing per-user activity trails or public reputation scores.
4. Storefront Management: The system shall allow the users to manage a verified business's profile, product listings, and inventory availability without publishing exact addresses.
5. Basket Creation: The system shall allow the users to create a basket containing products from only one local business.
5. Order Submission: The system shall allow the users to submit a basket as an order to its local business.
6. Fulfillment Selection: The system shall allow the users to choose pickup or delivery in a supported service area and keep exact addresses private order data.
7. Order Processing: The system shall allow the users to accept, reject, prepare, or complete orders for their verified business.
8. Order History: The system shall allow the users to view the status and history of only their own orders.
9. Listing Reports: The system shall allow the users to report unsafe, misleading, or inappropriate product listings for administrator review.
10. Marketplace Administration: The system shall allow the users to review listing reports, verify businesses, and manage product categories through platform-administrator controls.
10. Aggregate Analytics: The system shall allow the users to view marketplace aggregates only when the minimum-group threshold is met and without exposing exact addresses or per-user activity trails.
```
