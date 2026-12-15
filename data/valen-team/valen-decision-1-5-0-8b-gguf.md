# Valen-Team/Valen-Decision-1.5-0.8B-GGUF

## Resumen
Valen-Decision-1.5-0.8B es un modelo de decisión multimodal (texto e imagen) desarrollado por Valen-Team, especializado en clasificación, puntuación y localización visual (bbox) mediante preguntas estructuradas. Está construido sobre Qwen/Qwen3.5-0.8B, con 756.871.277 parámetros, y añade atención bidireccional por bloques junto con una cabeza de grounding para devolver cajas delimitadoras en una sola pasada. Resuelve tareas de decisión como enrutado de tickets, screening de imágenes y etiquetado de vídeo, devolviendo probabilidades por candidato en lugar de texto libre.

Este repositorio contiene los pesos convertidos a GGUF para el runtime propio de Valen (llama.cpp 0.2.0), con archivos de texto en F32 y Q8_0 y un archivo de visión compartido. El modelo se publica bajo licencia Apache 2.0 y forma parte de una familia de cinco tamaños (0.8B, 2B, 4B, 9B y 27B).

Su relevancia radica en que ofrece salidas estructuradas y tipadas (choice, score, noul, bbox) con cuantización de bajo coste, lo que permite desplegar decisiones multimodales en CPU sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención bidireccional por bloques y cabeza de grounding bbox (base Qwen/Qwen3.5-0.8B) |
| Parametros totales | 756.871.277 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configurado en el ejemplo de servicio con -c 4096) |
| Tipos de cuantizacion | GGUF F32 y Q8_0 (texto); archivo de visión en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (runtime Valen llama.cpp 0.2.0); pesos nativos en Transformers y ONNX en otros repos de la familia |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-0.8B y añade dos innovaciones: atención bidireccional por bloques (block-bidirectional attention) y una cabeza de grounding bbox. En una única pasada hacia adelante devuelve probabilidades para preguntas de tipo predicado, choice y score, y una caja delimitadora para cada pregunta bbox. El runtime expone los endpoints `/v1/systemone` y `/v1/decisions` con esquemas tipados.

Los datos de entrenamiento de Valen-Decision-1.5 no son públicos. El autor publica el código de entrenamiento en GitHub para permitir fine-tuning sobre datos propios. No se especifican en la información disponible el número de tokens, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades
- Clasificación de mensajes de cliente con devolución de probabilidades por candidato.
- Verificación de imágenes contra requisitos (preguntas choice y score).
- Localización visual: devolución de cajas delimitadoras (bbox) con confianza.
- Identificación de acciones en vídeos (etiquetado de vídeo).
- Preguntas estructuradas de tipo `choice`, `score`, `noul` y `bbox` en una sola pasada.
- Salida tipada y estructurada, orientada a pipelines de decisión.
- Soporte multimodal texto-imagen (pipeline image-text-to-text).
- No se documentan capacidades de generación libre de texto, tool calling ni razonamiento multi-paso en la información disponible.

## Casos de uso
- Enrutado de tickets de soporte: el modelo clasifica el mensaje del cliente con preguntas `choice` y devuelve probabilidades por categoría, lo que permite automatizar la asignación de colas con umbrales de confianza.
- Screening de imágenes de producto: mediante preguntas `score` y `choice` se comprueba si una imagen cumple requisitos (fondo, calidad, presencia de elementos) antes de publicarla.
- Etiquetado de vídeo: usando preguntas `bbox` y `choice` se identifican acciones y regiones en fotogramas, útil para indexación y moderación.
- Moderación de contenido: clasificación de texto e imagen con salida probabilística para decidir si se escala a revisión humana.
- Extracción de regiones en documentos escaneados: la cabeza bbox localiza campos o zonas de interés en imágenes.
- Servicio en CPU sin GPU: gracias a la cuantización Q8_0 (0.77 GiB) y al runtime nativo, se puede desplegar en servidores Linux x86-64 sin acelerador.
- Fine-tuning específico: con el código de entrenamiento publicado se puede adaptar el modelo a dominios propios de decisión.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, Decision Index, etc.) en la información disponible. El autor menciona un "Decision Index" para comparar tamaños, pero no se incluyen cifras.

