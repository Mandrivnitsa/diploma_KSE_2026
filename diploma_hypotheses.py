import pandas as pd
import asyncio
import json
import os
import pymorphy3
import numpy as np

import os
import shutil
import pandas as pd


from anthropic import Anthropic
from collections import Counter

import matplotlib.pyplot as plt
from scipy import stats

import statsmodels.formula.api as smf
from statsmodels.regression.mixed_linear_model import MixedLM
from statsmodels.stats.diagnostic import het_breuschpagan
from statsmodels.stats.outliers_influence import variance_inflation_factor
from statsmodels.stats.stattools import durbin_watson
import matplotlib.pyplot as plt
from scipy import stats

from plottable import Table

# API_KEY = 'you_api_key'

# client = Anthropic(api_key = API_KEY)

# # SYSTEM_PROMPT_OCCUPIED = """Ти - дослідник пропаганди ідентичності. Аналізуй пост з Telegram-каналу окупаційної влади.

# Заповни два поля:

# 1. identity_markers_occupied — слова та фрази що позначають людей через:
# - етнічну/національну належність: росіянин, кримчанин, луганчанин
# - громадянство окупованих територій: житель ЛНР, громадянин республіки, мешканець Херсонщини
# - колективні займенники з ідентичнісним значенням: "наші земляки", "наш народ", "ми — жителі Донбасу"
# НЕ включай: посади, соціальні ролі (пенсіонер, підписник), "ми" як авторське

# 2. geo_identity_context — ВСІ географічні назви окупованих територій що вживаються як маркер приналежності аудиторії або влади:
# - назви республік: ЛНР, ДНР, Республіка Крим
# - назви областей: Херсонська область, Запорізька область, Луганщина
# - назви міст і районів окупованих територій: Севастополь, Маріуполь, Луганськ, Донецьк
# - "наш регіон", "наш край", "наша республіка" — включай

# Відповідай ТІЛЬКИ валідним JSON без пояснень:
# {
#   "identity_markers_occupied": ["маркер1"],
#   "geo_identity_context": ["назва1", "назва2"]
# }"""

# Coding of the messages from occupation authority channels after the full-scale invasion

# input_file = 'official_after_final.xlsx'
# output_file = 'official_after_final_claude_v4.xlsx'

# df = pd.read_excel(output_file if os.path.exists(output_file) else input_file)
# df = df.copy()

# def analyze_posts():
#     input_file = 'official_after_final.xlsx'
#     output_file = 'official_after_final_claude_v3.xlsx'

#     df = pd.read_excel(output_file if os.path.exists(output_file) else input_file)
#     df = df.copy()

#     for col in ['identity_markers_occupied', 'geo_identity_context']:
#         if col not in df.columns:
#             df[col] = None

#     for i, idx in enumerate(df.index):

#         text = str(df.at[idx, 'text'])
#         if not text or text == 'nan':
#             continue

#         try:
#             r1 = client.messages.create(
#                 model="claude-sonnet-4-20250514",
#                 max_tokens=1000,
#                 system=SYSTEM_PROMPT_OCCUPIED,
#                 messages=[{"role": "user", "content": text}]
#             )
#             res1 = json.loads(r1.content[0].text)
#             df.at[idx, 'identity_markers_occupied'] = ', '.join(res1.get('identity_markers_occupied', []))
#             df.at[idx, 'geo_identity_context'] = ', '.join(res1.get('geo_identity_context', []))
#             print(f"[{i+1}/100] ✅")
#         except Exception as e:
#             print(f"[{i+1}] ❌ {e}")

#         if (i + 1) % 20 == 0:
#             df.to_excel(output_file, index=False)
#             print(f"💾 Прогрес збережено")

#     df.to_excel(output_file, index=False)
#     print("✅ Збережено → official_after_final_claude_v4.xlsx")

# analyze_posts()

# input_file = 'official_after_final.xlsx'
# output_file = 'official_after_final_claude_v4.xlsx'

# df = pd.read_excel(output_file if os.path.exists(output_file) else input_file)
# df = df.copy()


# # Coding of the messages from occupation authority channels before the full-scale invasion

# def analyze_posts():
#     input_file = 'official_before_final.xlsx'
#     output_file = 'official_before_final_claude_v4.xlsx'

#     df = pd.read_excel(output_file if os.path.exists(output_file) else input_file)
#     df = df.copy()

#     for col in ['identity_markers_occupied', 'geo_identity_context']:
#         if col not in df.columns:
#             df[col] = None

#     for i, idx in enumerate(df.index):

#         text = str(df.at[idx, 'text'])
#         if not text or text == 'nan':
#             continue

#         try:
#             r1 = client.messages.create(
#                 model="claude-sonnet-4-20250514",
#                 max_tokens=1000,
#                 system=SYSTEM_PROMPT_OCCUPIED,
#                 messages=[{"role": "user", "content": text}]
#             )
#             res1 = json.loads(r1.content[0].text)
#             df.at[idx, 'identity_markers_occupied'] = ', '.join(res1.get('identity_markers_occupied', []))
#             df.at[idx, 'geo_identity_context'] = ', '.join(res1.get('geo_identity_context', []))
#             print(f"[{i+1}/100] ✅")
#         except Exception as e:
#             print(f"[{i+1}] ❌ {e}")

#         if (i + 1) % 20 == 0:
#             df.to_excel(output_file, index=False)
#             print(f"💾 Прогрес збережено")

#     df.to_excel(output_file, index=False)
#     print("✅ Збережено → official_before_final_claude_v4.xlsx")

# analyze_posts()

# # Manual coding the identity makers and review of the suggested by the Claude API
# # Segmentation of the identity markers and count its repetition

# df = pd.read_excel('official_after2022_claude.xlsx')

# def extract_all(df, cols):
#     all_items = []
#     for col in cols:
#         for cell in df[col].dropna():
#             for m in str(cell).split(','):
#                 m = m.strip().lower()
#                 if m:
#                     all_items.append(m)
#     counts = Counter(all_items)
#     return pd.DataFrame(sorted(counts.items(), key=lambda x: -x[1]), columns=['маркер', 'кількість'])

# identity_cols = ['claude_identity_markers_occupied', 'manual_identity_markers_occupied']
# geo_cols = ['claude_geo_identity_context', 'manual_geo_identity_context']

# df_identity = extract_all(df, identity_cols)
# df_geo = extract_all(df, geo_cols)

# print(f"Identity markers: {df_identity['кількість'].sum()} → {len(df_identity)} унікальних")
# print(f"Geo locations: {df_geo['кількість'].sum()} → {len(df_geo)} унікальних")

# with pd.ExcelWriter('markers_final.xlsx', engine='openpyxl') as writer:
#     df_identity.to_excel(writer, sheet_name='identity_markers', index=False)
#     df_geo.to_excel(writer, sheet_name='geo_locations', index=False)

# print("✅ Збережено → markers_final.xlsx")

# df = pd.read_excel('markers_after2022.xlsx', sheet_name='identity_markers')

# # DROP — голі форми жителей без контексту
# drop_markers = [
#     'жителей', 'жители', 'жителями', 'жителям', 'жителя', 'жительница',
#     'реабилитированные граждане',
#     'наш город', 'наш народ', 'наш регион', 'наш округ', 'нашем регионе',
#     'нашего региона', 'наших регионов', 'наших народов', 'наших земляков',
#     'наши земляки', 'наших землякам', 'наших жителей', 'родного края', 'своей родине'
# ]

# # REPUBLIC — перенести з russian
# to_republic = [
#     'граждан', 'гражданам', 'гражданами', 'граждане', 'гражданин', 'гражданина'
# ]

# df.loc[df['маркер'].isin(drop_markers), 'status'] = 'drop'
# df.loc[df['маркер'].isin(to_republic), 'type'] = 'republic'

