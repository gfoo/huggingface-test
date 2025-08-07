from huggingface_hub import InferenceClient

client = InferenceClient()

completion = client.chat.completions.create(
    model="deepseek-ai/DeepSeek-V3-0324",
    messages=[{"role": "user", "content": "How many 'G's in 'huggingface'?"}],
)

print(completion.choices[0].message)


# CALL HUGGINGFACE

# $ python inference_client.py
# ChatCompletionOutputMessage(role='assistant', content='Alright, let\'s tackle the problem: **How many \'G\'s are in the word \'huggingface\'?**\n\n### Understanding the Problem\nFirst, I need to understand what the question is asking. We\'re given the word "huggingface," and we need to count how many times the letter \'G\' (uppercase or lowercase, though in this case, it\'s all lowercase) appears in it.\n\n### Breaking Down the Word\nLet\'s write down the word and look at each letter one by one:\n\nWord: h u g g i n g f a c e\n\nNow, let\'s list the letters with their positions to keep track:\n\n1. h\n2. u\n3. g\n4. g\n5. i\n6. n\n7. g\n8. f\n9. a\n10. c\n11. e\n\n### Counting the \'G\'s\nNow, let\'s go through each letter and count how many times \'g\' appears.\n\n1. h - not a g\n2. u - not a g\n3. g - this is the 1st g\n4. g - this is the 2nd g\n5. i - not a g\n6. n - not a g\n7. g - this is the 3rd g\n8. f - not a g\n9. a - not a g\n10. c - not a g\n11. e - not a g\n\n### Verifying the Count\nFrom the breakdown:\n- 3rd letter: g (1)\n- 4th letter: g (2)\n- 7th letter: g (3)\n\nNo other letters in the word are \'g\'s. \n\n### Potential Missteps\nIt\'s easy to miscount if we rush. For example, one might overlook the \'g\'s that are not at the beginning or end of the word. Also, sometimes letters can blend together, especially with double letters like \'gg\' in "hugging." \n\nTo ensure accuracy, I\'ll recount quickly:\n- h, u, g (1), g (2), i, n, g (3), f, a, c, e.\n\nYes, that confirms it\'s 3 \'g\'s.\n\n### Considering Upper and Lower Case\nThe word is in lowercase, but if it had uppercase \'G\'s, we\'d count those the same unless specified otherwise. Here, it\'s all lowercase, so no issue.\n\n### Final Answer\nAfter carefully examining each letter in "huggingface," the letter \'g\' appears **3 times**. \n\n**Answer:** There are 3 \'G\'s in \'huggingface\'.', tool_call_id=None, tool_calls=None)
