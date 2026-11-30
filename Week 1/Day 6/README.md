# Day 6: Visual Report for Non-Technical Stakeholders

A visual reporting pipeline built with Matplotlib and Seaborn analyzing sales performance across product categories, monthly trends, and product distribution.

---

## Executive Summary & Key Insights

### 1. Electronics Drives the Majority of Business Revenue
- **Chart:** `chart1_category_sales.png` (Bar Chart)
- **Insight:** The **Electronics** category generated $6,000, accounting for **75.6%** of total revenue. Accessories ($1,030) and Furniture ($900) serve as smaller supplementary revenue streams.
- **Actionable Takeaway:** Continue prioritizing inventory and marketing around high-margin electronics (specifically Laptops and Monitors).

### 2. Strong Growth Rebound in March
- **Chart:** `chart2_monthly_trend.png` (Line Chart)
- **Insight:** After a slight 12.8% revenue dip from January ($2,410) into February ($2,100), sales rebounded sharply in March reaching **$3,420** (+62.8% growth month-over-month).
- **Actionable Takeaway:** March showed the highest customer demand in Q1; investigate end-of-quarter purchasing cycles to replicate this momentum in Q2.

### 3. Laptops Represent Over 60% of Product Sales
- **Chart:** `chart3_product_share.png` (Pie Chart)
- **Insight:** **Laptops alone represent 60.5%** of all sales revenue ($4,800 out of $7,930), followed by Monitors at 15.1%. High-volume accessory items (Mice, Keyboards) provide high transaction volume but smaller financial share.
- **Actionable Takeaway:** Bundling accessories with Laptop purchases could boost overall order value.

---

## Generated Charts

1. `chart1_category_sales.png`: Total sales comparison across Electronics, Accessories, and Furniture.
2. `chart2_monthly_trend.png`: Q1 2024 revenue trend across January, February, and March.
3. `chart3_product_share.png`: Percentage breakdown of revenue by individual product.

---

## How to Run

1. Open terminal and navigate to Day 6:
   ```bash
   cd "Week 1/Day 6"
   ```
2. Run the script:
   ```bash
   python main.py
   ```
The 3 chart images will be saved automatically in the folder.
