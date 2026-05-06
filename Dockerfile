# Establecemos la version de python
FROM python:3.13-slim

# Definimos la carpeta de trabajo dentro del contenedor
WORKDIR /app

# Copiamos el archivo de requerimientos al contenedor
COPY requeriments.txt .

# Instalamos las librerías necesarias
RUN pip install --no-cache-dir -r requeriments.txt

# Copiamos todo el contenido de tu carpeta local al contenedor
COPY . .

# Exponemos el puerto que usa FastAPI por defecto
EXPOSE 8000

# Comando para iniciar la aplicación cuando el contenedor arranque
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]