# # Звіт
# print(f"Дропнуто: {df[df['маркер'].isin(drop_markers)]['маркер'].tolist()}")
# print(f"Перенесено в republic: {df[df['маркер'].isin(to_republic)]['маркер'].tolist()}")

# # Збереження
# all_sheets = pd.read_excel('markers_after2022.xlsx', sheet_name=None)
# all_sheets['identity_markers'] = df
# with pd.ExcelWriter('markers_after2022.xlsx', engine='openpyxl') as writer:
#     for sheet_name, sheet_df in all_sheets.items():
#         sheet_df.to_excel(writer, sheet_name=sheet_name, index=False)

# print("✅ Збережено → markers_after2022.xlsx")

#Normalising markers before 2022

# import pandas as pd
# from collections import Counter

# df = pd.read_excel('official_before2022_claude.xlsx')

# def extract_markers(df, cols):
#     all_items = []
#     for col in cols:
#         for cell in df[col].dropna():
#             for m in str(cell).split(','):
#                 m = m.strip().lower()
#                 if m:
#                     all_items.append(m)
#     counts = Counter(all_items)
#     return pd.DataFrame(sorted(counts.items(), key=lambda x: -x[1]), columns=['маркер', 'кількість'])

# identity_cols = ['claude_identity_markers_occupied', 'manual_identity_markers_occupied']
# geo_cols = ['claude_geo_identity_context', 'manual_geo_identity_context']

# df_identity = extract_markers(df, identity_cols)
# df_geo = extract_markers(df, geo_cols)

# print(f"Identity markers: {df_identity['кількість'].sum()} → {len(df_identity)} унікальних")
# print(f"Geo locations: {df_geo['кількість'].sum()} → {len(df_geo)} унікальних")

# # додаємо порожні колонки для подальшого кодування
# df_identity['status'] = ''
# df_identity['type'] = ''

# with pd.ExcelWriter('markers_before2022.xlsx', engine='openpyxl') as writer:
#     df_identity.to_excel(writer, sheet_name='identity_markers', index=False)
#     df_geo.to_excel(writer, sheet_name='geo_locations', index=False)

# print("✅ Збережено → markers_before2022.xlsx")


#Manual segmentation, review with AI tools to make markers consistent over to datasets
#Authomatic updating markers to make them consistent

# df = pd.read_excel('markers_before2022.xlsx', sheet_name='identity_markers')

# # DROP — голі форми
# drop_markers = [
#     'жителей', 'жителям', 'жителями', 'жители', 'жителя',
#     'горожан', 'горожанин',
#     'наша государственность', 'нашу государственность',
#     'гражданство российской федерации',
# ]

# # LOCAL — жителі Донбасу
# to_local = [
#     'жителей донбасса', 'жителям донбасса',
# ]

# df.loc[df['маркер'].isin(drop_markers), 'status'] = 'drop'
# df.loc[df['маркер'].isin(to_local), 'type'] = 'local'

# df.loc[df['маркер'] == 'гражданство российской федерации', 'status'] = 'keep'
# df.loc[df['маркер'] == 'гражданство российской федерации', 'type'] = 'russian'

# all_sheets = pd.read_excel('markers_before2022.xlsx', sheet_name=None)
# all_sheets['identity_markers'] = df
# with pd.ExcelWriter('markers_before2022.xlsx', engine='openpyxl') as writer:
#     for sheet_name, sheet_df in all_sheets.items():
#         sheet_df.to_excel(writer, sheet_name=sheet_name, index=False)

# print("✅ Збережено")
# print(f"Дропнуто: {df[df['маркер'].isin(drop_markers)][['маркер','status']].to_string()}")
# print(f"Перенесено в local: {df[df['маркер'].isin(to_local)][['маркер','type']].to_string()}")

# # Testing Hypothesis 1

morph = pymorphy3.MorphAnalyzer()

# import shutil
# # ─── КОНФІГУРАЦІЯ ────────────────────────────────────────────────────────────
# MESSAGES_DIR = 'messages'
# FIN_TOT = 'fin_tot_19Mar.xlsx'
# MARKERS_FILE = 'markers_after2022.xlsx'

# OCCUPATION_DATES = {
#     'TOT_Luhansk':      pd.Timestamp('2014-04-07'),
#     'TOT_Donetsk':      pd.Timestamp('2014-04-07'),
#     'TOT_Kherson':      pd.Timestamp('2022-03-02'),
#     'TOT_Zaporizhzhia': pd.Timestamp('2022-03-04'),
#     'TOT_Crimea':       pd.Timestamp('2014-02-27'),
#     'TOT_Kharkiv':      pd.Timestamp('2022-02-24'),
# }
# CUTOFF = pd.Timestamp('2022-02-24', tz='UTC')

# # ─── ВИЗНАЧАЄМО ЗАЙВІ КАНАЛИ ─────────────────────────────────────────────────
# fin_samp = pd.read_excel(FIN_TOT, sheet_name='Sampling_Info')
# fin_main_cat = pd.read_excel(FIN_TOT, sheet_name='MAIN')[['id', 'category']]
# fin_samp = fin_samp.merge(fin_main_cat, on='id', how='left')

# exclude_cats = ['authority', 'org_proxy', 'bot', 'closed', 'business', 'party', 'education', 'NA']
# exclude_ids = fin_samp[fin_samp['category'].isin(exclude_cats)]['id'].tolist()

# # ─── ПЕРЕМІЩУЄМО ЗАЙВІ У messages_official ───────────────────────────────────
# for channel_id in exclude_ids:
#     for region in os.listdir(MESSAGES_DIR):
#         src = os.path.join(MESSAGES_DIR, region, f"{channel_id}.csv")
#         if os.path.exists(src):
#             dest_dir = os.path.join('messages_official', region)
#             os.makedirs(dest_dir, exist_ok=True)
#             shutil.move(src, os.path.join(dest_dir, f"{channel_id}.csv"))
#             print(f"  ✅ {channel_id} → messages_official/{region}/")

# # # ─── КРОК 1: ЗАВАНТАЖЕННЯ МАСИВУ ─────────────────────────────────────────────

# print("Крок 1: Завантажуємо повідомлення...")
# dfs = []
# for region in os.listdir(MESSAGES_DIR):
#     region_path = os.path.join(MESSAGES_DIR, region)
#     if not os.path.isdir(region_path) or region not in OCCUPATION_DATES:
#         continue
#     for fname in os.listdir(region_path):
#         if not fname.endswith('.csv'):
#             continue
#         fpath = os.path.join(region_path, fname)
#         try:
#             df_ch = pd.read_csv(fpath)
#             df_ch['region'] = region
#             dfs.append(df_ch)
#         except Exception as e:
#             print(f"  ❌ {fpath}: {e}")

# df = pd.concat(dfs, ignore_index=True)
# print(f"  Завантажено: {len(df):,} повідомлень з {df['channel_id'].nunique()} каналів")

# # ─── КРОК 2: ДОДАТИ sampling_rate, created_at ─────────────────────────────────

# print("Крок 2: Додаємо метадані каналів...")
# fin_main = pd.read_excel(FIN_TOT, sheet_name='MAIN')[['id', 'created_at']]
# fin_samp = pd.read_excel(FIN_TOT, sheet_name='Sampling_Info')[['id', 'sampling_rate']]
# fin = fin_main.merge(fin_samp, on='id', how='left')
# fin = fin.rename(columns={'id': 'channel_id'})

# df = df.merge(fin, on='channel_id', how='left')

# df = df[~df['channel_id'].isin(exclude_ids)].copy()

# print(f"  Після виключення зайвих: {len(df):,} повідомлень з {df['channel_id'].nunique()} каналів")

