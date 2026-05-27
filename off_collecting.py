import asyncio
import os
import random
from datetime import datetime, timezone
import pandas as pd
import numpy as np

from telethon import TelegramClient
from telethon.errors import FloodWaitError

import glob
import re
import pymorphy3


ACCOUNT_CONFIG = {
    API_ID = 'your_API'        
    API_HASH = 'your_hash'
    FIN_TOT = 'fin_tot.xlsx'  
    MESSAGES_OFFICIAL_DIR = 'messages_official'}

base_dir = 'messages_official'
os.makedirs(base_dir, exist_ok=True)
for region in ['TOT_Crimea', 'TOT_Donetsk', 'TOT_Luhansk', 'TOT_Kherson', 'TOT_Zaporizhzhia']:
    os.makedirs(f'{base_dir}/{region}', exist_ok=True)


# ─── SAMPLING OFFICIAL CHANNELS ──────────────────────────────────
def calculate_sample_size(total_messages, confidence=0.95, margin_error=0.05, proportion=0.5):
    if total_messages <= 0:
        return 0
    z_scores = {0.90: 1.645, 0.95: 1.96, 0.99: 2.576}
    z = z_scores.get(confidence, 1.96)
    
    n = (z**2 * proportion * (1 - proportion)) / (margin_error**2)
    
    if total_messages < 100000:
        n_adjusted = n / (1 + (n - 1) / total_messages)
    else:
        n_adjusted = n
        
    return int(np.ceil(n_adjusted))


