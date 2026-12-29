# E-Commerce Public Dashboard

An interactive Streamlit dashboard that explores where customers live and whether product photos relate to sales, using public Brazilian e-commerce data. Built as a Dicoding data analysis project.

![Dashboard](images/dashboard.png)

## Key findings

1. **Customers are concentrated in three states.** São Paulo (SP), Rio de Janeiro (RJ) and Minas Gerais (MG) hold about 67% of the 96,096 unique customers. SP alone holds 42%.
2. **São Paulo is the largest city by far**, with 14,971 customers, more than twice as many as Rio de Janeiro (6,611).
3. **More photos barely relate to more sales.** The rank correlation between a product's photo count and its items sold is 0.02.

## Dataset

Four tables from the Brazilian E-Commerce Public Dataset by Olist:

| File | Rows | Content |
|---|---:|---|
| `customers_dataset.csv` | 99,441 | Customer ID, city and state |
| `order_items_dataset.csv` | 112,650 | Products in each order, price and freight |
| `products_dataset.csv` | 32,951 | Category, photo count, size and weight |
| `sellers_dataset.csv` | 3,095 | Seller location (not used in the dashboard) |

`customer_id` changes with every order, so customers are counted by `customer_unique_id`.

## Run it

```bash
git clone https://github.com/praygaa01/E-Commerce_Public_Dashboard.git
cd E-Commerce_Public_Dashboard
pip install -r requirements.txt
streamlit run dashboard.py
```

**Tools:** Python, pandas, Matplotlib, Streamlit