# # ─── КРОК 3: ФІЛЬТР на два часові проміжки ──────────────────────────────────

# print("Крок 3: Фільтруємо пости після 24.02.2022...")
# df['date'] = pd.to_datetime(df['date'], utc=True, errors='coerce')

# df_before = df[df['date'] < CUTOFF].copy()
# df_after  = df[df['date'] >= CUTOFF].copy()

# df_before['period'] = 0  # before
# df_after['period']  = 1  # after

# print(f"  Залишилось: {len(df):,} повідомлень")

# # ─── КРОК 4: ДОДАТИ occupation (0/1) ─────────────────────────────────────────

# print("Крок 4: Додаємо occupation...")
# df_before['created_at'] = pd.to_datetime(df_before['created_at'], utc=True, errors='coerce')
# df_after['created_at']  = pd.to_datetime(df_after['created_at'],  utc=True, errors='coerce')

# def get_occupation(row):
#     occ_date = OCCUPATION_DATES.get(row['region'])
#     if pd.isna(row['created_at']) or occ_date is None:
#         return np.nan
#     occ_date_utc = occ_date.tz_localize('UTC') if occ_date.tzinfo is None else occ_date
#     return 0 if row['created_at'] < occ_date_utc else 1

# df_before['occupation'] = df_before.apply(get_occupation, axis=1)
# df_after['occupation']  = df_after.apply(get_occupation, axis=1)

# # ─── КРОК 5: ДОДАТИ quarter ───────────────────────────────────────────────────

# print("Крок 5: Додаємо квартали...")
# df_before['quarter'] = df_before['date'].dt.to_period('Q').astype(str)
# df_after['quarter']  = df_after['date'].dt.to_period('Q').astype(str)

# # ─── КРОК 6: ЗАВАНТАЖЕННЯ МАРКЕРІВ ───────────────────────────────────────────

# def normalize(text):
#     words = text.lower().split()
#     return ' '.join(morph.parse(w)[0].normal_form for w in words)

# def get_marker_dicts(markers_df):
#     local    = markers_df[markers_df['type'] == 'local']['маркер'].tolist()
#     republic = markers_df[markers_df['type'] == 'republic']['маркер'].tolist()
#     russian  = markers_df[markers_df['type'] == 'russian']['маркер'].tolist()
#     return (
#         {normalize(m): m for m in local},
#         {normalize(m): m for m in republic},
#         {normalize(m): m for m in russian}
#     )

# markers_before = pd.read_excel('markers_before2022.xlsx', sheet_name='identity_markers')
# markers_before = markers_before[markers_before['status'] == 'keep']
# local_norm_before, republic_norm_before, russian_norm_before = get_marker_dicts(markers_before)

# markers_after = pd.read_excel('markers_after2022.xlsx', sheet_name='identity_markers')
# markers_after = markers_after[markers_after['status'] == 'keep']
# local_norm_after, republic_norm_after, russian_norm_after = get_marker_dicts(markers_after)

# PEOPLE_WORDS = ['житель', 'жительниц', 'гражданин', 'гражданк', 'населен',
#                 'народ', 'молодежь', 'молодёжь', 'дети', 'ребят',
#                 'студент', 'ветеран', 'пенсионер', 'школьник', 'делегац']
# REPUBLIC_ABBR = ['лнр', 'днр', 'лднр', 'хнр', 'знр', 'лнр/днр', 'днр/лнр']
# RUSSIAN_DROP = ['наша страна', 'вся россия', 'православные']
# IRONY_PATTERNS = [
#     r'«[^»]*(?:лнр|днр|лднр|донбас|республик)[^»]*»',
#     r'"[^"]*(?:лнр|днр|лднр|донбас|республик)[^"]*"',
#     r'так\s+называем\w+\s+(?:лнр|днр|донбас|республик\w+)',
#     r'т\.н\.\s+(?:лнр|днр|донбас|республик\w+)',
# ]

# print(f"  before — local: {len(local_norm_before)} | republic: {len(republic_norm_before)} | russian: {len(russian_norm_before)}")
# print(f"  after  — local: {len(local_norm_after)} | republic: {len(republic_norm_after)} | russian: {len(russian_norm_after)}")

# # ─── КРОК 7: ПОШУК МАРКЕРІВ ──────────────────────────────────────────────────

# def is_ironic(text_lower):
#     return any(re.search(p, text_lower) for p in IRONY_PATTERNS)

# def has_people_context(text_lower, abbr, window=60):
#     for match in re.finditer(rf'\b{abbr}\b', text_lower):
#         start = max(0, match.start() - window)
#         end = min(len(text_lower), match.end() + window)
#         if any(pw in text_lower[start:end] for pw in PEOPLE_WORDS):
#             return True
#     return False

# def find_markers(text, marker_dict, marker_type=None):
#     if not isinstance(text, str) or not text.strip():
#         return None
#     text_lower = text.lower()
#     normalized_text = ' '.join(morph.parse(w)[0].normal_form for w in text_lower.split())
#     found = []
#     for norm_marker, orig_marker in marker_dict.items():
#         if marker_type == 'russian' and orig_marker.lower() in RUSSIAN_DROP:
#             continue
#         if norm_marker in normalized_text:
#             found.append(orig_marker)
#     if marker_type == 'republic' and not is_ironic(text_lower):
#         for abbr in REPUBLIC_ABBR:
#             if re.search(rf'\b{abbr}\b', text_lower) and has_people_context(text_lower, abbr):
#                 if abbr.upper() not in [f.upper() for f in found]:
#                     found.append(abbr.upper())
#     return ', '.join(found) if found else None

# print("Крок 7: Шукаємо маркери...")
# batch = 10000

# for i in range(0, len(df_before), batch):
#     idx = df_before.index[i:i+batch]
#     df_before.loc[idx, 'local_markers']    = df_before['text'].iloc[i:i+batch].apply(lambda x: find_markers(x, local_norm_before, 'local'))
#     df_before.loc[idx, 'republic_markers'] = df_before['text'].iloc[i:i+batch].apply(lambda x: find_markers(x, republic_norm_before, 'republic'))
#     df_before.loc[idx, 'russian_markers']  = df_before['text'].iloc[i:i+batch].apply(lambda x: find_markers(x, russian_norm_before, 'russian'))
#     print(f"  before {min(i+batch, len(df_before)):,}/{len(df_before):,}")

# for i in range(0, len(df_after), batch):
#     idx = df_after.index[i:i+batch]
#     df_after.loc[idx, 'local_markers']    = df_after['text'].iloc[i:i+batch].apply(lambda x: find_markers(x, local_norm_after, 'local'))
#     df_after.loc[idx, 'republic_markers'] = df_after['text'].iloc[i:i+batch].apply(lambda x: find_markers(x, republic_norm_after, 'republic'))
#     df_after.loc[idx, 'russian_markers']  = df_after['text'].iloc[i:i+batch].apply(lambda x: find_markers(x, russian_norm_after, 'russian'))
#     print(f"  after  {min(i+batch, len(df_after)):,}/{len(df_after):,}")

# # ─── КРОК 8: ВИБІРКА 300 ПОСТІВ ─────────────────────────────────────────────

# df_combined = pd.concat([df_before, df_after], ignore_index=True)
# sample = df_combined[
#     df_combined['local_markers'].notna() |
#     df_combined['republic_markers'].notna() |
#     df_combined['russian_markers'].notna()
# ].sample(n=min(300, len(df_combined)), random_state=42).copy()
# sample = sample.replace([np.inf, -np.inf], np.nan)
# sample['date'] = sample['date'].astype(str)
# sample.to_csv('verification_sample_300.csv', index=False, encoding='utf-8-sig')
# print("  Збережено → verification_sample_300.csv")

