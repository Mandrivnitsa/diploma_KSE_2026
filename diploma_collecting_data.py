import re
import time

import pandas as pd
import numpy as np

from scipy import stats
import shutil

import asyncio
import random
import os
from datetime import datetime
import sys

from telethon.sync import TelegramClient, errors
from telethon.errors import FloodWaitError
from telethon import utils, functions

from telethon import TelegramClient, functions
from telethon.errors import FloodWaitError

from telethon.sync import TelegramClient
from telethon.errors import SessionPasswordNeededError

from datetime import datetime, timezone

from datetime import datetime
from openpyxl import load_workbook

folder = 'YOUR_FOLDER_PATH'

api_id = 'YOUR_API_ID'
api_hash = 'YOUR_API_HASH'
phone = 'YOUR_PHONE_NUMBER'
session_name = 'old_session'

# api_id = 'YOUR_API_ID'
# api_hash = 'YOUR_API_HASH'
# phone = 'YOUR_PHONE_NUMBER'
# session_name = 'new_phone_session'

# ACCOUNTS = {
#     'account1': {
#         'api_id': 'YOUR_API_ID',
#         'api_hash': 'YOUR_API_HASH',
#         'phone': 'YOUR_PHONE_NUMBER',
#         'session': 'session_acc1'
#     },
#     'account2': {
#         'api_id': 'YOUR_API_ID',
#         'api_hash': 'YOUR_API_HASH',
#         'phone': 'YOUR_PHONE_NUMBER',
#         'session': 'session_acc2'
#     }
# }

# #First merge of the database Yuliia Dukack and channels collected through the TgStat

# #Review of the columns titles and unification
# df_yd = pd.read_excel('tg_tot_yd.xlsx')
# df_tg = pd.read_excel('tgstat_tot.xlsx') 

# print(df_yd.columns)
# print(df_tg.columns)

# df_yd = df_yd.rename(columns={
#     'Label': 'label',
#     'type_upd': 'region',
#     'Id': 'id'
# })

# #Saving ONLY the channels that are affiliated with TOT in YDukach database
# df_yd = df_yd[df_yd['region'].str.contains('TOT|ТОТ', case=False, na=False)].copy()
# print(f"Знайдено каналів ТОТ у базі Юлії: {len(df_yd)}")
# print(df_yd['region'].unique())

# #Development of the new column – Category, to keep the information about the type of channel
# df_yd['category'] = None

# df_yd.loc[df_yd['is_media'].notna() & (df_yd['is_media'] != False), 'category'] = 'media'
# df_yd.loc[df_yd['is_church'].notna() & (df_yd['is_church'] != False), 'category'] = 'church'
# df_yd.loc[df_yd['political_party'].notna() & (df_yd['political_party'] != ''), 'category'] = 'party'

# #Dropping columns from the YDukach database
# cols_to_drop = [
#     'is_investigated', 'type_merged', 'type_merged_V2', 
#     'political_party', 'is_church', 'is_media', 
#     'RKN', 'foreign_agent', 'in_degree', 'out_degree', 
#     'total_degree', 'too_big', 'louvain_cluster', 
#     'louvain_cluster_pruned', 'louvain_cluster_name', 'citation_rate'
# ]

# df_yd = df_yd.drop(columns=cols_to_drop, errors='ignore')
# df_tg = df_tg.drop(columns=cols_to_drop, errors='ignore')

# df_yd['source'] = 'ydukach'
# df_tg['source'] = 'tgstat'

# #Combining tgstat with priority to Yuliia's database as a most full
# combined_df = pd.concat([df_yd, df_tg], ignore_index=True)
# combined_df = combined_df.drop_duplicates(subset='label', keep='first')

#Saving the merged database of Yuliia Dukach and Tgstat, with only TOT channels

# print(combined_df.columns.tolist())
# with pd.ExcelWriter('merged_yk_tgstat.xlsx', engine='openpyxl') as writer:
#     combined_df.to_excel(writer, sheet_name='MAIN', index=False)

# df_tot = pd.read_excel('merged_yk_tgstat.xlsx')

# #Unification a regional segmentation of two databases
# print(df_tot['region'].unique())

# region_mapping = {
#     'TOT_LNR': 'TOT_Luhansk',
#     'TOT_DNR': 'TOT_Donetsk',
#     'TOT_Zaporizzhia': 'TOT_Zaporizhzhia',
#     'TOT_Mariupol': 'TOT_Donetsk',
# }

# df_tot['region'] = df_tot['region'].replace(region_mapping)
# print(f"Унікальні регіони: {df_tot['region'].unique()}")

# df_tot['subscribers'] = df_tot['subscribers'].astype(str).str.replace(r'\s+', '', regex=True)
# df_tot['subscribers'] = pd.to_numeric(df_tot['subscribers'], errors='coerce').fillna(0).astype(int)

# print(df_tot['category'].unique())

# category_mapping = {
#     'Новости и СМИ': 'media',
#     'Шок-контент': 'shock_content',
#     'Образование': 'education',
#     'не указана': 'not specified',
#     'Политика': 'politics'
# }
# df_tot['category'] = df_tot['category'].replace(category_mapping)
# print(df_tot['category'].unique())

# #Check the channels without ID, previously collected through the Tgstat
# #search of the id, based on the channel title, hrough the Telegram API


# missing_indices = df_tot[df_tot['id'].isna()].index.tolist()
# random.shuffle(missing_indices)  

# print(f"Шукаємо ID для {len(missing_indices)} каналів...")

# with TelegramClient('kse_diploma_session', api_id, api_hash) as client:
#     for i, idx in enumerate(missing_indices, 1):
#         label = df_tot.at[idx, 'label']
#         print(f"[{i}/{len(missing_indices)}] {label}")
        
#         try:
#             result = client(functions.contacts.SearchRequest(q=label, limit=1))
            
#             if result.chats and hasattr(result.chats[0], 'username'):
#                 df_tot.at[idx, 'id'] = result.chats[0].username
#                 print(f"   ✅ {result.chats[0].username}")
#             else:
#                 print("   ❌ Не знайдено/приватний")
                
#         except Exception as e:
#             if "Flood" in str(e):
#                 time.sleep(random.uniform(300, 360))
#             print(f"   ⚠️ {e}")
        
#         time.sleep(random.uniform(3, 7))
        
#         if i % 20 == 0:
#             time.sleep(random.uniform(60, 120))


# with pd.ExcelWriter('merged_yk_tgstat.xlsx', engine='openpyxl') as writer:
#     df_tot.to_excel(writer, sheet_name='MAIN', index=False)


# Work with the channels of the occupying authorities

#The list of the occupying authorities channels data 
#was pre-collected manually on their websites
# df_official = pd.read_excel('tot_official.xlsx')

# # Cleaning ID of the channels
# df_official['id'] = df_official['id'].astype(str).str.replace(
#     r'^(https?://t\.me/|t\.me/|@|s/)', '', regex=True
# ).str.split('/').str[0].str.strip().replace('nan', None)

# all_reposts = []

# with TelegramClient('kse_official_session', api_id, api_hash) as client:   
#     for i, (idx, row) in enumerate(df_official.iterrows(), 1):
#         channel_id = row['id']
#         if not channel_id:
#             continue
        
#         try:
#             print(f"[{i}/{len(df_official)}] Обробка: {channel_id}")
#             entity = client.get_entity(channel_id)
#             full_chat = client(functions.channels.GetFullChannelRequest(channel=entity))
            
