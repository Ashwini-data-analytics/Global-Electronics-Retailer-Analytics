-- Table: public.customers

-- DROP TABLE IF EXISTS public.customers;

CREATE TABLE IF NOT EXISTS public.customers
(
    customerkey integer NOT NULL,
    gender character varying(10) COLLATE pg_catalog."default",
    name character varying(100) COLLATE pg_catalog."default",
    city character varying(100) COLLATE pg_catalog."default",
    state_code character varying(100) COLLATE pg_catalog."default",
    state character varying(100) COLLATE pg_catalog."default",
    zip_code character varying(20) COLLATE pg_catalog."default",
    country character varying(100) COLLATE pg_catalog."default",
    continent character varying(50) COLLATE pg_catalog."default",
    birthday date,
    CONSTRAINT customers_pkey PRIMARY KEY (customerkey)
)

TABLESPACE pg_default;

ALTER TABLE IF EXISTS public.customers
    OWNER to postgres;

ALTER TABLE IF EXISTS public.customers
    ALTER COLUMN customerkey
    SET (pg_attver=30377176);

ALTER TABLE IF EXISTS public.customers
    ALTER COLUMN gender
    SET (pg_attver=30377176);

ALTER TABLE IF EXISTS public.customers
    ALTER COLUMN name
    SET (pg_attver=30377176);

ALTER TABLE IF EXISTS public.customers
    ALTER COLUMN city
    SET (pg_attver=30377176);

ALTER TABLE IF EXISTS public.customers
    ALTER COLUMN state_code
    SET (pg_attver=36922352);

ALTER TABLE IF EXISTS public.customers
    ALTER COLUMN state
    SET (pg_attver=36922352);

ALTER TABLE IF EXISTS public.customers
    ALTER COLUMN zip_code
    SET (pg_attver=36922352);

ALTER TABLE IF EXISTS public.customers
    ALTER COLUMN country
    SET (pg_attver=36922352);

ALTER TABLE IF EXISTS public.customers
    ALTER COLUMN continent
    SET (pg_attver=36922352);

ALTER TABLE IF EXISTS public.customers
    ALTER COLUMN birthday
    SET (pg_attver=36922352);


-- Table: public.products

-- DROP TABLE IF EXISTS public.products;

CREATE TABLE IF NOT EXISTS public.products
(
    productkey integer NOT NULL,
    product_name character varying(200) COLLATE pg_catalog."default",
    brand character varying(100) COLLATE pg_catalog."default",
    color character varying(50) COLLATE pg_catalog."default",
    unit_cost_usd numeric(12,2),
    unit_price_usd numeric(12,2),
    subcategorykey integer,
    subcategory character varying(100) COLLATE pg_catalog."default",
    categorykey integer,
    category character varying(100) COLLATE pg_catalog."default",
    CONSTRAINT products_pkey PRIMARY KEY (productkey)
)

TABLESPACE pg_default;

ALTER TABLE IF EXISTS public.products
    OWNER to postgres;

ALTER TABLE IF EXISTS public.products
    ALTER COLUMN productkey
    SET (pg_attver=30588816);

ALTER TABLE IF EXISTS public.products
    ALTER COLUMN product_name
    SET (pg_attver=30588816);

ALTER TABLE IF EXISTS public.products
    ALTER COLUMN brand
    SET (pg_attver=30588816);

ALTER TABLE IF EXISTS public.products
    ALTER COLUMN color
    SET (pg_attver=30588816);

ALTER TABLE IF EXISTS public.products
    ALTER COLUMN unit_cost_usd
    SET (pg_attver=30588816);

ALTER TABLE IF EXISTS public.products
    ALTER COLUMN unit_price_usd
    SET (pg_attver=30588816);

ALTER TABLE IF EXISTS public.products
    ALTER COLUMN subcategorykey
    SET (pg_attver=30588816);

ALTER TABLE IF EXISTS public.products
    ALTER COLUMN subcategory
    SET (pg_attver=30588816);

ALTER TABLE IF EXISTS public.products
    ALTER COLUMN categorykey
    SET (pg_attver=30588816);

ALTER TABLE IF EXISTS public.products
    ALTER COLUMN category
    SET (pg_attver=30588816);


-- Table: public.sales

-- DROP TABLE IF EXISTS public.sales;

CREATE TABLE IF NOT EXISTS public.sales
(
    order_number character varying(50) COLLATE pg_catalog."default" NOT NULL,
    line_item integer NOT NULL,
    order_date date,
    delivery_date date,
    customerkey integer,
    storekey integer,
    productkey integer,
    quantity integer,
    currency_code character varying(3) COLLATE pg_catalog."default",
    CONSTRAINT sales_pkey PRIMARY KEY (order_number, line_item),
    CONSTRAINT sales_customerkey_fkey FOREIGN KEY (customerkey)
        REFERENCES public.customers (customerkey) MATCH SIMPLE
        ON UPDATE NO ACTION
        ON DELETE NO ACTION,
    CONSTRAINT sales_order_date_currency_code_fkey FOREIGN KEY (order_date, currency_code)
        REFERENCES public.exchange_rates (date, currency) MATCH SIMPLE
        ON UPDATE NO ACTION
        ON DELETE NO ACTION,
    CONSTRAINT sales_productkey_fkey FOREIGN KEY (productkey)
        REFERENCES public.products (productkey) MATCH SIMPLE
        ON UPDATE NO ACTION
        ON DELETE NO ACTION,
    CONSTRAINT sales_storekey_fkey FOREIGN KEY (storekey)
        REFERENCES public.stores (storekey) MATCH SIMPLE
        ON UPDATE NO ACTION
        ON DELETE NO ACTION
)

