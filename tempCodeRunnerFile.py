data=df,
    y="Page_URL",
    order=df["Page_URL"].value_counts().index,
    palette="viridis"