#             df_official.at[idx, 'title'] = df_official.at[idx, 'title'] or entity.title
#             df_official.at[idx, 'about'] = full_chat.full_chat.about or ""
#             df_official.at[idx, 'subscribers'] = getattr(entity, 'participants_count', 0)
#             df_official.at[idx, 'total_messages'] = client.get_messages(entity, limit=0).total
            
#             first_msg = client.get_messages(entity, limit=1, reverse=True)
#             df_official.at[idx, 'created_at'] = first_msg[0].date.strftime('%Y-%m-%d') if first_msg else None
            
#             # Analysis of reposts to find the most influential channels
#             found_ids = []
#             for message in client.iter_messages(channel_id, limit=150):
#                 if message.forward and message.forward.from_id:
#                     found_ids.append(utils.get_peer_id(message.forward.from_id))
            
#             if found_ids:
#                 counts = Counter(found_ids)
#                 for orig_id, count in counts.items():  
#                     try:
#                         repost_entity = client.get_entity(orig_id)
#                         username = getattr(repost_entity, 'username', None)
#                         if username:
#                             all_reposts.append({
#                                 'source_official_channel': channel_id,
#                                 'reposted_from_id': username,
#                                 'reposted_from_title': getattr(repost_entity, \
#                                     'title', getattr(repost_entity, 'first_name', 'No Title')),
#                                 'reposts_count': count
#                             })
#                     except:
#                         continue
            
#             time.sleep(random.uniform(4, 8))
            
#             if i % 15 == 0:
#                 long_pause = random.uniform(90, 150)
#                 print(f"☕️ Перерва: {long_pause:.1f}с")
#                 time.sleep(long_pause)
            
#             # Проміжне збереження
#             if i % 10 == 0:
#                 df_official.to_excel('tot_official_progress.xlsx', index=False)
#                 print(f"💾 Прогрес збережено")
        
#         except FloodWaitError as e:
#             print(f"🛑 FloodWait {e.seconds}с — зберігаємо та виходимо")
#             df_official.to_excel('tot_official_progress.xlsx', index=False)
#             break
#         except Exception as e:
#             print(f"   ❌ Помилка: {e}")
#             continue

# df_official = pd.read_excel('tot_official.xlsx', sheet_name='Main_Database')

# print(df_official['category'].unique())

# df_official = df_official.rename(columns={
#     'title': 'label',
#     'about': 'description',
#     'type': 'category'
# })

# df_official['category'] = df_official['category'].replace(['municipal_org', 'personality'], 'authority')
# df_official['source'] = 'occupying_auth'

# df_official = df_official.drop(columns=['link', 'restrictions', 'language', 'state_aff'], errors='ignore')

# with pd.ExcelWriter('tot_official.xlsx', engine='openpyxl') as writer:
#     df_official.to_excel(writer, sheet_name='Main_Database', index=False)
#     if not repost_df.empty:
#         repost_df.to_excel(writer, sheet_name='Reposts_Analysis', index=False)


# # Merging the table of the occupying authorities channels and Telegram channels
# database merged at the stage one

#Loading the databases
# telegram_tot = pd.read_excel('merged_yk_tgstat.xlsx')
# off_tot = pd.read_excel('tot_official.xlsx', sheet_name='Main_Database')

# def merge_and_patch(left_df, right_df, key, id_col='id'):
    
#     merged = pd.merge(left_df, right_df, on=key, how='outer', suffixes=('', '_off'))
    
#     cols_to_patch = [c for c in merged.columns if f"{c}_off" in merged.columns]
#     for col in cols_to_patch:
#         merged[col] = merged[col].combine_first(merged[f"{col}_off"])
    
#     if 'type' in merged.columns and 'category' in merged.columns:
#         merged['category'] = merged['category'].combine_first(merged['type'])
        
#     #Deleting duplicates
#     merged['score'] = merged.notna().sum(axis=1)
#     merged = merged.sort_values(by=[id_col, 'score'], ascending=[True, False])
#     merged = merged.drop_duplicates(subset=[id_col], keep='first')
    
#     cols_to_drop = [c for c in merged.columns if c.endswith('_off')] + \
#                    ['type', 'match_key', '_merge', 'score', f"{id_col}_off"]
    
#     return merged.drop(columns=cols_to_drop, errors='ignore')

# telegram_tot['match_key'] = telegram_tot['id'].astype(str).str.lower().str.strip()
# off_tot['match_key'] = off_tot['id'].astype(str).str.lower().str.strip()

# final_df = merge_and_patch(telegram_tot, off_tot, 'match_key')

# #Sorting for only 500+ subscribers, dropping channels from Russia and unifying the TOT_Donetsk
# final_df['subscribers'] = pd.to_numeric(final_df['subscribers'], errors='coerce').fillna(0)
# print(f"До фільтрації: {len(final_df)} каналів")
# final_df = final_df[final_df['subscribers'] >= 500]
# print(f"Після фільтрації (≥500 subscribers): {len(final_df)} каналів")
# final_df = final_df[final_df['region'].astype(str).str.strip() != 'Russia']
# final_df.replace('TOT_Donetsk', 'TOT_Donetsk')

# with pd.ExcelWriter('fin_tot.xlsx', engine='openpyxl') as writer:
#     final_df.to_excel(writer, sheet_name='MAIN', index=False)

# #Additional check of the authorities channels by authomatised review
# fin_tot = pd.read_excel('fin_tot.xlsx')

# keywords = 'глава|администрац|председател|управлен|депутат|правительств|министр|заместитель|комитет|совет|вга|мэр'
# mask = fin_tot['description'].str.contains(keywords, case=False, na=False)

# fin_tot.loc[mask, 'category'] = 'authority'

# with pd.ExcelWriter('fin_tot.xlsx', engine='openpyxl', mode='a', if_sheet_exists='replace') as writer:
#     fin_tot.to_excel(writer, sheet_name='MAIN', index=False)

#After automatic segmentation, I have also conducted the manual segmentation to avoid discrepancies

#Downloading the missed parts of the table such as ID, description, total number of messages

# df = pd.read_excel('fin_tot.xlsx')
# fin_tot = 'fin_tot.xlsx'
# source_tot = 'final_database.xlsx'

#Adding additional channels that covering Luhansk, and other found

# df1 = pd.read_excel("luhansk_cleaned_final_research.xlsx")
# df2 = pd.read_excel("fin_tot.xlsx")

# df = pd.concat([df1, df2], ignore_index=True)
# df.to_excel("merged.xlsx", index=False)

#Filling the missed indicies (subscribers, total messages and date of creation)
# START_INDEX = 0
# fin_tot = 'fin_tot_19Mar.xlsx'

# async def update_channel_data():
#     df = pd.read_excel(fin_tot, sheet_name='MAIN')
#     book = load_workbook(fin_tot)
    
#     # Додаємо колонки якщо їх немає
#     for col in ['total_messages', 'created_at', 'subscribers', 'description']:
#         if col not in df.columns:
#             df[col] = None
    
#     client = TelegramClient('session', api_id, api_hash)
#     await client.start(phone)
#     print("✅ Підключено до Telegram")
    
#     processed = 0
    
#     for idx, row in df.iterrows():
#         if idx < START_INDEX:
#             continue
        
#         if all(pd.notna(row[c]) for c in ['total_messages', 'created_at', 'subscribers', 'description']):
#             continue
        
#         print(f"[{idx}] {row['id']} — processing...")
        
