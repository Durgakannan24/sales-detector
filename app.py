from flask import Flask, render_template
import pandas as pd
import matplotlib.pyplot as plt

app = Flask(__name__)

@app.route('/')
def home():

    # STEP 1: Load Excel File
    df = pd.read_excel("BI.xlsx")

    # STEP 2: Histogram (Total Sales)
    plt.figure()
    plt.hist(df['Total Sales'])
    plt.title("Distribution of Total Sales")
    plt.xlabel("Total Sales")
    plt.ylabel("Frequency")
    plt.savefig("static/histogram.png")
    plt.close()

    # STEP 3: Bar Chart (Sales by Category)
    plt.figure()
    df.groupby('Category')['Total Sales'].sum().plot(kind='bar')
    plt.title("Total Sales by Category")
    plt.xlabel("Category")
    plt.ylabel("Total Sales")
    plt.savefig("static/bar_chart.png")
    plt.close()

    # STEP 4: Scatter Plot (Quantity vs Total Sales)
    plt.figure()
    plt.scatter(df['Quantity'], df['Total Sales'])
    plt.title("Quantity vs Total Sales")
    plt.xlabel("Quantity")
    plt.ylabel("Total Sales")
    plt.savefig("static/scatter.png")
    plt.close()

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)