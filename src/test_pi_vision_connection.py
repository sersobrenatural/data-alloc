#!/usr/bin/env python3
"""
Script de Prueba - Conexión PI Vision
====================================

Script para probar la conexión a PI Vision con la URL específica:
https://eqgts329/piwebapi/dataservers/F1DSy_y9E4bV-EGLFVHdjuCjHQRVFHUlMzNDI/points?nameFilter=B2_*

Uso:
    python test_pi_vision_connection.py
"""

import os
import sys
import json
from datetime import datetime
from integrations.pi_vision import PIVisionClient

def test_pi_vision_connection():
    """
    Probar conexión a PI Vision con configuración específica.
    """
    print("🚀 Iniciando prueba de conexión PI Vision...")
    print("=" * 60)
    
    # Configuración desde variables de entorno o valores por defecto
    base_url = os.getenv('PI_VISION_URL', 'https://eqgts329/piwebapi')
    username = os.getenv('PI_VISION_USERNAME', 'demo_user')
    password = os.getenv('PI_VISION_PASSWORD', 'demo_password')
    dataserver_id = 'F1DSy_y9E4bV-EGLFVHdjuCjHQRVFHUlMzNDI'
    
    print(f"📍 URL Base: {base_url}")
    print(f"👤 Usuario: {username}")
    print(f"🆔 DataServer ID: {dataserver_id}")
    print("-" * 60)
    
    try:
        # Crear cliente PI Vision
        print("🔌 Creando cliente PI Vision...")
        client = PIVisionClient(
            base_url=base_url,
            username=username,
            password=password,
            verify_ssl=False,  # Deshabilitar verificación SSL para servidores internos
            dataserver_id=dataserver_id
        )
        
        print("✅ Cliente PI Vision creado exitosamente")
        
        # Probar búsqueda de puntos con filtro B2_*
        print("\n🔍 Probando búsqueda de puntos con filtro B2_*...")
        points = client.search_points("B2_*")
        
        if points:
            print(f"✅ Encontrados {len(points)} puntos:")
            for i, point in enumerate(points[:5]):  # Mostrar solo los primeros 5
                print(f"   {i+1}. {point.get('Name', 'N/A')} - {point.get('Path', 'N/A')}")
            
            if len(points) > 5:
                print(f"   ... y {len(points) - 5} puntos más")
            
            # Guardar resultado completo
            output_file = f"pi_vision_points_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            with open(output_file, 'w') as f:
                json.dump(points, f, indent=2, default=str)
            print(f"💾 Puntos guardados en: {output_file}")
            
        else:
            print("❌ No se encontraron puntos con el filtro B2_*")
        
        # Probar autenticación individual
        print("\n🔐 Probando autenticación...")
        auth_result = client._authenticate()
        if auth_result:
            print("✅ Autenticación exitosa")
        else:
            print("❌ Error en autenticación")
        
        # Información adicional
        print(f"\n📊 Resumen de la prueba:")
        print(f"   • Cliente inicializado: ✅")
        print(f"   • Autenticación: {'✅' if auth_result else '❌'}")
        print(f"   • Puntos encontrados: {len(points) if points else 0}")
        print(f"   • URL utilizada: {client.base_url}")
        print(f"   • DataServer ID: {client.dataserver_id}")
        
    except Exception as e:
        print(f"❌ Error durante la prueba: {e}")
        print(f"\n🔧 Posibles soluciones:")
        print(f"   1. Verificar que las credenciales sean correctas")
        print(f"   2. Verificar que el servidor sea accesible")
        print(f"   3. Verificar que SSL esté configurado correctamente")
        print(f"   4. Verificar permisos de usuario")
        
        return False
    
    print("\n🎉 Prueba de conexión PI Vision completada")
    return True

def main():
    """
    Función principal del script de prueba.
    """
    print("Script de Prueba - Conexión PI Vision")
    print("Fecha:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print()
    
    # Verificar si se proporciona configuración personalizada
    if len(sys.argv) > 1:
        print("📝 Argumentos personalizados detectados:")
        for i, arg in enumerate(sys.argv[1:], 1):
            print(f"   {i}. {arg}")
        print()
    
    # Ejecutar prueba
    success = test_pi_vision_connection()
    
    # Código de salida
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()