#         channel_id = row['id']
#         try:
#             print(f"[{idx}] {channel_id}")
            
#             entity = await client.get_entity(channel_id)
#             full = await client(functions.channels.GetFullChannelRequest(entity))
            
#             new_subs = getattr(entity, 'participants_count', None)
#             if new_subs is not None and new_subs > 0:  
#                 df.at[idx, 'subscribers'] = new_subs
#             elif pd.isna(row['subscribers']):  
#                 df.at[idx, 'subscribers'] = 0

            
#             if pd.isna(row['description']) or row['description'] == '':
#                 df.at[idx, 'description'] = full.full_chat.about or ""
            
#             if pd.isna(row['total_messages']):
#                 df.at[idx, 'total_messages'] = (await client.get_messages(entity, limit=0)).total
            
#             if pd.isna(row['created_at']):
#                 first_msg = await client.get_messages(entity, limit=1, reverse=True)
#                 df.at[idx, 'created_at'] = first_msg[0].date.strftime('%Y-%m-%d') if first_msg else None
            
#             processed += 1  
            
#             if processed % 10 == 0:
#                 all_sheets = pd.read_excel(fin_tot, sheet_name=None)
#                 all_sheets['MAIN'] = df
#                 with pd.ExcelWriter(fin_tot, engine='openpyxl') as writer:
#                     for sheet_name, sheet_df in all_sheets.items():
#                         sheet_df.to_excel(writer, sheet_name=sheet_name, index=False)
#                 print(f"💾 Збережено ({processed} оброблено)")
            
            
#             if processed % 30 == 0:
#                 pause = random.uniform(120, 300)
#                 print(f"☕️ Перерва {pause/60:.1f} хв")
#                 await asyncio.sleep(pause)
            
#             await asyncio.sleep(random.uniform(7, 33))
        
#         except FloodWaitError as e:
#             print(f"🛑 FloodWait {e.seconds}с — зберігаємо та виходимо")
#             with pd.ExcelWriter(fin_tot, engine='openpyxl', mode='a', if_sheet_exists='replace') as writer:
#                 df.to_excel(writer, sheet_name='MAIN', index=False)
#             break
#         except Exception as e:
#             print(f"❌ {channel_id}: {e}")
    
#     all_sheets = pd.read_excel(fin_tot, sheet_name=None)
#     all_sheets['MAIN'] = df
#     with pd.ExcelWriter(fin_tot, engine='openpyxl') as writer:
#         for sheet_name, sheet_df in all_sheets.items():
#             sheet_df.to_excel(writer, sheet_name=sheet_name, index=False)

# if __name__ == '__main__':
#     asyncio.run(update_channel_data())

# Determining quotes for messages sample

# def calculate_sample_size(total_messages, confidence=0.95, margin_error=0.05, proportion=0.5):

#     z_scores = {0.90: 1.645, 0.95: 1.96, 0.99: 2.576}
#     z = z_scores.get(confidence, 1.96)
    
#     n = (z**2 * proportion * (1 - proportion)) / (margin_error**2)
    
#     if total_messages < 100000:  # Якщо канал не величезний
#         n_adjusted = n / (1 + (n - 1) / total_messages)
#     else:
#         n_adjusted = n
    
#     return int(np.ceil(n_adjusted))

# df = df[df['total_messages'].notna()].copy()
# df['sample_size'] = df['total_messages'].apply(calculate_sample_size)

# # Розрахунок sampling rate (кожен N-й пост)
# df['sampling_rate'] = (df['total_messages'] / df['sample_size']).round().astype(int)

# all_sheets = pd.read_excel('fin_tot.xlsx', sheet_name=None)

# all_sheets['Sampling_Info'] = df[['id', 'label', 'total_messages', 'sample_size', 'sampling_rate']]

# with pd.ExcelWriter('fin_tot.xlsx', engine='openpyxl') as writer:
#     for sheet_name, sheet_df in all_sheets.items():
#         sheet_df.to_excel(writer, sheet_name=sheet_name, index=False)


#Collection of the 600 messages out of the official channels

# async def complete_official_collection():
#     stats_file = 'official_period_stats.xlsx'
    
#     if not os.path.exists(stats_file):
#         print("❌ Файл official_period_stats.xlsx не знайдено!")
#         return
    
#     official = pd.read_excel(stats_file)
#     client = TelegramClient('session', api_id, api_hash)
#     await client.start(phone)
    
#     cutoff = datetime(2022, 2, 24, tzinfo=timezone.utc)
    
#     print("\n📊 КРОК 1: Перевірка відсутніх даних...")
    
#     # Канали де ПІСЛЯ == 0 або NaN
#     missing_after = official[(official['posts_after'] == 0) | (official['posts_after'].isna())]
#     print(f"⚠️ Відсутні дані ПІСЛЯ 24.02.2022: {len(missing_after)} каналів")
    
#     if len(missing_after) > 0:
#         print(f"\n🔄 Дозбір ПІСЛЯ і ДО для каналів без даних ПІСЛЯ...")
#         proc = 0
#         for idx, row in missing_after.iterrows():
#             try:
#                 before_count, after_count = 0, 0
                
#                 async for msg in client.iter_messages(row['id'], reverse=True):
#                     if not msg.text or len(msg.text.strip()) <= 20:
#                         continue
#                     if msg.date < cutoff:
#                         before_count += 1
#                     else:
#                         after_count += 1
                
#                 official.at[idx, 'posts_before'] = before_count
#                 official.at[idx, 'posts_after'] = after_count
#                 print(f"[{proc+1}/{len(missing_after)}] {row['id']}: {before_count} до / {after_count} після")
#                 proc += 1
                
#                 await asyncio.sleep(random.uniform(1, 3))
                
#                 if proc % 15 == 0:
#                     official.to_excel(stats_file, index=False)
#                     print(f"💾 Прогрес збережено")
            
#             except Exception as e:
#                 print(f"   ❌ {e}")
#                 official.at[idx, 'posts_before'] = 0
#                 official.at[idx, 'posts_after'] = 0
        
#         official.to_excel(stats_file, index=False)
    
#     # Оновлення квот
#     print("\n📊 КРОК 2: Оновлення квот...")
    
#     official['posts_before'] = official['posts_before'].fillna(0).astype(int)
#     official['posts_after'] = official['posts_after'].fillna(0).astype(int)
    
#     for period_col, target in [('posts_before', 600), ('posts_after', 600)]:
#         total = official[period_col].sum()
#         print(f"\n{period_col}: всього {total:,} постів")
        
#         if total > 0:
#             official[f'quota_{period_col}'] = (official[period_col] / total * target).round().astype(int)
#             diff = target - official[f'quota_{period_col}'].sum()
            
#             if diff != 0:
#                 official.loc[official.nlargest(abs(diff), period_col).index, f'quota_{period_col}'] += np.sign(diff)
            
#             print(f"   Квота розподілена: {official[f'quota_{period_col}'].sum()}")
#         else:
#             official[f'quota_{period_col}'] = 0
    
#     official.to_excel(stats_file, index=False)
    
#     print("\n" + "="*80)
#     print("ФІНАЛЬНА СТАТИСТИКА")
#     print("="*80)
#     print(f"ДО 24.02.2022: {official['posts_before'].sum():,} постів → квота {official['quota_posts_before'].sum()}")
#     print(f"ПІСЛЯ 24.02.2022: {official['posts_after'].sum():,} постів → квота {official['quota_posts_after'].sum()}")
#     print(f"\nКанали з постами ДО: {(official['posts_before'] > 0).sum()}")
#     print(f"Канали з постами ПІСЛЯ: {(official['posts_after'] > 0).sum()}")
    
