from fastapi import APIRouter

auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.get("/")
async def autenticar():
    """
    Essa é a rota de autenticação do sistema. Todas as rotas de login precisa de autenticação
    """
    return {"message": "Você acessou a rota de autenticação",
            "autenticado": False}