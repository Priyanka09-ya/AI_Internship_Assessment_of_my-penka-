## 1. Project Title

AI Support Ticket Assistant

## 2.Project Overviwe

AI Support Ticket Assistant is an AI-powered chatbot designed to help users resolve problems and issues they face while using a system. In this project, a ticket refers to any problem or issue reported by a user.

The chatbot analyzes the user's ticket and provides relevant suggestions to help resolve the issue. If the user is unsure about which module the issue belongs to, the system predicts and suggests the appropriate module (like Finance, Invetory, Sales, HR Payroll, Procurement).

It also determines whether a ticket can be resolved by AI-generated suggestions or requires human intervention. Artificial Intelligence is used for ticket classification, module prediction, resolution assessment, and generating relevant suggestions.

The final output of the system includes:

1. Ticket Classification: Identifies and categorizes the user's issue.
2. Module Prediction: Suggests the module related to the reported issue.
3. Resolution Assessment: Predicts whether the ticket can be handled by AI or requires human intervention.
4. Suggested Solution: Provides relevant suggestions based on the ticket and available historical information.
5.Human Intervention Recommendation: Identifies issues that may require further investigation or assistance from a human support team.

## 3.Problem Statement

In many systems, users face different types of problems while performing their daily tasks. However, identifying the correct module related to an issue and finding an appropriate solution can be difficult.

Traditional ticket-handling processes often require manual ticket classification and analysis, which can take time. Users may also struggle to find relevant solutions for their problems. Additionally, it is not always clear whether an issue can be resolved through automated assistance or requires human intervention.

Therefore, there is a need for an intelligent system that can analyze support tickets, identify their categories and related modules, provide relevant suggestions, and predict whether human assistance is required.

## 4.Project Objectives

The main objectives of the AI Support Ticket Assistant are:

1. **Ticket Classification:** To automatically analyze and classify user-reported issues into appropriate categories.

2. **Module Identification:** To identify and suggest the relevant system module, such as Finance, Inventory, Sales, HR Payroll, or Procurement.

3. **Solution Suggestions:** To provide relevant suggestions and possible solutions to help users resolve their issues.

4. **Resolution Prediction:** To predict whether a ticket can be resolved through AI-generated assistance or requires human intervention.

5. **Confidence Score:** To provide a confidence score indicating how confident the system is about its prediction.

6. **Historical Data Retrieval:** To retrieve and use related historical tickets and their available solutions to provide more relevant suggestions.

The overall objective is to make ticket analysis easier, provide faster guidance, and help identify issues that require human support.

## 5.Key Features

- **Ticket Classification:** Automatically classifies user-reported issues into appropriate categories.
- **Module Identification:** Identifies and suggests the relevant module, such as Finance, Inventory, Sales, HR Payroll, or Procurement.
- **AI-Based Suggestions:** Provides relevant suggestions to help users resolve their issues.
- **Resolution Prediction:** Predicts whether a ticket can be resolved by AI or requires human intervention.
- **Confidence Score:** Displays the confidence score of the system's predictions.
- **Historical Ticket Retrieval:** Retrieves related historical tickets and uses their information to provide relevant suggestions.
- **High-Risk Ticket Detection:** Identifies sensitive or high-risk issues that require human verification.
- **Structured JSON Prediction:** Generates prediction results in a structured JSON format for easy storage and further processing.
- **Human Intervention Recommendation:** Recommends human assistance when an issue cannot be safely handled through AI-generated suggestions.

# 6.Technology Stack

The project uses the following technologies:

| Technology | Purpose |
|---|---|
| Python | Core programming language used for ticket analysis, classification, prediction, and retrieval. |
| Flask | Backend web framework used to build the chatbot application. |
| HTML | Used to create the web page structure. |
| CSS | Used to style and customize the user interface. |
| Bootstrap | Used for responsive layout and frontend styling. |
| JSON | Used for storing ticket data, historical records, schemas, and structured prediction outputs. |

All required Python libraries and dependencies are listed in the `requirements.txt` file. These can be installed using:

pip install -r requirements.txt

## 7.Project Architecture

The system follows the below workflow:

1. **User Ticket Submission:** The user submits a ticket describing their problem or issue.

2. **Ticket Classification:** The system analyzes the ticket and identifies which module it belongs to, such as Finance, Inventory, Sales, HR Payroll, or Procurement.