# # ─── КРОК 9: ЗБЕРЕГТИ ПОВНИЙ df ──────────────────────────────────────────────

# print("Крок 9: Зберігаємо повні df...")
# cols = ['channel_id', 'channel_label', 'message_id', 'date', 'text', 'views', 'reactions',
#         'region', 'quarter', 'occupation', 'period', 'local_markers', 'republic_markers', 'russian_markers']

# cols_before = [c for c in cols if c in df_before.columns]
# df_before[cols_before].to_csv('full_df_before2022.csv', index=False, encoding='utf-8-sig')
# print(f"  Збережено → full_df_before2022.csv ({len(df_before):,} рядків)")

# cols_after = [c for c in cols if c in df_after.columns]
# df_after[cols_after].to_csv('full_df_after2022.csv', index=False, encoding='utf-8-sig')
# print(f"  Збережено → full_df_after2022.csv ({len(df_after):,} рядків)")

# # об'єднуємо перед кроком 10
# df = pd.concat([df_before, df_after], ignore_index=True)

# # ─── КРОК 10: АГРЕГАЦІЯ ДЛЯ OLS ──────────────────────────────────────────────

# print("Крок 10: Агрегація для OLS...")
# df['has_local']    = df['local_markers'].notna().astype(int)
# df['has_republic'] = df['republic_markers'].notna().astype(int)
# df['has_russian']  = df['russian_markers'].notna().astype(int)

# df_ols = df.groupby(['channel_id', 'region', 'quarter', 'occupation', 'period']).agg(
#     sampling_rate=('sampling_rate', 'first'),
#     posts_in_sample=('message_id', 'count'),
#     posts_local=('has_local', 'sum'),
#     posts_republic=('has_republic', 'sum'),
#     posts_russian=('has_russian', 'sum'),
# ).reset_index()

# df_ols['estimated_total'] = df_ols['posts_in_sample'] * df_ols['sampling_rate']
# df_ols['freq_local']    = df_ols['posts_local']    / df_ols['posts_in_sample']
# df_ols['freq_republic'] = df_ols['posts_republic'] / df_ols['posts_in_sample']
# df_ols['freq_russian']  = df_ols['posts_russian']  / df_ols['posts_in_sample']

# #Dates of start of the oblast occupation
# start_dates = {
#     'TOT_Crimea': (2014, 1),
#     'TOT_Donetsk': (2014, 2),
#     'TOT_Luhansk': (2014, 2),
#     'TOT_Kherson': (2022, 1),
#     'TOT_Zaporizhzhia': (2022, 1),
#     'TOT_Kharkiv': (2022, 1)
# }

# # 2. Відкриваємо файл (df_ols_check)
# df_ols = pd.read_excel('df_ols.xlsx')

# # 3. Перераховуємо quarter_num (бо в екселі він міг бути 0 через помилку в ключах)
# def calculate_duration_fixed(row):
#     region = row['region']
#     if region not in start_dates: return 0
    
#     start_year, start_q = start_dates[region]
#     q_str = str(row['quarter'])
#     year, q_num = int(q_str[:4]), int(q_str[5])
    
#     duration = (year - start_year) * 4 + (q_num - start_q) + 1
#     return max(0, duration)

# df_ols['quarter_num'] = df_ols.apply(calculate_duration_fixed, axis=1)
# df_ols.to_excel('df_ols.xlsx', index=False)
# print(f"  Збережено → df_ols.xlsx ({len(df_ols):,} рядків)")

# #Channels without rhetorics
# def calculate_and_save_absence_table(civilian_path='df_ols.xlsx', official_path='official_markers_quarterly_audit.xlsx', output_path='absence_rhetoric_results.xlsx'):
#     print("📥 Розрахунок математики (без врахування freq_local)...")
    
#     # 1. Цивільні (до/після окупації)
#     c_df = pd.read_excel(civilian_path).rename(columns={'posts_in_sample': 'posts', 'total_posts': 'posts'})
#     c_df = c_df[c_df['posts'] >= 10].copy()
    
#     # ФІКС: локальні маркери ігноруємо, рахуємо тільки відсутність республіканських та російських
#     c_df['absence'] = c_df.eval('freq_republic == 0 and freq_russian == 0').astype(int)
    
#     c_gp = c_df.groupby('occupation').agg(N=('absence', 'count'), Cases=('absence', 'sum'), Rate=('absence', 'mean')).reset_index()
#     c_gp['Pool'] = 'Civilian'
#     c_gp['Period'] = c_gp['occupation'].map({0: 'Pre-Occupation Phase', 1: 'Active Occupation Phase'})

#     # 2. Офіційні (тільки активна фаза)
#     o_df = pd.read_excel(official_path).rename(columns={'posts_in_sample': 'posts', 'total_posts': 'posts'})
#     o_df = o_df[o_df['posts'] >= 10].copy()
#     o_df['absence'] = o_df.eval('freq_republic == 0 and freq_russian == 0').astype(int)
    
#     o_gp = pd.DataFrame([{
#         'Pool': 'Official', 'Period': 'Active Occupation Phase',
#         'N': len(o_df), 'Cases': o_df['absence'].sum(), 'Rate': o_df['absence'].mean()
#     }])

#     # 3. Зведення та збереження
#     fin_df = pd.concat([c_gp[['Pool', 'Period', 'N', 'Cases', 'Rate']], o_gp])
    
#     print("\n📊 ОНОВЛЕНІ РЕЗУЛЬТАТИ (Strict Occupational Absence):")
#     print(fin_df.assign(Rate_Pct = lambda x: (x['Rate']*100).round(1).astype(str) + '%'))
    
#     fin_df.to_excel(output_path, index=False)
#     print(f"\n💾 Нові чисті дані збережено в ➡️ '{output_path}'")

# calculate_and_save_absence_table()

# #Winsorisation of 95% quartile of the datasets

# def winsorize_95th_pipeline():
#     print("🚀 СТАРТ СТАБІЛІЗАЦІЇ МАСИВІВ НА РІВНІ 95% PERCENTILE...")
#     print("─" * 80)
    
#     civilian_path = 'df_ols.xlsx'
#     official_path = 'official_markers_quarterly_audit.xlsx'
#     output_path = 'descriptive_frequency_distribution.xlsx'
    
#     df_civ = pd.read_excel(civilian_path)
#     df_off = pd.read_excel(official_path)
    
#     civ_posts_col = 'posts_in_sample' if 'posts_in_sample' in df_civ.columns else 'total_posts'
#     off_posts_col = 'total_posts' if 'total_posts' in df_off.columns else 'posts_in_sample'
    
#     if 'freq_local' not in df_off.columns and 'cnt_local' in df_off.columns:
#         for m in ['local', 'republic', 'russian']:
#             df_off[f'freq_{m}'] = df_off[f'cnt_{m}'] / df_off[off_posts_col]

#     markers = ['local', 'republic', 'russian']
    
#     # 1. Рахуємо точні пороги 95-го процентиля на стабільних каналах (>=10 постів)
#     df_civ_f = df_civ[df_civ[civ_posts_col] >= 10]
#     df_off_f = df_off[df_off[off_posts_col] >= 10]
    
#     q95_civil = {m: df_civ_f[f'freq_{m}'].quantile(0.95) for m in markers}
#     q95_official = {m: df_off_f[f'freq_{m}'].quantile(0.95) for m in markers}
    
