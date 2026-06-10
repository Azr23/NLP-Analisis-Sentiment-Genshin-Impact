from google_play_scraper import reviews, Sort
import pandas as pd

def scrape_by_score(score, target_count):
    scraped_data, _ = reviews(
    'com.miHoYo.GenshinImpact', # ID aplikasi yang ingin di-scrape
    lang = 'id', # Bahasa ulasan yang diinginkan (Indonesia)
    country = 'id', # Negara tempat aplikasi tersebut tersedia (Indonesia)
    sort = Sort.MOST_RELEVANT, # Urutkan ulasan berdasarkan palin relevan
    filter_score_with=score, # Filter ulasan berdasarkan skor tertentu
    count = target_count # Jumlah ulasan yang ingin diambil (batas maksimum yang dapat diambil)
    )
    return pd.DataFrame(scraped_data)[['content', 'score', 'at']]

def main():
    print("Mengekstrak data ulasan")

    df_neg_1 = scrape_by_score(1, 1300)
    df_neg_2 = scrape_by_score(2, 1300)
    df_pos_4 = scrape_by_score(4, 1300)
    df_pos_5 = scrape_by_score(5, 1300)
    
    # Gabungkan data
    df = pd.concat([df_neg_1, df_neg_2, df_pos_4, df_pos_5], ignore_index=True)
    # Pembersihan Data (Drop Null dan Duplikat)
    df = df.dropna().drop_duplicates(subset=['content'])
    df = df[df['content'].str.strip() != '']
    
    #Labeling Sentimen (Hanya 2 Kelas)
    def label_sentiment(score):
        if score <= 2: 
            return 'negative'
        else: 
            return 'positive'
            
    df['polarity'] = df['score'].apply(label_sentiment)
    
    # Acak Data
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)
    
    # Format Nama Kolom & Simpan ke CSV
    df[['content', 'score', 'at', 'polarity']].to_csv('genshin_reviews_dataset.csv', index=False)
    
    print(f"\nSelesai! {len(df)} data telah tersimpan di 'genshin_reviews_dataset.csv'.")
    print(f"Distribusi Sentimen:\n{df['polarity'].value_counts()}")

if __name__ == '__main__':
    main()