#     await client.disconnect()
#     print(f"\n✅ Статистика оновлена → {stats_file}")

#ЗБІР 600 ПОСТІВ ДО І ПІСЛЯ ПОЧАТКУ ВТОРГНЕННЯ

# async def collect_official_messages():
#     stats_file = 'official_period_stats.xlsx'
#     official = pd.read_excel(stats_file)
    
#     client = TelegramClient('session', api_id, api_hash)
#     await client.start(phone)
    
#     cutoff = datetime(2022, 2, 24, tzinfo=timezone.utc)
    
#     for name, start, end, quota_col in [
#         ('before', None, cutoff, 'quota_posts_before'),
#         ('after', cutoff, None, 'quota_posts_after')
#     ]:
#         prog_f = f'official_{name}_progress.csv'
        
#         # Безпечне завантаження прогресу
#         if os.path.exists(prog_f):
#             try:
#                 prog_df = pd.read_csv(prog_f)
#                 if len(prog_df) > 0:
#                     collected = prog_df.to_dict('records')
#                     done = set(prog_df['channel_id'].unique())
#                     print(f"🔄 {name.upper()}: знайдено {len(collected)} постів з {len(done)} каналів")
#                 else:
#                     collected = []
#                     done = set()
#             except:
#                 collected = []
#                 done = set()
#         else:
#             collected = []
#             done = set()
        
#         print(f"\n{'='*80}\n📅 ЗБІР: {name.upper()}\n{'='*80}")
#         proc = 0
        
#         for idx, row in official.iterrows():
#             quota = int(row[quota_col]) if pd.notna(row[quota_col]) else 0
            
#             if row['id'] in done or quota == 0:
#                 continue
            
#             try:
#                 print(f"[{idx+1}/{len(official)}] {row['id']}: квота {quota}")
                
#                 msgs = []
#                 async for msg in client.iter_messages(row['id'], reverse=True):
#                     if end and msg.date >= end:
#                         continue
#                     if start and msg.date < start:
#                         break
#                     if msg.text and len(msg.text.strip()) > 20:
#                         msgs.append({
#                             'channel_id': row['id'],
#                             'channel_label': row['label'],
#                             'message_id': msg.id,
#                             'date': msg.date.isoformat(),
#                             'text': msg.text,
#                             'views': msg.views
#                         })
                
#                 sample = random.sample(msgs, min(quota, len(msgs))) if msgs else []
#                 collected.extend(sample)
#                 print(f"   ✅ {len(sample)}/{len(msgs)} (всього: {len(collected)})")
#                 proc += 1
                
#                 await asyncio.sleep(random.uniform(2, 5))
                
#                 if proc % 15 == 0:
#                     pd.DataFrame(collected).to_csv(prog_f, index=False, encoding='utf-8-sig')
#                     print(f"💾 Прогрес: {len(collected)} постів")
#                     await asyncio.sleep(random.uniform(60, 120))
            
#             except FloodWaitError as e:
#                 print(f"🛑 FloodWait {e.seconds}с")
#                 pd.DataFrame(collected).to_csv(prog_f, index=False, encoding='utf-8-sig')
#                 await asyncio.sleep(e.seconds + 30)
            
#             except Exception as e:
#                 print(f"   ❌ {e}")
        
#         # Фінальне збереження
#         df_final = pd.DataFrame(collected)
#         df_final.to_csv(f'official_{name}_600.csv', index=False, encoding='utf-8-sig')
#         df_final.to_excel(f'official_{name}_600.xlsx', index=False)
#         print(f"\n✅ {name.upper()}: {len(df_final)} постів → official_{name}_600.csv/xlsx")
    
#     await client.disconnect()
#     print("\n🎉 ЗБІР ЗАВЕРШЕНО!")

# asyncio.run(collect_official_messages())

# #Searching for the channels with NaN number of messages and deleting them
# empty_ids = ['dprinfantry', 'yalta_mayak', 'prodnr_z', 'regionvostok22', 
#              'stv24ru', 'minmolsportturizmdnr', 'kvs_dpr', 'newskhersonlife', 
#              'gorlovka6tv', 'ldnr_today']

# all_sheets = pd.read_excel('fin_tot_19Mar.xlsx', sheet_name=None)
# main = all_sheets['MAIN']
# main.loc[main['id'].isin(empty_ids), 'total_messages'] = np.nan
# all_sheets['MAIN'] = main

# with pd.ExcelWriter('fin_tot_19Mar.xlsx', engine='openpyxl') as writer:
#     for sheet_name, sheet_df in all_sheets.items():
#         sheet_df.to_excel(writer, sheet_name=sheet_name, index=False)
# print("✅ Збережено")

# collected = set()
# for region in os.listdir('messages'):
#     region_path = os.path.join('messages', region)
#     if not os.path.isdir(region_path):
#         continue
#     for fname in os.listdir(region_path):
#         if fname.endswith('.csv'):
#             collected.add(fname.replace('.csv', ''))

# fin_samp = pd.read_excel('fin_tot_19Mar.xlsx', sheet_name='Sampling_Info')
# fin_main = pd.read_excel('fin_tot_19Mar.xlsx', sheet_name='MAIN')[['id', 'category', 'region']]
# fin_samp = fin_samp.merge(fin_main, on='id', how='left')

# missing_non_official = fin_samp[
#     (fin_samp['category'] == 'non-official') &
#     (~fin_samp['id'].isin(collected))
# ]
# print(f"Відсутніх non-official: {len(missing_non_official)}")
# print(missing_non_official[['id', 'region', 'sample_size', 'sampling_rate']].to_string())


# #DOUBLE CHECK SAMPLING AND MAIN NON_OFFICIAL
# fin_tot = 'fin_tot_19Mar.xlsx'

# # Завантаження всіх sheets
# all_sheets = pd.read_excel(fin_tot, sheet_name=None)

# # Очистити MAIN від дублікатів
# main = all_sheets['MAIN']
# main_clean = main.drop_duplicates(subset=['id'], keep='first')

# print(f"📊 До: {len(main)} → Після: {len(main_clean)}")
# print(f"🗑️ Видалено дублікатів: {len(main) - len(main_clean)}")

# # Зберегти всі sheets назад
# all_sheets['MAIN'] = main_clean

# with pd.ExcelWriter(fin_tot, engine='openpyxl') as writer:
#     for sheet_name, df in all_sheets.items():
#         df.to_excel(writer, sheet_name=sheet_name, index=False)

# print(f"✅ {fin_tot} оновлено")

# # Перевірка
# exclude = ['authority', 'bot', 'closed', 'business', 'NA', 'org_proxy', 'party', 'education']
# main_non_official = main_clean[~main_clean['category'].isin(exclude) & (main_clean['region'] != 'UA_TOT')]

# print(f"\n✅ MAIN non-official (фінал): {len(main_non_official)}")
# print(f"✅ Sampling: {len(all_sheets['Sampling_Info'])}")

# # v3 — 19 Mar 2025: оновлено fin_tot_19Mar.xlsx (+88 каналів)
# # перерахунок квот для каналів без Sampling_Info, дозбір відсутніх messages/
# fin_tot = 'fin_tot_19Mar.xlsx'

# df_main = pd.read_excel(fin_tot, sheet_name='MAIN')
# df_sampling = pd.read_excel(fin_tot, sheet_name='Sampling_Info')
# missing = df_main[~df_main['id'].isin(df_sampling['id'])]

