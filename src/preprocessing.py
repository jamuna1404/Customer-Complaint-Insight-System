import os
import spacy
import pandas as pd

# 1. Load the model outside the function to keep it in memory
# Using the small English model for speed during the seminar/project demo
try:
    nlp = spacy.load("en_core_web_sm", disable=['ner', 'parser'])
except:
    # Fallback if model isn't downloaded on the local machine
    import subprocess
    subprocess.run(["python", "-m", "spacy", "download", "en_core_web_sm"])
    nlp = spacy.load("en_core_web_sm", disable=['ner', 'parser'])

def preprocess_data(df):
    """
    Takes a DataFrame, cleans the text, and returns the processed DataFrame 
    with a new 'cleaned_complaint' column.
    """
    
    # Check for possible column names to handle different CSV structures
    target_col = None
    for col in ['complaint_text', 'complaint', 'text', 'Description']:
        if col in df.columns:
            target_col = col
            break
            
    if not target_col:
        print("Error: No valid complaint column found in the uploaded file!")
        return df

    print(f"Cleaning {len(df)} records from column: {target_col}...")

    # 2. Optimized cleaning process
    # Converting to string to avoid errors with empty/NaN cells
    texts = df[target_col].astype(str).tolist()
    cleaned_texts = []
    
    # Process in batches using spaCy pipe for maximum performance
    for doc in nlp.pipe(texts, batch_size=500):
        # Lemmatization: reduces words to base form (e.g., "running" -> "run")
        # Stop Word Removal: removes common words like "the", "is", "at"
        # is_alpha: removes numbers and punctuation
        tokens = [
            token.lemma_.lower() 
            for token in doc 
            if not token.is_stop and token.is_alpha
        ]
        cleaned_texts.append(" ".join(tokens))
    
    # 3. Add the cleaned text column required by insight_generator.py
    df['cleaned_complaint'] = cleaned_texts
    
    return df

# Test block for local execution
if __name__ == "__main__":
    # You can point this to your local complaints.csv for a quick test
    test_path = os.path.join('data', 'complaints.csv')
    if os.path.exists(test_path):
        raw_df = pd.read_csv(test_path)
        processed_df = preprocess_data(raw_df)
        print("Sample of cleaned text:", processed_df['cleaned_complaint'].head())
    else:
        print("Test file not found. Place a CSV in the data folder to test.")