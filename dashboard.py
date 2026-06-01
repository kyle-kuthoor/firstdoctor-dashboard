import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings("ignore")

excel_file = "Nirushala May 2.xlsx"

# These are the daily sheets — we'll skip everything else
daily_sheets = [
    "04.05.2026", "05.05.2026", "12.05.2026", "13.05.2026",
    "14.05.2026", "15.05.2026", "18.05.2026", "19.05.2026",
    "20.6.2026", "21.06.2026", "22.05.2026", "25.05.2026",
    "26.05.2026", "27.05.2026", "28.05.2026", "29.05.2026"
]

all_data = []

for sheet in daily_sheets:
    try:
        df = pd.read_excel(excel_file, sheet_name=sheet, header=None)
        
        # Find rows where column 0 is "Doctor name" — these are header rows
        # Data rows are everything between header rows that isn't NaN
        current_doctor = None
        for _, row in df.iterrows():
            val = str(row[0]).strip()
            if val == "Doctor name":
                continue
            elif val == "Nirushala" or val == "nan":
                continue
            elif "Dr" in val:
                current_doctor = val
                all_data.append({
                    "date": sheet,
                    "doctor": current_doctor,
                    "patient": str(row[1]).strip() if pd.notna(row[1]) else None
                })
    except Exception as e:
        print(f"Could not read sheet {sheet}: {e}")

# Build dataframe
df_all = pd.DataFrame(all_data)
df_all = df_all[df_all["patient"].notna()]
df_all = df_all[df_all["patient"] != "nan"]
df_all = df_all[df_all["patient"] != "Patient name"]

print(f"Total patient engagements found: {len(df_all)}")
print(f"\nEngagements by doctor:")
print(df_all["doctor"].value_counts())
print(f"\nEngagements by date:")
print(df_all["date"].value_counts().sort_index())
sns.set_theme(style="whitegrid")

# ── CHART 1: Engagements by date ────────────────────────────
date_counts = df_all["date"].value_counts().sort_index()

plt.figure(figsize=(14, 5))
bars = plt.bar(date_counts.index, date_counts.values, 
               color=sns.color_palette("YlGn", len(date_counts)))

# Rotate x labels so dates don't overlap
plt.xticks(rotation=45, ha="right")
plt.title("Daily Patient Engagements — Nirushala May 2026", fontsize=14, pad=15)
plt.xlabel("Date")
plt.ylabel("Engagements")

# Add value labels on top of each bar
for i, (date, val) in enumerate(zip(date_counts.index, date_counts.values)):
    plt.text(i, val + 5, str(val), ha="center", fontsize=8)

plt.tight_layout()
plt.savefig("daily_engagements.png", dpi=150)
plt.close()
print("Chart 1 saved.")

# ── CHART 2: Engagements by doctor ──────────────────────────
doctor_counts = df_all["doctor"].value_counts()

plt.figure(figsize=(12, 6))
sns.barplot(y=doctor_counts.index, x=doctor_counts.values, palette="YlGn")

for i, val in enumerate(doctor_counts.values):
    plt.text(val + 5, i, str(val), va="center", fontsize=9)

plt.title("Total Engagements by Doctor — Nirushala May 2026", fontsize=14, pad=15)
plt.xlabel("Total Engagements")
plt.ylabel("Doctor")
plt.tight_layout()
plt.savefig("engagements_by_doctor.png", dpi=150)
plt.close()
print("Chart 2 saved.")
# ── CHART 3: KPI TRACKING ───────────────────────────────────
kpi_df = pd.read_excel(excel_file, sheet_name="KPI", header=None)

# Targets are in row 3, 4, 5 — column 4 is May
target_engagements = 660
target_conversions = 44
target_consultations = 18

# Actuals are in row 35 — columns 2, 3, 4
total_engagements = kpi_df.iloc[35, 2]
total_conversions = kpi_df.iloc[35, 3]
total_consultations = kpi_df.iloc[35, 4]

print(f"\nKPI Summary — May 2026:")
print(f"Cx Engagements:  {int(total_engagements)} / {target_engagements} ({total_engagements/target_engagements*100:.1f}%)")
print(f"Conversions:     {int(total_conversions)} / {target_conversions} ({total_conversions/target_conversions*100:.1f}%)")
print(f"Consultations:   {int(total_consultations)} / {target_consultations} ({total_consultations/target_consultations*100:.1f}%)")

