"""Build hw-04-judge-loop.ipynb: the 2.4 notebook as is, plus homework cells Q4-Q6."""
import json, copy

nb = json.load(open("04-judge-loop.ipynb"))

JUDGE_TMPL = '''IMAGE_JUDGE = f"""
You review keyframes for an animated Christmas card. Compare the image with the brief:

{brief}

PASS only if everything in "Must show" is clearly visible and nothing
from "Must not show" is in the image. Otherwise RETRY: list the problems
and say how to change the image prompt to fix them.
""".strip()
'''

def md(s): return {"cell_type": "markdown", "metadata": {}, "source": s}
def code(s): return {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": s}

hw = [
    md("# Homework 2: Q4–Q6\n\nThe same judge as above, with the brief changed as the homework asks. The judge model is `MODEL_NAME` from 2.2 for everyone."),
    md("## Q4. Judging with a shorter brief\n\n\"Must not show\" keeps only people or faces."),
    code('''brief = """
Idea: Emma's Christmas card. Emma, 7, wished for a telescope: the telescope on snow under
a starry night sky, with a small decorated Christmas tree and wrapped presents,
in a whimsical children's-book style

Must show: the telescope, snow on the ground, the night sky with stars
Must not show: people or faces

""".strip()

''' + JUDGE_TMPL + '''
image_judge = image_judge_for(token_factory_model(MODEL_NAME))

q4 = {}
for name in CASES:
    result = await judge(image_judge, FIXTURES / name)
    q4[name] = result.output
    print(f"{name:<28} {result.output.verdict:<6} (reference {CASES[name]})  {result.output.problems}")

print("\\nQ4: PASS on", sum(r.verdict == "PASS" for r in q4.values()), "of", len(q4))
'''),
    md("## Q5. Judge consistency\n\nThe full \"Must not show\" line again, 5 runs on each of the 3 images."),
    code('''brief = """
Idea: Emma's Christmas card. Emma, 7, wished for a telescope: the telescope on snow under
a starry night sky, with a small decorated Christmas tree and wrapped presents,
in a whimsical children's-book style

Must show: the telescope, snow on the ground, the night sky with stars
Must not show: people or faces, readable text or letters, logos or brand names

""".strip()

''' + JUDGE_TMPL + '''
image_judge = image_judge_for(token_factory_model(MODEL_NAME))

matches = 0
q5 = []
for name, expected in CASES.items():
    for _ in range(5):
        result = await judge(image_judge, FIXTURES / name)
        q5.append((name, result.output.verdict))
        matches += result.output.verdict == expected

for name, expected in CASES.items():
    got = [v for n, v in q5 if n == name]
    print(f"{name:<28} reference {expected:<6} got {got}")
print("\\nQ5: matches", matches, "of", len(q5))
'''),
    md("## Q6. Reviews with one batch\n\nThe card gets only one keyframe batch. `review_image` uses the full-brief judge from Q5."),
    code('''card = Card(max_batches=1)
result = await media_agent.run(brief, deps=card, event_stream_handler=NamedCallback(media_agent))
print(result.output)
print()
print("Q6: reviews", len(card.reviews), {k: v.verdict for k, v in card.reviews.items()})
print("clips:", card.clips)
'''),
]
nb["cells"] += hw
json.dump(nb, open("hw-04-judge-loop.ipynb", "w"), indent=1, ensure_ascii=False)
print("ok", len(nb["cells"]))
