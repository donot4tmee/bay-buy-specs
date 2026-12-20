# Project Estimation (COSMIC)

TITLE: Development of a Web and Android local grocery marketplace using React, Kotlin, and Supabase for people and local businesses in Baybay City
TEAM: Baybay Local Commerce Team

## Estimate

```
# Project Estimation (Target)
Bay-Buy

## Data List
Data Group
Accounts
Businesses
Products
Orders
Listing Reports
Product Categories

## Process List
Process,Functional Process,Layer,Trigger,User
Sign up or sign in with Google,Sign up,,Customer or local business creates an account through Google,Customer or Local Business
Sign up or sign in with Google,Sign in,,Customer or local business authenticates through Google,Customer or Local Business
Sign out,End account session,,Authenticated user requests sign-out,Customer or Local Business or Administrator
Manage user accounts and roles,Manage account and role,,System administrator changes an account or role,System Administrator
Browse and search stores and products,Browse marketplace,,Customer or guest opens marketplace discovery,Customer or Guest
Browse and search stores and products,Search catalog,,Customer or guest selects a category or service area,Customer or Guest
Manage a business storefront,Manage storefront data,,Local business updates profile products or availability,Local Business
  Manage a business storefront: Check business verification,Check business status,,Local business opens storefront management,Local Business
  Manage a business storefront: Show access error,Present access denial,,System denies storefront management for an unverified business,Local Business
Create and submit a single-business order,Submit one-business order,,Customer confirms a basket,Customer
Choose order fulfillment,Set order fulfillment,,Customer selects pickup or delivery and a service area,Customer
Process customer orders,View order for processing,,Local business opens an order,Local Business
Process customer orders,Accept order,,Local business accepts an order,Local Business
Process customer orders,Reject order,,Local business rejects an order,Local Business
Process customer orders,Prepare order,,Local business prepares an accepted order,Local Business
Process customer orders,Complete order,,Local business completes an order,Local Business
View personal order status and history,View order status,,Customer opens an order,Customer
View personal order status and history,View order history,,Customer opens order history,Customer
Report a product listing,Submit listing report,,Customer or local business submits a report,Customer or Local Business
Review listing reports,List reports,,Platform administrator opens listing reports,Platform Administrator
Review listing reports,Review report,,Platform administrator reviews a listing report,Platform Administrator
Verify businesses,View business verification,,Platform administrator opens a business record,Platform Administrator
Verify businesses,Record verification decision,,Platform administrator records a verification decision,Platform Administrator
Manage product categories,List categories,,Platform administrator opens category management,Platform Administrator
Manage product categories,Change categories,,Platform administrator changes product categories,Platform Administrator
View thresholded marketplace aggregates,View qualifying aggregates,,Platform administrator requests marketplace analytics,Platform Administrator

## Movement List
Process,Functional Process,Movement,Data Group
Sign up or sign in with Google,Sign up,Entry,Accounts
Sign up or sign in with Google,Sign up,Write,Accounts
Sign up or sign in with Google,Sign up,Exit,Accounts
Sign up or sign in with Google,Sign in,Entry,Accounts
Sign up or sign in with Google,Sign in,Read,Accounts
Sign up or sign in with Google,Sign in,Exit,Accounts
Sign out,End account session,Entry,Accounts
Sign out,End account session,Exit,Accounts
Manage user accounts and roles,Manage account and role,Entry,Accounts
Manage user accounts and roles,Manage account and role,Read,Accounts
Manage user accounts and roles,Manage account and role,Write,Accounts
Manage user accounts and roles,Manage account and role,Exit,Accounts
Browse and search stores and products,Browse marketplace,Entry,Businesses
Browse and search stores and products,Browse marketplace,Read,Businesses
Browse and search stores and products,Browse marketplace,Read,Products
Browse and search stores and products,Browse marketplace,Exit,Businesses
Browse and search stores and products,Browse marketplace,Exit,Products
Browse and search stores and products,Search catalog,Entry,Product Categories
Browse and search stores and products,Search catalog,Entry,Businesses
Browse and search stores and products,Search catalog,Read,Businesses
Browse and search stores and products,Search catalog,Read,Products
Browse and search stores and products,Search catalog,Exit,Businesses
Browse and search stores and products,Search catalog,Exit,Products
Manage a business storefront,Manage storefront data,Entry,Businesses
Manage a business storefront,Manage storefront data,Entry,Products
Manage a business storefront,Manage storefront data,Read,Businesses
Manage a business storefront,Manage storefront data,Write,Businesses
Manage a business storefront,Manage storefront data,Write,Products
Manage a business storefront,Manage storefront data,Exit,Businesses
Manage a business storefront,Manage storefront data,Exit,Products
  Manage a business storefront: Check business verification,Check business status,Entry,Businesses
  Manage a business storefront: Check business verification,Check business status,Read,Businesses
  Manage a business storefront: Check business verification,Check business status,Exit,Businesses
  Manage a business storefront: Show access error,Present access denial,Entry,Businesses
  Manage a business storefront: Show access error,Present access denial,Exit,Businesses
Create and submit a single-business order,Submit one-business order,Entry,Orders
Create and submit a single-business order,Submit one-business order,Read,Businesses
Create and submit a single-business order,Submit one-business order,Read,Products
Create and submit a single-business order,Submit one-business order,Write,Orders
Create and submit a single-business order,Submit one-business order,Exit,Orders
Choose order fulfillment,Set order fulfillment,Entry,Orders
Choose order fulfillment,Set order fulfillment,Read,Businesses
Choose order fulfillment,Set order fulfillment,Write,Orders
Choose order fulfillment,Set order fulfillment,Exit,Orders
Process customer orders,View order for processing,Entry,Orders
Process customer orders,View order for processing,Read,Orders
Process customer orders,View order for processing,Exit,Orders
Process customer orders,Accept order,Entry,Orders
Process customer orders,Accept order,Read,Orders
Process customer orders,Accept order,Write,Orders
Process customer orders,Accept order,Exit,Orders
Process customer orders,Reject order,Entry,Orders
Process customer orders,Reject order,Read,Orders
Process customer orders,Reject order,Write,Orders
Process customer orders,Reject order,Exit,Orders
Process customer orders,Prepare order,Entry,Orders
Process customer orders,Prepare order,Read,Orders
Process customer orders,Prepare order,Write,Orders
Process customer orders,Prepare order,Exit,Orders
Process customer orders,Complete order,Entry,Orders
Process customer orders,Complete order,Read,Orders
Process customer orders,Complete order,Write,Orders
Process customer orders,Complete order,Exit,Orders
View personal order status and history,View order status,Entry,Orders
View personal order status and history,View order status,Read,Orders
View personal order status and history,View order status,Exit,Orders
View personal order status and history,View order history,Entry,Orders
View personal order status and history,View order history,Read,Orders
View personal order status and history,View order history,Exit,Orders
Report a product listing,Submit listing report,Entry,Listing Reports
Report a product listing,Submit listing report,Read,Businesses
Report a product listing,Submit listing report,Read,Products
Report a product listing,Submit listing report,Write,Listing Reports
Report a product listing,Submit listing report,Exit,Listing Reports
Review listing reports,List reports,Entry,Listing Reports
Review listing reports,List reports,Read,Listing Reports
Review listing reports,List reports,Exit,Listing Reports
Review listing reports,Review report,Entry,Listing Reports
Review listing reports,Review report,Read,Listing Reports
Review listing reports,Review report,Write,Listing Reports
Review listing reports,Review report,Exit,Listing Reports
Verify businesses,View business verification,Entry,Businesses
Verify businesses,View business verification,Read,Businesses
Verify businesses,View business verification,Exit,Businesses
Verify businesses,Record verification decision,Entry,Businesses
Verify businesses,Record verification decision,Read,Businesses
Verify businesses,Record verification decision,Write,Businesses
Verify businesses,Record verification decision,Exit,Businesses
Manage product categories,List categories,Entry,Product Categories
Manage product categories,List categories,Read,Product Categories
Manage product categories,List categories,Exit,Product Categories
Manage product categories,Change categories,Entry,Product Categories
Manage product categories,Change categories,Read,Product Categories
Manage product categories,Change categories,Write,Product Categories
Manage product categories,Change categories,Exit,Product Categories
View thresholded marketplace aggregates,View qualifying aggregates,Entry,Product Categories
View thresholded marketplace aggregates,View qualifying aggregates,Read,Products
View thresholded marketplace aggregates,View qualifying aggregates,Read,Businesses
View thresholded marketplace aggregates,View qualifying aggregates,Exit,Product Categories
```
