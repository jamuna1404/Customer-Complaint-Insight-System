import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

def generate_insights(df):
    """
    Performs clustering on cleaned text and generates a structured summary table.
    """
    # 1. Safety Check & Copy
    df = df.copy()
    if 'cleaned_complaint' not in df.columns:
        # Fallback in case preprocessing failed to create the column
        return pd.DataFrame({"Error": ["Cleaned data column missing"]})

    # 2. Vectorization
    # max_df=0.95 removes words appearing in almost all documents
    # min_df=2 ignores words that appear only once
    tfidf = TfidfVectorizer(max_df=0.95, min_df=2, stop_words='english')
    tfidf_matrix = tfidf.fit_transform(df['cleaned_complaint'])

    # 3. Clustering (K-Means)
    num_clusters = 5  # Adjusted for better grouping in academic projects
    kmeans = KMeans(n_clusters=num_clusters, random_state=42, n_init=10)
    df['cluster_id'] = kmeans.fit_predict(tfidf_matrix)

    # 4. Dynamic Cluster Naming
    # Identifies the most significant word in each cluster center
    terms = tfidf.get_feature_names_out()
    cluster_map = {}
    for i in range(num_clusters):
        center_id = kmeans.cluster_centers_[i].argsort()[-1]
        cluster_map[i] = terms[center_id].capitalize()

    df['issue_type'] = df['cluster_id'].map(cluster_map)

    # 5. Sentiment Simulation 
    # (If you don't have a sentiment model yet, we simulate it for the UI)
    if 'sentiment' not in df.columns:
        import random
        df['sentiment'] = random.choices(['negative', 'neutral', 'positive'], weights=[0.6, 0.3, 0.1], k=len(df))

    # 6. Generate the Final Summary Table
    # Identifying the original text column for counting
    text_col = 'complaint_text' if 'complaint_text' in df.columns else df.columns[0]
    
    summary = df.groupby('issue_type').agg(
        total_complaints=(text_col, 'count'),
        negative=('sentiment', lambda x: (x == 'negative').sum()),
        neutral=('sentiment', lambda x: (x == 'neutral').sum()),
        positive=('sentiment', lambda x: (x == 'positive').sum())
    )

    # 7. Priority Logic
    summary['negative_ratio'] = summary['negative'] / summary['total_complaints']

    def assign_priority(ratio):
        if ratio > 0.6: return '🔴 Critical'
        if ratio > 0.3: return '🟡 Moderate'
        return '🟢 Low'

    summary['priority_level'] = summary['negative_ratio'].apply(assign_priority)
    
    # Clean up table for display
    summary = summary.drop(columns=['negative_ratio']).sort_values(by='total_complaints', ascending=False)
    
    return summary.reset_index()