# ─── SCRIPT OF DATA COLLECTION──────────────────────────────────────
async def main():
    # STEP 1: Check audit results and calculate quotas

    try:
        df_volume = pd.read_excel('official_channels_volume.xlsx')
    except Exception as e:
        print(f"❌ Did not open official_channels_volume.xlsx: {e}")
        return
    
    vol_col = 'Після' if 'Після' in df_volume.columns else 'total_messages'
    if vol_col not in df_volume.columns:
        vol_col = df_volume.select_dtypes(include=[np.number]).columns[-1]
    
    df_volume['total_messages'] = pd.to_numeric(df_volume[vol_col], errors='coerce').fillna(0).astype(int)
    
    # Quotes calculation
    df_volume['sample_size'] = df_volume['total_messages'].apply(lambda x: calculate_sample_size(x))
    df_volume['sampling_rate'] = (df_volume['total_messages'] / df_volume['sample_size']).round().fillna(1).astype(int)
    df_volume['sampling_rate'] = df_volume['sampling_rate'].apply(lambda x: max(1, x))
    
    if 'channel_id' in df_volume.columns and 'id' not in df_volume.columns:
        df_volume['id'] = df_volume['channel_id']
    if 'id' not in df_volume.columns:
        df_volume['id'] = df_volume.select_dtypes(include=[object]).columns[0]

    df_volume.to_excel('official_channels_sampling_config.xlsx', index=False)
    print("✅ Quotes are saved in file 'official_channels_sampling_config.xlsx'!")
    
    df_active = df_volume[df_volume['total_messages'] > 0].reset_index(drop=True)
    print(f"📊 The total sample of channels: {len(df_active)}")
    print("="*70)
    
    # STEP 2: Acces to Telegram
    print("🔐 STEP 2: Acces to Telegram...")
    client = TelegramClient(ACCOUNT_CONFIG['session'], ACCOUNT_CONFIG['api_id'], ACCOUNT_CONFIG['api_hash'])
    await client.connect()
    
    if not await client.is_user_authorized():
        print("⚠️ Session does not authorised! ...")
        await client.start(phone=ACCOUNT_CONFIG['phone'])
        
    print("✅ Аuthorisation is successful! Starting the data collection.")
    print("="*70)
    
    progress_file = 'collection_progress_official_mono.csv'
    if os.path.exists(progress_file):
        progress_df = pd.read_csv(progress_file)
    else:
        progress_df = pd.DataFrame({
            'channel_id': df_active['id'],
            'region': df_active['region'],
            'sample_size': df_active['sample_size'],
            'collected': 0,
            'status': 'pending',
            'timestamp': None
        })
        progress_df.to_csv(progress_file, index=False)
    
    processed = 0
    
    # STEP 3: Collecting all channels
    for idx, row in df_active.iterrows():
        channel_id = row['id']
        region = row['region']
        sampling_rate = int(row['sampling_rate'])
        
        # Check the status
        current_status = progress_df.loc[progress_df['channel_id'] == channel_id, 'status'].values
        if len(current_status) > 0 and current_status[0] == 'completed':
            continue
            
        # Check the physical presence of the file on the disc
        output_file = f'{base_dir}/{region}/{channel_id}.xlsx'
        if os.path.exists(output_file):
            print(f"📦 [{idx+1}/{len(df_active)}] {channel_id} вже викачано раніше. Пропускаємо.")
            progress_df.loc[progress_df['channel_id'] == channel_id, 'status'] = 'completed'
            progress_df.to_csv(progress_file, index=False)
            continue
            
        progress_df.loc[progress_df['channel_id'] == channel_id, 'status'] = 'in_progress'
        progress_df.to_csv(progress_file, index=False)
            
            messages = []
            counter = 0
            
            async for msg in client.iter_messages(channel_id, reverse=True):
                counter += 1
                if counter % sampling_rate != 0:
                    continue
                if not msg.text or len(msg.text.strip()) <= 20:
                    continue
                
                # Text of reactions
                reactions_str = ""
                if msg.reactions and msg.reactions.results:
                    reactions_list = []
                    for r in msg.reactions.results:
                        emoji = r.reaction.emoticon if hasattr(r.reaction, 'emoticon') else str(r.reaction)
                        reactions_list.append(f"{emoji}:{r.count}")
                    reactions_str = ", ".join(reactions_list)
                
                messages.append({
                    'channel_id': channel_id,
                    'channel_label': row.get('label', channel_id),
                    'message_id': msg.id,
                    'date': msg.date.isoformat() if msg.date else "",
                    'text': msg.text,
                    'views': msg.views if msg.views else 0,
                    'reactions': reactions_str
                })
            
            # Writing personal Excel file
            if messages:
                df_messages = pd.DataFrame(messages)
                df_messages.to_excel(output_file, index=False, engine='openpyxl')
                print(f"   ✅ Successfully saved in Excel: '{output_file}' ({len(messages)} постів)")
            else:
                print("   ⚠️ There were no text posts.")
            
            # Оновлення статусу
            progress_df.loc[progress_df['channel_id'] == channel_id, 'status'] = 'completed'
            progress_df.loc[progress_df['channel_id'] == channel_id, 'collected'] = len(messages)
            progress_df.loc[progress_df['channel_id'] == channel_id, 'timestamp'] = datetime.now().isoformat()
            progress_df.to_csv(progress_file, index=False)
            
            processed += 1
            
            await asyncio.sleep(random.uniform(2, 5))
            
            # Technical pause per 10 channels
            if processed % 10 == 0:
                long_pause = random.uniform(60, 120)
                print(f"☕️ ТTechnical pause: {long_pause:.1f} сек...")
                await asyncio.sleep(long_pause)
                
        except FloodWaitError as e:
            print(f"🛑 Got FloodWait from Telegram! Wait for {e.seconds} seconds...")
            await asyncio.sleep(e.seconds + 10)
            continue
        except Exception as e:
            print(f"❌ Channel error {channel_id}: {e}")
            progress_df.loc[progress_df['channel_id'] == channel_id, 'status'] = 'failed'
            progress_df.to_csv(progress_file, index=False)
            continue
            
    await client.disconnect()
    print("\n" + "="*70)
    print("🎉 We are done!")
    print("="*70)

if __name__ == '__main__':
    import asyncio
    asyncio.run(main())

#CALCULATING IDENTITY MARKERS
# ─── 1. INITIALISATION AND FUNCTIONS FOR NORMALISATIONS ───────────────────────────────
morph = pymorphy3.MorphAnalyzer()

def normalize(text):
    if not isinstance(text, str):
        return ""
    return ' '.join(morph.parse(w)[0].normal_form for w in text.lower().split())

