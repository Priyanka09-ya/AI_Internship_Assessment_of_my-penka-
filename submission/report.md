---
candidate_name: "AI Support Ticket Assistant"
github_repo: "https://github.com/Priyanka09-ya/AI_Internship_Assessment_of_my-penka-"
llm_models: "Not used"
embedding_model: "TF-IDF"
retrieval: "TF-IDF with cosine similarity"
storage: "JSON files"
extensions_built: []
avg_cost_usd_per_ticket: 0.0
p95_latency_seconds: "Not measured"
---

## 1. Summary

AI Support Ticket Assistant is an AI-powered chatbot designed to help users resolve problems and issues they face while using a system. The chatbot analyzes the user's ticket and provides relevant suggestions. It predicts the appropriate module (like Finance, Inventory, Sales, HR Payroll, Procurement) and determines whether a ticket can be resolved by AI-generated suggestions or requires human intervention.

## 2. Architecture

The project uses the following technologies:

| Technology | Purpose |
|---|---|
| Python | Core programming language used for ticket analysis, classification, prediction, and retrieval. |
| Flask | Backend web framework used to build the chatbot application. |
| HTML | Used to create the web page structure. |
| CSS | Used to style and customize the user interface. |
| Bootstrap | Used for responsive layout and frontend styling. |
| JSON | Used for storing ticket data, historical records, schemas, and structured prediction outputs. |

The system follows the below workflow:

```mermaid
flowchart 
    A[User Ticket Submission] --> B[Ticket Classification]
    B --> C[Module Identification]
    C --> D[Ticket Priority Assessment]
    D --> E[Historical Data Matching]
    E --> F[AI / Human Resolution Prediction]
    F --> G[Confidence Score and Suggestions]
    G --> H[Final Output to User]
```

## 3. How it decides

The system analyzes the ticket and identifies which module it belongs to, such as Finance, Inventory, Sales, HR Payroll, or Procurement.

The main objectives of the AI Support Ticket Assistant are:

1. **Ticket Classification:** To automatically analyze and classify user-reported issues into appropriate categories.
2. **Module Identification:** To identify and suggest the relevant system module, such as Finance, Inventory, Sales, HR Payroll, or Procurement.
3. **Solution Suggestions:** To provide relevant suggestions and possible solutions to help users resolve their issues.
4. **Resolution Prediction:** To predict whether a ticket can be resolved through AI-generated assistance or requires human intervention.
5. **Confidence Score:** To provide a confidence score indicating how confident the system is about its prediction.
6. **Historical Data Retrieval:** To retrieve and use related historical tickets and their available solutions to provide more relevant suggestions.

## 4. Finding the right sources

The system compares the ticket subject with historical ticket data to check whether a similar issue has occurred before.

Historical Data Retrieval: Retrieves related historical tickets and uses their information to provide relevant suggestions.

The practice ticket dataset is used for evaluation and is not included in the knowledge base.

## 5. Techniques and why

| Technique | Purpose |
|---|---|
| Ticket Classification | Automatically classifies user-reported issues into appropriate categories. |
| Module Identification | Identifies and suggests the relevant module. |
| AI-Based Suggestions | Provides relevant suggestions to help users resolve their issues. |
| Resolution Prediction | Predicts whether a ticket can be resolved by AI or requires human intervention. |
| Confidence Score | Displays the confidence score of the system's predictions. |

## 6. Results

The AI Support Ticket Assistant was tested using the Pytest framework to verify the functionality of its main components.

A total of 5 test cases were collected and executed successfully.

| Test File | Tests Passed |
|---|---:|
| `test_classifier.py` | 3 |
| `test_engine.py` | 1 |
| `test_retrieval.py` | 1 |
| **Total** | **5** |

**Final Result:** 5 passed, 0 failed.

**Evaluation Metrics:**

| Metric | Result |
|---|---:|
| solvability_accuracy | 0.65 |
| clarity_f1 | 0.5671 |
| technical_routing_f1 | 0.6571 |
| citation_hit_rate | 0.3000 |
| avg_cost_usd_per_ticket | 0.0000 |

## 7. Limitations and next steps

**Limitations:** The current system is designed for small-scale ticket processing and has not yet been tested with a large volume of support tickets. Its performance with large datasets and multiple simultaneous users may require further evaluation and optimization.

**Next Steps:** In the future, the system can be improved to handle large datasets, multiple simultaneous users, and higher ticket-processing loads.