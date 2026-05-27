#Descriptive analysis
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import os

import plotly.graph_objects as go

#Palettes for visualisation
CP = {
    'p': '#0047AB', 's': '#86C5FF', 'g': '#FFA62B',
    'w': '#FFFFFF', 't': '#1E293B', 'grid': '#E2E8F0'
}

plt.rcParams.update({
    'font.family': 'serif', 'font.serif': ['Georgia', 'DejaVu Serif', 'serif'],
    'axes.facecolor': CP['w'], 'figure.facecolor': CP['w'],
    'text.color': CP['t'], 'axes.labelcolor': CP['t'],
    'axes.spines.top': False, 'axes.spines.right': False,
    'axes.grid': True, 'grid.color': CP['grid'], 'grid.alpha': 0.6
})


def get_color(key):
    return CP.get(key, CP['p'])

def get_palette(n=3):
    ext = [CP['p'], CP['s'], CP['g'], '#10B981', '#EC4899', '#8B5CF6', '#F59E0B']
    return ext[:n]

#General descriptive statistics in a table format: subscribers and total messages

def get_descriptive_stats(data, cols=['subscribers', 'total_messages']):
    stats = {}
    for col in cols:
        clean = data[col].dropna()
        stats[col] = {
            'N': len(clean),
            'Min': clean.min(),
            'Max': clean.max(),
            'Mean': clean.mean(),
            'Median': clean.median(),
            'Std': clean.std(),
            'Q1': clean.quantile(0.25),
            'Q3': clean.quantile(0.75)
        }
        # дати створення
    dates = data['created_at'].dropna()
    if len(dates) > 0 and hasattr(dates.min(), 'strftime'):
        stats['created_at'] = {
            'N': len(dates),
            'Min': dates.min().strftime('%Y-%m-%d'),
            'Max': dates.max().strftime('%Y-%m-%d'),
            'Mean': '', 'Median': '', 'Std': '', 'Q1': '', 'Q3': ''
        }
    return pd.DataFrame(stats).T
    

df = pd.read_excel('fin_tot_19Mar.xlsx', sheet_name='MAIN')

df['created_at'] = pd.to_datetime(df['created_at'], errors='coerce')
df['subscribers'] = pd.to_numeric(df['subscribers'], errors='coerce')
df['total_messages'] = pd.to_numeric(df['total_messages'], errors='coerce')

official = df[df['category'] == 'authority'].copy()
proxy_categories = ['org_proxy', 'party']
proxies = df[df['category'].isin(proxy_categories)].copy()

exclude = ['authority', 'bot', 'closed', 'business', 'NA', 'org_proxy', 'party', 'education']
non_official = df[~df['category'].isin(exclude) & (df['region'] != 'UA_TOT')].copy()

#General information about statistics
print(f"\n📋 OFFICIAL: {len(official)} channels")
print(get_descriptive_stats(official).to_string())

print(f"\n🎭 PROXY (parties and organisations): {len(proxies)} channels")
print(get_descriptive_stats(proxies).to_string())

print(f"\n📊 NON_OFFICIAL: {len(non_official)} channels")
print(get_descriptive_stats(non_official).to_string())

sum_off = official['subscribers'].sum()
sum_proxy = proxies['subscribers'].sum()
sum_non_off = non_official['subscribers'].sum()

grand_total_subs = sum_off + sum_proxy + sum_non_off
print(f"\n Total subscribers in all dataset:{grand_total_subs}")

# # Table with frequency of each channel
# os.makedirs('visualisations', exist_ok=True)

# counts = df[~df['category'].isin(['bot', 'closed', 'NA'])]['category'].value_counts().to_dict()

# total = sum(counts.values())
# rows = [[k, v, f"{v/total*100:.1f}%"] for k, v in counts.items()]
# rows.append(['TOTAL', total, '100%'])

# fig, ax = plt.subplots(figsize=(8, len(rows) * 0.5 + 1))
# ax.axis('off')
# t = ax.table(cellText=rows, colLabels=['CATEGORY', 'COUNT', 'PERCENTAGE'], loc='center', cellLoc='left')