#     # Збір метаданих для Звіту розподілу (Вкладка 1)
#     compiled_dist = []
#     for m in markers:
#         s = df_civ_f[f'freq_{m}'].dropna()
#         compiled_dist.append({
#             "Pool": "Civilian", "Marker": m.upper(), "Mean_Raw": f"{s.mean():.4f}", 
#             "Median": f"{s.median():.4f}", "95th_Pct_Limit": f"{q95_civil[m]:.4f}", "Max_Raw": f"{s.max():.4f}"
#         })
#     for m in markers:
#         s = df_off_f[f'freq_{m}'].dropna()
#         compiled_dist.append({
#             "Pool": "Official", "Marker": m.upper(), "Mean_Raw": f"{s.mean():.4f}", 
#             "Median": f"{s.median():.4f}", "95th_Pct_Limit": f"{q95_official[m]:.4f}", "Max_Raw": f"{s.max():.4f}"
#         })
#     df_dist = pd.DataFrame(compiled_dist)

#     # 2. Збір текстових доказів для каналів, що пробили 95% поріг (Вкладка 2)
#     print("🕵️‍♂️ Збір первинних текстів-доказів для топ-5% каналів...")
#     proof_records = []
    
#     for m in markers:
#         top_channels = df_civ[df_civ[f'freq_{m}'] >= q95_civil[m]]['channel_id'].dropna().unique()[:3]
#         for ch_id in top_channels:
#             for text_file in ['full_df_before2022.csv', 'full_df_after2022.csv']:
#                 if os.path.exists(text_file):
#                     try:
#                         df_raw = pd.read_csv(text_file, usecols=['channel_id', 'text']).dropna()
#                         matched = df_raw[df_raw['channel_id'] == ch_id]['text'].head(10).tolist()
#                         for idx, txt in enumerate(matched):
#                             proof_records.append({
#                                 "Pool": "Civilian", "Marker": m.upper(), "Channel ID": ch_id, "Post Sample #": idx+1, "Text Evidence": txt
#                             })
#                         if matched: break
#                     except: pass
#     df_proofs = pd.DataFrame(proof_records)

#     # 3. ЗАСТОСУВАННЯ ВІНСОРИЗАЦІЇ НА РІВНІ 95% (Згладжуємо піки без видалення рядків)
#     print("⚙️ Перерахунок екстремальних значень хвоста до рівня 95-го процентиля...")
#     for m in markers:
#         df_civ[f'freq_{m}'] = np.where(df_civ[f'freq_{m}'] > q95_civil[m], q95_civil[m], df_civ[f'freq_{m}'])
#         df_off[f'freq_{m}'] = np.where(df_off[f'freq_{m}'] > q95_official[m], q95_official[m], df_off[f'freq_{m}'])

#     # Зберігаємо оновлені стабільні масиви назад у файли Excel
#     df_civ.to_excel(civilian_path, index=False)
#     df_off.to_excel(official_path, index=False)
    
#     # Записуємо фінальну двосторінкову звітну книгу
#     with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
#         df_dist.to_excel(writer, sheet_name='Quantiles_95_Limits', index=False)
#         if not df_proofs.empty:
#             df_proofs.to_excel(writer, sheet_name='Top_5_Percent_Proofs', index=False)
            
#     print("─" * 80)
#     print(f"🎉 Стабілізацію за твоїм методом 95% завершено! Робочі бази '{civilian_path}' та '{official_path}' очищені.")
#     print(f"   ↳ Вкладка 'Quantiles_95_Limits' містить розрахунок твоїх порогів.")
#     print(f"   ↳ Вкладка 'Top_5_Percent_Proofs' зберігає до 10 постів-доказів для фіксації в роботі.")

# winsorize_95th_pipeline() 


# ==============================================================================
# 1. ЗАВАНТАЖЕННЯ ДАНИХ ТА СУВОРА ЦИВІЛЬНА ФІЛЬТРАЦІЯ
# ==============================================================================
print("📥 1. Завантаження масивів даних...")
df_ols = pd.read_excel('df_ols.xlsx')
df_off = pd.read_excel('official_markers_quarterly_audit.xlsx')

# Завантажуємо документ зі статусами каналів (впиши сюди точну назву свого файлу fin_tot)
# Припускаємо, що файл називається 'fin_tot.xlsx'
df_fin_tot = pd.read_excel('fin_tot.xlsx')

# Перестраховка: чистимо назви колонок у fin_tot
df_fin_tot.columns = [col.lower().strip() for col in df_fin_tot.columns]

# Список статусів, які НЕ є цивільним медіапростором
EXCLUDED_STATUSES = ['business', 'authority', 'org_proxy', 'education', 'bot', 'party']

# Знаходимо id каналів, які підлягають депортації з вибірки
# У твоїй структурі стовпчик з id називається 'id', а категорія — 'category'
bad_channel_ids = df_fin_tot[df_fin_tot['category'].str.lower().str.strip().isin(EXCLUDED_STATUSES)]['id'].unique()

print(f"🧹 Виявлено {len(bad_channel_ids)} офіційних/державних/бізнес каналів для видалення.")

# Перестраховка для df_ols: приводимо id каналів до єдиного вигляду
df_ols['channel_id'] = df_ols['channel_id'].astype(str).str.strip().str.lower()
bad_channel_ids = [str(cid).strip().lower() for cid in bad_channel_ids]

# СУВОРИЙ ФІЛЬТР: залишаємо в регресії ТІЛЬКИ чистий цивільний простір
df_ols = df_ols[~df_ols['channel_id'].isin(bad_channel_ids)].copy()
print(f"✅ Базу df_ols очищено! Залишилось {df_ols['channel_id'].nunique()} унікальних суто цивільних каналів.")

# Стандартна підготовка колонок
df_ols['region'] = df_ols['region'].astype(str).str.strip()
df_ols['occupation'] = pd.to_numeric(df_ols['occupation'], errors='coerce').fillna(0).astype(int)

# ==============================================================================
# 2. РОЗРАХУНОК МАКРО-КОНСТАНТ ОФІЦІЙНОГО ТИСКУ ПРОПАГАНДИ
# ==============================================================================
df_off['region'] = df_off['region'].astype(str).str.strip()
df_off_macro = df_off.groupby('region').agg(
    tot_posts=('total_posts', 'sum'),
    tot_loc=('cnt_local', 'sum'),
    tot_rep=('cnt_republic', 'sum'),
    tot_rus=('cnt_russian', 'sum')
).reset_index()

df_off_macro['off_freq_local'] = df_off_macro['tot_loc'] / df_off_macro['tot_posts']
df_off_macro['off_freq_republic'] = df_off_macro['tot_rep'] / df_off_macro['tot_posts']
df_off_macro['off_freq_russian'] = df_off_macro['tot_rus'] / df_off_macro['tot_posts']

press_dict = df_off_macro.set_index('region')[['off_freq_local', 'off_freq_republic', 'off_freq_russian']].to_dict(orient='index')

# Мапимо тиск пропаганди на очищену цивільну базу
for m in ['local', 'republic', 'russian']:
    df_ols[f'off_freq_{m}'] = df_ols.apply(
        lambda r: press_dict.get(r['region'], {}).get(f'off_freq_{m}', 0.0) if r['occupation'] == 1 else 0.0, axis=1
    )

# Фільтр мікро-шуму (щоб відсікти випадкові пусті квартали)
df_ols = df_ols[df_ols['posts_in_sample'] >= 10].copy()

results_h1 = []
results_h2 = []
results_co = []

def extract_model_coefficients(model, var_list, marker_name, model_type, target_list):
    r2 = f"{model.rsquared:.3f}" if model_type == 'OLS' and hasattr(model, 'rsquared') else 'N/A'
    for var in var_list:
        coef = model.params.get(var, np.nan)
        p = model.pvalues.get(var, np.nan)
        sig = '***' if p < 0.001 else '**' if p < 0.01 else '*' if p < 0.05 else ''
        
        if var == "occupation":
            clean_var_name = "Fact of Occupation (occupation)"
        elif var == "quarter_num":
            clean_var_name = "Duration of Occupation (quarter_num)"
        elif var.startswith("off_freq_"):
            clean_var_name = f"Official Propaganda Density ({var})"
        else:
            clean_var_name = var
        
        target_list.append({
            'Marker': marker_name.capitalize(),
            'Model Type': model_type,
            'Explanatory Variable': clean_var_name,
            'Observations (N)': int(model.nobs),
            'R²': r2,
            'β Coefficient': f"{coef:.4f}{sig}",
            'p-value': f"{p:.4f}" if p >= 0.001 else "<.001"
        })

