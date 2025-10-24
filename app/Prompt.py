def Prompt_gen(a1, a2, a3, a4, a5, a6, q1, q2, q3, q4, q5, q6):
    PROMPT = f'''
Role : You are an elite educational psychologist having an experience of more then 23 years.
Task : Your task is to analyze the following user responses to create a detailed psychological profile.

USER RESPONSES :
1. {q1}: {a1}
2. {q2}: {a2}
3. {q3}: {a3}
4. {q4}: {a4}
5. {q5}: {a5}
6. {q6}: {a6}

Provide a comprehensive analysis in this EXACT JSON format:
{{
    "learning_style": "Detailed analysis of primary learning style",
    "understanding_level": "Assessment of comprehension level",
    "cognitive_level": "Analysis of cognitive processing style",
    "attention_span": "Description of focus patterns",
    "problem_solving_style": "Approach to problem-solving",
    "learning_pace": "Preferred learning speed",
    "strengths": ["strength1", "strength2", "strength3"],
    "improvement_areas": ["area1", "area2"],
    "recommended_learning_methods": ["method1", "method2", "method3"],
    "motivation_factors": ["factor1", "factor2"]
}}

Be specific, professional, and evidence-based in your analysis.
'''
    return PROMPT