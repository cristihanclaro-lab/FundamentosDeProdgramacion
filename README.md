# Clasificación del Nivel de Compromiso de Sesiones de Clientes

**Fase 5 – Evaluación Final POA · Fundamentos de Programación (213022)**
Universidad Nacional Abierta y a Distancia – UNAD · Programa de Ingeniería de Sistemas

![Python](https://img.shields.io/badge/Python-3-blue)

## Descripción

Este repositorio contiene la solución del **Problema 1** del Banco de Problemas de la Fase 5 – Evaluación Final POA del curso Fundamentos de Programación (código 213022).

El programa recibe una matriz con datos de sesiones de clientes en una plataforma digital, clasifica el nivel de compromiso de cada sesión según su duración y su número de clics, y muestra un informe con el ID del cliente y su clasificación.

## Propósito

Aplicar el enfoque de programación estructurada para resolver un problema de negocio básico, usando una matriz de datos, una función, estructuras de decisión y un ciclo de repetición. Esta actividad valida los resultados de aprendizaje del curso (fundamentos de programación, estructuras de control y estructuras de repetición con funciones).

## Lenguaje utilizado

- **Python 3**

## Problema resuelto

Cada fila de la matriz tiene el formato:

```
[ID del cliente, Duración de la sesión (segundos), Número de clics]
```

La clasificación del compromiso sigue estas reglas:

| Nivel | Condición |
|-------|-----------|
| **Alto** | Duración > 180 segundos **y** clics > 8 |
| **Bajo** | Duración < 60 segundos **o** clics < 3 |
| **Medio** | Cualquier otro caso |

El programa contiene 6 sesiones de ejemplo, que incluyen casos límite (por ejemplo, la sesión 105 con exactamente 180 segundos y 8 clics, que queda como "Medio" porque los umbrales son estrictos).

## Conceptos de programación aplicados

- **Matriz** (lista de listas) para almacenar los datos de las sesiones.
- **Constantes** para definir los umbrales de la lógica de negocio.
- **Función** con parámetros y valor de retorno (`clasificar_compromiso`).
- **Estructuras condicionales** `if / elif / else`.
- **Operadores relacionales** (`>`, `<`) y **operadores lógicos** (`and`, `or`).
- **Estructura repetitiva** `for` para recorrer la matriz.
- **Acceso a elementos por índice** de cada fila.
- **Salida formateada** con f-strings.
- **Función principal** `main()` y uso de `if __name__ == "__main__"`.

## Estructura del repositorio

```
.
├── problema1_compromiso_sesiones.py
└── README.md
```

## Instrucciones de ejecución

1. Instala Python 3 desde [python.org](https://www.python.org/downloads/) si aún no lo tienes.
2. Clona el repositorio o descarga el archivo `problema1_compromiso_sesiones.py`.
3. Abre una terminal en la carpeta del archivo y ejecuta:

```bash
python problema1_compromiso_sesiones.py
```

En algunos sistemas el comando es `python3`:

```bash
python3 problema1_compromiso_sesiones.py
```

También puedes abrir el archivo en un editor como IDLE o Visual Studio Code y ejecutarlo desde ahí.

## Salida esperada

```
========================================
  INFORME DE COMPROMISO DE SESIONES
========================================
ID Cliente  Compromiso
----------------------------------------
101         Alto
102         Bajo
103         Medio
104         Bajo
105         Medio
106         Alto
========================================
```

## Autor

**Cristhian Eduardo Rodriguez Alfonso**
Estudiante de Ingeniería de Sistemas – UNAD, Cúcuta
Curso: Fundamentos de Programación (213022)
