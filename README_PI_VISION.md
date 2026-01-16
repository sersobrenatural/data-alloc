# Configuración PI Vision - Proyecto MR-PROD

## 📋 Información de Conexión

La configuración de PI Vision ha sido actualizada con los datos específicos de tu servidor:

- **URL Base**: `https://eqgts329/piwebapi`
- **DataServer ID**: `F1DSy_y9E4bV-EGLFVHdjuCjHQRVFHUlMzNDI`
- **Endpoint de Puntos**: `https://eqgts329/piwebapi/dataservers/F1DSy_y9E4bV-EGLFVHdjuCjHQRVFHUlMzNDI/points`

## 🔧 Configuración de Variables de Entorno

### Archivo `.env`
Crea un archivo `.env` en la raíz del proyecto con las siguientes variables:

```bash
# PI Vision (OSIsoft) - Datos en tiempo real de procesos
PI_VISION_URL=https://eqgts329/piwebapi
PI_VISION_USERNAME=tu_usuario_aqui
PI_VISION_PASSWORD=tu_password_aqui
```

### Archivo `config/agent_config.yaml`
La configuración ya incluye los parámetros correctos:

```yaml
pi_vision:
  enabled: true
  base_url: "https://eqgts329/piwebapi"
  username: "${PI_VISION_USERNAME}"
  password: "${PI_VISION_PASSWORD}"
  verify_ssl: false  # Deshabilitado para servidor interno
  timeout: 60
  retry_attempts: 3
  rate_limit: 100
  dataserver_id: "F1DSy_y9E4bV-EGLFVHdjuCjHQRVFHUlMzNDI"
```

## 🧪 Prueba de Conexión

### Script de Prueba
Usa el script incluido para verificar la conexión:

```bash
cd mr-prod
python test_pi_vision_connection.py
```

### Resultado Esperado
El script debe:
1. ✅ Conectar al servidor PI Vision
2. ✅ Autenticar con las credenciales
3. ✅ Buscar puntos con filtro `B2_*`
4. ✅ Mostrar lista de puntos encontrados
5. ✅ Guardar resultados en archivo JSON

### Salida Típica
```
🚀 Iniciando prueba de conexión PI Vision...
============================================================
📍 URL Base: https://eqgts329/piwebapi
👤 Usuario: demo_user
🆔 DataServer ID: F1DSy_y9E4bV-EGLFVHdjuCjHQRVFHUlMzNDI
------------------------------------------------------------
🔌 Creando cliente PI Vision...
✅ Cliente PI Vision creado exitosamente

🔍 Probando búsqueda de puntos con filtro B2_*...
✅ Encontrados 15 puntos:
   1. B2_PRESURE - \\\\SERVER\\TAG
   2. B2_TEMPERATURE - \\\\SERVER\\TAG
   ...
💾 Puntos guardados en: pi_vision_points_20241119_143626.json
```

## 🔍 Funcionalidades Disponibles

### 1. Búsqueda de Puntos
```python
from integrations.pi_vision import PIVisionClient

client = PIVisionClient(
    base_url="https://eqgts329/piwebapi",
    username="tu_usuario",
    password="tu_password",
    dataserver_id="F1DSy_y9E4bV-EGLFVHdjuCjHQRVFHUlMzNDI"
)

# Buscar puntos con filtro B2_*
points = client.search_points("B2_*")
```

### 2. Datos en Tiempo Real
```python
# Obtener valor actual de un tag
data = client.get_realtime_data("SIN.001")
```

### 3. Datos Históricos
```python
from datetime import datetime, timedelta

# Datos de las últimas 24 horas
start_time = datetime.now() - timedelta(days=1)
end_time = datetime.now()

historical_data = client.get_historical_data(
    tag_name="SIN.001",
    start_time=start_time,
    end_time=end_time,
    interval="1h"
)
```

## 📊 Integración con LangChain Agent

El agente LangChain ya está configurado para usar PI Vision:

```python
# El agente puede usar automáticamente:
# - Búsqueda de puntos de presión/temperatura
# - Datos en tiempo real para análisis
# - Datos históricos para tendencias
# - Optimización basada en condiciones operacionales
```

## 🚨 Consideraciones de Seguridad

1. **SSL**: Deshabilitado (`verify_ssl: false`) para servidor interno
2. **Autenticación**: Básica con usuario/contraseña
3. **Timeouts**: Configurados para servidor interno (60s)
4. **Rate Limiting**: 100 requests/minuto

## 🔧 Solución de Problemas

### Error de Autenticación
```
❌ Error autenticación PI Vision: 401 - Unauthorized
```
**Solución**: Verificar credenciales en archivo `.env`

### Error de Conexión
```
❌ Error conectando a PI Vision: Connection timeout
```
**Solución**: 
- Verificar que el servidor sea accesible
- Revisar configuración de red/firewall
- Ajustar `timeout` en configuración

### Error SSL
```
SSL: CERTIFICATE_VERIFY_FAILED
```
**Solución**: Ya configurado `verify_ssl: false` para servidores internos

### Sin Datos Encontrados
```
⚠️ No se encontraron puntos con filtro B2_*
```
**Solución**: 
- Verificar que el filtro sea correcto
- Confirmar que existen tags que coincidan
- Revisar permisos del usuario

## 📈 Próximos Pasos

1. **Configurar credenciales reales** en archivo `.env`
2. **Ejecutar prueba de conexión** con `test_pi_vision_connection.py`
3. **Verificar datos disponibles** para optimización de pozos
4. **Integrar con agente LangChain** para análisis automatizado
5. **Configurar monitoreo continuo** de puntos críticos

## 🎯 Tags Recomendados para Análisis

Basado en el filtro `B2_*`, considera monitorear:

- `B2_PRESSURE` - Presión del pozo
- `B2_TEMPERATURE` - Temperatura operacional
- `B2_FLOW_RATE` - Caudal de producción
- `B2_WATER_CUT` - Porcentaje de agua
- `B2_CHOKE` - Posición del choke

## 💡 Notas Técnicas

- **API Version**: PI Web API 1.0
- **Formato de Datos**: JSON
- **Autenticación**: Basic Auth
- **Filtros Soportados**: Wildcards (`*`), AND, OR
- **Intervalos**: 1m, 5m, 1h, 1d
- **Max Records**: 1000 por consulta