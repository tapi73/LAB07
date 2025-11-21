import json
from app import app

def lambda_handler(event, context):
    """
    Handler para AWS Lambda + API Gateway
    """
    print(f"Event recibido: {json.dumps(event)}")
    
    # Detectar el formato del evento (API Gateway REST vs HTTP)
    if 'requestContext' in event:
        # API Gateway REST API (el formato que estás usando en el test)
        path = event.get('path', '/')
        http_method = event.get('httpMethod', 'GET')
    elif 'rawPath' in event:
        # API Gateway HTTP API (v2)
        path = event.get('rawPath', '/')
        http_method = event.get('requestContext', {}).get('http', {}).get('method', 'GET')
    else:
        # Invocación directa
        return {
            'statusCode': 200,
            'body': json.dumps({'message': 'Lambda está funcionando'})
        }
    
    print(f"Procesando: {http_method} {path}")
    
    # Usar Flask test client
    with app.test_client() as client:
        try:
            if http_method == 'GET':
                response = client.get(path)
            elif http_method == 'POST':
                body = event.get('body', '{}')
                response = client.post(path, data=body, content_type='application/json')
            else:
                response = client.open(path, method=http_method)
            
            return {
                'statusCode': response.status_code,
                'headers': {
                    'Content-Type': response.content_type,
                    'Access-Control-Allow-Origin': '*'
                },
                'body': response.get_data(as_text=True)
            }
        except Exception as e:
            print(f"Error procesando petición: {str(e)}")
            return {
                'statusCode': 500,
                'body': json.dumps({'error': str(e)})
            }