def get_marker_dicts(markers_df):
    local    = markers_df[markers_df['type'] == 'local']['маркер'].tolist()
    republic = markers_df[markers_df['type'] == 'republic']['маркер'].tolist()
    russian  = markers_df[markers_df['type'] == 'russian']['маркер'].tolist()
    return (
        {normalize(m): m for m in local},
        {normalize(m): m for m in republic},
        {normalize(m): m for m in russian}
    )

#Dates of the occupation of oblasts start
start_dates = {
    'TOT_Crimea': (2014, 1),
    'TOT_Donetsk': (2014, 2),
    'TOT_Luhansk': (2014, 2),
    'TOT_Kherson': (2022, 1),
    'TOT_Zaporizhzhia': (2022, 1),
    'TOT_Kharkiv': (2022, 1)
}

def calculate_duration_fixed(region, quarter_str):
    if region not in start_dates: 
        return 0
    try:
        start_year, start_q = start_dates[region]
        q_str = str(quarter_str)
        year, q_num = int(q_str[:4]), int(q_str[5])
        
        duration = (year - start_year) * 4 + (q_num - start_q) + 1
        return max(0, duration)
    except:
        return 0

# ─── 2. USE THE VOCABULARIES FROM TABLES───────────────────────────────
print("📂 Upload vocabularies...")
markers_before = pd.read_excel('TABLES/markers_before2022.xlsx', sheet_name='identity_markers')
markers_before = markers_before[markers_before['status'] == 'keep']
local_norm_before, republic_norm_before, russian_norm_before = get_marker_dicts(markers_before)

markers_after = pd.read_excel('TABLES/markers_after2022.xlsx', sheet_name='identity_markers')
markers_after = markers_after[markers_after['status'] == 'keep']
local_norm_after, republic_norm_after, russian_norm_after = get_marker_dicts(markers_after)

PEOPLE_WORDS = ['житель', 'жительниц', 'гражданин', 'гражданк', 'населен',
                'народ', 'молодежь', 'молодёжь', 'дети', 'ребят',
                'студент', 'ветеран', 'пенсионер', 'школьник', 'делегац']
REPUBLIC_ABBR = ['лнр', 'днр', 'лднр', 'хнр', 'знр', 'лнр/днр', 'днр/лнр']
RUSSIAN_DROP = ['наша страна', 'вся россия', 'православные']
IRONY_PATTERNS = [
    r'«[^»]*(?:лнр|днр|лднр|донбас|республик)[^»]*»',
    r'"[^"]*(?:лнр|днр|лднр|донбас|республик)[^"]*"',
    r'так\s+называем\w+\s+(?:лнр|днр|донбас|республик\w+)',
    r'т\.н\.\s+(?:лнр|днр|донбас|республик\w+)',
]

# ─── 3. FUNCTION OF MARKER SEARCH ────────────────────────────────────────────
def is_ironic(text_lower):
    return any(re.search(p, text_lower) for p in IRONY_PATTERNS)

def has_people_context(text_lower, abbr, window=60):
    for match in re.finditer(rf'\b{abbr}\b', text_lower):
        start = max(0, match.start() - window)
        end = min(len(text_lower), match.end() + window)
        if any(pw in text_lower[start:end] for pw in PEOPLE_WORDS):
            return True
    return False

def find_markers(text, marker_dict, marker_type=None):
    if not isinstance(text, str) or not text.strip():
        return None
    text_lower = text.lower()
    normalized_text = ' '.join(morph.parse(w)[0].normal_form for w in text_lower.split())
    found = []
    for norm_marker, orig_marker in marker_dict.items():
        if marker_type == 'russian' and orig_marker.lower() in RUSSIAN_DROP:
            continue
        if norm_marker in normalized_text:
            found.append(orig_marker)
    if marker_type == 'republic' and not is_ironic(text_lower):
        for abbr in REPUBLIC_ABBR:
            if re.search(rf'\b{abbr}\b', text_lower) and has_people_context(text_lower, abbr):
                if abbr.upper() not in [f.upper() for f in found]:
                    found.append(abbr.upper())
    return ', '.join(found) if found else None

def apply_markers_chunked(series, marker_dict, marker_type, channel_id, quarter):
    total = len(series)
    results = []
    for idx, text in enumerate(series):
        results.append(find_markers(text, marker_dict, marker_type))
    print(f"      ⏳ [{channel_id} | {quarter}] Оброблено постів: {total}")
    return results


