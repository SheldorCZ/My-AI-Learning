from typing import Literal

from pydantic import BaseModel, Field, EmailStr
from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

client=OpenAI(api_key=os.getenv("OPENROUTER_API_KEY"), base_url="https://openrouter.ai/api/v1")

class CVSummary(BaseModel):
    name:str
    email:EmailStr # import that validates even formatting
    years_of_experience: int | None = None
    top_skills: list[str] | None = Field(default_factory=list, max_length=5) #how to modify max length
    seniority_level: Literal["junior", "mid", "senior", "lead" ] | None #“junior”, “mid”, “senior”, “lead”, only these options

def parse_cv(text: str) -> CVSummary:
    response=client.chat.completions.parse(
            model=os.getenv("FREE_MODELS"),
            messages=[
                {"role":"system", "content":"you are CV (résumé) parser, extract requested informations from CVs you received. Read it carefully and fill the BaseModel "},
                {"role":"user", "content": text},],
            response_format=CVSummary,)
    print(response.choices[0].message.content)
    return response.choices[0].message.parsed

cv="Samira ChenBackend Developer at NovaTech, where I build REST APIs and maintain database schemas. Experienced with Python, FastAPI, PostgreSQL, Docker, Redis, and Linux."
result=parse_cv(cv)
print(f"Name: {result.name}")
print(f"Email: {result.email}")
print(f"Years of experience: {result.years_of_experience} ({type(result.years_of_experience).__name__})")
print(f"Top skills: {result.top_skills}")
print(f"Seniority level: {result.seniority_level}")


    