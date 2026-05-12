from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import datetime
import os

app = FastAPI(title="Gerenciamento de Obras e Superpoderes")

# Modelos de dados
class Projeto(BaseModel):
    id: int
    nome: str
    descricao: str
    data_inicio: datetime

class Superpower(BaseModel):
    id: int
    nome: str
    descricao: str

# Dados de exemplo
projetos_db = {
    1: Projeto(id=1, nome="Construção de Mall", descricao="Projeto de construção de um shopping", data_inicio=datetime(2023, 3, 1)),
    2: Projeto(id=2, nome="Reforma Residencial", descricao="Projeto para reformar uma residência", data_inicio=datetime(2023, 6, 15))
}

superpowers_db = {
    1: Superpower(id=1, nome="Auto-escopo", descricao="Capacidade de definir escopo automaticamente"),
    2: Superpower(id=2, nome="Calendário Inteligente", descricao="Gerenciamento automático de cronograma de projeto")
}

@app.get("/health")
async def health_check():
    return {"status": "ok"}

@app.get("/projetos")
async def listar_projetos():
    return list(projetos_db.values())

@app.get("/projetos/{projeto_id}")
async def obter_projeto(projeto_id: int):
    projeto = projetos_db.get(projeto_id)
    if not projeto:
        raise HTTPException(status_code=404, detail="Projeto não encontrado")
    return projeto

@app.get("/superpowers")
async def listar_superpowers():
    return list(superpowers_db.values())

@app.get("/superpowers/{superpower_id}")
async def obter_superpower(superpower_id: int):
    superpower = superpowers_db.get(superpower_id)
    if not superpower:
        raise HTTPException(status_code=404, detail="Superpower não encontrado")
    return superpower

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)