# ─── 4. START OF THE QUARTER AUDIT─────────────────────────
print("\n🔎 START OF THE QUARTER AUDIT...")

base_dir = 'messages_official'
regions = ['TOT_Crimea', 'TOT_Donetsk', 'TOT_Luhansk', 'TOT_Kherson', 'TOT_Zaporizhzhia', 'TOT_Kharkiv']

all_xlsx_files = []
for reg in regions:
    reg_path = os.path.join(base_dir, reg)
    if os.path.exists(reg_path):
        all_xlsx_files.extend([(reg, f) for f in glob.glob(os.path.join(reg_path, "*.xlsx"))])

total_channels_to_process = len(all_xlsx_files)
print(f"📊 TOTAL OFFICIAL CHANNEL FOUND {total_channels_to_process}")
print("="*80)

quarterly_records = []

for global_idx, (reg, file_path) in enumerate(all_xlsx_files):
    ch_id = os.path.basename(file_path).replace('.xlsx', '')
    print(f"\n🚀 [Канал {global_idx + 1}/{total_channels_to_process}] Обробка: {ch_id} ({reg})")
    
    try:
        df_ch = pd.read_excel(file_path)
        if df_ch.empty or 'text' not in df_ch.columns:
            print(f"  ⚠️ CHANNEL {ch_id} IS EMPTY OR THERE ARE NO TEXT.")
            continue
        
        df_ch['date_parsed'] = pd.to_datetime(df_ch['date'], errors='coerce')
        df_ch = df_ch.dropna(subset=['date_parsed'])
        df_ch['quarter'] = df_ch['date_parsed'].dt.to_period('Q').astype(str)
        
        for quarter, df_q in df_ch.groupby('quarter'):
            year = df_q['date_parsed'].dt.year.iloc[0]
            
            if year < 2022:
                l_dict, rep_dict, rus_dict = local_norm_before, republic_norm_before, russian_norm_before
                period_val = "before_2022"
            else:
                l_dict, rep_dict, rus_dict = local_norm_after, republic_norm_after, russian_norm_after
                period_val = "after_2022"
                
            l_markers = apply_markers_chunked(df_q['text'], l_dict, 'local', ch_id, quarter)
            rep_markers = apply_markers_chunked(df_q['text'], rep_dict, 'republic', ch_id, quarter)
            rus_markers = apply_markers_chunked(df_q['text'], rus_dict, 'russian', ch_id, quarter)
            
            cnt_l = sum(1 for x in l_markers if x is not None)
            cnt_rep = sum(1 for x in rep_markers if x is not None)
            cnt_rus = sum(1 for x in rus_markers if x is not None)
            
            # 🔥 QUARTER_NUM FOR ALL CHANNELS
            q_num_calculated = calculate_duration_fixed(reg, quarter)
            
            quarterly_records.append({
                'region': reg,
                'channel_id': ch_id,
                'quarter': quarter,
                'quarter_num': q_num_calculated,  
                'period': period_val,
                'total_posts': len(df_q),
                'cnt_local': cnt_l,
                'cnt_republic': cnt_rep,
                'cnt_russian': cnt_rus
            })
            
    except Exception as e:
        print(f"  ❌ CRITICAL MISTAKES {ch_id}: {e}")

df_audit = pd.DataFrame(quarterly_records)

df_audit['freq_local'] = df_audit['cnt_local'] / df_audit['total_posts']
df_audit['freq_republic'] = df_audit['cnt_republic'] / df_audit['total_posts']
df_audit['freq_russian'] = df_audit['cnt_russian'] / df_audit['total_posts']

print("\n" + "="*80)
print("📊 REVIEW OF THE QUARTER_NUM):")
print(df_audit[['region', 'channel_id', 'quarter', 'quarter_num', 'total_posts', 'freq_local', 'freq_republic', 'freq_russian']].head(10))

output_file = 'official_markers_quarterly_audit.xlsx'
df_audit.to_excel(output_file, index=False)
print(f"\n🎉 DONE! RESULTS ARE AVAILABLE AT THE DOC '{output_file}'")