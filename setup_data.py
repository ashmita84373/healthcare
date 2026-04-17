import pandas as pd

dataset = [
    {"Age": 45, "Gender": "Male", "Severity": "High", "No_of_Visits": 4, "Medication_Adherence": "Low", "Followup_Advice": "No", "Health_Condition": "Poor", "Days_Since_Last_Visit": 12, "Will_Revisit": "Yes"},
    {"Age": 50, "Gender": "Female", "Severity": "Moderate", "No_of_Visits": 3, "Medication_Adherence": "Moderate", "Followup_Advice": "Yes", "Health_Condition": "Average", "Days_Since_Last_Visit": 28, "Will_Revisit": "No"},
    {"Age": 60, "Gender": "Male", "Severity": "High", "No_of_Visits": 5, "Medication_Adherence": "Low", "Followup_Advice": "No", "Health_Condition": "Poor", "Days_Since_Last_Visit": 10, "Will_Revisit": "Yes"},
    {"Age": 35, "Gender": "Female", "Severity": "Low", "No_of_Visits": 2, "Medication_Adherence": "High", "Followup_Advice": "Yes", "Health_Condition": "Good", "Days_Since_Last_Visit": 40, "Will_Revisit": "No"},
    {"Age": 55, "Gender": "Male", "Severity": "High", "No_of_Visits": 6, "Medication_Adherence": "Low", "Followup_Advice": "No", "Health_Condition": "Poor", "Days_Since_Last_Visit": 8, "Will_Revisit": "Yes"},
    {"Age": 42, "Gender": "Female", "Severity": "Moderate", "No_of_Visits": 3, "Medication_Adherence": "Moderate", "Followup_Advice": "Yes", "Health_Condition": "Average", "Days_Since_Last_Visit": 25, "Will_Revisit": "No"},
    {"Age": 48, "Gender": "Male", "Severity": "High", "No_of_Visits": 4, "Medication_Adherence": "Low", "Followup_Advice": "No", "Health_Condition": "Poor", "Days_Since_Last_Visit": 14, "Will_Revisit": "Yes"},
    {"Age": 30, "Gender": "Female", "Severity": "Low", "No_of_Visits": 1, "Medication_Adherence": "High", "Followup_Advice": "Yes", "Health_Condition": "Good", "Days_Since_Last_Visit": 45, "Will_Revisit": "No"},
    {"Age": 65, "Gender": "Male", "Severity": "High", "No_of_Visits": 6, "Medication_Adherence": "Low", "Followup_Advice": "No", "Health_Condition": "Poor", "Days_Since_Last_Visit": 6, "Will_Revisit": "Yes"},
    {"Age": 38, "Gender": "Female", "Severity": "Moderate", "No_of_Visits": 2, "Medication_Adherence": "Moderate", "Followup_Advice": "Yes", "Health_Condition": "Average", "Days_Since_Last_Visit": 30, "Will_Revisit": "No"},
    {"Age": 52, "Gender": "Male", "Severity": "High", "No_of_Visits": 5, "Medication_Adherence": "Low", "Followup_Advice": "No", "Health_Condition": "Poor", "Days_Since_Last_Visit": 9, "Will_Revisit": "Yes"},
    {"Age": 29, "Gender": "Female", "Severity": "Low", "No_of_Visits": 1, "Medication_Adherence": "High", "Followup_Advice": "Yes", "Health_Condition": "Good", "Days_Since_Last_Visit": 50, "Will_Revisit": "No"},
    {"Age": 47, "Gender": "Male", "Severity": "Moderate", "No_of_Visits": 3, "Medication_Adherence": "Moderate", "Followup_Advice": "Yes", "Health_Condition": "Average", "Days_Since_Last_Visit": 27, "Will_Revisit": "No"},
    {"Age": 58, "Gender": "Female", "Severity": "High", "No_of_Visits": 5, "Medication_Adherence": "Low", "Followup_Advice": "No", "Health_Condition": "Poor", "Days_Since_Last_Visit": 11, "Will_Revisit": "Yes"},
    {"Age": 33, "Gender": "Male", "Severity": "Low", "No_of_Visits": 2, "Medication_Adherence": "High", "Followup_Advice": "Yes", "Health_Condition": "Good", "Days_Since_Last_Visit": 38, "Will_Revisit": "No"},
    {"Age": 62, "Gender": "Female", "Severity": "High", "No_of_Visits": 6, "Medication_Adherence": "Low", "Followup_Advice": "No", "Health_Condition": "Poor", "Days_Since_Last_Visit": 7, "Will_Revisit": "Yes"},
    {"Age": 41, "Gender": "Male", "Severity": "Moderate", "No_of_Visits": 3, "Medication_Adherence": "Moderate", "Followup_Advice": "Yes", "Health_Condition": "Average", "Days_Since_Last_Visit": 26, "Will_Revisit": "No"},
    {"Age": 53, "Gender": "Female", "Severity": "High", "No_of_Visits": 4, "Medication_Adherence": "Low", "Followup_Advice": "No", "Health_Condition": "Poor", "Days_Since_Last_Visit": 13, "Will_Revisit": "Yes"},
    {"Age": 36, "Gender": "Male", "Severity": "Low", "No_of_Visits": 2, "Medication_Adherence": "High", "Followup_Advice": "Yes", "Health_Condition": "Good", "Days_Since_Last_Visit": 42, "Will_Revisit": "No"},
    {"Age": 57, "Gender": "Female", "Severity": "High", "No_of_Visits": 5, "Medication_Adherence": "Low", "Followup_Advice": "No", "Health_Condition": "Poor", "Days_Since_Last_Visit": 10, "Will_Revisit": "Yes"}
]

df = pd.DataFrame(dataset)
df.to_csv('patient_data.csv', index=False)
print("Healthcare Dataset Saved!")