TABLESPACE pg_default;

ALTER TABLE IF EXISTS public.sales
    OWNER to postgres;

ALTER TABLE IF EXISTS public.sales
    ALTER COLUMN order_number
    SET (pg_attver=30955976);

ALTER TABLE IF EXISTS public.sales
    ALTER COLUMN line_item
    SET (pg_attver=30955976);

ALTER TABLE IF EXISTS public.sales
    ALTER COLUMN order_date
    SET (pg_attver=30955976);

ALTER TABLE IF EXISTS public.sales
    ALTER COLUMN delivery_date
    SET (pg_attver=30955976);

ALTER TABLE IF EXISTS public.sales
    ALTER COLUMN customerkey
    SET (pg_attver=30955976);

ALTER TABLE IF EXISTS public.sales
    ALTER COLUMN storekey
    SET (pg_attver=30955976);

ALTER TABLE IF EXISTS public.sales
    ALTER COLUMN productkey
    SET (pg_attver=30955976);

ALTER TABLE IF EXISTS public.sales
    ALTER COLUMN quantity
    SET (pg_attver=30955976);

ALTER TABLE IF EXISTS public.sales
    ALTER COLUMN currency_code
    SET (pg_attver=30955976);


-- Table: public.stores

-- DROP TABLE IF EXISTS public.stores;

CREATE TABLE IF NOT EXISTS public.stores
(
    storekey integer NOT NULL,
    country character varying(100) COLLATE pg_catalog."default",
    state character varying(100) COLLATE pg_catalog."default",
    square_meters numeric(12,2),
    open_date date,
    CONSTRAINT stores_pkey PRIMARY KEY (storekey)
)

TABLESPACE pg_default;

ALTER TABLE IF EXISTS public.stores
    OWNER to postgres;

ALTER TABLE IF EXISTS public.stores
    ALTER COLUMN storekey
    SET (pg_attver=30765392);

ALTER TABLE IF EXISTS public.stores
    ALTER COLUMN country
    SET (pg_attver=30765392);

ALTER TABLE IF EXISTS public.stores
    ALTER COLUMN state
    SET (pg_attver=30765392);

ALTER TABLE IF EXISTS public.stores
    ALTER COLUMN square_meters
    SET (pg_attver=30765392);

ALTER TABLE IF EXISTS public.stores
    ALTER COLUMN open_date
    SET (pg_attver=30765392);


-- Table: public.exchange_rates

-- DROP TABLE IF EXISTS public.exchange_rates;

CREATE TABLE IF NOT EXISTS public.exchange_rates
(
    date date NOT NULL,
    currency character varying(3) COLLATE pg_catalog."default" NOT NULL,
    exchange numeric(18,6),
    CONSTRAINT exchange_rates_pkey PRIMARY KEY (date, currency)
)

TABLESPACE pg_default;

ALTER TABLE IF EXISTS public.exchange_rates
    OWNER to postgres;

ALTER TABLE IF EXISTS public.exchange_rates
    ALTER COLUMN date
    SET (pg_attver=30895000);

ALTER TABLE IF EXISTS public.exchange_rates
    ALTER COLUMN currency
    SET (pg_attver=30895000);

ALTER TABLE IF EXISTS public.exchange_rates
    ALTER COLUMN exchange
    SET (pg_attver=30895000);


-- Table: public.api_exchange_rates

-- DROP TABLE IF EXISTS public.api_exchange_rates;

CREATE TABLE IF NOT EXISTS public.api_exchange_rates
(
    currency character varying(3) COLLATE pg_catalog."default",
    exchange_rate numeric(18,6),
    base_currency character varying(3) COLLATE pg_catalog."default",
    rate_date date,
    CONSTRAINT unique_api_exchange_rate UNIQUE (rate_date, base_currency, currency)
)

TABLESPACE pg_default;

ALTER TABLE IF EXISTS public.api_exchange_rates
    OWNER to postgres;

ALTER TABLE IF EXISTS public.api_exchange_rates
    ALTER COLUMN currency
    SET (pg_attver=50521168);

ALTER TABLE IF EXISTS public.api_exchange_rates
    ALTER COLUMN exchange_rate
    SET (pg_attver=50521168);

ALTER TABLE IF EXISTS public.api_exchange_rates
    ALTER COLUMN base_currency
    SET (pg_attver=50521168);

ALTER TABLE IF EXISTS public.api_exchange_rates
    ALTER COLUMN rate_date
    SET (pg_attver=50521168);	

	

	