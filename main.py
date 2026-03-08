from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

app = FastAPI()

templates = Jinja2Templates(directory="templates")

app.mount("/static", StaticFiles(directory="static"), name="static")

model = ChatMistralAI(
    model="mistral-small-2506"
)

prompt = ChatPromptTemplate.from_messages([
    ("system","Extract movie information from the paragraph and summarize it."),
    ("human","{paragraph}")
])


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/extract")
async def extract(request: Request):

    data = await request.json()
    paragraph = data["paragraph"]

    final_prompt = prompt.invoke({"paragraph": paragraph})

    response = model.invoke(final_prompt)

    return {"result": response.content}