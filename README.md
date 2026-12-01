# LLM_Performance_Evaluation
Evaluating LLMs effectiveness at answering medical problems, evaluating reasoning and testing different prompting techniques and models. 

Models being compared: 
Gemini 3.5 Flash, NVIDIA Nemotron 3 Ultra, Qwen 3.8 27B, Mistral Small 4

Results: 
Gemini3.5 Flash - Zero shot baseline: Evaluating Gemini 3.5 Flash on 1273 problems with basic zero-shot prompting, no justification. The model answered 272 incorrectly (78.6949686)
For zero shot baseline but asking for justification the model's performance improved drastically to ~91.4% accuracy, only answering 110 questions incorrectly 

Next step: 
- Alter prompt to Seek justification and see how it affects results
- Evaluate basline of different models
