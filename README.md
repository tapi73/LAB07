# Pregunta 1: API de Tipo de Cambio

Aplicación Flask que muestra el tipo de cambio de USD, EUR y SOL en tiempo real, desplegada en AWS Lambda.

## 📋 Requisitos Previos

- Python 3.11
- Cuenta AWS
- PowerShell (Windows) o Terminal (Linux/Mac)
- pip instalado

## 🏗️ Estructura del Proyecto

```
pregunta1/
├── lambda_function.py
├── app.py
└── README.md
```

## 📄 Archivos del Proyecto

### `lambda_function.py`
Handler principal que adapta Flask a AWS Lambda.

### `app.py`
Aplicación Flask con dos endpoints:
- `/` - Página web con interfaz HTML
- `/api/exchange-rates` - API REST que retorna JSON con tasas de cambio

## 🚀 Pasos para Desplegar

### Paso 1: Preparar los archivos

Crea una carpeta `pregunta1` y dentro crea los archivos `lambda_function.py` y `app.py` con el código proporcionado.

### Paso 2: Crear el paquete de despliegue (.zip)

**En Windows (PowerShell):**

```powershell
# Navegar a la carpeta del proyecto
cd C:\ruta\a\tu\proyecto\pregunta1

# Instalar Flask en el directorio actual
pip install --target . Flask

# Crear el archivo zip
Compress-Archive -Path * -DestinationPath ..\lambda_function_p1.zip -Force
```

**En Linux/Mac:**

```bash
# Navegar a la carpeta del proyecto
cd /ruta/a/tu/proyecto/pregunta1

# Instalar Flask en el directorio actual
pip install -t . Flask

# Crear el archivo zip
zip -r ../lambda_function_p1.zip .
```

### Paso 3: Crear función Lambda en AWS

1. Ir a **AWS Console** → **Lambda** → **Create function**
2. Configuración:
   - **Function name:** `exchange-rates-api`
   - **Runtime:** Python 3.11
   - **Architecture:** x86_64
   - **Permissions:** Use an existing role → Seleccionar `LabRole`
3. Click en **Create function**

### Paso 4: Subir el código

1. En la función Lambda, ir a **Code** → **Upload from** → **.zip file**
2. Seleccionar el archivo `lambda_function_p1.zip`
3. Click **Save**

### Paso 5: Configurar Runtime Settings

1. Ir a **Code** → **Runtime settings** → **Edit**
2. **Handler:** `lambda_function.lambda_handler`
3. Click **Save**

### Paso 6: Ajustar configuración de memoria y timeout

1. Ir a **Configuration** → **General configuration** → **Edit**
2. Configurar:
   - **Memory:** 512 MB
   - **Timeout:** 30 seconds
3. Click **Save**

### Paso 7: Probar la función

1. Ir a la pestaña **Test**
2. Click en **Test** → **Create new event**
3. Configurar:
   - **Event name:** `TestGET`
   - **Event JSON:**

```json
{
  "resource": "/",
  "path": "/",
  "httpMethod": "GET",
  "headers": {
    "Accept": "text/html",
    "Host": "example.execute-api.us-east-1.amazonaws.com"
  },
  "multiValueHeaders": {
    "Accept": ["text/html"]
  },
  "queryStringParameters": null,
  "multiValueQueryStringParameters": null,
  "pathParameters": null,
  "stageVariables": null,
  "requestContext": {
    "resourcePath": "/",
    "httpMethod": "GET",
    "path": "/prod/",
    "identity": {
      "sourceIp": "127.0.0.1",
      "userAgent": "lambda-test"
    }
  },
  "body": null,
  "isBase64Encoded": false
}
```

4. Click **Save** → **Test**
5. Verificar que el resultado sea exitoso (statusCode: 200)

### Paso 8: Crear API Gateway

1. En **Function overview**, click **Add trigger**
2. Seleccionar **API Gateway**
3. Configurar:
   - **Intent:** Create a new API
   - **API type:** HTTP API
   - **Security:** Open
   - **CORS:** ✅ Activar
4. Click **Add**

### Paso 9: Obtener URL pública

Después de crear el trigger, copiar la **API endpoint URL** que aparece.

Ejemplo: `https://abc123xyz.execute-api.us-east-1.amazonaws.com/default/exchange-rates-api`

### Paso 10: Probar en el navegador

Abrir la URL en el navegador para ver la aplicación funcionando.

## 🧪 Endpoints Disponibles

### GET `/`
Página HTML con interfaz de usuario que muestra los tipos de cambio.

**Respuesta:** HTML con diseño responsivo

### GET `/api/exchange-rates`
API REST que retorna las tasas de cambio en formato JSON.

**Respuesta:**
```json
{
  "success": true,
  "rates": {
    "USD": 1.0,
    "EUR": 0.9234,
    "PEN": 3.7512
  },
  "timestamp": 1700000000
}
```

## 🔍 API Externa Utilizada

- **ExchangeRate-API:** `https://api.exchangerate-api.com/v4/latest/USD`
- API gratuita que no requiere autenticación
- Proporciona tasas de cambio actualizadas en tiempo real

## 🛠️ Troubleshooting

### Error: "Unable to import module 'lambda_function'"
**Solución:** El .zip tiene estructura incorrecta. Asegúrate de comprimir el contenido, no la carpeta.

### Error: "No module named 'flask'"
**Solución:** Flask no está incluido en el .zip. Ejecuta `pip install --target . Flask` desde la carpeta del proyecto.

### Error: Timeout
**Solución:** Aumenta el timeout a 30 segundos en Configuration → General configuration.

### Error: API no responde
**Solución:** Verifica que CORS esté habilitado en API Gateway y que el security group permita tráfico.

## 📸 Capturas de Pantalla

- Captura 1: Función Lambda creada exitosamente
- Captura 2: Test ejecutado con éxito (statusCode 200)
- Captura 3: API Gateway configurado con URL pública
- Captura 4: Aplicación funcionando en el navegador

## 🔗 Recursos

- [Documentación AWS Lambda](https://docs.aws.amazon.com/lambda/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [ExchangeRate-API](https://exchangerate-api.com/)

## 👨‍💻 Autor

[Tu nombre]

## 📅 Fecha

Noviembre 2024