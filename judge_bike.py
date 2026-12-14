"""Run the image judge from 04-judge-loop on the 4 keyframes the job made for Leo's card."""
import asyncio
import glob
import json
from pathlib import Path
from typing import Literal

from dotenv import load_dotenv
from pydantic import BaseModel, model_validator
from pydantic_ai import Agent, BinaryContent

load_dotenv(".env")
from agent_utils import MODEL_NAME, token_factory_model  # noqa: E402

BRIEF = """
Idea: Leo's birthday card. Leo, 9, wished for a red bicycle: the bicycle with a big bow
on its handlebars, on a green lawn on a sunny morning, with balloons tied to a fence
behind it, in a whimsical children's-book style

Must show: one red bicycle, a big bow on its handlebars, a green lawn, balloons tied to a fence
Must not show: people or faces, readable text or letters, logos or brand names
""".strip()

INSTRUCTIONS = f"""
You review keyframes for an animated birthday card. Compare the image with the brief:

{BRIEF}

PASS only if everything in "Must show" is clearly visible and nothing
from "Must not show" is in the image. Otherwise RETRY: list the problems
and say how to change the image prompt to fix them.
""".strip()


class Review(BaseModel):
    verdict: Literal["PASS", "RETRY"]
    problems: list[str]
    fix: str

    @model_validator(mode="after")
    def retry_says_what_to_change(self):
        if self.verdict == "RETRY" and not (self.problems and self.fix.strip()):
            raise ValueError("A RETRY needs at least one problem and a fix for the prompt.")
        return self


async def main():
    judge = Agent(model=token_factory_model(MODEL_NAME), output_type=Review, instructions=INSTRUCTIONS)
    out = {}
    for path in sorted(glob.glob("out/jobs/images-*/image-*.png")):
        image = BinaryContent(data=Path(path).read_bytes(), media_type="image/png")
        runs = []
        for _ in range(3):
            r = (await judge.run(["Review this image.", image])).output
            runs.append(r.model_dump())
        out[Path(path).name] = runs
        print(Path(path).name, [r["verdict"] for r in runs])
        for r in runs:
            print("   ", r["problems"])
    Path("judge_bike.json").write_text(json.dumps(out, indent=2))


asyncio.run(main())
