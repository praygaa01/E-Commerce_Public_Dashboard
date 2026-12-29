from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

DATA_DIR = Path(__file__).resolve().parent
PHOTO_BINS = [0, 1, 2, 3, 5, 20]
PHOTO_LABELS = ["1", "2", "3", "4-5", "6+"]

st.set_page_config(page_title="E-Commerce Public Dashboard", page_icon="🛒", layout="wide")


@st.cache_data
def load_data():
    customers = pd.read_csv(DATA_DIR / "customers_dataset.csv")
    products = pd.read_csv(DATA_DIR / "products_dataset.csv")
    order_items = pd.read_csv(DATA_DIR / "order_items_dataset.csv")

    # customer_id is new for every order; customer_unique_id identifies the person.
    customers = customers.drop_duplicates("customer_unique_id")

    items_sold = order_items.groupby("product_id").size().rename("items_sold").reset_index()
    products = products.merge(items_sold, on="product_id", how="inner")
    products = products.dropna(subset=["product_photos_qty"])
    products["photos"] = pd.cut(products["product_photos_qty"], PHOTO_BINS, labels=PHOTO_LABELS)
    return customers, products, len(order_items)


def bar_chart(labels, values, xlabel, ylabel, rotation=0, color="#2F6E9E", fmt="{:,.0f}"):
    fig, ax = plt.subplots(figsize=(10, 4.5))
    bars = ax.bar(labels, values, color=color)
    if len(values) <= 15:
        ax.bar_label(bars, labels=[fmt.format(v) for v in values], padding=3, fontsize=9)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.tick_params(axis="x", rotation=rotation)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)


customers, products, total_items = load_data()

st.title("🛒 E-Commerce Public Dashboard")
st.caption("Dicoding project by Sayfullah Baruna Prayoga · Brazilian e-commerce data")

c1, c2, c3 = st.columns(3)
c1.metric("Unique customers", f"{len(customers):,}")
c2.metric("Items sold", f"{total_items:,}")
c3.metric("States", customers["customer_state"].nunique())

st.sidebar.header("Filters")
top_n_states = st.sidebar.slider("Number of states", 1, customers["customer_state"].nunique(), 10)
top_n_cities = st.sidebar.slider("Number of cities", 1, 50, 10)

st.subheader("Which states have the most customers?")
states = customers["customer_state"].value_counts().head(top_n_states)
bar_chart(states.index, states.values, "State", "Unique customers")

st.subheader("Which cities have the most customers?")
cities = customers["customer_city"].value_counts().head(top_n_cities)
bar_chart(cities.index.str.title(), cities.values, "City", "Unique customers", rotation=45, color="#D9795D")

st.subheader("Do products with more photos sell more?")
photos = products.groupby("photos", observed=True)["items_sold"].mean()
bar_chart(photos.index.astype(str), photos.values, "Photos in the listing", "Average items sold per product", fmt="{:.2f}")
correlation = products["product_photos_qty"].corr(products["items_sold"], method="spearman")
st.write(
    f"Barely. The rank correlation between photo count and items sold is {correlation:.2f}, "
    "so photo count alone says almost nothing about how well a product sells."
)
