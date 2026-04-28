from fastapi import APIRouter

order_router = APIRouter(prefix="/pedidos", tags=["pedidos"])

@order_router.get("/")
async def pedidos():
    """
    Essa é a toda padrão de pedidos do sistema. Todas as rotas de pedidos precisa de autenticação
    """
    return {"message": "Você acessou a rota de pedidos"}