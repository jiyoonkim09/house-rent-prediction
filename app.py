import joblib
import pandas as pd


def main():
    model = joblib.load("model.joblib")
    area = float(input("Enter Area: "))
    bedrooms = float(input("Enter Bedrooms: "))
    age = float(input("Enter Age: "))

    features = pd.DataFrame([{"Area": area, "Bedrooms": bedrooms, "Age": age}])
    prediction = model.predict(features)[0]
    print(f"Predicted Rent: {prediction:,.2f}")


if __name__ == "__main__":
    main()