# exclude = ['authority', 'media_proxy', 'org_proxy', 'bot', 'closed', 'NA', 'party', 'education', 'business']
# valid_regions = ['TOT_Crimea', 'TOT_Donetsk', 'TOT_Luhansk', 'TOT_Kherson', 'TOT_Zaporizhzhia', 'TOT_Kharkiv']

# def calculate_sample_size(total):
#     try:
#         total = float(total)
#         if pd.isna(total) or total <= 0:
#             return 0
#         n = (1.96**2 * 0.5 * 0.5) / (0.05**2)
#         return int(np.ceil(n / (1 + (n - 1) / total))) if total < 100000 else int(np.ceil(n))
#     except:
#         return 0

# new_rows = missing[
#     ~missing['category'].isin(exclude) &
#     missing['category'].isna() &  # лише NaN категорії
#     missing['id'].notna() &
#     missing['total_messages'].notna() &
#     ~missing['total_messages'].astype(str).isin(['bot', 'closed', 'authority']) &
#     missing['region'].isin(valid_regions)
# ].copy()

# new_rows['total_messages'] = pd.to_numeric(new_rows['total_messages'], errors='coerce')
# new_rows = new_rows[new_rows['total_messages'] > 0]

# new_rows['sample_size'] = new_rows['total_messages'].apply(calculate_sample_size)
# new_rows['sampling_rate'] = (new_rows['total_messages'] / new_rows['sample_size'].replace(0, np.nan)).round().clip(lower=1).fillna(1).astype(int)

# df_sampling_updated = pd.concat([df_sampling, new_rows[['id', 'label', 'total_messages', 'sample_size', 'sampling_rate']]], ignore_index=True)

# all_sheets = pd.read_excel(fin_tot, sheet_name=None)
# all_sheets['Sampling_Info'] = df_sampling_updated
# with pd.ExcelWriter(fin_tot, engine='openpyxl') as writer:
#     for sheet_name, sheet_df in all_sheets.items():
#         sheet_df.to_excel(writer, sheet_name=sheet_name, index=False)

# print(f"✅ Додано {len(new_rows)} каналів до Sampling_Info")
# print(new_rows[['id', 'region', 'total_messages', 'sample_size', 'sampling_rate']].to_string())

# missing = df_main[~df_main['id'].isin(df_sampling['id'])]
# print(f"Відсутні в Sampling_Info: {len(missing)}")
# print(missing[['id', 'region', 'category', 'total_messages']].to_string())

# async def collect_missing_channels():
#     fin_tot = 'fin_tot_19Mar.xlsx'
#     df_main = pd.read_excel(fin_tot, sheet_name='MAIN')
#     df_sampling = pd.read_excel(fin_tot, sheet_name='Sampling_Info')
    
#     exclude = ['authority', 'org_proxy', 'bot', 'closed', 'NA', 'party', 'education']
#     valid_regions = ['TOT_Crimea', 'TOT_Donetsk', 'TOT_Luhansk', 'TOT_Kherson', 'TOT_Zaporizhzhia', 'TOT_Kharkiv']
    
#     df = df_main[
#         ~df_main['category'].isin(exclude) &
#         df_main['region'].isin(valid_regions)
#     ].merge(df_sampling[['id', 'sample_size', 'sampling_rate']], on='id', how='left')


#     # Перерахунок квоти для каналів без Sampling_Info
#     def calculate_sample_size(total):
#         try:
#             total = float(total)
#             if pd.isna(total) or total <= 0:
#                 return 0
#             n = (1.96**2 * 0.5 * 0.5) / (0.05**2)
#             return int(np.ceil(n / (1 + (n - 1) / total))) if total < 100000 else int(np.ceil(n))
#         except:
#             return 0
    
#     missing_quota = df['sample_size'].isna()
#     df['sample_size'] = pd.to_numeric(df['sample_size'], errors='coerce')
#     df['sampling_rate'] = pd.to_numeric(df['sampling_rate'], errors='coerce')

#     def calc_row(row):
#         if not missing_quota[row.name]:
#             return row['sample_size'], row['sampling_rate']
#         ss = calculate_sample_size(row['total_messages'])
#         sr = max(1, round(float(row['total_messages']) / ss)) if ss > 0 else 1
#         return float(ss), float(sr)

#     df[['sample_size', 'sampling_rate']] = df.apply(calc_row, axis=1, result_type='expand')
#     # Канали яких немає в messages/
#     df['file_exists'] = df.apply(lambda r: os.path.exists(f"messages/{r['region']}/{r['id']}.csv"), axis=1)
#     to_collect = df[~df['file_exists'] & (df['sample_size'] > 0)].copy()

#     print(f"\nПо регіонах:")
#     print(df.groupby('region').size().to_string())
#     print(f"\nПо категоріях:")
#     print(df.groupby('category').size().to_string())
#     print(f"\nТреба зібрати по регіонах:")
#     print(to_collect.groupby('region').size().to_string())
#     print(f"\nТреба зібрати по категоріях:")
#     print(to_collect.groupby('category').size().to_string())

    
#     print(f"Всього каналів: {len(df)}\nВже зібрано: {df['file_exists'].sum()}\nТреба зібрати: {len(to_collect)}")
    
#     # Зберігаємо оновлений Sampling_Info
#     all_sheets = pd.read_excel(fin_tot, sheet_name=None)
#     all_sheets['Sampling_Info'] = df[['id', 'label', 'total_messages', 'sample_size', 'sampling_rate']]
#     with pd.ExcelWriter(fin_tot, engine='openpyxl') as writer:
#         for sheet_name, sheet_df in all_sheets.items():
#             sheet_df.to_excel(writer, sheet_name=sheet_name, index=False)
#     print("💾 Sampling_Info оновлено")

#     client = TelegramClient('session', api_id, api_hash)
#     await client.start(phone)
    
#     prog_f = 'collect_missing_progress.csv'
#     collected_ids = set()
#     if os.path.exists(prog_f):
#         collected_ids = set(pd.read_csv(prog_f)['id'].astype(str))
#         print(f"🔄 Прогрес: {len(collected_ids)} вже оброблено")
    
#     processed = 0
#     for i, row in enumerate(to_collect.itertuples(), 1):
#         if str(row.id) in collected_ids:
#             continue
        
#         output_f = f"messages/{row.region}/{row.id}.csv"
#         os.makedirs(f"messages/{row.region}", exist_ok=True)
        
#         try:
#             print(f"[{i}/{len(to_collect)}] {row.id} — rate: {row.sampling_rate}")
#             msgs, counter = [], 0
            
#             async for msg in client.iter_messages(row.id, reverse=True):
#                 counter += 1
#                 if counter % int(row.sampling_rate) != 0: continue
#                 if not msg.text or len(msg.text.strip()) <= 20: continue
#                 msgs.append({
#                     'channel_id': row.id, 'channel_label': row.label,
#                     'message_id': msg.id, 'date': msg.date.isoformat(),
#                     'text': msg.text, 'views': msg.views or 0
#                 })
            
#             if msgs:
#                 pd.DataFrame(msgs).to_csv(output_f, index=False, encoding='utf-8-sig')
#             print(f"   ✅ {len(msgs)} повідомлень")
            
#             collected_ids.add(str(row.id))
#             processed += 1
            
