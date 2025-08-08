import streamlit as st
import pickle

# Load models
model = {
    "diabetes": pickle.load(open('diabetes_model.sav', "rb")),
    "heart": pickle.load(open('heart_disease_model.sav', "rb")),
    "lungs": pickle.load(open('lungs_disease_model.sav', "rb")),
    "parkinsons": pickle.load(open('parkinsons_model.sav', "rb")),
    "thyroid": pickle.load(open('Thyroid_model.sav', "rb")),
}

# Dropdown menu
selectbox = st.selectbox(
    'Select disease to predict',
    ['diabetes prediction',
     'heart prediction',
     'lungs prediction',
     'parkinsons prediction',
     'thyroid prediction']
)

# Input helper function
def display_input(label, tooltip, key, type="number"):
    if type == "text":
        return st.text_input(label, key=key, help=tooltip)
    else:
        return st.number_input(label, key=key, help=tooltip)

# Diabetes
if selectbox == 'diabetes prediction':
    st.title("Diabetes Predictor")
    st.write("Enter the details below:")

    pregnancies = display_input("Pregnancies", "Number of pregnancies", 'pregnancies')
    glucose = display_input("Glucose", "Glucose level", 'glucose')
    blood_pressure = display_input("Blood Pressure", "Blood pressure", 'blood_pressure')
    skin_thickness = display_input("Skin Thickness", "Skin thickness", 'skin_thickness')
    insulin = display_input("Insulin", "Insulin level", 'insulin')
    bmi = display_input("BMI", "Body mass index", 'bmi')
    dpf = display_input("Diabetes Pedigree Function", "DPF", 'dpf')
    age = display_input("Age", "Age", 'age')

    if st.button("Predict"):
        prediction = model["diabetes"].predict([[pregnancies, glucose, blood_pressure, skin_thickness,
                                                 insulin, bmi, dpf, age]])
        result = "The person is diabetic." if prediction[0] == 1 else "No diabetes."
        st.success(result)

# Heart
elif selectbox == 'heart prediction':
    st.title("Heart Disease Predictor")
    st.write("Enter the details below:")

    age = display_input("Age", "Age", 'h_age')
    sex = display_input("Sex", "1 = Male, 0 = Female", 'h_sex')
    cp = display_input("Chest Pain Type", "Chest pain type (0–3)", 'cp')
    trestbps = display_input("Resting BP", "Resting blood pressure", 'trestbps')
    chol = display_input("Cholesterol", "Serum cholesterol", 'chol')
    fbs = display_input("Fasting Blood Sugar", "1 = true; 0 = false", 'fbs')
    restecg = display_input("Rest ECG", "Resting electrocardiographic results", 'restecg')
    thalach = display_input("Max Heart Rate", "Maximum heart rate achieved", 'thalach')
    exang = display_input("Exercise Induced Angina", "1 = yes; 0 = no", 'exang')
    oldpeak = display_input("Oldpeak", "ST depression", 'oldpeak')
    slope = display_input("Slope", "Peak exercise ST segment", 'slope')
    ca = display_input("CA", "Number of vessels", 'ca')
    thal = display_input("Thal", "Thalassemia (1–3)", 'thal')

    if st.button("Predict"):
        prediction = model["heart"].predict([[age, sex, cp, trestbps, chol, fbs, restecg, thalach,
                                              exang, oldpeak, slope, ca, thal]])
        result = "The person has heart disease." if prediction[0] == 1 else "No heart disease."
        st.success(result)