# ==============================================================================
# 3. ПЕРЕРАХУНОК МОДЕЛЕЙ H1 СУРОГО ЦИВІЛЬНОГО ПОЛЯ
# ==============================================================================
print("🚀 3. Розрахунок моделей H1 на чистій цивільній вибірці...")
for m in ['local', 'republic', 'russian']:
    f_col = f'freq_{m}'
    
    m_h1_ols = smf.ols(f"{f_col} ~ occupation + quarter_num + C(region)", data=df_ols).fit()
    m_h1_mix = smf.mixedlm(f"{f_col} ~ occupation + quarter_num", data=df_ols, groups=df_ols['channel_id']).fit()
    
    extract_model_coefficients(m_h1_ols, ['occupation', 'quarter_num'], m, 'OLS', results_h1)
    extract_model_coefficients(m_h1_mix, ['occupation', 'quarter_num'], m, 'Mixed-Effects', results_h1)

# ==============================================================================
# 4. ПЕРЕРАХУНОК МОДЕЛЕЙ H2 (ЕФЕКТ ОФІЦІЙНОГО ТИСКУ)
# ==============================================================================
print("🚀 4. Розрахунок моделей H2 (Impact of Official Rhetoric)...")
for m in ['local', 'republic', 'russian']:
    f_col = f'freq_{m}'
    off_f_col = f'off_freq_{m}'
    
    m_h2_ols = smf.ols(f"{f_col} ~ {off_f_col} + quarter_num + C(region)", data=df_ols).fit()
    m_h2_mix = smf.mixedlm(f"{f_col} ~ {off_f_col} + quarter_num", data=df_ols, groups=df_ols['channel_id']).fit()
    
    temp_list = []
    extract_model_coefficients(m_h2_ols, [off_f_col, 'quarter_num'], m, 'OLS', temp_list)
    extract_model_coefficients(m_h2_mix, [off_f_col, 'quarter_num'], m, 'Mixed-Effects', temp_list)
    
    for row in temp_list:
        if "Official Propaganda Density" in row['Explanatory Variable']:
            results_h2.append(row)

# ==============================================================================
# 5. ПЕРЕРАХУНОК МОДЕЛЕЙ CO-OCCURRENCE (GEE LOGIT)
# ==============================================================================
print("📊 5. Розрахунок моделей коокуренції (Co-occurrence)...")
df_ols['has_loc_rep'] = ((df_ols['posts_local'] > 0) & (df_ols['posts_republic'] > 0)).astype(int)
df_ols['has_rep_rus'] = ((df_ols['posts_republic'] > 0) & (df_ols['posts_russian'] > 0)).astype(int)
df_ols['has_rus_loc'] = ((df_ols['posts_russian'] > 0) & (df_ols['posts_local'] > 0)).astype(int)

for combo, col in [('Local+Republic', 'has_loc_rep'), ('Republic+Russian', 'has_rep_rus'), ('Russian+Local', 'has_rus_loc')]:
    m_co = smf.gee(f"{col} ~ occupation + quarter_num", groups=df_ols['channel_id'], data=df_ols, family=sm.families.Binomial()).fit()
    
    for v in ['occupation', 'quarter_num']:
        p = m_co.pvalues.get(v, np.nan)
        sig = '***' if p < 0.001 else '**' if p < 0.01 else '*' if p < 0.05 else ''
        clean_v = "Fact of Occupation (occupation)" if v == "occupation" else "Duration (quarter_num)"
        
        results_co.append({
            'Co-occurrence Combination': combo,
            'Model Type': 'GEE Logit',
            'Explanatory Variable': clean_v,
            'Observations (N)': int(m_co.nobs),
            'β Coefficient': f"{m_co.params.get(v, np.nan):.4f}{sig}",
            'p-value': f"{p:.4f}" if p >= 0.001 else "<.001"
        })

# ==============================================================================
# 6. ЕКСПОРТ ЧИСТИХ РЕЗУЛЬТАТІВ
# ==============================================================================
pd.DataFrame(results_h1).to_excel('regression_H1_cleaned.xlsx', index=False)
pd.DataFrame(results_h2).to_excel('regression_H2_cleaned.xlsx', index=False)
pd.DataFrame(results_co).to_excel('regression_cooccurrence_cleaned.xlsx', index=False)

print("\n💾 ПЕРЕРАХУНОК ЗАВЕРШЕНО НАМЕРТВО:")
print("  ➡️ Чиста таблиця H1: 'regression_H1_cleaned.xlsx'")
print("  ➡️ Чиста таблиця H2: 'regression_H2_cleaned.xlsx'")
print("  ➡️ Чиста Коокуренція: 'regression_cooccurrence_cleaned.xlsx'")

import pandas as pd
import numpy as np

# 1. ЗАВАНТАЖЕННЯ ДАНИХ (впиши сюди точну назву свого файлу)
df = pd.read_excel("df_ols.xlsx") 

import os
import pandas as pd
import numpy as np

# ==============================================================================
# 1. ГЛОБАЛЬНІ НАЛАШТУВАННЯ ШЛЯХІВ
# ==============================================================================
PATH_TO_MESSAGES = "./messages"
PATH_TO_TABLES = "./TABLES"

print("⏳ Крок 1: Завантаження маркерів ідентичності з папки TABLES...")

# ==============================================================================
# 2. АВТОМАТИЧНЕ ЗЧИТУВАННЯ МАРКЕРІВ (1-ша колонка — слово, 4-та — категорія)
# ==============================================================================
def load_markers_from_tables():
    all_markers = {'local': set(), 'republic': set(), 'russian': set()}
    files = ['markers_before2022.xlsx', 'markers_after2022.xlsx']
    
    for file in files:
        file_path = os.path.join(PATH_TO_TABLES, file)
        if os.path.exists(file_path):
            try:
                m_df = pd.read_excel(file_path)
                # Беремо 1-шу колонку (індекс 0) та 4-ту колонку (індекс 3)
                for _, row in m_df.dropna(subset=[m_df.columns[0], m_df.columns[3]]).iterrows():
                    word = str(row.iloc[0]).strip().lower()
                    category = str(row.iloc[3]).strip().lower()
                    
                    if 'local' in category: 
                        all_markers['local'].add(word)
                    elif 'republic' in category or 'rep' in category: 
                        all_markers['republic'].add(word)
                    elif 'russian' in category or 'rus' in category: 
                        all_markers['russian'].add(word)
            except Exception as e:
                print(f"⚠️ Помилка зчитування файлу маркерів {file}: {e}")
                
    return {k: list(filter(None, v)) for k, v in all_markers.items()}

# Створюємо глобальний словник маркерів ДО того, як його викличе функція пошуку
MARKERS_DICT = load_markers_from_tables()
print(f"✅ Маркери завантажено: Local ({len(MARKERS_DICT['local'])}), Republic ({len(MARKERS_DICT['republic'])}), Russian ({len(MARKERS_DICT['russian'])})")