#             if processed % 10 == 0:
#                 pd.DataFrame({'id': list(collected_ids)}).to_csv(prog_f, index=False)
#                 print(f"💾 Прогрес: {processed} каналів")
            
#             if processed % 30 == 0:
#                 pause = random.uniform(120, 300)
#                 print(f"☕️ Перерва {pause/60:.1f} хв")
#                 await asyncio.sleep(pause)
            
#             await asyncio.sleep(random.uniform(2, 6))
        
#         except FloodWaitError as e:
#             pd.DataFrame({'id': list(collected_ids)}).to_csv(prog_f, index=False)
#             print(f"🛑 FloodWait {e.seconds}с")
#             await asyncio.sleep(e.seconds + 30)
#         except Exception as e:
#             print(f"   ❌ {row.id}: {e}")
    
#     pd.DataFrame({'id': list(collected_ids)}).to_csv(prog_f, index=False)
#     await client.disconnect()
#     print(f"\n✅ Завершено: {processed} каналів зібрано")

# asyncio.run(collect_missing_channels())

#ДОЗБІР ПО КАНАЛАМ ПІСЛЯ ПОЧАТКУ ВТОРГНЕННЯ

# for name in ['before', 'after']:
#     for f in [f'official_{name}_600.csv', f'official_{name}_progress.csv']:
#         try:
#             df = pd.read_csv(f)
#             if len(df) > 0:
#                 df.to_csv(f'official_{name}_final.csv', index=False, encoding='utf-8-sig')
#                 df.to_excel(f'official_{name}_final.xlsx', index=False)
#                 print(f"✅ {name}: {len(df)} постів → official_{name}_final")
#                 break
#         except:
#             pass

# async def collect_official_messages():
#     official = pd.read_excel('official_period_stats.xlsx')
#     client = TelegramClient('session', api_id, api_hash)
#     await client.start(phone)
    
#     cutoff = datetime(2022, 2, 24, tzinfo=timezone.utc)
    
#     for name, start, end, posts_col in [
#         ('before', None, cutoff, 'posts_before'),
#         ('after', cutoff, None, 'posts_after')
#     ]:
#         final_f = f'official_{name}_600.csv'
#         prog_f = f'official_{name}_progress.csv'
        
#         # Завантаження існуючих
#         collected, done = [], set()
#         for f in [final_f, prog_f]:
#             if os.path.exists(f):
#                 try:
#                     df = pd.read_csv(f)
#                     if len(df) > 0:
#                         collected = df.to_dict('records')
#                         done = set(df['channel_id'].unique())
#                         print(f"🔄 {name.upper()}: {len(collected)} постів з {f}")
#                         break
#                 except:
#                     pass
        
#         channels = official[(official[posts_col] > 0) & (~official['id'].isin(done))].copy()
#         old_total = 260
#         new_total = len(official)
#         target = round(600 / old_total * new_total)
#         needed = target - len(collected)
        
#         if len(channels) == 0 or needed <= 0:
#             print(f"✅ {name.upper()}: {len(collected)}/{target}")
        
#         total = channels[posts_col].sum()
#         channels['quota'] = (channels[posts_col] / total * needed).round().astype(int)
#         diff = needed - channels['quota'].sum()
#         if diff != 0:
#             channels.loc[channels.nlargest(abs(diff), posts_col).index, 'quota'] += np.sign(diff)
#         channels = channels[channels['quota'] > 0]
        
#         print(f"\n{'='*60}\n📅 {name.upper()}: {len(collected)} → {len(collected)+needed}\n{'='*60}")
        
#         for i, row in enumerate(channels.itertuples(), 1):
#             try:
#                 print(f"[{i}/{len(channels)}] {row.id}: квота {row.quota}")
                
#                 msgs = []
#                 async for msg in client.iter_messages(
#                     row.id,
#                     reverse=(name == 'after'),
#                     offset_date=start if name == 'after' else end
#                 ):
#                     if name == 'before':
#                         if msg.date >= cutoff:
#                             continue
#                     else:  # after
#                         if msg.date < cutoff:
#                             continue
                    
#                     if msg.text and len(msg.text.strip()) > 20:
#                         msgs.append({
#                             'channel_id': row.id, 'channel_label': row.label,
#                             'message_id': msg.id, 'date': msg.date.isoformat(),
#                             'text': msg.text, 'views': msg.views
#         })
                
#                 sample = random.sample(msgs, min(row.quota, len(msgs))) if msgs else []
#                 collected.extend(sample)
#                 print(f"   ✅ {len(sample)}/{len(msgs)} (всього: {len(collected)})")
                
#                 await asyncio.sleep(random.uniform(2, 5))
                
#                 if i % 15 == 0:
#                     pd.DataFrame(collected).to_csv(prog_f, index=False, encoding='utf-8-sig')
#                     print(f"💾 {len(collected)} постів")
#                     await asyncio.sleep(random.uniform(60, 120))
            
#             except FloodWaitError as e:
#                 pd.DataFrame(collected).to_csv(prog_f, index=False, encoding='utf-8-sig')
#                 await asyncio.sleep(e.seconds + 30)
#             except Exception as e:
#                 print(f"   ❌ {e}")
        
#         df = pd.DataFrame(collected)
#         df.to_csv(final_f, index=False, encoding='utf-8-sig')
#         df.to_excel(final_f.replace('.csv', '.xlsx'), index=False)
#         print(f"\n✅ {name.upper()}: {len(df)} → {final_f}")
    
#     await client.disconnect()


# asyncio.run(collect_official_messages())

#Collection of a sample out of all channels in occupied territories

# Окремий скрипт для авторизації

# ACCOUNTS = {
#     'account1': {
#         'api_id': 'YOUR_API_ID',
#         'api_hash': 'YOUR_API_HASH',
#         'phone': 'YOUR_PHONE_NUMBER',
#         'session': 'session_acc1'
#     },
#     'account2': {
#         'api_id': 'YOUR_API_ID',
#         'api_hash': 'YOUR_API_HASH',
#         'phone': 'YOUR_PHONE_NUMBER',
#         'session': 'session_acc2'
#     }
# }


# # Створення папок
# os.makedirs('messages', exist_ok=True)
# for region in ['TOT_Crimea', 'TOT_Donetsk', 'TOT_Luhansk', 'TOT_Kherson', 'TOT_Zaporizhzhia']:
#     os.makedirs(f'messages/{region}', exist_ok=True)

# async def collect_for_account(account_name, account_config, channels_subset):
#     """Збір даних для одного акаунта"""
    
#     client = TelegramClient(account_config['session'], account_config['api_id'], account_config['api_hash'])
#     await client.connect()
    
#     # Перевірка авторизації (БЕЗ автоматичної авторизації)
#     if not await client.is_user_authorized():
#         print(f"❌ [{account_name}] НЕ АВТОРИЗОВАНИЙ!")
#         print(f"   Запусти окремо скрипт авторизації для {account_name}")
#         await client.disconnect()
#         return
    
#     print(f"✅ [{account_name}] Вже авторизований, використовую .session файл")
#     print(f"✅ [{account_name}] Підключено до Telegram\n")
    
#     progress_file = f'collection_progress_{account_name}.csv'
    
#     # Завантаження прогресу
#     if os.path.exists(progress_file):
#         progress_df = pd.read_csv(progress_file)
#         print(f"🔄 [{account_name}] Знайдено прогрес: {len(progress_df[progress_df['status']=='completed'])} завершено")
#     else:
#         progress_df = pd.DataFrame({
#             'channel_id': channels_subset['id'],
#             'region': channels_subset['region'],
#             'sample_size': channels_subset['sample_size'],
#             'collected': 0,
#             'status': 'pending',
#             'timestamp': None
#         })
#         progress_df.to_csv(progress_file, index=False)
    