# t.auto_set_font_size(False); t.set_fontsize(12); t.scale(1, 2.5)
# for (r, c), cell in t.get_celld().items():
#     cell.set_edgecolor(CP['grid'])
#     if r == 0:
#         cell.set_text_props(weight='bold', color='w', family='Georgia')
#         cell.set_facecolor(CP['p'])
#     elif r == len(rows):  # total row
#         cell.set_text_props(weight='bold', color=CP['t'], family='Georgia')
#         cell.set_facecolor('#E2E8F0')
#     else:
#         cell.set_text_props(family='Georgia', color=CP['t'])
#         cell.set_facecolor(CP['w'] if r % 2 else '#F1F5F9')

# plt.savefig('візуалізації/summary_table.png', dpi=300, bbox_inches='tight')
# plt.show()

# #Visualisation of the top 30 channels of the sample

# top_all = pd.concat([
#     official.nlargest(30, 'subscribers').assign(type='Official'),
#     non_official.nlargest(30, 'subscribers').assign(type='Non-Official')
# ]).nlargest(30, 'subscribers')[['label', 'subscribers', 'type', 'description']].copy()

# top_all['subscribers'] = top_all['subscribers'].apply(lambda x: f"{int(x):,}")
# top_all['description'] = top_all['description'].fillna('').apply(
#     lambda x: ' '.join(x.replace('\n', ' ').split())[:50] + '...'
# )
# top_all.insert(0, 'rank', range(1, len(top_all) + 1))
# rows = top_all.values.tolist()

# fig, ax = plt.subplots(figsize=(16, len(rows) * 0.55 + 0.8))
# ax.axis('off')
# t = ax.table(cellText=rows, colLabels=['#', 'CHANNEL', 'SUBSCRIBERS', 'TYPE', 'DESCRIPTION'],
#              loc='center', cellLoc='left', bbox=[0, 0, 1, 1])


# t.auto_set_font_size(False)
# t.set_fontsize(9)
# t.scale(1, 1.8)

# col_widths = [0.05, 0.22, 0.12, 0.10, 0.41]
# for (r, c), cell in t.get_celld().items():
#     cell.set_edgecolor(CP['grid'])
#     cell.set_width(col_widths[c])
#     if r == 0:
#         cell.set_text_props(weight='bold', color='w', family='Georgia')
#         cell.set_facecolor(CP['p'])
#     else:
#         type_val = rows[r-1][2] if r <= len(rows) else ''
#         cell.set_facecolor(CP['w'] if r % 2 else '#F1F5F9')
#         cell.set_text_props(family='Georgia', color=CP['t'])

# ax.set_title('Top 30 Channels by Subscribers', fontsize=14, color=CP['t'],
#              family='Georgia', pad=8, loc='center')
# plt.savefig('візуалізації/top30_all.png', dpi=300, bbox_inches='tight')
# plt.show()

# # Dates of the creation of the Telegram channels
# OCCUPATION_DATES = {
#     'TOT_Crimea':       '2014-02-27',
#     'TOT_Luhansk':      '2014-04-07',
#     'TOT_Donetsk':      '2014-04-07',
#     'TOT_Kherson':      '2022-02-24',
#     'TOT_Zaporizhzhia': '2022-02-24',
#     'TOT_Kharkiv':      '2022-02-24',
# }

# df['created_at'] = pd.to_datetime(df['created_at'], errors='coerce')
# df_dated = df[df['created_at'].notna() & df['region'].isin(OCCUPATION_DATES.keys())].copy()
# df_dated['is_official'] = df_dated['category'] == 'authority'

# monthly_off = df_dated[df_dated['is_official']].groupby(
#     df_dated[df_dated['is_official']]['created_at'].dt.to_period('M')).size().reset_index()
# monthly_off.columns = ['month', 'official']
# monthly_off['month'] = monthly_off['month'].dt.to_timestamp()

# monthly_non = df_dated[~df_dated['is_official']].groupby(
#     df_dated[~df_dated['is_official']]['created_at'].dt.to_period('M')).size().reset_index()
# monthly_non.columns = ['month', 'non_official']
# monthly_non['month'] = monthly_non['month'].dt.to_timestamp()

# monthly = monthly_off.merge(monthly_non, on='month', how='outer').fillna(0)
# monthly = monthly.sort_values('month')

# occupation_events = [
#     (pd.Timestamp('2014-02-27'), 'Crimea¹',          'right', 0.90),
#     (pd.Timestamp('2014-04-07'), 'Luhansk/Donetsk²', 'right', 0.75),
#     (pd.Timestamp('2022-02-24'), 'Kharkiv³',          'right', 0.90),
#     (pd.Timestamp('2022-02-24'), 'Kherson⁴',          'right',  0.72),
#     (pd.Timestamp('2022-02-24'), 'Zaporizhzhia⁵',   'right', 0.38),
# ]