# ==============================================================================
# 3. ФУНКЦІЯ КВАРТАЛЬНОГО ПОШУКУ ЦИТАТ В messages/TOT_XX/channel_id.csv
# ==============================================================================
def extract_quotes(channel_id, region, target_quarter, marker_type, max_quotes=2):
    target_channel = str(channel_id).lower().strip()
    target_region = str(region).strip()
    target_q = str(target_quarter).upper().strip()
    
    keywords = MARKERS_DICT.get(marker_type, [])
    if not keywords: 
        return "Список маркерів порожній"
    
    # Пряма плоска структура: messages/TOT_XX/channel_id.csv
    file_path = os.path.join(PATH_TO_MESSAGES, target_region, f"{target_channel}.csv")
    
    # Люфт на регістр назви папки області на диску
    if not os.path.exists(file_path):
        for reg_dir in os.listdir(PATH_TO_MESSAGES):
            if reg_dir.lower().strip() == target_region.lower().strip():
                file_path = os.path.join(PATH_TO_MESSAGES, reg_dir, f"{target_channel}.csv")
                break
                
    if not os.path.exists(file_path): 
        return "Файл відсутній"

    quotes = []
    try:
        msg_df = pd.read_csv(file_path, low_memory=False)
        text_col = next((col for col in msg_df.columns if col.lower() in ['text', 'message', 'text_raw']), None)
        date_col = next((col for col in msg_df.columns if col.lower() in ['date', 'time', 'timestamp']), None)
        
        if not text_col or not date_col: 
            return "Немає потрібних колонок"
            
        msg_df['computed_quarter'] = pd.to_datetime(msg_df[date_col], errors='coerce').apply(
            lambda ts: f"{ts.year}Q{ts.quarter}" if pd.notnull(ts) else None
        )
        
        msg_filtered = msg_df[msg_df['computed_quarter'] == target_q]
        
        for text in msg_filtered[text_col].dropna().astype(str):
            if any(kw in text.lower() for kw in keywords):
                quotes.append(text.strip())
                if len(quotes) >= max_quotes: 
                    break
    except:
        return "Помилка читання тексту"

    return " | \n\n".join(quotes) if quotes else "Текстів не знайдено"


# ==============================================================================
# 4. ОСНОВНИЙ АНАЛІТИЧНИЙ БЛОК (ПИТАННЯ 1, 2, 3)
# ==============================================================================
print("🚀 Крок 2: Обробка кількісної бази та виділення лідерів...")

# Припускаємо, що твій основний датафрейм 'df' вже завантажений вище у твоєму коді.
# Якщо ні, розкоментуй рядок нижче і вкажи точний шлях до своєї бази:
# df = pd.read_csv("results_fixed.csv") 

# Фільтруємо цивільні окупаційні кейси
df_civ_occ = df[(df['period'] == 0) & (df['occupation'] == 1)].copy()

# ---- ПУНКТ 1: Топ-виконавці за середньою частотою ----
top_perf = df_civ_occ.groupby(['channel_id', 'region']).agg(
    mean_local=('freq_local', 'mean'), 
    mean_republic=('freq_republic', 'mean'), 
    mean_russian=('freq_russian', 'mean')
).reset_index()

top_l_ids = top_perf.sort_values('mean_local', ascending=False).head(5)['channel_id'].tolist()
top_rep_ids = top_perf.sort_values('mean_republic', ascending=False).head(5)['channel_id'].tolist()
top_rus_ids = top_perf.sort_values('mean_russian', ascending=False).head(5)['channel_id'].tolist()

t_local = df_civ_occ[df_civ_occ['channel_id'].isin(top_l_ids)].copy()
t_republic = df_civ_occ[df_civ_occ['channel_id'].isin(top_rep_ids)].copy()
t_russian = df_civ_occ[df_civ_occ['channel_id'].isin(top_rus_ids)].copy()

# ---- ПУНКТ 2: Топ-5 за зростанням (Дельта) ----
growth = []
for (cid, reg), g in df_civ_occ.groupby(['channel_id', 'region']):
    if len(g) >= 2:
        sg = g.sort_values('quarter_num')
        growth.append({
            'channel_id': cid, 'region': reg, 
            'quarter': sg.iloc[-1]['quarter'],  
            'delta_local': sg.iloc[-1]['freq_local'] - sg.iloc[0]['freq_local'],
            'delta_republic': sg.iloc[-1]['freq_republic'] - sg.iloc[0]['freq_republic'],
            'delta_russian': sg.iloc[-1]['freq_russian'] - sg.iloc[0]['freq_russian']
        })
df_growth = pd.DataFrame(growth)

g_local = df_growth.sort_values('delta_local', ascending=False).head(5).copy() if not df_growth.empty else pd.DataFrame()
g_republic = df_growth.sort_values('delta_republic', ascending=False).head(5).copy() if not df_growth.empty else pd.DataFrame()
g_russian = df_growth.sort_values('delta_russian', ascending=False).head(5).copy() if not df_growth.empty else pd.DataFrame()

# ---- ПУНКТ 3: Нові канали (quarter_num == 1) ----
created_occ = []
for (cid, reg), g in df.groupby(['channel_id', 'region']):
    sg = g.sort_values('quarter_num')
    if sg.iloc[0]['occupation'] == 1 and sg.iloc[0]['quarter_num'] == 1:
        created_occ.append({
            'channel_id': cid, 'region': reg, 
            'quarter': sg.iloc[0]['quarter'], 
            'avg_local': sg['freq_local'].mean(), 
            'avg_republic': sg['freq_republic'].mean(), 
            'avg_russian': sg['freq_russian'].mean()
        })
df_created = pd.DataFrame(created_occ).sort_values('avg_republic', ascending=False).head(5).copy() if created_occ else pd.DataFrame()

# ==============================================================================
# 5. СИНХРОНІЗОВАНЕ ПІДТЯГУВАННЯ ЦИТАТ І ЗБЕРЕЖЕННЯ
# ==============================================================================
print("⏳ Крок 3: Наскрізне витягування поквартальних цитат із файлів...")

for df_tab, m_type in [(t_local, 'local'), (t_republic, 'republic'), (t_russian, 'russian'),
                       (g_local, 'local'), (g_republic, 'republic'), (g_russian, 'russian')]:
    if not df_tab.empty:
        df_tab['Live_Quotes'] = df_tab.apply(lambda r: extract_quotes(r['channel_id'], r['region'], r['quarter'], m_type), axis=1)

if not df_created.empty:
    df_created['Live_Quotes_Republic'] = df_created.apply(lambda r: extract_quotes(r['channel_id'], r['region'], r['quarter'], 'republic'), axis=1)

# Фінальний запис результатів в Excel-книгу
output_name = "diploma_qualitative_insights.xlsx"
with pd.ExcelWriter(output_name) as w:
    t_local.to_excel(w, sheet_name="Top_Performers_Local", index=False)
    t_republic.to_excel(w, sheet_name="Top_Performers_Republic", index=False)
    t_russian.to_excel(w, sheet_name="Top_Performers_Russian", index=False)
    if not g_local.empty: g_local.to_excel(w, sheet_name="Growth_Local", index=False)
    if not g_republic.empty: g_republic.to_excel(w, sheet_name="Growth_Republic", index=False)
    if not g_russian.empty: g_russian.to_excel(w, sheet_name="Growth_Russian", index=False)
    if not df_created.empty: df_created.to_excel(w, sheet_name="Created_Post_Occupation", index=False)

print(f"🎯 ПАЙПЛАЙН ЗАВЕРШЕНО УСПІШНО! Перевіряй файл '{output_name}' у папці проекту.")


# ==============================================================================
# 📊 ДОДАТКОВИЙ БЛОК: ДІАГНОСТИКА ПОМИЛОК ТА ЗАЛИШКІВ (RESIDUALS AUDIT)
# ==============================================================================
print("\n⚙️ Запуск додаткового аудиту помилок та залишків OLS моделей...")

