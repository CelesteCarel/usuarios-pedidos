import uvicorn
from infraestructure.api.usuario_controller import app

if __name__ == "__main__":
    uvicorn.run(
        app, 
        host="0.0.0.0", 
        port=8001,
        reload=True  # Auto-recarga durante desarrollo
    )