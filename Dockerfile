FROM python:3.11-slim

WORKDIR /app

# Copiar el archivo de dependencias
COPY requirements.txt .

# Instalar las librerías necesarias
RUN pip install --no-cache-dir -r requirements.txt

# Copiar las carpetas de la aplicación y artefactos
COPY app ./app
COPY artifacts ./artifacts

# Exponer el puerto que usará la API
EXPOSE 8000

# Comando para ejecutar la aplicación
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]