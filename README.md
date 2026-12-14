# GenMedia course, homework 2: Media Agent

Homework for module 2 of the DataTalks.Club course "Production AI Agents for Generative Media".

- `hw-03-gpu-tools.ipynb`: Q1–Q3. A media agent controls a Sana endpoint and a batch Job on a Nebius spot H100.
- `hw-04-judge-loop.ipynb`: Q4–Q6. The image judge and the judge loop run on Nebius Token Factory (`zai-org/GLM-5.3-Flash`).
- `build_hw03.py` and `build_hw04.py` build the homework notebooks from the course notebooks `03-gpu-tools.ipynb` and `04-judge-loop.ipynb`.

## Results

| Q | Answer | How it was measured |
|---|--------|------|
| 1 | 3 tool calls | start_endpoint → generate_image → stop_endpoint |
| 2 | 4 | The agent asked for 6 prompts. ModelRetry rejected them, and the second call sent 4. |
| 3 | $0.03 | The job ran 207 s for 4 images: 207 / 3600 × $2.07 = $0.119, or $0.0297 per image |
| 4 | 2 PASS | The short brief allows the signature, so the illustration now passes |
| 5 | 15 / 15 | 5 runs × 3 images, every verdict matched |
| 6 | 2 reviews | With `max_batches=1`, both are RETRY and no clips are produced |

## Extra: the judge on my own keyframes

`judge_bike.py` runs the same image judge 3 times on each of the 4 keyframes the Job made for Leo's card. The results are in `judge_bike.json`.

![judge verdicts](judge-grid.png)

The judge caught the missing bow on frames 3 and 4 every time. It never noticed the two seats and the second bike on frame 3, although the brief says "one red bicycle". On frame 1 the same image got RETRY, RETRY, PASS.

## Run

```bash
uv sync
cp .env.example .env   # NEBIUS_API_KEY (Token Factory), BUCKET
uv run jupyter nbconvert --to notebook --execute --inplace hw-04-judge-loop.ipynb
```
