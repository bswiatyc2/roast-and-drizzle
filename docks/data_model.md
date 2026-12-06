For the DB wree going to need:
    1. Costomer table
    2. Order Table
    3. Product table
    4. Order_item table - juction_table of Product and Order


Costomer table:
    1. cus_id - 
        INT - the costomers id will serve as the PK must be unique
    2. cus_first_name 
        VARCHAR(20) - must have
    3. cus_last_name 
        VARCHAR(30) - must have
    4. cus_st_adress
        VARCHAR(100) must have
    5. cus_city - 
        VAR_CHAR(30) must have
    6. cus_state- 
        VARCHAR(50) must have
    7. cus_country-
         VARCHAR(100)  must have, default = USA
    8. cus_zip - 
        VARCHAR(10) must have
    9. cus_email - 
        VARCHAR(75) - must have, unique
    10. cus_phone_num
        VARCHAR(10) optional

Order Table:
    1. order_id - 
        INT serves as PK must be unique and present 
    2. order_cus - 
        Costomer.cus_id tracks who orderd
    3. order_paid - 
        Numeric(10, 2) - recorded in real time not as compilation from product plus quanitity from her can double check thogh throgh price history and quanitity
    4. order_date - 
        DATE - must have
    5. order_status - 
        VARCHAR(10) - must have - holds: "placed" → "in_progress" → "shipped" → "arrived"
    6. order_fulfillment - 
        VARCHAR(50) eather shipped or pickup
    7. order_shipping_cost - 
        numeric(10, 2) must be present
    8. order_stripe_id - 
        VARCHAR(50) - must be present 

Product table:
    1. prod_id - 
        INT - the product id - PK
    2. prod_label - 
        CHARECTERS - unique
    3. prod_descript - 
        CHARECTERS - must have, describes product to user put on webs as detail ex. sweet with a hint of ...
    4. prod_quntity - 
        INT - shows wether or not have - goes down by each order in order_item
    5. prod_price - 
        Numeric(10, 2) - must be present
    6. prod_image_url- 
        nullable false String(500) default = text"coming soon"

Order_item table:
    1. oi_order_id - 
        oreder.order_id 
    2. oi_prod_id - 
        product.prod_id 
    
    both togeter are a composit pk and must be unique

    3. oi_qunanity
        INT - must be present - minuses of of - product.prod_quantity
    4. oi_unit_price - 
        Numeric(10, 2) must be present 
    

RELASHINSHIPS - 
   1.  costomer (cus_id)  --> order (FK - costomer.cus_id)  1:M
   2. product (PK prod_id) --> Order_item (oi_prod_id FK product.prod_id)1:M
   3. order (PK order_id) --> Order_item (oi_order_id FK order.order_id)1:M


