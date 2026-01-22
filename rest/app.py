from fastapi import FastAPI, HTTPException
from typing import Dict

from .models import Term, TermUpdate
from .data import data

app = FastAPI()

@app.get("/", response_model=Dict[str, Term])
async def get_all_terms():
  return data

@app.post('/term/{keyword}', response_model=Term)
async def create_term(keyword: str, term: Term) -> Term:
  if keyword in data:
    raise HTTPException(
      status_code=400, 
      detail=f"error"
    )
  else:
    data[keyword] = term
  return data[keyword]

@app.put('/term/{keyword}', response_model=Term)
async def update_term(keyword: str, term_update: TermUpdate) -> Term:
  if keyword not in data:
    raise HTTPException(
      status_code=404,
      detail=f"error"
    )
  
  data[keyword].definition = term_update.definition
  data[keyword].source_link = term_update.source_link
  
  return data[keyword]