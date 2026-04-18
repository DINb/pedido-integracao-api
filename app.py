from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from integracao import enviar_pedido
from logger import log

app = FastAPI()

class Pedido(BaseModel):
    cliente: str
    valor: float
    status: str

@app.get("/")
def home():
    return {"mensagem": "API rodando!"}

@app.post("/pedido")
def criar_pedido(pedido: Pedido):

    
    log(f"Pedido recebido: {pedido.dict()}")

    if not pedido.cliente:
        raise HTTPException(status_code=400, detail="Cliente obrigatório")

    if pedido.valor <= 0:
        raise HTTPException(status_code=400, detail="Valor inválido")

    if pedido.status not in ["NOVO", "APROVADO", "REJEITADO"]:
        raise HTTPException(status_code=400, detail="Status inválido")

    if pedido.valor > 1000:
        log("Pedido acima de 1000 - precisa aprovação") 
        return {
            "mensagem": "Pedido precisa de aprovação",
            "pedido": pedido.model_dump()
        }

   
    log("Enviando pedido para integração")

    status_envio = enviar_pedido(pedido.model_dump())

   
    log(f"Pedido enviado. Status: {status_envio}")

    return {
        "mensagem": "Pedido enviado para integração",
        "status_envio": status_envio,
        "pedido": pedido.model_dump()
    }



