import streamlit as st
import pandas as pd


# ==========================================================
# DAY 1 — PAGE SETTINGS
# ==========================================================

st.set_page_config(
    page_title="Where Should I Eat?",
    page_icon="🍽️",
    layout="wide"
)


# ==========================================================
# DAY 1 — TITLE
# ==========================================================

st.title("🍽️ Where Should I Eat?")

st.write(
    "Find restaurants according to your preferences."
)


# ==========================================================
# DAY 1 — LOAD DATA
# ==========================================================

df = pd.read_csv("restraunts.csv")

# ==========================================================
# DAY 1 — SHOW ORIGINAL DATA
# ==========================================================

st.subheader("Original Restaurant Data")

st.dataframe(df)

# ==========================================================
# DAY 2 — CLEAN DATA
# ==========================================================

df = df.drop_duplicates()

df = df.dropna(
    subset = [
        "Restaurant Name",
        "City",
        "Cuisine",
        "Rating",
        "Cost for Two"
    ]

)

# ==========================================================
# DAY 2 — SHOW CLEANED DATA
# ==========================================================
st.subheader("Cleaned Restaurant Data")

st.dataframe(df)

# ==========================================================
# DAY 3 — SIDEBAR FILTERS
# ==========================================================

st.sidebar.header("🔎 Find Your Restaurant")


# ----------------------------------------------------------
# CITY FILTER
# ----------------------------------------------------------

city = st.sidebar(
    "Choose City",
    ["All"] + sorted(df["City"].unique().tolist())
)

# ----------------------------------------------------------
# CUISINE FILTER
# ----------------------------------------------------------

cuisine = st.sidebar.selectbox(
    "Choose Cuisine",
    ["All"] + sorted(df["Cuisine"].unique().tolist())
)


# ----------------------------------------------------------
# MAXIMUM BUDGET FILTER
# ----------------------------------------------------------

max_budget = st.sidebar.slider(
    "Maximum Budget",
    min = int(df["Cost for 2"].min()),
    max = int(df["Cost for 2"].max()),
    value = int(df["Cost for 2"].max())
)

# ----------------------------------------------------------
# MINIMUM RATING FILTER
# ----------------------------------------------------------

min_rating = st.sidebar.slider(
    "Ratings",
    min_rating = float(df["Ratings"].min()),
    max_rating = float(df["Ratings"].min()),
    value  = float(df["Ratings"].min()),
    step = 0.1
)


# ==========================================================
# DAY 3 — APPLY BUDGET + RATING FILTERS
# ==========================================================

filtered = df[
    (df["Cost for 2"]<= max_budget)&
    (df["Ratings"]>= min_rating)
]


# ==========================================================
# DAY 3 — APPLY CITY FILTER
# ==========================================================

if city != "All":
    filtered_df = filtered[
        filtered["City"] == city
    ]


# ==========================================================
# DAY 3 — APPLY CUISINE FILTER
# ==========================================================

if cuisine != "All":

    filtered_df = filtered_df[
        filtered_df["Cuisine"] == cuisine
    ]


# ==========================================================
# DAY 3 — SHOW FILTERED RESULTS
# ==========================================================

st.subheader("🍽️ Restaurants Matching Your Preferences")


st.write(
    f"Found**{len(filtered_df)}restaurants**."
)
st.dataframe(filtered_df)

st.subheader("🏆 Top 10 Best Restaurants")

top_10 = filtered_df.sort_values(
    by = ["Rating", "Values"]
    ascending = [False,False]
).head(10)

st.dataframe(top_10)

# ==========================================================
# DAY 4 — RESTAURANT RATING ANALYSIS
# ==========================================================
st.subheader ("📊 Restaurant Rating Analysis")

if filtered_df.empty:
    st.warning ("No restaurants available for analysis.")
else:
    rating_counts = (
        filtered_df["Rating"]
        .value_counts()
        .sort_index()
    )
    st.bar_chart(rating_counts)

    st.write(
        "This chart shows how many restaurants "
        "have each rating."
    )

# ==========================================================
# DAY 5 — CUISINE-WISE RATING
# ==========================================================

st.subheader("🍜 Average Rating by Cuisine")

if not filtered_df.empty:
    cuisine_rating = (
        filtered_df.groupby("Cuisine")["Rating"].mean().sort_values(ascending = False)

    )

st.bar_chart(cuisine_rating)

st.write("Average ratings for different cuisines:")

st.dataframe(
    cuisine_rating.reset_index(),
    use_container_width = True
)

# ==========================================================
# DAY 6 — BUDGET-FRIENDLY RESTAURANTS
# ==========================================================

st.subheader("💰 Budget-Friendly Restaurants")

if not filtered_df.empty:
    budget_restaurants = (
        filtered_df.sort_values(
            by = ["Cost for Two", "Rating"],
            ascending=[True, False]   
        )
        .head(10)
    )

    st.dataframe(
        budget_restaurants,
        use use_container_width= True
    )
else:
    st.info("No restaurants match your filters.")




