# Lungs
elif selectbox == 'lungs prediction':
    st.title("Lung Cancer Predictor")
    st.write("Enter the details below:")

    gender = display_input("Gender", "1 = Male, 0 = Female", 'gender')
    age = display_input("Age", "Age", 'l_age')
    smoking = display_input("Smoking", "1 = Yes, 0 = No", 'smoking')
    yellow_fingers = display_input("Yellow Fingers", "1 = Yes, 0 = No", 'yellow_fingers')
    anxiety = display_input("Anxiety", "1 = Yes, 0 = No", 'anxiety')
    peer_pressure = display_input("Peer Pressure", "1 = Yes, 0 = No", 'peer_pressure')
    chronic = display_input("Chronic Disease", "1 = Yes, 0 = No", 'chronic')
    fatigue = display_input("Fatigue", "1 = Yes, 0 = No", 'fatigue')
    allergy = display_input("Allergy", "1 = Yes, 0 = No", 'allergy')
    wheezing = display_input("Wheezing", "1 = Yes, 0 = No", 'wheezing')
    alcohol = display_input("Alcohol Consuming", "1 = Yes, 0 = No", 'alcohol')
    coughing = display_input("Coughing", "1 = Yes, 0 = No", 'coughing')
    sob = display_input("Shortness of Breath", "1 = Yes, 0 = No", 'sob')
    swallowing = display_input("Swallowing Difficulty", "1 = Yes, 0 = No", 'swallowing')
    chest_pain = display_input("Chest Pain", "1 = Yes, 0 = No", 'chest_pain')

    if st.button("Predict"):
        prediction = model["lungs"].predict([[gender, age, smoking, yellow_fingers, anxiety, peer_pressure,
                                              chronic, fatigue, allergy, wheezing, alcohol, coughing,
                                              sob, swallowing, chest_pain]])
        result = "The person has lung cancer." if prediction[0] == 1 else "No lung cancer."
        st.success(result)

# Parkinson's
elif selectbox == 'parkinsons prediction':
    st.title("Parkinson’s Disease Predictor")
    st.write("Enter the details below:")

    f0 = display_input("MDVP:Fo(Hz)", "", 'f0')
    fhi = display_input("MDVP:Fhi(Hz)", "", 'fhi')
    flo = display_input("MDVP:Flo(Hz)", "", 'flo')
    jitter = display_input("MDVP:Jitter(%)", "", 'jitter')
    jitter_abs = display_input("MDVP:Jitter(Abs)", "", 'jitter_abs')
    rap = display_input("MDVP:RAP", "", 'rap')
    ppq = display_input("MDVP:PPQ", "", 'ppq')
    ddp = display_input("Jitter:DDP", "", 'ddp')
    shimmer = display_input("MDVP:Shimmer", "", 'shimmer')
    shimmer_db = display_input("MDVP:Shimmer(dB)", "", 'shimmer_db')
    apq3 = display_input("Shimmer:APQ3", "", 'apq3')
    apq5 = display_input("Shimmer:APQ5", "", 'apq5')
    apq = display_input("MDVP:APQ", "", 'apq')
    dda = display_input("Shimmer:DDA", "", 'dda')
    nhr = display_input("NHR", "", 'nhr')
    hnr = display_input("HNR", "", 'hnr')
    rpde = display_input("RPDE", "", 'rpde')
    dfa = display_input("DFA", "", 'dfa')
    spread1 = display_input("Spread1", "", 'spread1')
    spread2 = display_input("Spread2", "", 'spread2')
    d2 = display_input("D2", "", 'd2')
    ppe = display_input("PPE", "", 'ppe')

    if st.button("Predict"):
        prediction = model["parkinsons"].predict([[f0, fhi, flo, jitter, jitter_abs, rap, ppq, ddp, shimmer,
                                                   shimmer_db, apq3, apq5, apq, dda, nhr, hnr, rpde, dfa,
                                                   spread1, spread2, d2, ppe]])
        result = "The person has Parkinson’s disease." if prediction[0] == 1 else "No Parkinson’s disease."
        st.success(result)

# Thyroid
elif selectbox == 'thyroid prediction':
    st.title("Thyroid Disease Predictor")
    st.write("Enter the details below:")

    age = display_input("Age", "", 't_age')
    sex = display_input("Sex", "1 = Male, 0 = Female", 't_sex')
    on_thyroxine = display_input("On Thyroxine", "", 'on_thyroxine')
    pregnant = display_input("Pregnant", "", 'pregnant')
    tsh = display_input("TSH", "", 'tsh')
    t3 = display_input("T3", "", 't3')
    tt4 = display_input("TT4", "", 'tt4')
    t4u = display_input("T4U", "", 't4u')
    fti = display_input("FTI", "", 'fti')

    if st.button("Predict"):
        prediction = model["thyroid"].predict([[age, sex, on_thyroxine, pregnant, tsh, t3, tt4, t4u, fti]])
        result = "The person has thyroid disease." if prediction[0] == 1 else "No thyroid disease."
        st.success(result)
