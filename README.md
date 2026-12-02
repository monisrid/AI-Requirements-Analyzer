# AI-Powered Requirements Analyzer

**Project Overview**
An AI-assisted Business Analysis project that transforms unstructured stakeholder notes into structured business requirements using Python and the Groq API.

**Objective**
To explore how Generative AI can support Business Analysts in analysing stakeholder inputs, identifying requirements, and highlighting areas that need clarification.

**Technologies Used**
- Python
- Google Colab
- Groq API
- GPT-OSS-120B

**Key Features**
- Extracts explicit functional requirements
- Identifies derived functional requirements
- Identifies non-functional requirements
- Highlights conflicts, risks, and constraints
- Identifies missing information and ambiguities
- Generates stakeholder clarification questions

**How It Works**
1. Accepts unstructured stakeholder notes as input.
2. Sends the input to an AI model through the Groq API.
3. Analyses the information using Business Analysis instructions.
4. Produces structured requirements and clarification points.

**Security**
The Groq API key is stored separately using Google Colab Secrets and is not included in the source code.