# fig, ax = plt.subplots(figsize=(16, 7))
# fig.patch.set_facecolor('white')
# ax.set_facecolor('white')

# ax.bar(monthly['month'], monthly['official'], width=25,
#        color=CP['p'], alpha=0.9, edgecolor='none', label='Official')
# ax.bar(monthly['month'], monthly['non_official'], width=25,
#        bottom=monthly['official'], color=CP['s'], alpha=0.85,
#        edgecolor='none', label='Non-Official')

# total = monthly['official'] + monthly['non_official']
# for _, row in monthly.iterrows():
#     h = row['official'] + row['non_official']
#     if h > 5:
#         ax.text(row['month'], h + 0.3, str(int(h)),
#                 ha='center', va='bottom', fontsize=7, color='#1E293B', family='Georgia')

# for date, label, side, h in occupation_events:
#     ax.axvline(date, color='#1E293B', linestyle='--', linewidth=1.0, alpha=0.7)
#     offset = pd.Timedelta(days=-25) if side == 'right' else pd.Timedelta(days=60)
#     ha = 'right' if side == 'right' else 'left'
#     ax.text(date + offset, ax.get_ylim()[1] * h, label,
#             fontsize=8, color='#1E293B', family='Georgia', va='top', ha=ha)

# ax.spines['top'].set_visible(False)
# ax.spines['right'].set_visible(False)
# ax.spines['left'].set_visible(False)
# ax.spines['bottom'].set_color('#E2E8F0')
# ax.yaxis.set_visible(False)
# ax.xaxis.set_major_formatter(plt.matplotlib.dates.DateFormatter('%Y'))
# ax.xaxis.set_major_locator(plt.matplotlib.dates.YearLocator())
# ax.tick_params(axis='x', labelsize=10, colors='#1E293B')
# ax.legend(fontsize=9, loc='upper right', frameon=False,
#           prop={'family': 'Georgia'}, bbox_to_anchor=(0.99, 0.99))

# ax.set_title('Channel Creation Dates on Occupied Territories',
#              fontsize=15, family='Georgia', color='#1E293B', pad=12, loc='left')

# footnote = (
#     "¹ Crimea: 27.02.2014  ² Luhansk / Donetsk: 07.04.2014  "
#     "³ Kharkiv: 24.02.2022  ⁴ Kherson: 02.03.2022  ⁵ Zaporizhzhia: 04.03.2022\n"
#     f"* Occupation start dates by region.  Total channels: {len(df_dated):,}"
# )
# plt.figtext(0.01, 0.01, footnote, fontsize=8, family='Georgia', color='#64748B', va='bottom')
# plt.subplots_adjust(bottom=0.12)

# plt.savefig('візуалізації/channel_creation_dates.png', dpi=300, bbox_inches='tight')
# plt.show()

# #Mean, max and medium of subscribers in the channels
# stats = {n: get_descriptive_stats(d) for n, d in
#          [('Official', official), ('Proxies', proxies), ('Non-official', non_official)]}

# comparison = pd.DataFrame({
#     group: s.loc['subscribers', ['Mean', 'Median']] for group, s in stats.items()
# }).T.reset_index()
# comparison.columns = ['group', 'Mean', 'Median']

# x = range(len(comparison))
# width = 0.35

# fig, ax = plt.subplots(figsize=(10, 6))
# fig.patch.set_facecolor('white')
# ax.set_facecolor('white')

# bars1 = ax.bar([i - width/2 for i in x], comparison['Mean'],
#                width=width, color=CP['p'], alpha=0.9, edgecolor='none', label='Mean')
# bars2 = ax.bar([i + width/2 for i in x], comparison['Median'],
#                width=width, color=CP['s'], alpha=0.9, edgecolor='none', label='Median')

# for bar in bars1:
#     ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 500,
#             f"{int(bar.get_height()):,}", ha='center', va='bottom',
#             fontsize=9, color='#1E293B', family='Georgia')
# for bar in bars2:
#     ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 500,
#             f"{int(bar.get_height()):,}", ha='center', va='bottom',
#             fontsize=9, color='#1E293B', family='Georgia')