Sí se documenta la fidelidad de la conversión GGUF frente al modelo nativo en FP32 (diferencia máxima absoluta, gate de 0.08 en probabilidad):

| Archivo | Probabilidad | Box | Confianza bbox |
|---|---:|---:|---:|
| F32 | 0.00029 | 0.0045 | 0.0031 |
| Q8_0 | 0.02081 | 0.0335 | 0.0438 |

## Requisitos de hardware
- VRAM/RAM para inferencia: Q8_0 texto 0.77 GiB; F32 texto 2.83 GiB; archivo de visión F32 0.37 GiB. Con Q8_0 y visión se requiere aproximadamente 1.14 GiB.
- GPU recomendadas: no se especifican; el runtime documentado es CPU Linux x86-64 (Ubuntu 22.04+, glibc 2.35+, AVX2/FMA/F16C/BMI2).
- Cabe en GPU de consumo: sí, por tamaño (menos de 2 GiB en Q8_0), aunque el runtime oficial documentado es de CPU y no se detalla soporte GPU.
- Opciones de despliegue: runtime Valen GGUF 0.2.0 (`serve`), pesos nativos en Transformers (`model.predict`) y ONNX en repos separados.
- Latencia y throughput: no disponibles. El ejemplo de servicio usa `-t 4 --parallel 1 -c 4096 -b 4096 -ub 4096`.

## Comparativa con modelos similares
No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. Como referencia de la misma familia, el autor publica Valen-Decision-1.5 en tamaños 0.8B, 2B, 4B, 9B y 27B, indicando que los tamaños mayores obtienen puntuaciones superiores en el Decision Index a cambio de más memoria y cómputo.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Valen-Decision-1.5-0.8B-GGUF | 756.871.277 | 4096 | Apache 2.0 | GGUF |
| Valen-Decision-1.5-2B | no disponible | no disponible | Apache 2.0 | nativo/ONNX/GGUF |
| Valen-Decision-1.5-4B | no disponible | no disponible | Apache 2.0 | nativo/ONNX/GGUF |
| Valen-Decision-1.5-9B | no disponible | no disponible | Apache 2.0 | nativo/ONNX/GGUF |
| Valen-Decision-1.5-27B | no disponible | no disponible | Apache 2.0 | nativo/ONNX/GGUF |

## Limitaciones y advertencias
- Los datos de entrenamiento no son públicos, lo que dificulta evaluar sesgos y cobertura.
- No se documentan idiomas soportados; el comportamiento multilingüe es desconocido.
- El modelo está orientado a decisión estructurada, no a generación libre de texto; usarlo como chatbot general no es su propósito.
- La cuantización Q8_0 introduce diferencias de hasta 0.0438 en confianza bbox y 0.02081 en probabilidad frente a FP32; para aplicaciones sensibles conviene usar F32.
- El runtime oficial documentado es CPU Linux x86-64 con requisitos de instrucciones (AVX2/FMA/F16C/BMI2); no se detalla soporte GPU ni otros sistemas operativos.
- El contexto de 4096 tokens limita entradas largas; el autor indica subir `-c`, `-b` y `-ub` conjuntamente para peticiones mayores.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las notas de licencia del cookbook y del modelo base Qwen/Qwen3.5-0.8B.
- El repositorio GGUF depende de un runtime propio (Valen llama.cpp 0.2.0), no del llama.cpp estándar; verificar compatibilidad antes de integrarlo en producción.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B-GGUF
- Modelo nativo 0.8B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- Modelo ONNX 0.8B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B-ONNX
- Modelo 2B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- Modelo 4B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Modelo 9B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B
- Modelo 27B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- API y demo web: https://valen-team.github.io/
- Space de playground: https://huggingface.co/spaces/Valen-Team/Valen-API
- Código de entrenamiento: https://github.com/Valen-Team/Valen
- Release del runtime GGUF 0.2.0: https://github.com/Valen-Team/Valen/releases/tag/gguf-runtime-v0.2.0
- Guía GGUF: https://valen-team.github.io/docs/valen/gguf/
- Cookbook: https://valen-team.github.io/cookbook/
- Paper referenciado: arxiv:2612.19976
