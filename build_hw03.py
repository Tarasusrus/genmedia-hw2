"""Build hw-03-gpu-tools.ipynb: the 2.3 notebook with the homework changes for Q1-Q3."""
import json

nb = json.load(open("03-gpu-tools.ipynb"))
cells = nb["cells"]

def src(i): return "".join(cells[i]["source"])
def setsrc(i, s): cells[i]["source"] = s

# Leo's idea instead of Emma's
s = src(6)
start, end = s.index("IDEA = ("), s.index("KEYFRAME_SIZE")
setsrc(6, s[:start] + '''IDEA = (
    "Leo's birthday card. Leo, 9, wished for a red bicycle. Show the bicycle with a big bow "
    "on its handlebars, on a green lawn on a sunny morning, with balloons tied to a fence "
    "behind it, in a whimsical children's-book style. "
    "No people, no faces, no text, no logos."
)
''' + s[end:])

# Q3: keep each Job run's seconds and image count
s = src(24)
assert "    return paths" in s
s = s.replace("MAX_OPTIONS = 4\n", "MAX_OPTIONS = 4\njob_runs = []  # homework Q3: (seconds, images) of every successful tool call\n", 1)
s = s.replace("    return paths", '    job_runs.append((seconds, len(paths)))\n    print(f"Job ran {seconds:.0f} s for {len(paths)} images")\n    return paths')
setsrc(24, s)

# Q2: ask for 6 prompts
s = src(26)
old = "Write 4 different prompts for the idea and generate them with one call to\ngenerate_keyframe_options."
assert old in s
setsrc(26, s.replace(old, "Write 6 different prompts for the idea and generate them with one call to\ngenerate_keyframe_options."))

def md(s): return {"cell_type": "markdown", "metadata": {}, "source": s}
def code(s): return {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": s}

# Homework answers, right after the Job gallery (before Clean up)
clean = next(i for i, c in enumerate(cells) if "delete_agent_endpoints()" in "".join(c["source"]))
cells[clean:clean] = [
    md("## Homework 2: Q2 and Q3\n\nImages the Jobs made, and the cost of one image at the H100 spot price from 1.5, $2.07 per hour."),
    code('''print("Q2: len(options) =", len(options))
for seconds, n in job_runs:
    job_cost = seconds / 3600 * 2.07
    cost_per_image = job_cost / n
    print(f"Q3: seconds = {seconds:.0f}, images = {n}, job_cost = ${job_cost:.3f}, cost_per_image = ${cost_per_image:.4f}")
'''),
]
nb["cells"] = cells
json.dump(nb, open("hw-03-gpu-tools.ipynb", "w"), indent=1, ensure_ascii=False)
print("ok")