# ax.set_xticks(list(x))
# ax.set_xticklabels(comparison['group'], fontsize=11, family='Georgia', color='#1E293B')
# ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f'{int(v):,}'))
# ax.tick_params(axis='y', labelsize=9, colors='#64748B')

# ax.spines['top'].set_visible(False)
# ax.spines['right'].set_visible(False)
# ax.spines['left'].set_color('#E2E8F0')
# ax.spines['bottom'].set_color('#E2E8F0')
# ax.yaxis.grid(True, color='#E2E8F0', linewidth=0.8)
# ax.set_axisbelow(True)

# ax.legend(fontsize=10, frameon=False, prop={'family': 'Georgia'})
# ax.set_title('Subscribers by Channel Category', fontsize=15,
#              family='Georgia', color='#1E293B', pad=12, loc='left')

# plt.tight_layout()
# plt.savefig('візуалізації/subscribers_comparison.png', dpi=300, bbox_inches='tight')
# plt.show()

# # Boxplot for subscribers
# fig, ax = plt.subplots(figsize=(12, 5))
# fig.patch.set_facecolor('white')
# ax.set_facecolor('white')

# bp = ax.boxplot([official['subscribers'].dropna(),
#                  proxies['subscribers'].dropna(),
#                  non_official['subscribers'].dropna()],
#                 vert=False, patch_artist=True, widths=0.5,
#                 medianprops=dict(color=CP['p'], linewidth=2),
#                 whiskerprops=dict(color='#64748B', linewidth=1),
#                 capprops=dict(color='#64748B', linewidth=1),
#                 flierprops=dict(marker='o', color='#64748B', alpha=0.4, markersize=4))

# colors = [CP['p'], CP['s'], CP['g']]
# for patch, color in zip(bp['boxes'], colors):
#     patch.set_facecolor(color)
#     patch.set_alpha(0.85)
#     patch.set_edgecolor('none')

# ax.set_yticklabels([
#     f"Official (n={len(official)})",
#     f"Proxies (n={len(proxies)})",
#     f"Non-official (n={len(non_official)})"
# ], fontsize=11, family='Georgia', color='#1E293B')

# ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f'{int(v):,}'))
# ax.tick_params(axis='x', labelsize=9, colors='#64748B')

# ax.spines['top'].set_visible(False)
# ax.spines['right'].set_visible(False)
# ax.spines['left'].set_visible(False)
# ax.spines['bottom'].set_color('#E2E8F0')
# ax.xaxis.grid(True, color='#E2E8F0', linewidth=0.8)
# ax.set_axisbelow(True)

# ax.set_xlabel('Subscribers', fontsize=10, family='Georgia', color='#64748B')
# ax.set_title('Distribution of Subscribers by Channel Category',
#              fontsize=15, family='Georgia', color='#1E293B', pad=12, loc='left')

# plt.tight_layout()
# plt.savefig('візуалізації/boxplot_subscribers.png', dpi=300, bbox_inches='tight')
# plt.show()

# # ─── DESCRIPTIVE STATISTICS: SUBSCRIBER DISTRIBUTION ─────────────────────────

# fig, axes = plt.subplots(1, 3, figsize=(15, 5), sharey=True)
# fig.patch.set_facecolor('white')

# for ax, (name, data, color) in zip(axes, [
#     ('Official', official, CP['p']),
#     ('Proxies', proxies, CP['s']),
#     ('Non-official', non_official, CP['g'])
# ]):
#     ax.set_facecolor('white')
#     ax.hist(np.log10(data['subscribers'] + 1), bins=20, color=color,
#             edgecolor='none', alpha=0.85)
#     ax.axvline(np.log10(data['subscribers'].median() + 1),
#                color='#1E293B', linestyle='--', linewidth=1.5, label='Median')

#     ax.spines['top'].set_visible(False)
#     ax.spines['right'].set_visible(False)
#     ax.spines['left'].set_color('#E2E8F0')
#     ax.spines['bottom'].set_color('#E2E8F0')
#     ax.yaxis.grid(True, color='#E2E8F0', linewidth=0.8)
#     ax.set_axisbelow(True)

#     ax.set_title(f'{name}\n(n={len(data)})', fontsize=12,
#                  family='Georgia', color='#1E293B', pad=8)
#     ax.set_xlabel('Log₁₀(Subscribers)', fontsize=9,
#                   family='Georgia', color='#64748B')
#     ax.tick_params(labelsize=9, colors='#64748B')
#     ax.legend(fontsize=9, frameon=False, prop={'family': 'Georgia'})

