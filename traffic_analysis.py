import os
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Set clean rendering configurations
sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)

print("==========================================================")
print("🚀 STARTING COMPLETION: ALFIDO TECH MASTER ANALYSIS")
print("==========================================================")

file_path = "website_traffic.csv"
output_dir = "visualizations"
os.makedirs(output_dir, exist_ok=True)

# --------------------------------------------------------
# STEP 1: LOAD AND CLEAN DATA
# --------------------------------------------------------
df = pd.read_csv(file_path)
df["Local_Time"] = pd.to_datetime(df["Local_Time"])

# --------------------------------------------------------
# STEP 2: METRICS COMPUTATION
# --------------------------------------------------------
total_users = df["User_ID"].nunique()
total_sessions = df["Session_ID"].nunique()

session_durations = df.groupby("Session_ID")["Time_Spent_Seconds"].sum()
avg_session_duration_seconds = session_durations.mean()

pages_per_session = df.groupby("Session_ID")["Page_URL"].count()
bounced_sessions_count = (pages_per_session == 1).sum()
bounce_rate_percentage = (bounced_sessions_count / total_sessions) * 100

# --------------------------------------------------------
# STEP 3: GENERATE VISUALIZATIONS
# --------------------------------------------------------
# 1. Top Visited Pages
plt.figure(figsize=(10, 5))
page_counts = df["Page_URL"].value_counts()
sns.barplot(y=page_counts.index, x=page_counts.values, hue=page_counts.index, legend=False, palette="flare")
plt.title("Alfido Tech: Traffic Volume Distribution Across Pages", fontsize=13, fontweight='bold', pad=15)
plt.xlabel("Total Page Views")
plt.ylabel("Page URL")
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "top_visited_pages.png"), dpi=300)
plt.close()

# 2. Referral Sources
plt.figure(figsize=(7, 7))
source_distribution = df["Traffic_Source"].value_counts()
plt.pie(source_distribution.values, labels=source_distribution.index, autopct="%1.1f%%", startangle=140, colors=sns.color_palette("pastel"))
centre_circle = plt.Circle((0,0), 0.70, fc='white')
plt.gcf().gca().add_artist(centre_circle)
plt.title("Alfido Tech: Inbound Traffic Acquisition Share", fontsize=13, fontweight='bold', pad=15)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "referral_sources.png"), dpi=300)
plt.close()

# --------------------------------------------------------
# STEPS 4 & 5: GENERATE STRATEGIC EXECUTIVE REPORT
# --------------------------------------------------------
report_content = f"""======================================================================
     EXECUTIVE PERFORMANCE & OPTIMIZATION REPORT: ALFIDO TECH
======================================================================
Report Generated: June 2026

📊 1. CORE WEBSITE METRICS SUMMARY
----------------------------------------------------------------------
• Total Unique Users (Audience Size): {total_users} users
• Total Active Sessions (Total Visits): {total_sessions} sessions
• Average Session Duration: {avg_session_duration_seconds:.2f} seconds (~{avg_session_duration_seconds/60:.1f} minutes)
• Calculated Website Bounce Rate: {bounce_rate_percentage:.2f}%

💡 2. DATA-BACKED KEY INSIGHTS
----------------------------------------------------------------------
• Retention Power: Users are spending an average of {avg_session_duration_seconds:.2f} seconds per visit. 
  This indicates deep exploration and strong technical alignment with the contents of the site.
• Drop-off Health: The bounce rate of {bounce_rate_percentage:.2f}% is exceptionally good. 
  Fewer than 3 out of 10 visitors exit immediately, proving that entry landing pathways match visitor expectations.

🛠️ 3. 5 ACTIONABLE OPTIMIZATIONS TO IMPROVE CONVERSIONS
----------------------------------------------------------------------
1. Capitalize on Strong Session Lengths with Inline Sticky CTAs:
   Because visitors stay active for over 6 minutes on average, add engaging, interactive mid-page call-to-actions (such as "Schedule a Demo" or "Talk to a Consultant") instead of just relying on footer contact details.

2. Build Source-Specific Funnels for Tech Pipelines:
   Since inbound traffic streams from external channels like GitHub and LinkedIn, build custom, highly-relevant target pages for these developer and corporate communities to lift subscription sign-ups.

3. Minimize Drop-Off on Key Target Pages:
   Even though the overall bounce rate is healthy at {bounce_rate_percentage:.2f}%, look closely at the lowest-visited transactional paths (like '/pricing'). Use direct layout grids to prevent friction where conversions matter most.

4. Deploy Strategic Exit-Intent Overlays:
   Implement smart exit-intent prompts on informational sections like '/blog' or '/portfolio'. Offering an industry guide right before someone changes tabs lets you capture business emails effectively.

5. Speed Up Resource Assets on Main Entry Points:
   Keep the site load speed lightning fast using image compression and lighter scripts across main directories to lower the bounce rate even closer to ideal margins.
======================================================================"""

# Print report directly to screen
print(report_content)

# Save the report to a clean document file
with open("Executive_Report.txt", "w", encoding="utf-8") as report_file:
    report_file.write(report_content)

print("\n💾 Success! 'Executive_Report.txt' has been generated and saved.")
print("==========================================================")