# Progress bar chart
fig, ax = plt.subplots(figsize=(10, 4))

metrics = ["Cx Engagements", "Conversions", "Consultations"]
actuals = [total_engagements, total_conversions, total_consultations]
targets = [target_engagements, target_conversions, target_consultations]
pcts = [a/t*100 for a, t in zip(actuals, targets)]

colors = ["#6b9e4e" if p >= 100 else "#e8a838" if p >= 70 else "#e05c3a" for p in pcts]
ax.barh(metrics, pcts, color=colors)
ax.axvline(100, color="red", linestyle="--", label="Monthly Target")

for i, (pct, actual, target) in enumerate(zip(pcts, actuals, targets)):
    ax.text(pct + 1, i, f"{int(actual)} / {target} ({pct:.1f}%)", va="center", fontsize=10)

ax.set_xlim(0, 130)
ax.set_xlabel("% of Monthly Target")
ax.set_title("KPI Progress — Nirushala May 2026", fontsize=14, pad=15)
ax.legend()
plt.tight_layout()
plt.savefig("kpi_progress.png", dpi=150)
plt.close()
print("Chart 3 saved.")
# ── DASHBOARD: All 3 charts in one image ────────────────────
fig, axes = plt.subplots(1, 3, figsize=(20, 6))
fig.suptitle("Nirushala — May 2026 Performance Dashboard", 
             fontsize=16, fontweight="bold", y=1.02)

# Chart 1 - Daily engagements
date_counts = df_all["date"].value_counts().sort_index()
axes[0].bar(range(len(date_counts)), date_counts.values,
            color=sns.color_palette("YlGn", len(date_counts)))
axes[0].set_xticks(range(len(date_counts)))
axes[0].set_xticklabels(date_counts.index, rotation=45, ha="right", fontsize=7)
axes[0].set_title("Daily Engagements", fontsize=12)
axes[0].set_ylabel("Engagements")

# Chart 2 - By doctor
doctor_counts = df_all["doctor"].value_counts()
axes[1].barh(doctor_counts.index, doctor_counts.values,
             color=sns.color_palette("YlGn", len(doctor_counts)))
axes[1].set_title("Engagements by Doctor", fontsize=12)
axes[1].set_xlabel("Total Engagements")
# Shorten doctor names for readability
axes[1].set_yticklabels([d.replace("Dr ", "Dr. ")[:20] for d in doctor_counts.index], fontsize=8)

# Chart 3 - KPI progress
axes[2].barh(metrics, pcts, color=colors)
axes[2].axvline(100, color="red", linestyle="--", label="Target")
for i, (pct, actual, target) in enumerate(zip(pcts, actuals, targets)):
    axes[2].text(pct + 1, i, f"{int(actual)}/{target}", va="center", fontsize=9)
axes[2].set_xlim(0, 130)
axes[2].set_title("KPI Progress vs Target", fontsize=12)
axes[2].set_xlabel("% of Monthly Target")
axes[2].legend(fontsize=8)

plt.tight_layout()
plt.savefig("nirushala_dashboard.png", dpi=150, bbox_inches="tight")
plt.close()
print("Full dashboard saved as nirushala_dashboard.png")
# ── TEXT SUMMARY ────────────────────────────────────────────
print("\n" + "=" * 50)
print("NIRUSHALA — MAY 2026 SUMMARY")
print("=" * 50)
print(f"\nTotal patient engagements tracked: {len(df_all):,}")
print(f"Working days recorded:             {len(daily_sheets)}")
print(f"Average engagements per day:       {len(df_all)/len(daily_sheets):.0f}")
print(f"\nTop doctor by engagements:         {doctor_counts.index[0]} ({doctor_counts.values[0]})")
print(f"Busiest day:                        {date_counts.idxmax()} ({date_counts.max()} engagements)")
print(f"\nKPI Progress (partial month):")
print(f"  Cx Engagements:  {int(total_engagements):>4} / {target_engagements} ({total_engagements/target_engagements*100:.1f}%)")
print(f"  Conversions:     {int(total_conversions):>4} / {target_conversions} ({total_conversions/target_conversions*100:.1f}%)")
print(f"  Consultations:   {int(total_consultations):>4} / {target_consultations} ({total_consultations/target_consultations*100:.1f}%)")
print("\n" + "=" * 50)
cd ~/firstdoctor-dashboard
git init
git add dashboard.py
git commit -m "Initial commit - FirstDoctor Nirushala dashboard"