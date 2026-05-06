from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

# Iniciamos fastapi
app = FastAPI()

# Definir el modelo de entrada 
class Recolector(BaseModel):
    nombre: str
    kilos_diarios: List[int]

# Crear la ruta POST
@app.post("/liquidar-pago")
async def liquidar_pago(datos: Recolector):
    # Usamos un ciclo para contar el total de kilos
    total_kilos = 0
    for kilo in datos.kilos_diarios:
        total_kilos += kilo
    
    # definimos el valor base del kilo, el bono inicial, y pago base sin contar el bono
    pago_por_kilo = 600
    pago_base = total_kilos * pago_por_kilo
    bono = 0
    
    # usamos condicionales para las bonificaciones
    # Si el total es mayor a 150, el bono es de $50,000
    if total_kilos > 150:
        bono = 50000
    # Si el total es mayor a 100 (pero menor o igual a 150), el bono es de $20,000
    elif total_kilos > 100:
        bono = 20000
        
    # calculamos el pago neto con todo y bono
    pago_neto = pago_base + bono
    
    # 4. devolvemos la informacion esperada en foramto json
    return {
        "nombre": datos.nombre,
        "total_kilos": total_kilos,
        "pago_base": pago_base,
        "valor_del_bono": bono,
        "pago_neto_total": pago_neto
    }