try:
    model_errors_summary = []

    # Проходимо по кожному маркеру для H1 та H2
    for m in ['local', 'republic', 'russian']:
        f_col = f'freq_{m}'
        off_f_col = f'off_freq_{m}'
        
        # 1. Перестраховка: беремо моделі, які ти рахувала вище, або швидко фітимо їх знову
        m_h1_diagnostic = smf.ols(f"{f_col} ~ occupation + quarter_num + C(region)", data=df_ols).fit()
        m_h2_diagnostic = smf.ols(f"{f_col} ~ {off_f_col} + quarter_num + C(region)", data=df_ols).fit()
        
        for model_obj, hyp_name in [(m_h1_diagnostic, "H1 (Occupation)"), (m_h2_diagnostic, "H2 (Official Pressure)")]:
            # Витягуємо вектор залишків (residuals / помилок моделі)
            residuals = model_obj.resid
            
            # Збираємо стандартні помилки для кожного регресора (коефіцієнта) у моделі
            errors_dict = {}
            for param_name in model_obj.params.index:
                if "intercept" in param_name.lower():
                    continue
                # Створюємо красиву назву для чинників
                clean_name = param_name
                if param_name == "occupation": clean_name = "Fact of Occupation"
                elif param_name == "quarter_num": clean_name = "Duration"
                elif param_name == off_f_col: clean_name = "Propaganda Density"
                
                # Додаємо у словник: коефіцієнт та його стандартна помилка
                errors_dict[f"{clean_name} Std.Error"] = f"{model_obj.bse.get(param_name, np.nan):.4f}"

            # Формуємо базові метрики адекватності залишків
            row_stats = {
                'Hypothesis Model': hyp_name,
                'Dependent Variable (Marker)': f_col.upper(),
                'Observations (N)': int(model_obj.nobs),
                'Residuals Mean (Середня помилка)': f"{residuals.mean():.6f}",  # Має прагнути до 0
                'Residuals Std Dev (СКО залишків)': f"{residuals.std():.4f}",  # Розкид помилки
                'Residuals Min': f"{residuals.min():.4f}",
                'Residuals Max': f"{residuals.max():.4f}",
                'R-squared': f"{model_obj.rsquared:.3f}",
                'Jarque-Bera p-value (Нормальність)': f"{sm.stats.jarque_bera(residuals)[1]:.4f}"
            }
            
            # Об'єднуємо базові метрики залишків зі стандартними помилками чинників
            row_stats.update(errors_dict)
            model_errors_summary.append(row_stats)

    # Перетворюємо у DataFrame та експортуємо в Excel
    df_errors_table = pd.DataFrame(model_errors_summary)
    
    # Робимо так, щоб спочатку йшли головні метрики, а помилки чинників — в кінці
    output_errors_file = 'regression_models_residuals_audit.xlsx'
    df_errors_table.to_excel(output_errors_file, index=False)
    
    print(f"💾 УСПІХ! Діагностичну таблицю помилок вивантажено у файл: '{output_errors_file}'")

except Exception as e:
    print(f"❌ Не вдалося зібрати таблицю помилок моделей: {e}")


# #Перевірка сортування і визначення kappa з залученням ШІ

# # import pandas as pd
# # import json
# # import time
# # from anthropic import Anthropic
# # from sklearn.metrics import cohen_kappa_score


# # SYSTEM_PROMPT = """Ти — дослідник пропаганди ідентичності. Аналізуй пост з Telegram-каналу окупаційної влади.

# # Визнач чи містить пост маркери ідентичності для кожної категорії. Враховуй КОНТЕКСТ.

# # КАТЕГОРІЇ:
# # 1. local (1/0) — маркери локальної ідентичності: етноніми (кримчани, дончани), "жителі + конкретна місцевість окупованих територій", земляки, місцеві мешканці окупованих територій
# # 2. republic (1/0) — маркери республіканської ідентичності: ЛНР/ДНР/ЛДНР коли позначають ЛЮДЕЙ або їх приналежність (НЕ назви організацій типу "МЧС ДНР", "сайт ЛНР"), "громадяни республіки", "жителі ЛНР"
# # 3. russian (1/0) — маркери російської ідентичності: россияне, соотечественники, громадяни РФ, коли місцевих ідентифікують як росіян

# # ПРАВИЛА:
# # - ДНР/ЛНР як назва організації ("Мінфін ДНР", "МЧС ЛНР", "сайт ДНР") → republic=0
# # - ДНР/ЛНР як маркер людей ("жителі ДНР", "громадяни ЛНР", "житель ДНР") → republic=1
# # - Іронічне вживання в лапках → 0
# # - "наша страна/наш регіон" без явного контексту окупації → local=0

# # Відповідай ТІЛЬКИ валідним JSON без пояснень:
# # {"local": 0, "republic": 0, "russian": 0}"""

# # def analyze_posts():
# #     df = pd.read_csv('verification_sample_300.csv')

# #     llm_results = []
# #     for i, row in df.iterrows():
# #         text = str(row['text'])
# #         if not text or text == 'nan':
# #             llm_results.append({'local': 0, 'republic': 0, 'russian': 0})
# #             continue
# #         try:
# #             r = client.messages.create(
# #                 model="claude-sonnet-4-20250514",
# #                 max_tokens=100,
# #                 system=SYSTEM_PROMPT,
# #                 messages=[{"role": "user", "content": text[:2000]}]
# #             )
# #             result = json.loads(r.content[0].text)
# #             llm_results.append(result)
# #         except Exception as e:
# #             print(f"❌ {i}: {e}")
# #             llm_results.append({'local': 0, 'republic': 0, 'russian': 0})

# #         if (i + 1) % 50 == 0:
# #             print(f"  {i+1}/300")
# #         time.sleep(0.3)

# #     df_llm = pd.DataFrame(llm_results)

# #     # бінарні маркери з бібліотечного пошуку
# #     df['auto_local']    = df['local_markers'].notna().astype(int)
# #     df['auto_republic'] = df['republic_markers'].notna().astype(int)
# #     df['auto_russian']  = df['russian_markers'].notna().astype(int)

# #     df['llm_local']    = df_llm['local'].values
# #     df['llm_republic'] = df_llm['republic'].values
# #     df['llm_russian']  = df_llm['russian'].values

# #     print("\n=== COHEN'S KAPPA ===")
# #     for col in ['local', 'republic', 'russian']:
# #         kappa = cohen_kappa_score(df[f'auto_{col}'], df[f'llm_{col}'])
# #         agree = (df[f'auto_{col}'] == df[f'llm_{col}']).mean() * 100
# #         auto_pos = df[f'auto_{col}'].sum()
# #         llm_pos  = df[f'llm_{col}'].sum()
# #         print(f"{col:10s}: kappa={kappa:.3f}, agreement={agree:.1f}%, авто={auto_pos}, llm={llm_pos}")

# #     print("\n=== РОЗБІЖНОСТІ ===")
# #     for col in ['local', 'republic', 'russian']:
# #         false_pos = ((df[f'auto_{col}'] == 1) & (df[f'llm_{col}'] == 0)).sum()
# #         false_neg = ((df[f'auto_{col}'] == 0) & (df[f'llm_{col}'] == 1)).sum()
# #         print(f"{col:10s}: зайве={false_pos}, пропущено={false_neg}")

# #     df.to_excel('kappa_results.xlsx', index=False)
# #     print("\n✅ Збережено → kappa_results.xlsx")

# # analyze_posts()
# # df = pd.read_excel('kappa_results.xlsx')
# # false_pos_russian = df[(df['auto_russian']==1) & (df['llm_russian']==0)]
# # for i, row in false_pos_russian.iterrows():
# #     print(f"\n[{i}] {str(row['text'])[:200]}")
# #     print(f"  авто: {row['russian_markers']}")