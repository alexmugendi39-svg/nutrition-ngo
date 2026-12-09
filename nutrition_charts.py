import pandas as pd
import matplotlib.pyplot as plt
import os
os.makedirs("charts", exist_ok=True)

df = pd.read_csv("nutrition_data.csv", encoding="utf-8-sig")
df.columns = df.columns.str.strip().str.lower()

# Chart 1 - County Best - Bar chart
avg_county = df.groupby("county")["weight_gain_kg"].mean().sort_values()
fig, ax = plt.subplots(figsize=(8, 4))
avg_county.plot(kind="barh", ax=ax, color=["#AED6F1", "#1F4E79", "#AED6F1"])
ax.set_title("Finding 1: Children in Kisumu are recovering fastest")
ax.set_xlabel("Average Weight Gain (kg)")
plt.tight_layout()
plt.savefig("charts/nutrition_county.png")
plt.close()

# Chart 2 - Attendance vs Outcomes - Scatter
fig, ax = plt.subplots(figsize=(8, 4))
ax.scatter(df["sessions_attended"], df["weight_gain_kg"], color="#1F4E79", s=80)
ax.set_title("Finding 2: When children come regularly, they get healthier")
ax.set_xlabel("Sessions Attended")
ax.set_ylabel("Weight Gain (kg)")
plt.tight_layout()
plt.savefig("charts/nutrition_attendance.png")
plt.close()

# Chart 3 - Age Group - Bar chart
avg_age = df.groupby("age_group")["weight_gain_kg"].mean()
# Panga kwa mpangilio
avg_age = avg_age.reindex(["0-2 years", "3-5 years", "6-10 years"])
fig, ax = plt.subplots(figsize=(8, 4))
avg_age.plot(kind="bar", ax=ax, color=["#1F4E79", "#AED6F1", "#AED6F1"])
ax.set_title("Finding 3: The youngest children benefit the most")
ax.set_ylabel("Average Weight Gain (kg)")
plt.tight_layout()
plt.savefig("charts/nutrition_age.png")
plt.close()
print("Done! Charts 3 zimetengenezwa")