#     processed = 0
    
#     for idx, row in channels_subset.iterrows():
#         channel_id = row['id']
#         region = row['region']
#         sampling_rate = row['sampling_rate']
        
#         # Перевірка чи вже зібрано
#         channel_progress = progress_df[progress_df['channel_id'] == channel_id]
#         if not channel_progress.empty and channel_progress.iloc[0]['status'] == 'completed':
#             continue
        
#         # Перевірка чи існує файл
#         output_file = f'messages/{region}/{channel_id}.csv'
#         if os.path.exists(output_file):
#             progress_df.loc[progress_df['channel_id']==channel_id, 'status'] = 'completed'
#             progress_df.to_csv(progress_file, index=False)
#             continue
        
#         # Оновлення статусу
#         progress_df.loc[progress_df['channel_id']==channel_id, 'status'] = 'in_progress'
#         progress_df.to_csv(progress_file, index=False)
        
#         try:
#             print(f"\n[{account_name}] [{idx+1}/{len(channels_subset)}] {channel_id} ({region})")
#             print(f"   Sampling rate: кожен {sampling_rate}-й пост")
            
#             # Збір повідомлень
#             messages = []
#             counter = 0
            
#             async for msg in client.iter_messages(channel_id, reverse=True):
#                 counter += 1
                
#                 # Семплінг
#                 if counter % sampling_rate != 0:
#                     continue
                
#                 # Фільтр текстових постів
#                 if not msg.text or len(msg.text.strip()) <= 20:
#                     continue
                
#                 # Reactions
#                 reactions_str = ""
#                 if msg.reactions and msg.reactions.results:
#                     reactions_list = []
#                     for r in msg.reactions.results:
#                         emoji = r.reaction.emoticon if hasattr(r.reaction, 'emoticon') else str(r.reaction)
#                         reactions_list.append(f"{emoji}:{r.count}")
#                     reactions_str = ", ".join(reactions_list)
                
#                 messages.append({
#                     'channel_id': channel_id,
#                     'channel_label': row['label'],
#                     'message_id': msg.id,
#                     'date': msg.date.isoformat(),
#                     'text': msg.text,
#                     'views': msg.views if msg.views else 0,
#                     'reactions': reactions_str
#                 })
            
#             print(f"   ✅ Зібрано {len(messages)} постів")
            
#             # Збереження
#             if messages:
#                 df_messages = pd.DataFrame(messages)
#                 df_messages.to_csv(output_file, index=False, encoding='utf-8-sig')
            
#             # Оновлення прогресу
#             progress_df.loc[progress_df['channel_id']==channel_id, 'status'] = 'completed'
#             progress_df.loc[progress_df['channel_id']==channel_id, 'collected'] = len(messages)
#             progress_df.loc[progress_df['channel_id']==channel_id, 'timestamp'] = datetime.now().isoformat()
#             progress_df.to_csv(progress_file, index=False)
            
#             processed += 1
            
#             # Паузи
#             await asyncio.sleep(random.uniform(2, 6))
            
#             if processed % 20 == 0:
#                 long_pause = random.uniform(90, 180)
#                 print(f"☕️ [{account_name}] Велика перерва: {long_pause/60:.1f} хв")
#                 await asyncio.sleep(long_pause)
            
#             if processed % 10 == 0:
#                 print(f"💾 [{account_name}] Прогрес: {processed} каналів завершено")
        
#         except FloodWaitError as e:
#             print(f"🛑 [{account_name}] FloodWait {e.seconds}с")
#             progress_df.to_csv(progress_file, index=False)
#             await asyncio.sleep(e.seconds + random.uniform(5, 15))
#             continue
        
#         except Exception as e:
#             print(f"❌ [{account_name}] {channel_id}: {e}")
#             progress_df.loc[progress_df['channel_id']==channel_id, 'status'] = 'failed'
#             progress_df.to_csv(progress_file, index=False)
#             continue
    
#     await client.disconnect()
#     print(f"\n✅ [{account_name}] ЗАВЕРШЕНО: {processed} каналів")

# async def main():
#     # СПОЧАТКУ ПЕРЕВІРЯЄМО АВТОРИЗАЦІЮ ОБОХ АКАУНТІВ (послідовно)
#     print("🔐 ПЕРЕВІРКА АВТОРИЗАЦІЇ...\n")
    
#     for account_name, config in ACCOUNTS.items():
#         client = TelegramClient(config['session'], config['api_id'], config['api_hash'])
#         await client.connect()
        
#         if not await client.is_user_authorized():
#             print(f"⚠️ {account_name} НЕ авторизований")
#             print(f"   Авторизуємо...")
#             await client.start(config['phone'])
#             print(f"✅ {account_name} авторизовано!\n")
#         else:
#             print(f"✅ {account_name} вже авторизований\n")
        
#         await client.disconnect()
#         await asyncio.sleep(2)
    
#     print("="*60)
    
#     # 1. ПІДГОТОВКА ДАНИХ
#     df_main = pd.read_excel(fin_tot, sheet_name='MAIN')
#     df_sampling = pd.read_excel(fin_tot, sheet_name='Sampling_Info')
    
#     df = pd.merge(df_main, df_sampling[['id', 'sample_size', 'sampling_rate']], on='id', how='inner')
    
#     # Фільтрація
#     exclude_categories = ['authority', 'media_proxy', 'org_proxy', 'bot', 'closed', 'NA', 'party']
#     df = df[~df['category'].isin(exclude_categories)].copy()
#     df = df[df['region'] != 'UA_TOT'].copy()
    
#     valid_regions = ['TOT_Crimea', 'TOT_Donetsk', 'TOT_Luhansk', 'TOT_Kherson', 'TOT_Zaporizhzhia']
#     df = df[df['region'].isin(valid_regions)].copy()
#     df = df[df['sampling_rate'].notna()].copy()
#     df['sampling_rate'] = df['sampling_rate'].astype(int)
    
#     # Сортування
#     df = df.sort_values(['sample_size', 'region']).reset_index(drop=True)
    
#     print(f"📊 Всього каналів для збору: {len(df)}")
#     print(f"📊 Розподіл по регіонах:")
#     print(df['region'].value_counts())
    
#     # 2. РОЗПОДІЛ КАНАЛІВ ПО АКАУНТАХ
#     mid_point = len(df) // 2
    
#     account1_channels = df.iloc[:mid_point].reset_index(drop=True)
#     account2_channels = df.iloc[mid_point:].reset_index(drop=True)
    
#     print(f"\n📌 Account 1: {len(account1_channels)} каналів")
#     print(f"📌 Account 2: {len(account2_channels)} каналів\n")
#     print("="*60)
#     print("🚀 СТАРТ ЗБОРУ ДАНИХ")
#     print("="*60)
    
#     # 3. ПАРАЛЕЛЬНИЙ ЗАПУСК
#     await asyncio.gather(
#         collect_for_account('account1', ACCOUNTS['account1'], account1_channels),
#         collect_for_account('account2', ACCOUNTS['account2'], account2_channels)
#     )
    
#     # 4. СТАТИСТИКА
#     print("\n" + "="*60)
#     print("✅ ЗАВЕРШЕНО")
#     print("="*60)
    
