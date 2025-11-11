#!/usr/bin/env python3
"""
Programa para obtener información básica del procesador
"""
import platform
import subprocess
import os

def obtener_info_cpu():
    print("="*60)
    print("INFORMACIÓN BÁSICA DEL PROCESADOR")
    print("="*60)
    
    # Información usando platform
    print(f"\nArquitectura: {platform.machine()}")
    print(f"Procesador: {platform.processor()}")
    print(f"Sistema: {platform.system()} {platform.release()}")
    
    # Leer /proc/cpuinfo
    print("\n" + "="*60)
    print("DETALLES DEL PROCESADOR (/proc/cpuinfo)")
    print("="*60)
    
    cpu_info = {}
    with open('/proc/cpuinfo', 'r') as f:
        for line in f:
            if ':' in line:
                key, value = line.split(':', 1)
                key = key.strip()
                value = value.strip()
                
                if key == 'model name' and key not in cpu_info:
                    cpu_info['Nombre del Modelo'] = value
                elif key == 'cpu cores' and key not in cpu_info:
                    cpu_info['Núcleos Físicos'] = value
                elif key == 'siblings' and key not in cpu_info:
                    cpu_info['Núcleos Lógicos'] = value
                elif key == 'cpu MHz' and key not in cpu_info:
                    cpu_info['Frecuencia Actual'] = f"{value} MHz"
                elif key == 'cache size' and key not in cpu_info:
                    cpu_info['Tamaño de Caché'] = value
                elif key == 'vendor_id' and key not in cpu_info:
                    cpu_info['Fabricante'] = value
                elif key == 'cpu family' and key not in cpu_info:
                    cpu_info['Familia CPU'] = value
                elif key == 'model' and 'Modelo' not in cpu_info:
                    cpu_info['Modelo'] = value
                elif key == 'stepping' and key not in cpu_info:
                    cpu_info['Stepping'] = value
    
    for key, value in cpu_info.items():
        print(f"\n{key}: {value}")
    
    # Contar procesadores
    num_procesadores = os.cpu_count()
    print(f"\nNúmero total de CPUs (lógicas): {num_procesadores}")

def obtener_flags():
    print("\n" + "="*60)
    print("FLAGS DEL PROCESADOR (Características)")
    print("="*60)
    
    with open('/proc/cpuinfo', 'r') as f:
        for line in f:
            if line.startswith('flags'):
                flags = line.split(':', 1)[1].strip().split()
                print(f"\nTotal de flags: {len(flags)}\n")
                
                # Mostrar flags importantes
                flags_importantes = ['sse', 'sse2', 'sse3', 'ssse3', 'sse4_1', 'sse4_2', 
                                   'avx', 'avx2', 'aes', 'vmx', 'svm', 'lm', 'nx']
                
                print("Flags importantes detectados:")
                for flag in flags_importantes:
                    if flag in flags:
                        print(f"  ✓ {flag.upper()}")
                
                print(f"\nTodos los flags:")
                for i, flag in enumerate(flags, 1):
                    print(f"{flag:15}", end="")
                    if i % 4 == 0:
                        print()
                print()
                break

if __name__ == "__main__":
    obtener_info_cpu()
    obtener_flags()