3. **Priority Assessment:** The system determines the priority of the ticket based on the reported issue.

4. **Historical Data Matching:** The system compares the ticket subject with historical ticket data to check whether a similar issue has occurred before.

5. **Prediction and Suggestions:** Based on the ticket analysis and related historical data, the system predicts whether the ticket can be resolved by AI or requires human intervention and provides relevant suggestions.

User Ticket Submission  ->   Ticket Classification (Module Identification)   ->  Ticket Priority Assessment   ->
Historical Data Matching    ->  AI / Human Resolution Prediction    ->     Confidence Score & Suggestions   ->
Final Output to User

## 8.Project structure

AI_Support_Ticket_Assistant/
├── app/
│   ├── __init__.py
│   ├── __main__.py
│   ├── routes.py
│   ├── services.py
│   ├── templates/
│   │   ├── index.html
│   │   └── result.html
│   └── static/
│       ├── css/style.css
│       └── js/main.js
├── data/
│   ├── modules/                 
│   ├── tickets/
│   │   ├── past_tickets.json    
│   │   └── practice_tickets.json# Evaluation only; never indexed
│   └── index/                   
├── solution/
│   ├── __init__.py
│   ├── __main__.py
│   ├── classifier.py
│   ├── data_loader.py
│   ├── engine.py
│   ├── evaluation.py
│   ├── indexer.py
│   ├── retrieval.py
│   └── utils.py
├── submission/
├── tests/
├── requirements.txt
└── README.md

## 9.Installation

Write this code in cmd to take this project from gitHub

git clone <repository-url>

python -m venv venv
venv\Scripts\activate

**Note** :- Write clone code and create virtual environment on particular directory where you want devlop project.

pip install -r requirements.txt

## 10.How To Run

After succesful dbuging run project by writing command on cmd

python -m app

The application starts a local development server and provides a URL:

http://127.0.0.1:5000

Open this URL in your web browser to access.

**Some CLI commands**

Build historical knowledge base index:

python -m solution index --past data/tickets/past_tickets.json

Generate predictions for practice records:

python -m solution predict --input data/tickets/practice_tickets.json --out submission/predictions.json

Evaluate against practice gold labels:

python -m solution evaluate --gold data/tickets/practice_tickets.json --out submission/metrics.json

## 11.Input & Output

The project uses JSON files to accept ticket data, validate input structure, store prediction results, and represent evaluation metrics.

**Input JSON**

The ticket input JSON contains the details required by the system to process a support ticket, such as ticket ID, priority, module, subject, and description.

**Prediction JSON**

The prediction JSON stores the results generated by the system after processing the ticket. It contains the ticket analysis and prediction details, such as classification, module, priority, AI or human resolution prediction, confidence score, historical ticket information, and suggestions.

**Metrics JSON**

The metrics JSON stores evaluation-related information generated during system evaluation. It is used to represent the performance of the system.

**Required Schema Files**

The project includes the following schema files under the `data` folder:
- **Ticket Input Schema:** Defines the expected structure and fields of ticket input data.
- **Prediction Schema:** Defines the expected structure of prediction results.
- **Metrics Schema:** Defines the expected structure of evaluation metrics.

These schemas help maintain a consistent JSON structure for input and output data.

## 12.Testing & Evaluation

The AI Support Ticket Assistant was tested using the Pytest framework to verify the functionality of its main components.

**1.Test Execution**:-
The following command was used to execute the test cases:
python -m pytest

**2.Test Results**:-
A total of 5 test cases were collected and executed successfully.

| Test File | Tests Passed |
|---|---:|
| `test_classifier.py` | 3 |
| `test_engine.py` | 1 |
| `test_retrieval.py` | 1 |
| **Total** | **5** |

**Final Result:** 5 passed, 0 failed.

**3.Classifier Testing**:-
The classifier component was tested using 3 test cases to verify its functionality.

**4.Engine Testing**:-
The engine component was tested using 1 test case to check the ticket processing functionality.

**5.Retrieval Testing**:-
The retrieval component was tested using 1 test case to check historical ticket retrieval functionality.

**6.Evaluation Metrics**:-
The project includes a Metrics JSON schema for defining the structure of evaluation metrics. Actual evaluation values should be documented separately based on the generated metrics output.

