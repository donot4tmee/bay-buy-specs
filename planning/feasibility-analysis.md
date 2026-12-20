# Feasibility Analysis

TITLE: Development of a Web and Android local grocery marketplace using React, Kotlin, and Supabase for people and local businesses in Baybay City
TEAM: Baybay Local Commerce Team

## Items

```csv
# Current MVP has no approved price or revenue feature; modeled inflows are therefore zero and no payback occurs.
# Required Conservative + Default baseline: estimated Year 0 investment PHP 15000; 10% NPV approximately -PHP 2855996.
# Conservative + Conventional is the least-cost tested scenario, but still has no payback; higher growth tolerances add costs.
# Slower adoption or lower prices still yield zero inflows; a delayed launch also cannot produce payback without monetization.
# Assumes one proponent performs Technical Lead duties, uses own devices until replacement, and works remotely.
# A one-person Conservative team is already lean; adding roles increases costs and worsens NPV.
# DTI city-scope business-name registration is PHP 530 and valid for five years; BIR stopped collecting its PHP 500 annual fee in 2024.
# Supabase Free is assumed for the MVP; its projects pause after a week inactive. Pro starts at USD 25 monthly and is not included.
Type,Category,Item,Description,Value per Year,From Year,Thru Year,Stable,Staff
Outflow,"Taxes, Insurance, and Other Fees","Taxes, duties, and licenses","Startup reserve includes DTI city-scope fee of PHP 530; remaining local startup fees are unverified.",15000,0,0,Yes,
Outflow,"Taxes, Insurance, and Other Fees","Taxes, duties, and licenses","Estimated annual Baybay local permit and inspection renewals; confirm the current assessment.",7500,1,10,Yes,
Outflow,"Taxes, Insurance, and Other Fees","Taxes, duties, and licenses","DTI city-scope business-name renewal after its five-year validity; PHP 500 fee plus PHP 30 DST.",530,5,5,Yes,
Outflow,Personnel Services,Honoraria,"One proponent; PHP 8000 monthly for the first three operating years.",96000,1,3,Yes,
Outflow,Labor and Wages,"Labor and wages [salary item: list its Staff; leave Value per Year empty]","One proponent modeled as Technical Lead; full salary begins in Year 4 at the STAFF rate of PHP 54000 monthly.",,4,10,Yes,Technical Lead
Outflow,Operating Expenses,Others,"PHP 1000 monthly reserve for domain and off-site backups; Supabase Free assumed, paid upgrade excluded.",12000,1,10,No,
Outflow,Operating Expenses,Advertising,"Low-cost digital and community promotion allowance of PHP 500 monthly from launch.",6000,1,10,No,
Outflow,Equipment and Machinery,ICT equipment,"Replace the proponent's own development device in Year 4.",45000,4,4,Yes,
Outflow,Equipment and Machinery,ICT equipment,"Replace the development device again in Year 8, four years after the previous replacement.",45000,8,8,Yes,
```