# axes[0].set_ylabel('Frequency', fontsize=10, family='Georgia', color='#64748B')

# fig.suptitle('Distribution of Subscribers by Channel Category',
#              fontsize=15, family='Georgia', color='#1E293B', y=0.98)

# plt.tight_layout(rect=[0, 0, 1, 0.95])
# plt.savefig('візуалізації/hist_subscribers.png', dpi=300, bbox_inches='tight')
# plt.show()

# # #Dissaggregation based on the region

# regions_data = non_official.groupby('region').agg({
#     'subscribers': ['count', 'mean', 'median', 'std'],
#     'total_messages': ['mean', 'median']
# }).round(0)

# regions_data.columns = ['N', 'Mean_Subs', 'Median_Subs', 'Std_Subs', 'Mean_Msgs', 'Median_Msgs']
# regions_data = regions_data.reset_index()

# print("\n" + "="*100)
# print("СТАТИСТИКА ПО РЕГІОНАХ (неофіційні канали)")
# print("="*100)
# print(regions_data.to_string(index=False))

# regions = sorted(non_official['region'].unique())
# palette = get_palette(len(regions))

# fig, axes = plt.subplots(2, 3, figsize=(18, 12), sharey=False)
# fig.patch.set_facecolor('white')
# axes = axes.flatten()

# for i, region in enumerate(regions):
#     ax = axes[i]
#     ax.set_facecolor('white')
#     data = non_official[non_official['region'] == region]['subscribers'].dropna()

#     ax.hist(np.log10(data + 1), bins=15, color=palette[i], edgecolor='none', alpha=0.85)
#     ax.axvline(np.log10(data.median() + 1), color='#1E293B',
#                linestyle='--', linewidth=1.5, label='Median')

#     ax.spines['top'].set_visible(False)
#     ax.spines['right'].set_visible(False)
#     ax.spines['left'].set_color('#E2E8F0')
#     ax.spines['bottom'].set_color('#E2E8F0')
#     ax.yaxis.grid(True, color='#E2E8F0', linewidth=0.8)
#     ax.set_axisbelow(True)

#     ax.set_title(f'{region}\n(n={len(data)})', fontsize=11,
#                  family='Georgia', color='#1E293B', pad=8)
#     ax.set_xlabel('Log₁₀(Subscribers)', fontsize=9, family='Georgia', color='#64748B')
#     ax.tick_params(labelsize=9, colors='#64748B')
#     ax.legend(fontsize=9, frameon=False, prop={'family': 'Georgia'})

#     if i % 3 == 0:
#         ax.set_ylabel('Frequency', fontsize=10, family='Georgia', color='#64748B')

# # прибираємо зайві axes якщо регіонів менше 6
# for j in range(len(regions), len(axes)):
#     axes[j].set_visible(False)

# fig.suptitle('Subscriber Distribution by Region (Non-official Channels)',
#              fontsize=15, family='Georgia', color='#1E293B')

# plt.tight_layout(rect=[0, 0, 1, 0.94], h_pad=5, w_pad=3)
# plt.savefig('візуалізації/hist_regions.png', dpi=300, bbox_inches='tight')
# plt.show()


# #Check of the number of messages in the non-official channels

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

# # Розподіл по датам
# cutoff = pd.Timestamp('2022-02-24', tz='UTC')
# before_cutoff = 0
# after_cutoff = 0
# total_posts = 0
# regional_before = {}
# regional_after = {}

# for idx, row in sampling.iterrows():
#     channel_id = row['id']
#     region = row['region']
#     file_path = f'messages/{region}/{channel_id}.csv'
    
#     if os.path.exists(file_path):
#         try:
#             df = pd.read_csv(file_path)
#             df['date'] = pd.to_datetime(df['date'], utc=True)
            
#             before = len(df[df['date'] < cutoff])
#             after = len(df[df['date'] >= cutoff])
            
#             before_cutoff += before
#             after_cutoff += after
#             total_posts += len(df)
            
#             if region not in regional_before:
#                 regional_before[region] = 0
#                 regional_after[region] = 0
            
#             regional_before[region] += before
#             regional_after[region] += after
#         except Exception as e:
#             pass

# print(f"\n{'='*80}")
# print("РОЗПОДІЛ ПО ДАТАМ (24.02.2022)")
# print(f"{'='*80}")

