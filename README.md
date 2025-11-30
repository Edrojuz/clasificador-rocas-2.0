# Clasificador de Muestras de Roca

## Descripción

Este proyecto es un **clasificador de muestras de roca** desarrollado en Python. Permite ingresar las propiedades de una muestra (color, textura y tamaño de grano) y clasifica automáticamente la roca como **ígnea, sedimentaria o metamórfica**.  

El programa es interactivo y permite:  
- Agregar nuevas muestras.  
- Listar todas las muestras clasificadas.  
- Modificar las propiedades de una muestra y reclasificar automáticamente.  
- Guardar y cargar las muestras de manera persistente en un archivo JSON (`rocas.json`), para que los datos se mantengan entre ejecuciones.

---

## Funcionalidades

1. **Agregar muestra**: Selección de propiedades mediante opciones numeradas para evitar errores de transcripción.  
2. **Listar muestras**: Muestra cada roca en varias líneas con su clasificación al final.  
3. **Modificar muestra**: Permite actualizar color, textura o tamaño de grano y recalcula la clasificación automáticamente.  
4. **Persistencia de datos**: Todas las muestras se guardan en `rocas.json` y se cargan al iniciar el programa.  
5. **Validación de entradas**: Controla errores al ingresar números fuera de rango o valores inválidos.  

---

## Requerimientos

- Python 3.x
- Sistema operativo: Windows, macOS o Linux
- No requiere librerías externas (solo el módulo estándar `json`)

---

## Estructura de archivos

```text
project/
│
├── main.py # Menú interactivo y flujo principal
├── roca.py # Clase Roca con método de clasificación
├── gestor_rocas.py # Gestión de la lista de rocas y persistencia
├── rocas.json # Archivo de almacenamiento de las muestras (se crea automáticamente)
└── README.md # Este archivo
```

---

## Instrucciones de uso

- Abrir una terminal o VS Code.  
- Ejecutar el programa:

```
python main.py

```

---

## Seguir el menú:

1. Agregar muestra: Selecciona color, textura y tamaño de grano mediante números.

2. Listar muestras: Ver todas las muestras clasificadas.

3. Modificar muestra: Elegir el número de la muestra y actualizar propiedades.

4. Salir: Termina el programa y guarda automáticamente todas las muestras.

```
=== Clasificador de Muestras de Roca ===
1. Agregar muestra
2. Listar muestras
3. Modificar muestra
4. Salir
Elige una opción: 1

Elige el color:
1. Negro
2. Gris
3. Blanco
4. Marrón
5. Rojo
Número del color: 1

Elige la textura:
1. Vítrea
2. Afanítica
3. Fanerítica
4. Foliada
5. No foliada
Número de textura: 2

Elige el tamaño de grano:
1. Fino
2. Medio
3. Grueso
Número de tamaño: 3

Muestra agregada y clasificada automáticamente: Ígnea - Textura Afanítica

=== Lista de muestras clasificadas ===
Muestra #1
Color: Negro
Textura: Afanítica
Tamaño de grano: Grueso
Clasificación: Ígnea - Textura Afanítica
------------------------------
```

## Autor
Eduardo Rojas