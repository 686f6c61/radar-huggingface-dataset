# raonigabriel/siglip2-base-patch32-256-static-w8a8

## Resumen

Este repositorio contiene una cuantización estática W8A8 (pesos y activaciones en int8) del modelo SigLIP 2 base con patch de 32 y resolución de entrada de 256 píxeles, desarrollado originalmente por Google. La versión cuantizada ha sido generada por el usuario raonigabriel para su uso en imgindex, un índice semántico de fotografías. SigLIP 2 es un modelo de visión-lenguaje de tipo dual-encoder (torres separadas de visión y texto) que produce embeddings de 768 dimensiones normalizados en L2, orientado a tareas de recuperación imagen-texto y búsqueda semántica.

La relevancia de esta variante radica en que reduce el tamaño del export ONNX de aproximadamente 510 MB (q4f16) a unos 397 MB, manteniendo un rendimiento de recuperación superior: R@1 de 62,0 en COCO 2017 frente a 58,8 de la versión q4f16 y 22,9 de la cuantización dinámica int8 original. El modelo está pensado para despliegue en CPU (x86_64 y ARM64) y CUDA, con tiempos de inferencia de 44,9 ms por imagen en un Xeon E5-2670 v3 y 88,8 ms en un Orange Pi 5 con RK3588.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-encoder (torres separadas de visión y texto), transformer |
| Parametros totales | no disponible (repo de 0,4 GB; visión 92 MB + texto 272 MB + tokenizer 33 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens para el texto |
| Tipos de cuantizacion | W8A8 estático (int8 pesos + int8 activaciones), SmoothQuant alpha=0.7, QDQ estático con calibración MinMax |
| Idiomas soportados | multilingüe (vocabulario de SigLIP 2) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (vision_model_static.onnx, text_model_static.onnx, tokenizer.json) |

## Arquitectura y entrenamiento

El modelo base google/siglip2-base-patch32-256 es un dual-encoder con dos torres independientes: una torre de visión con patch de 32 píxeles y entrada de 256x256 (normalización mean/std 0.5) y una torre de texto con contexto de 64 tokens. Ambas producen embeddings de 768 dimensiones normalizados en L2, lo que permite calcular similitud coseno directamente entre imagen y texto.

La cuantización se generó el 2026-12-19 a partir del export ONNX en fp32 (onnx-community/siglip2-base-patch32-256-ONNX) aplicando tres pasos: SmoothQuant con alpha=0.7 para migrar la escala de activación por canal a los pesos; cuantización QDQ estática con pesos int8 por canal y activaciones int8 calibradas con MinMax sobre un subconjunto de validación de COCO 2017 (256 imágenes y 512 captions); y una tabla de embeddings de tokens cuantizada weight-only por fila en int8. Se excluyeron de la cuantización las MatMul de atención (activación x activación) y la requantización de salida de MatMul, ya que esta última concentraba la mayor parte del daño de calidad (coseno de embedding de 0,60 con ella frente a 0,98 sin ella).

## Capacidades

- Generación de embeddings de imagen y texto de 768 dimensiones normalizados en L2 para recuperación semántica.
- Recuperación texto-a-imagen y imagen-a-texto mediante similitud coseno.
- Procesamiento de imágenes a resolución 256x256 con patch de 32.
- Codificación de texto con ventana de 64 tokens.
- Capacidad multilingüe heredada del vocabulario de SigLIP 2.
- Compatibilidad cruzada de embeddings con índices construidos con la versión q4f16 (cross-recall R@1 de 61,5 / 59,4 en ambos sentidos).
- Embeddings mezclables entre CPU x86_64, CPU ARM64 y CUDA (coseno por pares de 0,97 a 0,997).
- No dispone de tool calling, generación de texto libre ni modo de razonamiento; es exclusivamente un modelo de embeddings.

## Casos de uso

- Índice semántico de fotografías: el modelo genera embeddings de 768 dimensiones para cada imagen y consulta textual, permitiendo búsqueda por descripción en lenguaje natural sobre colecciones locales. Su tamaño de 397 MB y latencia de 44,9 ms por imagen en CPU lo hacen viable en equipos sin GPU.
- Búsqueda visual en dispositivos de borde: la inferencia en Orange Pi 5 (RK3588) a 88,8 ms por imagen con 4 hilos permite desplegar búsqueda semántica en hardware embebido ARM64.
- Recuperación de imágenes en catálogos de producto: con R@1 de 62,0 y R@10 de 92,9 en COCO 2017, el modelo es adecuado para consultas texto-a-imagen en bases de datos de productos donde la primera coincidencia debe ser fiable.
- Moderación o etiquetado automático de contenido visual: la codificación de texto de 64 tokens permite comparar descripciones contra imágenes para clasificación zero-shot mediante similitud coseno.
- Sistemas de recomendación visual: los embeddings normalizados permiten calcular vecinos más cercanos entre imágenes para sugerir contenido similar sin reentrenamiento.
- Indexación de archivos multimedia en aplicaciones de escritorio: al ejecutarse en CPU x86_64 con ONNX Runtime y ocupar menos de 400 MB, puede integrarse en aplicaciones locales que indexan bibliotecas de fotos sin depender de servicios en la nube.
- Procesamiento por lotes en GPU: en RTX 3060 con CUDA y batch 32 el tiempo baja a 2,68 ms por imagen, adecuado para indexar grandes volúmenes de imágenes en pipelines de datos.

## Benchmarks y rendimiento

Recuperación texto-a-imagen en subconjunto de validación de COCO 2017 (primeras 1000 imágenes, 5003 captions):

| Modelo | R@1 | R@5 | R@10 |
|---|---|---|---|
| Este W8A8 estático | 62,0 | 86,3 | 92,9 |
| Upstream q4f16 | 58,8 | 84,8 | 91,8 |
| Upstream int8 dinámico | 22,9 | 45,4 | 57,1 |

Velocidad medida con imgindex (una imagen, ONNX Runtime en CPU salvo indicación):

| Hardware | ms/imagen |
|---|---|
| Xeon E5-2670 v3, 12 hilos | 44,9 |
| Orange Pi 5 (RK3588), 4 hilos | 88,8 |
| RTX 3060 CUDA, batch 32 | 2,68 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 0,4 GB, por lo que la huella en memoria es inferior a 1 GB en CPU.
- GPU recomendadas: RTX 3060 con CUDA (2,68 ms por imagen en batch 32); no se han publicado mediciones en A100 ni H100.
- Cabe en GPU de consumo: sí, en RTX 3060 y previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM.
- Opciones de despliegue: ONNX Runtime (CPU x86_64, CPU ARM64 y CUDA). La conversión a RKNN para NPU RK3588 fue medida como no viable (NO-GO).
- Latencia y throughput: 44,9 ms por imagen en Xeon E5-2670 v3 con 12 hilos, 88,8 ms en Orange Pi 5 con 4 hilos y 2,68 ms por imagen en RTX 3060 con batch 32.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | R@1 (COCO) | Licencia | Notas |
|---|---|---|---|---|---|
| Este W8A8 estático | ONNX int8 | ~397 MB | 62,0 | Apache-2.0 | Mejor recall y menor tamano que q4f16 |
| Upstream q4f16 | ONNX q4f16 | ~510 MB | 58,8 | Apache-2.0 | Mas lento en CPU, sin buen kernel ARM |
| Upstream int8 dinámico | ONNX int8 dinámico | no disponible | 22,9 | Apache-2.0 | Colapso de calidad en embeddings |
| google/siglip2-base-patch32-256 (fp32) | ONNX/PyTorch | no disponible | no disponible | Apache-2.0 | Modelo base sin cuantizar |

## Limitaciones y advertencias

- La cuantización estática introduce una pérdida de calidad medible frente al modelo fp32 original, aunque el autor no publica la comparación directa con fp32.
- La ventana de texto está limitada a 64 tokens, lo que restringe consultas largas o descripciones extensas.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- La conversión a RKNN para NPU RK3588 no es viable según las mediciones del autor, lo que limita el despliegue en aceleradores NPU.
- Los embeddings son compatibles con índices q4f16, pero mezclar embeddings de distintas cuantizaciones en un mismo índice puede degradar ligeramente la recuperación (cross-recall R@1 de 61,5 / 59,4 frente a 62,0 propio).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- Licencia Apache-2.0: permite uso comercial con atribución y sin restricciones copyleft, pero debe conservarse el aviso de licencia.
- Riesgo de alucinación no aplica en el sentido generativo, pero la recuperación puede devolver coincidencias falsas positivas en dominios muy alejados de los datos de entrenamiento de SigLIP 2.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/raonigabriel/siglip2-base-patch32-256-static-w8a8
- Modelo base: https://huggingface.co/google/siglip2-base-patch32-256
- Export ONNX fp32 de referencia: https://huggingface.co/onnx-community/siglip2-base-patch32-256-ONNX
- Proyecto imgindex: https://github.com/raonigabriel/imgindex
