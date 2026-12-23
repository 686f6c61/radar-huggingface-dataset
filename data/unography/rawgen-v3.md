# unography/rawgen-v3

## Resumen

RawGen V3 es un modelo de reconstrucción RAW desarrollado por unography que implementa un inverso del pipeline ISP (Image Signal Processor). Su función es convertir imágenes JPEG en sRGB de 8 bits en archivos DNG lineales en espacio de color Rec.2020 con precisión Float16, es decir, reconstruir una representación en espacio de escena (scene-referred) a partir de una imagen ya procesada y comprimida.

El modelo emplea una arquitectura NAFNetInverseISP en su variante `large`, con 71,8 millones de parámetros, un backbone U-Net en bfloat16 y un wrapper físico estricto en float32 que incorpora un módulo `GlobalToneHead`. Está entrenado exclusivamente con datos de licencias permisivas para uso comercial (CC0-1.0, CC-BY-4.0 y CC-BY-3.0) del dataset `unography/rawgen-data-v3`.

Su relevancia radica en que ofrece una alternativa comercialmente segura (Apache-2.0) para flujos de trabajo de fotografía computacional que necesitan recuperar información de escena a partir de JPEGs, algo habitualmente imposible sin los datos RAW originales. El checkpoint publicado corresponde a la época 7 de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NAFNetInverseISP (variante large), U-Net con backbone NAFNet y modulo GlobalToneHead |
| Parametros totales | 71,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | bfloat16 en el backbone U-Net; float32 en el wrapper fisico |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible explicitamente; tamano del repo 0,1 GB (137,26 MB de pesos) |

## Arquitectura y entrenamiento

RawGen V3 se basa en `NAFNetInverseISP`, una red U-Net con bloques NAFNet (Nonlinear Activation Free Network) disenada especificamente para la tarea inversa del ISP. El backbone opera en bfloat16 y se envuelve en un wrapper fisico en float32 que aplica una transformacion inversa del espacio sRGB junto con un `GlobalToneHead` para modelar la curva de tono global. La salida es un archivo DNG lineal en Rec.2020 con `WhiteLevel=32768`, compatible con Adobe Lightroom Classic y Camera Raw.

El entrenamiento utiliza exclusivamente el dataset `unography/rawgen-data-v3`, compuesto por datos con licencias comercialmente permisivas (CC0-1.0, CC-BY-4.0 y CC-BY-3.0). El checkpoint publicado corresponde a la epoca 7. No se dispone de informacion sobre el numero total de tokens, la composicion detallada del dataset ni sobre el uso de tecnicas de RLHF o DPO, que no aplican a este tipo de modelo de imagen.

## Capacidades

- Conversion de imagenes JPEG en sRGB de 8 bits a archivos DNG lineales en Rec.2020 con precision Float16.
- Reconstruccion en espacio de escena (scene-referred) mediante inverso del ISP.
- Generacion de archivos DNG con `WhiteLevel=32768` compatibles con Adobe Lightroom Classic y Camera Raw.
- Modelado de curva de tono global mediante el modulo `GlobalToneHead`.
- Procesamiento image-to-image de una sola pasada.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo thinking, vision general ni audio; su dominio es exclusivamente la reconstruccion RAW.

## Casos de uso

- Recuperacion de RAW a partir de JPEG en flujos de edicion fotografica: el modelo genera un DNG lineal que puede abrirse en Lightroom o Camera Raw para aplicar ajustes de exposicion y color con mayor margen que sobre el JPEG original.
- Pipelines de fotografia computacional: integracion en cadenas de procesamiento que necesitan una representacion scene-referred intermedia antes de aplicar correcciones de color o tono.
- Archivo y preservacion de imagenes: conversion de colecciones JPEG a un formato lineal con mayor rango dinamico util para futuras reediciones.
- Automatizacion de revelado por lotes: procesamiento masivo de JPEGs a DNG para estudios fotograficos que requieren un punto de partida mas flexible que el JPEG.
- Investigacion en inverse ISP: uso como baseline reproducible y con licencia permisiva para experimentos academicos sobre reconstruccion de escena.
- Integracion en aplicaciones de edicion movil o web: el tamano reducido (71,8 M de parametros, 137,26 MB) permite desplegar el modelo en entornos con recursos limitados.
- Generacion de datos sinteticos para entrenamiento: producir pares JPEG-DNG para aumentar datasets de fotografia computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa 137,26 MB (backbone bfloat16 + wrapper float32), por lo que la huella en memoria es reducida; no se dispone de cifras exactas de VRAM pico.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cualquier GPU con soporte bfloat16 (Ampere o posterior) es adecuada.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna con al menos unos pocos GB de VRAM, aunque no se especifican modelos concretos.
- Opciones de despliegue: no disponible; la model card menciona una demo en ZeroGPU (Hugging Face Spaces), lo que sugiere despliegue via PyTorch en Spaces.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. No obstante, la categoria (inverse ISP / reconstruccion RAW) cuenta con propuestas como las redes de inverso ISP basadas en U-Net o modelos de restauracion RAW, pero no se aportan datos concretos para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La reconstruccion a partir de JPEG es inherentemente lossy: la informacion eliminada por la compresion y el procesado ISP original no puede recuperarse de forma fiable, por lo que el DNG generado es una aproximacion, no un RAW real.
- No se han publicado benchmarks ni evaluaciones cuantitativas que permitan validar la fidelidad de la reconstruccion.
- El modelo esta entrenado exclusivamente con datos de licencias permisivas, lo que puede limitar la diversidad de escenas y condiciones de iluminacion cubiertas.
- El checkpoint corresponde a la epoca 7; no se indica si es el mejor checkpoint ni si el entrenamiento ha finalizado.
- No se especifican los formatos de pesos ni los requisitos exactos de despliegue, lo que dificulta la integracion en produccion sin pruebas adicionales.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (CC0-1.0, CC-BY-4.0, CC-BY-3.0) para atribuciones si se redistribuye el modelo o derivados.
- No dispone de capacidades de texto, razonamiento ni agentes; no debe emplearse fuera de su dominio de imagen.

## Enlaces

- Hugging Face: https://huggingface.co/unography/rawgen-v3
- Demo ZeroGPU: https://huggingface.co/spaces/unography/rawgen-demo
- Dataset de entrenamiento: https://huggingface.co/datasets/unography/rawgen-data-v3
