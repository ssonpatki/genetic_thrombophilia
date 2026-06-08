# Week 1 Progress

### Criteria of Problem & Dataset for ML
Problem should clearly state:
* _what_ the model will predict/detect
* _why_ this prediction matters clinically
* _what kind of data_ will be used to make that prediction

Dataset should be:
* a sufficient size (100+ samples preffered)
* accessible and downloadable
* reasonably clean
* legal/ethical to use

### Brainstorm

General Idea: Create project that connects to IPG project (analysis of EEG data for seizure prediction) or gain more experience with ml for biomedical purposes

Project Examples w/ focus in healthcare (GeeksforGeeks):
* Heart Disease Prediction using Logistic Regression
* Breast Cancer Wisconsin Diagnosis using kNN and Cross-Validation 
* Heart Disease Prediction using ANN (artificial neural network)
* Lung Cancer Detection using CNN (convolution neural network)
* Pneumonia Detection using Deep Learning


### Project Idea

Title: Predicting Genetic Thrombophilia Risk Using Artificial Neural Networks: A Case Study Motivated by Protein S Deficiency

Problem Overview: Protein S deficiency is a hereditary thrombophilia that increases susceptibility to abnormal blood clotting. It is one of several genetic risk factors for thrombosis, alongside Protein C deficiency, Factor V Leiden mutation, and Antithrombin III deficiency. Direct datasets on Protein S levels are limited, but broader thrombophilia data can reveal patterns in clotting risk. This project develops an Artificial Neural Network (ANN) to predict genetic thrombophilia using open clinical data, exploring how such models could support early detection of conditions like Protein S deficiency.

Dataset:
* OpenML Dataset 43520 — “Thrombosis” (from: https://www.openml.org/d/43520)
    * Publicly accessible via OpenML (you can load it directly with sklearn.datasets.fetch_openml)
    * Contains clinical and genetic thrombophilia indicators (age, sex, family history, blood factors, etc.)

Task: Binary classification — predict thrombosis or genetic thrombophilia presence


### Example Pipeline: Heart Disease Prediction using ANN (GeeksforGeeks)

*In Repository: /Heart_Disease_Prediction_using_ANN_example*

Source: https://www.geeksforgeeks.org/deep-learning/heart-disease-prediction-using-ann/

* See Heart_Disease_Prediction_using_ANN.ipynb for notes on basic ANN implementation