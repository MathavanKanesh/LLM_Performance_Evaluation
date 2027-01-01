# LLM_Performance_Evaluation
Evaluating LLMs effectiveness at answering medical problems, evaluating reasoning and testing different prompting techniques and models. 

Models being compared: 
Gemini 3.5 Flash-Lite, NVIDIA Nemotron 3 Ultra, Qwen 3.8 27B, Mistral Small 4

Results: 

1) Model: Gemini 3.5 Flash-Lite
Evaluation dataset: 1,273 test questions from MedQA-USMLE-4-options.
Prompting techniques: 
- Zero-shot (without justification): No example questions or answers provided, model was instructed to select the letter corresponding to the correct answer without providing an explanation. Gemini answered 1,139/1,273 questions correctly, ~ 89.47% accuracy.

- Zero-shot (with justification): No example questions or answers provided, model was instructed to provide a justification with its selected answer. Gemini answered 1,165/1,273 questions correctly, achieving 91.52% accuracy with accuracy improving ~2.05% from zero shot baseline without justification. 

- Few-shot: Extract "n" question + answer pairs from the training set provided in the prompt as a reference before each test question. Each reference question included the medical question, its answer options, and the correct answer. The model was asked to answer the test question without providing a justification.

- 3-shot prompting results: 1110 correct, 163 incorrect, ~ 87.2% accuracy 
- 7-shot prompting results: 1130 correct, 143 incorrect, ~88.8% accuracy

Relatively small increase in accuracy from 3-shot prompting to 7-shot prompting, around 1.6% but an increase nonetheless. surprisingly both fewshot prompting results were worse than zero shot prompting results, suggesting that giving a model more context doesn't necessarily increase response accuracy. 


Limitation: Used the same 3 and 7 question reference sets across all test questions, thus performance is heavily influenced by the quality of the selected samples. 

Advantage: Consistency across all trials
