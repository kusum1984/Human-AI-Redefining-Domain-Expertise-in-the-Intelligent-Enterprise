import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.rcParams['font.size'] = 11
matplotlib.rcParams['figure.dpi'] = 150

np.random.seed(42)
rng = np.random.default_rng(42)

# -----------------------------------------------------------------
# Synthetic dataset 1: Emergency Department triage & documentation
# 6-month rollout of an AI clinical-documentation + triage-support
# copilot across 5 hospital sites (N = 4,800 encounters)
# -----------------------------------------------------------------
n = 4800
months = np.repeat(np.arange(1, 7), n // 6)
site = rng.choice(['Site A', 'Site B', 'Site C', 'Site D', 'Site E'], n)
condition = rng.choice(['Baseline (No AI)', 'Human+AI'], n, p=[0.5, 0.5])

# Domain-expertise level of the clinician using the tool (novice/intermediate/expert)
expertise = rng.choice(['Novice (<2y)', 'Intermediate (2-7y)', 'Expert (>7y)'], n,
                        p=[0.25, 0.45, 0.30])

# Base documentation time (minutes) — decreases with AI and with expertise, and over months (learning curve)
base_time = 18 + rng.normal(0, 3, n)
ai_effect = np.where(condition == 'Human+AI', -6.5, 0)
expertise_effect = np.select(
    [expertise == 'Novice (<2y)', expertise == 'Intermediate (2-7y)', expertise == 'Expert (>7y)'],
    [1.5, 0, -1.2]
)
learning_effect = np.where(condition == 'Human+AI', -0.35 * (months - 1), 0)
doc_time = np.clip(base_time + ai_effect + expertise_effect + learning_effect + rng.normal(0, 1.5, n), 4, None)

# Diagnostic concordance with final confirmed diagnosis (%) — proxy for accuracy
base_acc = 78 + rng.normal(0, 4, n)
ai_acc_effect = np.where(condition == 'Human+AI', 9, 0)
expertise_acc_effect = np.select(
    [expertise == 'Novice (<2y)', expertise == 'Intermediate (2-7y)', expertise == 'Expert (>7y)'],
    [-4, 0, 3]
)
# interaction: AI helps novices the most (skill-leveling effect), consistent with literature
interaction = np.where((condition == 'Human+AI') & (expertise == 'Novice (<2y)'), 6, 0)
accuracy = np.clip(base_acc + ai_acc_effect + expertise_acc_effect + interaction + rng.normal(0, 2, n), 40, 99.5)

# Patient-reported satisfaction (1-5 Likert, simulated continuous)
base_sat = 3.4 + rng.normal(0, 0.4, n)
ai_sat_effect = np.where(condition == 'Human+AI', 0.55, 0)
wait_penalty = -0.02 * (doc_time - 12)
satisfaction = np.clip(base_sat + ai_sat_effect + wait_penalty + rng.normal(0, 0.25, n), 1, 5)

# Time-to-triage-decision (minutes)
base_triage = 14 + rng.normal(0, 3, n)
ai_triage_effect = np.where(condition == 'Human+AI', -5.2, 0)
triage_time = np.clip(base_triage + ai_triage_effect + rng.normal(0, 1.2, n), 2, None)

df = pd.DataFrame({
    'month': months, 'site': site, 'condition': condition, 'expertise': expertise,
    'doc_time_min': doc_time, 'diagnostic_concordance_pct': accuracy,
    'satisfaction_1to5': satisfaction, 'triage_time_min': triage_time
})
import os
OUT_DATA = os.path.join(os.path.dirname(__file__), '..', 'data')
OUT_FIG = os.path.join(os.path.dirname(__file__), '..', 'figures')
os.makedirs(OUT_DATA, exist_ok=True)
os.makedirs(OUT_FIG, exist_ok=True)

df.to_csv(os.path.join(OUT_DATA, 'synthetic_ed_data.csv'), index=False)

# -----------------------------------------------------------------
# Chart 1: Documentation time & triage time, Baseline vs Human+AI
# -----------------------------------------------------------------
fig, ax = plt.subplots(figsize=(6.5, 4.2))
metrics = ['Documentation\ntime (min)', 'Time-to-triage\ndecision (min)']
baseline_vals = [df[df.condition == 'Baseline (No AI)'].doc_time_min.mean(),
                  df[df.condition == 'Baseline (No AI)'].triage_time_min.mean()]
ai_vals = [df[df.condition == 'Human+AI'].doc_time_min.mean(),
           df[df.condition == 'Human+AI'].triage_time_min.mean()]
x = np.arange(len(metrics))
w = 0.32
b1 = ax.bar(x - w/2, baseline_vals, w, label='Baseline (No AI)', color='#8fa3b0')
b2 = ax.bar(x + w/2, ai_vals, w, label='Human+AI Copilot', color='#1f6f8b')
for bars in (b1, b2):
    for b in bars:
        ax.text(b.get_x() + b.get_width()/2, b.get_height() + 0.3, f'{b.get_height():.1f}',
                 ha='center', fontsize=9)
ax.set_xticks(x); ax.set_xticklabels(metrics)
ax.set_ylabel('Minutes')
ax.set_title('Figure 1. Workflow Speed: Baseline vs. Human+AI Collaboration')
ax.legend(frameon=False)
ax.spines[['top', 'right']].set_visible(False)
plt.tight_layout()
plt.savefig(os.path.join(OUT_FIG, 'fig1_time.png'))
plt.close()

# -----------------------------------------------------------------
# Chart 2: Diagnostic concordance by expertise level x condition
# (shows the "domain understanding" effect / skill-leveling)
# -----------------------------------------------------------------
fig, ax = plt.subplots(figsize=(6.8, 4.3))
pivot = df.groupby(['expertise', 'condition'])['diagnostic_concordance_pct'].mean().unstack()
order = ['Novice (<2y)', 'Intermediate (2-7y)', 'Expert (>7y)']
pivot = pivot.loc[order]
x = np.arange(len(order))
w = 0.32
b1 = ax.bar(x - w/2, pivot['Baseline (No AI)'], w, label='Baseline (No AI)', color='#8fa3b0')
b2 = ax.bar(x + w/2, pivot['Human+AI'], w, label='Human+AI Copilot', color='#1f6f8b')
for bars in (b1, b2):
    for b in bars:
        ax.text(b.get_x() + b.get_width()/2, b.get_height() + 0.5, f'{b.get_height():.1f}%',
                 ha='center', fontsize=9)
ax.set_xticks(x); ax.set_xticklabels(order)
ax.set_ylabel('Diagnostic concordance (%)')
ax.set_ylim(0, 100)
ax.set_title('Figure 2. Diagnostic Concordance by Clinician Experience Level')
ax.legend(frameon=False, loc='lower right')
ax.spines[['top', 'right']].set_visible(False)
plt.tight_layout()
plt.savefig(os.path.join(OUT_FIG, 'fig2_accuracy.png'))
plt.close()

# -----------------------------------------------------------------
# Chart 3: Patient satisfaction trend over 6-month rollout
# -----------------------------------------------------------------
fig, ax = plt.subplots(figsize=(6.8, 4.2))
trend = df.groupby(['month', 'condition'])['satisfaction_1to5'].mean().unstack()
ax.plot(trend.index, trend['Baseline (No AI)'], marker='o', color='#8fa3b0', label='Baseline (No AI)')
ax.plot(trend.index, trend['Human+AI'], marker='o', color='#1f6f8b', label='Human+AI Copilot')
ax.set_xlabel('Month of rollout')
ax.set_ylabel('Patient satisfaction (1-5 scale)')
ax.set_title('Figure 3. Patient Satisfaction Trend During 6-Month Rollout')
ax.set_ylim(3, 4.6)
ax.legend(frameon=False)
ax.spines[['top', 'right']].set_visible(False)
ax.grid(alpha=0.25)
plt.tight_layout()
plt.savefig(os.path.join(OUT_FIG, 'fig3_satisfaction.png'))
plt.close()

# -----------------------------------------------------------------
# Chart 4: Distribution (box plot) of documentation time by condition
# -----------------------------------------------------------------
fig, ax = plt.subplots(figsize=(6.2, 4.2))
data_box = [df[df.condition == 'Baseline (No AI)'].doc_time_min,
            df[df.condition == 'Human+AI'].doc_time_min]
bp = ax.boxplot(data_box, labels=['Baseline (No AI)', 'Human+AI Copilot'], patch_artist=True,
                 medianprops=dict(color='black'))
colors = ['#8fa3b0', '#1f6f8b']
for patch, c in zip(bp['boxes'], colors):
    patch.set_facecolor(c)
ax.set_ylabel('Documentation time (minutes)')
ax.set_title('Figure 4. Distribution of Clinical Documentation Time')
ax.spines[['top', 'right']].set_visible(False)
plt.tight_layout()
plt.savefig(os.path.join(OUT_FIG, 'fig4_boxplot.png'))
plt.close()

# -----------------------------------------------------------------
# Summary stats table for the paper (printed for reference)
# -----------------------------------------------------------------
summary = df.groupby('condition').agg(
    mean_doc_time=('doc_time_min', 'mean'),
    mean_triage_time=('triage_time_min', 'mean'),
    mean_accuracy=('diagnostic_concordance_pct', 'mean'),
    mean_satisfaction=('satisfaction_1to5', 'mean')
).round(2)
print(summary)

from scipy import stats
b = df[df.condition == 'Baseline (No AI)']
a = df[df.condition == 'Human+AI']
for col in ['doc_time_min', 'triage_time_min', 'diagnostic_concordance_pct', 'satisfaction_1to5']:
    t, p = stats.ttest_ind(a[col], b[col], equal_var=False)
    d = (a[col].mean() - b[col].mean()) / np.sqrt((a[col].std()**2 + b[col].std()**2)/2)
    print(col, 't=', round(t,2), 'p=', p, 'cohens_d=', round(d,2))

print("N per condition:", df.condition.value_counts().to_dict())
