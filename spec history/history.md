\# Meat Cooking Simulation — Specification History



\*Retrospective summary of project development\*



\## November 19, 2026 — Original Project



\*\*Original goal:\*\* Create a Python program that predicts how long different meats take to reach a certain internal temperature.



The original program:

\- Compared chicken breast, pork loin, and beef sirloin.

\- Used preset values for protein, fat, water, and minerals.

\- Calculated thermal properties using Choi–Okos equations.

\- Simulated heat moving through the meat.

\- Created a temperature graph and CSV file.



\*\*Limitation:\*\* The program only worked with three preset meats and didn't allow users to enter their own food information.



\## November 19, 2026 — Updated Project Scope



\*\*AI prompt:\*\*



"Re give me the code with meeting all of the requirements. Make the code easy to understand if you can. We want to be able to input the food type and the macros of the food."



\*\*Changes made:\*\*

\- Allowed users to enter their own food name and macros.

\- Added carbohydrates to the food composition.

\- Added adjustable thickness and cooking temperatures.

\- Split the program into separate Python files.

\- Added tests to verify that the simulation works.



\*\*Reason:\*\* These changes made the program more flexible and helped it meet the assignment requirements.



\## December 1, 2026 — Understanding and Reviewing the Code



\*\*AI prompts:\*\*



"What does this line do?"



"What's this do def properties(food, temperature=20.0)?"



I used AI to better understand the code, especially how the program calculates density, thermal conductivity, heat capacity, and diffusivity.



\*\*Result:\*\* I gained a better understanding of how the different calculations work together and how the food's macros affect the simulation.



\## December 1, 2026 — Documentation and Report



\*\*AI prompt:\*\*



"Can you simplify this part down? This language is barely readable."



\*\*Changes made:\*\*

\- Simplified explanations of the Python code.

\- Made the report easier to understand.

\- Explained verification tests using simpler language.

\- Organized the report around the professor's template.



\*\*Reason:\*\* I wanted the report to be understandable while still explaining the engineering behind the project.



\## December 2, 2026 — Final Organization



\*\*AI prompts:\*\*



"Can you redo the read me part cuz its way too long and confusing make it simple."



"Can you rewrite the last cell to make it more simpler?"



\*\*Changes made:\*\*

\- Simplified the README.

\- Simplified the specification-history code.

\- Organized the files for GitHub.

\- Uploaded the Python files, notebook, graph, and CSV results.



\*\*Final goal:\*\* Create a Python program that uses food composition and cooking conditions to estimate heating time, display the results, and verify that the calculations behave as expected.

