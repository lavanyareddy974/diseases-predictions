import streamlit as st
import pickle

model={
    "diabetes":pickle.load(open('diabetes_model.sav',"rb")),
    "heart":pickle.load(open('heart_disease_model.sav',"rb")),
    "lungs":pickle.load(open('lungs_disease_model.sav',"rb")),
    "parkinsons":pickle.load(open('parkinsons_model.sav',"rb")),
    "Thyroid":pickle.load(open('Thyroid_model.sav',"rb")),
}

selectbox=st.selectbox(
    'select diseases to predict',
    ['diabetes prediction',
     'heart prediction',
     'lungs prediction',
     'parkinsons prediction',
     'thyroid prediction'
     ]
)

def display_input(label, tooltip, key, type="text"):
    if type=="text":
        return st.text_input(label, key=key, help=tooltip)
    elif type=="number":
        return st.number_input(label, key=key, help=tooltip)

if selectbox=='diabetes prediction':
    st.title("diabetes predictor")
    st.write("enter the details below")

    pregnancies = display_input("Pregnancies", "Enter number of pregnancies", 'pregnancies')
    glucose = display_input("Glucose", "Enter glucose level", 'glucose')
    blood_pressure = display_input("Blood Pressure", "Enter blood pressure", 'blood_pressure')
    skin_thickness = display_input("Skin Thickness", "Enter skin thickness", 'skin_thickness')
    insulin = display_input("Insulin", "Enter insulin level", 'insulin')
    bmi = display_input("BMI", "Enter BMI", 'bmi')
    diabetes_pedigree = display_input("Diabetes Pedigree Function", "Enter DPF", 'dpf')
    age = display_input("Age", "Enter age", 'age')



    if st.button("Predict"):
        diag=model["diabetes"].predict([[pregnancies,glucose,blood_pressure,skin_thickness,insulin,bmi,diabetes_pedigree,age]])
        diag="the person is diabetic" if diag[0]==1 else "no"
        st.success(diag)
    



    elif selectbox == 'heart prediction':
        st.title("heart Predictor")
        st.write("enter the details below")

    age = display_input("Age", "Age", 'h_age')
    sex = display_input("Sex", "1=Male, 0=Female", 'h_sex')
    cp = display_input("Chest Pain Type", "Chest pain type (0–3)", 'cp')
    trestbps = display_input("Resting BP", "Resting blood pressure", 'trestbps')
    chol = display_input("Cholesterol", "Serum cholesterol", 'chol')
    fbs = display_input("Fasting Blood Sugar", "FBS > 120 mg/dl (1 = true; 0 = false)", 'fbs')
    restecg = display_input("Rest ECG", "Resting electrocardiographic results", 'restecg')
    thalach = display_input("Max Heart Rate", "Maximum heart rate achieved", 'thalach')
    exang = display_input("Exercise Induced Angina", "1 = yes; 0 = no", 'exang')
    oldpeak = display_input("Oldpeak", "ST depression induced by exercise", 'oldpeak')
    slope = display_input("Slope", "Slope of the peak exercise ST segment", 'slope')
    ca = display_input("CA", "Number of major vessels (0–3)", 'ca')
    thal = display_input("Thal", "Thalassemia (1 = normal; 2 = fixed defect; 3 = reversible)", 'thal')

    if st.button("Predict"):
        diag = model["heart"].predict([[age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang,
                                        oldpeak, slope, ca, thal]])
        diag="the person is heat disease" if diag[0]==1 else "no"
        st.success(diag)




    elif selectbox == 'lungs prediction':
        st.title("Lung Cancer Predictor")
        st.write("enter the details below")
    gender = display_input("Gender", "1 = Male, 0 = Female", 'gender')
    age = display_input("Age", "Enter age", 'l_age')
    smoking = display_input("Smoking", "1 = Yes, 0 = No", 'smoking')
    yellow_fingers = display_input("Yellow Fingers", "1 = Yes, 0 = No", 'yellow_fingers')
    anxiety = display_input("Anxiety", "1 = Yes, 0 = No", 'anxiety')
    peer_pressure = display_input("Peer Pressure", "1 = Yes, 0 = No", 'peer_pressure')
    chronic_disease = display_input("Chronic Disease", "1 = Yes, 0 = No", 'chronic')
    fatigue = display_input("Fatigue", "1 = Yes, 0 = No", 'fatigue')
    allergy = display_input("Allergy", "1 = Yes, 0 = No", 'allergy')
    wheezing = display_input("Wheezing", "1 = Yes, 0 = No", 'wheezing')
    alcohol = display_input("Alcohol Consuming", "1 = Yes, 0 = No", 'alcohol')
    coughing = display_input("Coughing", "1 = Yes, 0 = No", 'coughing')
    sob = display_input("Shortness of Breath", "1 = Yes, 0 = No", 'sob')
    swallowing = display_input("Swallowing Difficulty", "1 = Yes, 0 = No", 'swallowing')
    chest_pain = display_input("Chest Pain", "1 = Yes, 0 = No", 'chest_pain')


    if st.button("Predict"):
        diag = model["lungs"].predict([[gender, age, smoking, yellow_fingers, anxiety, peer_pressure,
                                        chronic_disease, fatigue, allergy, wheezing, alcohol, coughing,
                                        sob, swallowing, chest_pain]])
        diag="the person is lungs disease" if diag[0]==1 else "no"
        st.success(diag)
        

    elif selectbox == 'parkinsons prediction':
        st.title("Parkinson’s Disease Predictor")
        st.write("enter the details below")
    f0 = display_input("MDVP:Fo(Hz)", "Average vocal fundamental frequency", 'f0')
    fhi = display_input("MDVP:Fhi(Hz)", "Maximum vocal fundamental frequency", 'fhi')
    flo = display_input("MDVP:Flo(Hz)", "Minimum vocal fundamental frequency", 'flo')
    jitter = display_input("MDVP:Jitter(%)", "Jitter in voice", 'jitter')
    jitter_abs = display_input("MDVP:Jitter(Abs)", "Absolute jitter", 'jitter_abs')
    rap = display_input("MDVP:RAP", "Relative average perturbation", 'rap')
    ppq = display_input("MDVP:PPQ", "Five-point period perturbation quotient", 'ppq')
    ddp = display_input("Jitter:DDP", "Three-point perturbation quotient", 'ddp')
    shimmer = display_input("MDVP:Shimmer", "Shimmer in voice", 'shimmer')
    shimmer_db = display_input("MDVP:Shimmer(dB)", "Shimmer in dB", 'shimmer_db')
    apq3 = display_input("Shimmer:APQ3", "3-point amplitude perturbation quotient", 'apq3')
    apq5 = display_input("Shimmer:APQ5", "5-point amplitude perturbation quotient", 'apq5')
    apq = display_input("MDVP:APQ", "Average perturbation quotient", 'apq')
    dda = display_input("Shimmer:DDA", "Average absolute difference of differences", 'dda')
    nhr = display_input("NHR", "Noise to Harmonics ratio", 'nhr')
    hnr = display_input("HNR", "Harmonics to Noise ratio", 'hnr')
    rpde = display_input("RPDE", "Recurrence period density entropy", 'rpde')
    dfa = display_input("DFA", "Signal fractal scaling exponent", 'dfa')
    spread1 = display_input("Spread1", "Nonlinear measure of fundamental frequency variation", 'spread1')
    spread2 = display_input("Spread2", "Second nonlinear measure", 'spread2')
    d2 = display_input("D2", "Correlation dimension", 'd2')
    ppe = display_input("PPE", "Pitch period entropy", 'ppe')

    if st.button("Predict"):
        diag = model["parkinsons"].predict([[f0, fhi, flo, jitter, jitter_abs, rap, ppq, ddp, shimmer,
                                             shimmer_db, apq3, apq5, apq, dda, nhr, hnr, rpde, dfa,
                                             spread1, spread2, d2, ppe]])
        diag="the person is parkinsons disease" if diag[0]==1 else "no"
        st.success(diag)
        

    elif selectbox == 'thyroid prediction':
        st.title("Thyroid Disease Predictor")
        st.write("enter the details below")
    age = display_input("Age", "Age", 't_age')
    sex = display_input("Sex", "1 = Male, 0 = Female", 't_sex')
    on_thyroxine = display_input("On Thyroxine", "1 = Yes, 0 = No", 'thyroxine')
    pregnant = display_input("Pregnant", "1 = Yes, 0 = No", 'pregnant')
    tsh = display_input("TSH", "Thyroid Stimulating Hormone", 'tsh')
    t3 = display_input("T3", "Triiodothyronine", 't3')
    tt4 = display_input("TT4", "Total thyroxine", 'tt4')
    t4u = display_input("T4U", "Thyroxine uptake", 't4u')
    fti = display_input("FTI", "Free thyroxine index", 'fti')

    if st.button("Predict"):
        diag = model["thyroid"].predict([[age, sex, on_thyroxine, pregnant, tsh, t3, tt4, t4u, fti]])
        diag="the person is thyroid disease" if diag[0]==1 else "no"
        st.success(diag)
    