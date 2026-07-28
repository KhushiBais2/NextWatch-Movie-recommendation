import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os

class Recommender:
    def __init__(self, data_path='data/movies.csv'):
        self.data_path = data_path
        self.df = None
        self.cosine_sim = None
        self._load_and_train()

    def _load_and_train(self):
        if not os.path.exists(self.data_path):
            print("Dataset not found")
            return

        self.df = pd.read_csv(self.data_path)

        self.df['combined_features'] = (
            self.df['genres'].fillna('') + ' ' +
            self.df['overview'].fillna('') + ' ' +
            self.df['tagline'].fillna('')
        )

        tfidf = TfidfVectorizer(stop_words='english')
        tfidf_matrix = tfidf.fit_transform(self.df['combined_features'])

        self.cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)

    def get_recommendations(self, title, num=10):
        if self.df is None:
            return []

        idx = self.df.index[
            self.df['title'].astype(str).str.contains(title, case=False, na=False)
        ].tolist()

        if not idx:
            return []

        movie_idx = idx[0]

        sim_scores = list(enumerate(self.cosine_sim[movie_idx]))
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)

        sim_scores = sim_scores[1:num+1]
        indices = [i[0] for i in sim_scores]

        

        return self.df.iloc[indices].to_dict(orient='records')






# import pandas as pd
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.metrics.pairwise import cosine_similarity
# import os


# class Recommender:
#     def __init__(self, data_path='data/movies.csv'):
#         self.data_path = data_path
#         self.df = None
#         self.cosine_sim = None
#         self._load_and_train()

#     def _load_and_train(self):
#         if not os.path.exists(self.data_path):
#             print("Dataset not found")
#             return

#         self.df = pd.read_csv(self.data_path)
#         print("Loaded rows:", len(self.df))

#         # Fill missing values
#         self.df['genres'] = self.df['genres'].fillna('')
#         self.df['overview'] = self.df['overview'].fillna('')
#         self.df['tagline'] = self.df['tagline'].fillna('')
#         self.df['title'] = self.df['title'].fillna('')

#         # 🔥 Add industry (Bollywood / Hollywood)
#         self.df['industry'] = self.df['genres'].apply(
#             lambda x: 'bollywood' if 'bollywood' in str(x).lower() else 'hollywood'
#         )

#         # Combine features
#         self.df['combined_features'] = (
#             self.df['genres'] + ' ' +
#             self.df['overview'] + ' ' +
#             self.df['tagline']
#         )

#         # TF-IDF
#         tfidf = TfidfVectorizer(stop_words='english')
#         tfidf_matrix = tfidf.fit_transform(self.df['combined_features'])

#         # Cosine similarity
#         self.cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)

#     # 🎯 Recommendation API
#     def get_recommendations(self, title: str, num=15):
#         if self.df is None:
#             return []

#         # Exact match first
#         exact = self.df.index[
#             self.df['title'].str.strip().str.lower() == title.strip().lower()
#         ].tolist()

#         if exact:
#             movie_idx = exact[0]
#         else:
#             idx = self.df.index[
#                 self.df['title'].str.contains(title, case=False, na=False)
#             ].tolist()

#             if not idx:
#                 return []

#             movie_idx = idx[0]

#         sim_scores = list(enumerate(self.cosine_sim[movie_idx]))

#         # ⭐ Boost with rating
#         def boost(item):
#             base = item[1]
#             try:
#                 rating = float(self.df.iloc[item[0]]['rating']) / 10
#             except:
#                 rating = 0.5
#             return base * (1 + rating)

#         sim_scores = sorted(sim_scores, key=boost, reverse=True)
#         sim_scores = sim_scores[1:num+1]

#         movie_indices = [i[0] for i in sim_scores]

#         results = []
#         for i in movie_indices:
#             m = self.df.iloc[i]

#             poster = str(m.get('poster_url', '')).strip()
#             if not poster or poster == 'nan':
#                 poster = "https://via.placeholder.com/300x400?text=No+Poster"

#             results.append({
#                 "id": str(m.get('id', '')),
#                 "title": str(m.get('title', '')),
#                 "release_year": str(m.get('release_year', '')),
#                 "genres": str(m.get('genres', '')).split(" "),
#                 "rating": float(m.get('rating', 0.0)),
#                 "poster_url": poster,
#                 "overview": str(m.get('overview', '')),
#                 "platform": str(m.get('platform', '')),
#                 "budget": str(m.get('budget', '')),
#                 "runtime": str(m.get('runtime', '')),
#                 "tagline": str(m.get('tagline', '')),
#                 "industry": str(m.get('industry', ''))
#             })

#         return results

#     # 🎯 Filter API
#     def filter_movies(self, included, excluded, min_year=None, max_year=None, length_category=None, industry=None):
#         if self.df is None:
#             return []

#         df = self.df.copy()

#         # 🎭 Industry filter
#         if industry:
#             df = df[df['industry'].str.lower() == industry.lower()]

#         # ⏱ Runtime filter
#         if length_category:
#             df['runtime_val'] = pd.to_numeric(
#                 df['runtime'].astype(str).str.extract(r'(\d+)')[0],
#                 errors='coerce'
#             )

#             if length_category == 'short':
#                 df = df[df['runtime_val'] < 90]
#             elif length_category == 'average':
#                 df = df[(df['runtime_val'] >= 90) & (df['runtime_val'] <= 120)]
#             elif length_category == 'epic':
#                 df = df[df['runtime_val'] > 120]

#         # 📅 Year filter
#         if min_year or max_year:
#             df['year_num'] = pd.to_numeric(df['release_year'], errors='coerce')

#             if min_year:
#                 df = df[df['year_num'] >= min_year]
#             if max_year:
#                 df = df[df['year_num'] <= max_year]

#         # 🎬 Genre filter
#         if included:
#             pattern = '|'.join(included)
#             df = df[df['genres'].str.contains(pattern, case=False, na=False)]

#         if excluded:
#             pattern = '|'.join(excluded)
#             df = df[~df['genres'].str.contains(pattern, case=False, na=False)]

#         # ⭐ Sort by rating
#         df['rating_val'] = pd.to_numeric(df['rating'], errors='coerce').fillna(0)
#         df = df.sort_values(by='rating_val', ascending=False).head(100)

#         results = []
#         for _, m in df.iterrows():
#             poster = str(m.get('poster_url', '')).strip()
#             if not poster or poster == 'nan':
#                 poster = "https://via.placeholder.com/300x400?text=No+Poster"

#             results.append({
#                 "id": str(m.get('id', '')),
#                 "title": str(m.get('title', '')),
#                 "release_year": str(m.get('release_year', '')),
#                 "genres": str(m.get('genres', '')).split(" "),
#                 "rating": float(m.get('rating', 0.0)),
#                 "poster_url": poster,
#                 "overview": str(m.get('overview', '')),
#                 "platform": str(m.get('platform', '')),
#                 "budget": str(m.get('budget', '')),
#                 "runtime": str(m.get('runtime', '')),
#                 "tagline": str(m.get('tagline', '')),
#                 "industry": str(m.get('industry', ''))
#             })

#         return results