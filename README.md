# procesador_info

Programa en Python para obtener información básica del procesador en sistemas Linux.

## Descripción

`procesador_info.py` es un script de consola que muestra información detallada de la CPU mediante la lectura del archivo del sistema `/proc/cpuinfo` y el módulo estándar `platform`. La información se presenta de forma clara y formateada, agrupada en dos secciones principales: detalles generales del procesador y características (flags) soportadas.

## Ejecución

```bash
python3 procesador_info.py
```

El script es autoejecutable (incluye shebang `#!/usr/bin/env python3`), por lo que también se puede ejecutar directamente:

```bash
chmod +x procesador_info.py
./procesador_info.py
```

## Características de programación

### Lenguaje y requisitos
- Python 3 (sin dependencias externas; solo usa la biblioteca estándar).
- Orientado a GNU/Linux, ya que lee `/proc/cpuinfo`.

### Módulos utilizados
| Módulo | Propósito |
| ------ | --------- |
| `platform` | Obtener arquitectura, tipo de procesador y versión del sistema operativo. |
| `os` | Contar el número total de CPUs lógicas mediante `os.cpu_count()`. |
| `subprocess` | Importado, aunque actualmente no se utiliza en el programa. |

### Estructura del código
El programa se organiza en dos funciones principales y un bloque de arranque:

- **`obtener_info_cpu()`**: muestra la información básica y los detalles del procesador.
- **`obtener_flags()`**: lista las características (flags) soportadas por la CPU.
- **Bloque `if __name__ == "__main__"`**: punto de entrada que ejecuta ambas funciones en orden.

### Entrada / Salida
- **Entrada**: lectura de archivos del sistema (`/proc/cpuinfo`).
- **Salida**: texto formateado en la consola (stdout), con separadores de 60 caracteres `=`.

### Formato de salida
- Uso de f-strings para interpolar variables dentro de las cadenas.
- Cabeceras y títulos de sección delimitados por líneas de `=`.
- Flags importantes resaltados con el símbolo `✓`.
- Alineación de columnas mediante formato de ancho fijo para la lista completa de flags.
- Salida compacta que imprime en una misma línea cada 4 flags para ahorrar espacio vertical.

### Detalles que muestra el programa
- **Información general**: arquitectura, tipo de procesador y sistema operativo.
- **Detalles del CPU** (desde `/proc/cpuinfo`): nombre del modelo, núcleos físicos y lógicos, frecuencia actual, tamaño de caché, fabricante, familia, modelo y stepping.
- **Recuento total** de CPUs lógicas.
- **Flags o características**: total de flags, destacando los más relevantes (SSE, AVX, AES, VT-x/AMD-V, 64-bit `lm`, NX, etc.).

### Observaciones
- El módulo `subprocess` se importa pero no llega a utilizarse en la versión actual; puede eliminarse si no se planea usar.
- La salida depende de la información disponible en `/proc/cpuinfo`; funcional principalmente en distribuciones Linux.

## Versión
- **Versión**: 0.1