#     prog1 = pd.read_csv('collection_progress_account1.csv') if os.path.exists('collection_progress_account1.csv') else pd.DataFrame()
#     prog2 = pd.read_csv('collection_progress_account2.csv') if os.path.exists('collection_progress_account2.csv') else pd.DataFrame()
    
#     if not prog1.empty and not prog2.empty:
#         total_progress = pd.concat([prog1, prog2])
        
#         print(f"\n📊 СТАТИСТИКА:")
#         print(f"   Завершено: {len(total_progress[total_progress['status']=='completed'])}")
#         print(f"   Зібрано постів: {total_progress['collected'].sum():,}")
#         print(f"\n📁 По регіонах:")
#         stats = total_progress[total_progress['status']=='completed'].groupby('region')['collected'].agg(['count', 'sum'])
#         print(stats)

# if __name__ == '__main__':
#     asyncio.run(main())



#UPDATE AFTER MANUAL CODING 

# df = pd.read_excel('fin_tot.xlsx', sheet_name='MAIN')
# print(f"📊 Завантажено {len(df)} каналів")

# # 2. РОЗПОДІЛ КАНАЛІВ
# official_ids = set(df[df['category'] == 'authority']['id'].dropna())
# exclude = ['authority', 'media_proxy', 'org_proxy', 'bot', 'closed', 'NA', 'party']
# nonofficial_ids = set(df[~df['category'].isin(exclude) & (df['region'] != 'UA_TOT')]['id'].dropna())

# print(f"\n📋 Офіційних каналів: {len(official_ids)}")
# print(f"📊 Неофіційних каналів: {len(nonofficial_ids)}")

# # 3. СТВОРЕННЯ ПАПКИ ДЛЯ ОФІЦІЙНИХ
# os.makedirs('messages_official', exist_ok=True)
# for region in ['TOT_Crimea', 'TOT_Donetsk', 'TOT_Luhansk', 'TOT_Kherson', 'TOT_Zaporizhzhia']:
#     os.makedirs(f'messages_official/{region}', exist_ok=True)

# # 4. ПЕРЕВІРКА ФАЙЛІВ У ПАПЦІ messages/
# moved = 0
# missing_official = []
# missing_nonofficial = []

# for region in ['TOT_Crimea', 'TOT_Donetsk', 'TOT_Luhansk', 'TOT_Kherson', 'TOT_Zaporizhzhia']:
#     msg_dir = f'messages/{region}'
#     if not os.path.exists(msg_dir):
#         continue
    
#     for filename in os.listdir(msg_dir):
#         if not filename.endswith('.csv'):
#             continue
        
#         channel_id = filename.replace('.csv', '')
#         source = f'{msg_dir}/{filename}'
        
#         # Перевірка: чи це офіційний канал?
#         if channel_id in official_ids:
#             dest = f'messages_official/{region}/{filename}'
#             shutil.move(source, dest)
#             moved += 1
#             print(f"✅ Переміщено офіційний: {channel_id}")

# print(f"\n📦 Переміщено {moved} файлів офіційних каналів")

# # 5. ПЕРЕВІРКА ВІДСУТНІХ ФАЙЛІВ
# for channel_id in official_ids:
#     channel_row = df[df['id'] == channel_id].iloc[0]
#     region = channel_row['region']
#     file_path = f'messages_official/{region}/{channel_id}.csv'
    
#     if not os.path.exists(file_path):
#         missing_official.append(channel_id)

# for channel_id in nonofficial_ids:
#     channel_row = df[df['id'] == channel_id].iloc[0]
#     region = channel_row['region']
#     file_path = f'messages/{region}/{channel_id}.csv'
    
#     if not os.path.exists(file_path):
#         missing_nonofficial.append(channel_id)

# print(f"\n🔍 ВІДСУТНІ ФАЙЛИ:")
# print(f"   Офіційні: {len(missing_official)}")
# print(f"   Неофіційні: {len(missing_nonofficial)}")

# # 6. ЗБЕРЕЖЕННЯ СПИСКІВ ДЛЯ ДОЗБОРУ
# if missing_official:
#     pd.DataFrame({'channel_id': missing_official}).to_csv('missing_official.csv', index=False)
#     print(f"💾 Список відсутніх офіційних: missing_official.csv")

# if missing_nonofficial:
#     pd.DataFrame({'channel_id': missing_nonofficial}).to_csv('missing_nonofficial.csv', index=False)
#     print(f"💾 Список відсутніх неофіційних: missing_nonofficial.csv")

# print("\n✅ ПЕРЕВІРКА ЗАВЕРШЕНА")

# #Review the collected messages in comparison to the sampling info, 
# # as well as verifying statistical significance

# fin_tot = 'fin_tot_19Mar.xlsx'
# main = pd.read_excel(fin_tot, sheet_name='MAIN')
# sampling = pd.read_excel(fin_tot, sheet_name='Sampling_Info')

# # Додати region до sampling
# if 'region' not in sampling.columns:
#     sampling = sampling.merge(main[['id', 'region']], on='id', how='left')

# # Перевірка зібраних файлів
# results = []
# for idx, row in sampling.iterrows():
#     channel_id = row['id']
#     region = row['region']
#     file_path = f'messages/{region}/{channel_id}.csv'
    
#     if os.path.exists(file_path):
#         try:
#             df = pd.read_csv(file_path)
#             collected = len(df)
#         except:
#             collected = 0
#     else:
#         collected = 0
    
#     results.append({
#         'channel_id': channel_id,
#         'region': region,
#         'collected': collected
#     })

# results_df = pd.DataFrame(results)

# # Фільтр non-official для популяції
# exclude = ['authority', 'bot', 'closed', 'business', 'NA', 'org_proxy', 'party', 'education']
# main_non_official = main[~main['category'].isin(exclude) & (main['region'] != 'UA_TOT')].copy()

# main_non_official['total_messages'] = pd.to_numeric(main_non_official['total_messages'], errors='coerce').fillna(0)
# total_population = main_non_official['total_messages'].sum()
# total_collected = results_df['collected'].sum()
# sampling_rate = total_collected / total_population

# print("="*80)
# print("РОЗРАХУНОК CONFIDENCE INTERVAL")
# print("="*80)

# print(f"\n📊 ГЕНЕРАЛЬНА СУКУПНІСТЬ (non-official, без UA_TOT):")
# print(f"   Всього каналів: {len(main_non_official)}")
# print(f"   Всього постів: {total_population:,.0f}")
# print(f"   Зібрано: {total_collected:,}")
# print(f"   Sampling rate: {sampling_rate:.2%}")

# for confidence in [0.90, 0.95, 0.99]:
#     z = stats.norm.ppf(1 - (1-confidence)/2)
#     p = 0.5
#     n = total_collected
#     N = total_population
    
#     fpc = np.sqrt((N - n) / (N - 1))
#     margin_error = z * np.sqrt(p * (1-p) / n) * fpc
    
#     print(f"\n{confidence*100:.0f}% CI: ±{margin_error*100:.2f}%")

# z_95 = 1.96
# fpc_95 = np.sqrt((total_population - total_collected) / (total_population - 1))
# me_95 = z_95 * np.sqrt(0.5 * 0.5 / total_collected) * fpc_95

# print(f"\n✅ {total_collected:,} постів з {total_population:,.0f}:")
# print(f"   95% CI: ±{me_95*100:.2f}%")
# print(f"   {'✅ ДОСТАТНЯ для ±5%' if me_95 <= 0.05 else '⚠️ Потрібно більше'}")

