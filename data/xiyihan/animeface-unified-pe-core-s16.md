# xiyihan/AnimeFace-Unified-PE-Core-S16

## Resumen

AnimeFace-Unified-PE-Core-S16 es un codificador visual ligero de 24,2 millones de parámetros desarrollado por el usuario xiyihan, orientado a caras de personajes de anime y avatares. Se construye sobre el backbone `PE-Core-S/16` de Meta (licencia Apache-2.0) y, en una única pasada de inferencia sobre imágenes de 224x224, produce tres representaciones desacopladas: un embedding de identidad de personaje invariante a la expresión (256 dimensiones), un clasificador de 48 microexpresiones faciales de anime y un embedding residual de expresión intra-personaje (128 dimensiones).

El modelo resuelve un problema concreto en pipelines de análisis de capturas de conversación y sistemas de recuperación de avatares: separar la identidad del personaje de su estado expresivo, de modo que la búsqueda por personaje no se vea afectada por cambios de expresión, y a la vez poder describir semánticamente la microexpresión con un coste computacional mínimo. Está pensado para despliegue en movilidad y borde (MNN W4 de 15,17 MiB, 37,9 ms por imagen en CPU de 4 hilos) y también para servidor mediante ONNX FP32.

La relevancia actual radica en su relación calidad-tamaño: iguala el 99,3% del Macro AUROC de un etiquetador Danbooru de 400M de parámetros con 1/140 del tamaño de archivo, y supera al codificador de identidad CCIP-caformer-24 en recuperación de personaje sobre un banco real de 1.099 skins, usando vectores de 256 dimensiones frente a 768. La licencia Apache-2.0 y la disponibilidad de pesos en ONNX, safetensors y MNN lo hacen apto para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (PE-Core-S/16, 12 bloques, 224x224, 196 patch tokens de 14x14) con tres cabezas desacopladas |
| Parametros totales | 24.239.408 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | FP32 (ONNX), FP16 (seguro, calibrado v2.1-fp16safe), MNN W8 (23,92 MiB), MNN W4-HQQ b64 (15,16 MiB) |
| Idiomas soportados | en, zh (etiquetas de la model card; el modelo no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX (batch dinámico FP32), MNN (W4 y W8) |

## Arquitectura y entrenamiento

El modelo parte del backbone `PE-Core-S/16` de Meta, un transformer de visión con 12 bloques y 23,6M de parámetros que procesa parches de 16x16 sobre entradas de 224x224. Sobre él se injertan tres cabezas situadas a distintas profundidades para evitar conflicto de gradientes: la cabeza de identidad se conecta al bloque 11 (token global con pooling, proyección MLP a 256 dimensiones); la cabeza de microexpresión se conecta al bloque 8 mediante atención cruzada sobre los 196 tokens espaciales (unos 0,4M de parámetros, salida de 48 logits con sigmoide); y la cabeza de expresión residual se conecta también al bloque 8 combinando parches centrales con un resumen de etiquetas, produciendo 128 dimensiones.

El entrenamiento combina tres estrategias. La cabeza de identidad se entrena con destilación coseno de conjunto abierto desde `CCIP-caformer-24` más ArcFace sobre 545 clústeres de skin depurados (tras fusionar 150 skins duplicadas del mismo personaje con coseno CCIP mayor o igual a 0,94). La cabeza de microexpresión usa destilación multi-profesor con etiquetas suaves BCE y estandarización por varianza de etiqueta, combinando salidas de `CL-Tagger-v2` (peso 0,65) y `DanbooruTagQuery-B/16` (peso 0,35) sobre 14.700 sprites de caras de anime y 3.500 recortes reales de avatares de capturas. La cabeza de expresión residual emplea InfoNCE con negativos duros intra-skin, emparejando plantillas limpias con vistas degradadas de forma realista (jitter de recorte y desplazamiento, máscaras redondeadas, reescalado y artefactos JPEG). Los pesos v2.1-fp16safe aplican un reescalado matemáticamente equivalente sin reentrenamiento para mantener todos los tensores intermedios por debajo de 5.000 y garantizar inferencia FP16 sin NaN.

## Capacidades

- Extracción de embedding de identidad de personaje invariante a la expresión (`e_id`, 256 dimensiones, normalizado L2), válido para recuperación de conjunto abierto.
- Clasificación de 48 clases de microexpresión facial de anime (ojos, boca, mejillas y efectos como rubor, gota de sudor o lágrimas, además de emociones), con salida sigmoide independiente por etiqueta.
- Embedding residual de expresión intra-personaje (`e_expr`, 128 dimensiones, normalizado L2) para distinguir variantes sutiles del mismo personaje y vestuario.
- Tres salidas en una sola pasada de inferencia, sin coste adicional de cómputo por tarea.
- Generalización zero-shot a personajes no vistos en entrenamiento, incluidos dibujos de fans y personajes originales.
- Robustez frente a compresión de captura, recorte, reescalado y máscaras de avatar redondeadas.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente: es un codificador visual, no un modelo generativo.
- No procesa texto ni audio; los idiomas en, zh solo describen el contexto de las etiquetas.

## Casos de uso

- Análisis de capturas de conversación de anime: el modelo identifica el personaje de cada avatar y describe su microexpresión en la misma pasada, lo que permite transcribir guiones con anotaciones de estado emocional sin un segundo modelo.
- Recuperación de avatares y skins en producción: sustituye a codificadores de identidad más pesados como CCIP manteniendo alta recuperación de personaje y de skin exacta, con un banco de vectores tres veces más pequeño (256 frente a 768 dimensiones) y archivos de 15,17 MiB en MNN W4.
- Etiquetado semántico de imágenes y stickers: asigna automáticamente descripciones legibles de expresión a ilustraciones `[image]` en fichas de información de fanworks o en pipelines de catalogación.
- Inferencia offline en Android y dispositivos de borde: con MNN W4 y 37,9 ms por imagen en CPU de 4 hilos, permite clasificación y búsqueda local sin conexión en aplicaciones móviles.
- Servicio de recuperación en servidor: el ONNX FP32 con batch dinámico se integra en servicios de búsqueda por similitud y en pipelines de moderación o indexación de personajes.
- Deduplicación y agrupación de skins: el embedding de identidad permite fusionar variantes del mismo personaje en catálogos y detectar duplicados con umbral de coseno, como se hizo en la construcción del propio conjunto de entrenamiento.
- Sistemas de recomendación de personajes: la combinación de identidad y expresión residual permite recomendar variantes expresivas de un personaje favorito o filtrar por estado emocional.

## Benchmarks y rendimiento

Benchmark de identidad sobre 200 recortes reales de avatares de capturas de Bilibili, 83 personajes y 20 consultas de personajes no vistos, banco de 1.099 skins:

| Modelo | Tamano / latencia (CPU 4 hilos) | Char Top-1 / Top-5 | Skin exacta Top-1 / Top-5 | Personaje no visto Top-1 / Top-5 | Dimension |
|---|---|---|---|---|---|
| CCIP-caformer-24 (37M) | 21,15 MiB (W4) | 96,5% / 100,0% | 56,0% / 99,0% | 100,0% / 100,0% | 768 |
| AnimeFace-Unified v2 (FP32) | 95,06 MiB | 97,5% / 100,0% | 58,0% / 99,5% | 100,0% / 100,0% | 256 |
| AnimeFace-Unified v2 (MNN W4) | 15,17 MiB / 37,9 ms | 97,5% / 100,0% | 58,0% / 99,5% | 100,0% / 100,0% | 256 |

Reconocimiento de microexpresión zero-shot sobre 287 sprites de 22 personajes no vistos, 12 clases estándar:

| Modelo | Parametros / tamano | Licencia | Macro AUROC | Macro F1 | closed_eyes | blush | surprised | shouting | open_mouth | smile | sweat_drop |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CL-Tagger-v2 (profesor) | 400M / 2,1 GiB | Propia (sin redistribución) | 0,8288 | 0,5313 | 0,97 | 0,91 | 0,88 | 0,88 | 0,86 | 0,81 | 0,80 |
| AnimeFace-Unified v2 (MNN W8) | 24,2M / 23,93 MiB | Apache-2.0 | 0,8250 | 0,5189 | 0,99 | 0,94 | 0,89 | 0,87 | 0,85 | 0,83 | 0,81 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 ONNX; en la práctica el modelo cabe en cualquier GPU con más de 1 GB libre, y en CPU funciona con memoria del sistema.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes en servidor, A100 o H100 aportan margen sobrado, y una RTX 4090 o RTX 3090 es más que suficiente para inferencia en tiempo real.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en iGPU y dispositivos móviles mediante MNN.
- Opciones de despliegue: ONNX Runtime (servidor y PC), MNN (Android y borde, W4 y W8), PyTorch con safetensors, y exportación a TensorRT FP16 (soportada por la calibración fp16safe). No se mencionan vLLM, llama.cpp ni TGI, que no aplican a un codificador visual.
- Latencia y throughput: 37,9 ms por imagen en CPU de 4 hilos con MNN W4; en GPU la latencia será sustancialmente menor, aunque la model card no publica cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension de embedding | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AnimeFace-Unified-PE-Core-S16 | 24,2M | 256 | 224x224 | Char Top-1 97,5%, Macro AUROC 0,8250 | Apache-2.0 | Hugging Face (ONNX, safetensors, MNN) |
| CCIP-caformer-24 | 37M | 768 | no disponible | Char Top-1 96,5%, sin cabeza de expresión | no disponible en la información | Referenciado como base de destilación |
| CL-Tagger-v2 | 400M | no aplica (etiquetador) | no disponible | Macro AUROC 0,8288 | Propia, sin redistribución | Referenciado como profesor |
| DanbooruTagQuery-B/16 | no disponible | no disponible | no disponible | Usado como profesor secundario (peso 0,35) | no disponible | Referenciado como profesor |

## Limitaciones y advertencias

- Dominio restringido a caras de anime y avatares; el rendimiento en rostros humanos reales o ilustraciones no anime no está documentado.
- El clasificador de microexpresiones se limita a 48 etiquetas predefinidas; expresiones fuera de ese vocabulario no se reconocen.
- Riesgo de falsos positivos en etiquetas correlacionadas (por ejemplo, rubor y sonrisa) por el uso de sigmoides independientes; las salidas no están calibradas como probabilidades conjuntas.
- Los benchmarks se basan en conjuntos relativamente pequeños (200 consultas de identidad, 287 sprites de expresión), por lo que la varianza de las métricas puede ser apreciable.
- El modelo no genera texto ni razona: cualquier descripción legible debe construirse externamente a partir de los logits.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los datos de entrenamiento derivados de Danbooru y de los profesores destilados, ya que la model card no detalla la procedencia completa del corpus.
- La calibración FP16 es específica de los pesos v2.1-fp16safe; usar versiones anteriores en FP16 puede provocar desbordamientos.
- No se han publicado datos de sesgo demográfico ni de robustez frente a dominios visuales distintos de capturas y sprites.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiyihan/AnimeFace-Unified-PE-Core-S16
- Modelo base: https://huggingface.co/facebook/PE-Core-S-16-384
- Repositorio MNN: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Demo web o aplicación Android: no disponible en la información proporcionada