# if total_posts > 0:
#     print(f"\n📅 ЗАГАЛЬНИЙ РОЗПОДІЛ:")
#     print(f"   ДО 24.02.2022: {before_cutoff:,} ({before_cutoff/total_posts*100:.1f}%)")
#     print(f"   ПІСЛЯ 24.02.2022: {after_cutoff:,} ({after_cutoff/total_posts*100:.1f}%)")
#     print(f"   ВСЬОГО: {total_posts:,}")
    
#     print(f"\n📊 РОЗПОДІЛ ПО РЕГІОНАХ:")
#     regional_df = pd.DataFrame({
#         'Регіон': list(regional_before.keys()),
#         'До 24.02.2022': list(regional_before.values()),
#         'Після 24.02.2022': list(regional_after.values())
#     })
#     regional_df['Всього'] = regional_df['До 24.02.2022'] + regional_df['Після 24.02.2022']
#     regional_df['% до'] = (regional_df['До 24.02.2022'] / regional_df['Всього'] * 100).round(1)
#     regional_df['% після'] = (regional_df['Після 24.02.2022'] / regional_df['Всього'] * 100).round(1)
    
#     print(regional_df.to_string(index=False))
# else:
#     print("\n⚠️ Не знайдено жодного файлу з повідомленнями")


# fig, ax = plt.subplots(figsize=(16, 9))
# fig.patch.set_facecolor('white')
# ax.set_facecolor('white')

# # Сортування по загальній кількості
# regional_sorted = regional_df.sort_values('Всього', ascending=True)

# regions = regional_sorted['Регіон']
# before = regional_sorted['До 24.02.2022']
# after = regional_sorted['Після 24.02.2022']
# total = regional_sorted['Всього']

# # Переклад назв регіонів
# region_names_en = {
#     'TOT_Donetsk': 'Donetsk',
#     'TOT_Crimea': 'Crimea',
#     'TOT_Zaporizhzhia': 'Zaporizhzhia',
#     'TOT_Kherson': 'Kherson',
#     'TOT_Luhansk': 'Luhansk',
#     'TOT_Kharkiv': 'Kharkiv'
# }
# regions_en = [region_names_en.get(r, r) for r in regions]

# # Stacked horizontal bar
# y_pos = np.arange(len(regions))
# bar_height = 0.75

# # Після (базовий шар) - блакитний
# ax.barh(y_pos, after, bar_height, color=CP['s'], 
#         edgecolor='white', linewidth=3, alpha=0.9)

# # До (поверх) - ультрамарин
# ax.barh(y_pos, before, bar_height, color=CP['p'], 
#         edgecolor='white', linewidth=3, alpha=0.95)

# # Анотації
# for i, (reg, tot, bef, aft) in enumerate(zip(regions_en, total, before, after)):
#     # % всередині синього бару
#     if bef > 0:
#         pct = bef/tot*100
#         text_pos = bef * 0.5
#         ax.text(text_pos, i, f'{pct:.1f}%', va='center', ha='center', 
#                 fontsize=13, color='white', fontweight='bold', family='Georgia')
    
#     # Загальна кількість ПІСЛЯ бару (праворуч від блакитного)
#     ax.text(tot + tot*0.03, i, f'{tot:,}', va='center', ha='left',
#             fontsize=14, color=CP['t'], fontweight='bold', family='Georgia')

# # Назви регіонів
# ax.set_yticks(y_pos)
# ax.set_yticklabels(regions_en, fontsize=14, family='Georgia', color=CP['t'])

# # Заголовок
# ax.set_title('Distribution of Posts Before/After Full-Scale Invasion (24.02.2022)', 
#              fontsize=17, fontweight='bold', pad=25, color=CP['t'], family='Georgia')

# # Прибрати все зайве
# ax.spines['top'].set_visible(False)
# ax.spines['right'].set_visible(False)
# ax.spines['bottom'].set_visible(False)
# ax.spines['left'].set_visible(False)
# ax.tick_params(bottom=False, left=False)
# ax.set_xticks([])
# ax.set_xlabel('')
# ax.grid(False)

# # Розширити x-axis щоб цифри влізли
# ax.set_xlim(0, total.max() * 1.15)

# plt.tight_layout()
# plt.savefig('posts_timeline_flourish.png', dpi=300, bbox_inches='tight', facecolor='white')
# plt.show()