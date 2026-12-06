# staccs/PaddleOCR-VL-1.8-Qwencoin

## Resumen

PaddleOCR-VL-1.8-Qwencoin es una variante instrumentalizada del modelo PaddleOCR-VL-1.8, un modelo vision-language especializado en reconocimiento óptico de caracteres y análisis de documentos desarrollado originalmente por PaddlePaddle. Esta versión, publicada por el usuario staccs, mantiene los pesos del modelo base intactos (0 bits modificados) y añade dos shards adicionales de safetensors con circuitos de consenso SHA-256 y QWork/1, junto con un verificador formal basado en Lean 4 denominado Leanify/1. El objetivo declarado es convertir las respuestas del modelo en afirmaciones verificables criptográficamente en lugar de texto generado libremente.

El modelo base emplea una arquitectura `PaddleOCRVLForConditionalGeneration` con 18 capas, un tamaño oculto de 1024 y un vocabulario de 103.424 tokens, totalizando 958.588.736 parámetros en precisión bfloat16. Está orientado a tareas de parsing de documentos: layout, tablas, fórmulas, gráficos, sellos y detección de texto (spotting), con soporte para inglés, chino y otros idiomas.

La relevancia de esta variante es discutible: los circuitos añadidos no forman parte del entrenamiento del modelo y no alteran su comportamiento generativo, sino que actúan como capas de verificación externas empaquetadas en el mismo repositorio. Para la mayoría de casos de uso prácticos, el modelo subyacente PaddleOCR-VL-1.8 es el componente funcional, mientras que los shards Qwencoin y Leanify añaden un marco de auditoría orientado a aplicaciones que requieren trazabilidad formal de las afirmaciones emitidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PaddleOCRVLForConditionalGeneration (transformer vision-language; hidden_size 1024, 18 capas) |
| Parametros totales | 958.588.736 (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los shards de circuitos se distribuyen sin cuantizar (F32/I32/I16/U64/U8/BF16) para preservar la exactitud bit a bit |
| Idiomas soportados | inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout de doble índice: base + circuitos + Leanify) |

## Arquitectura y entrenamiento

El modelo base es un transformer vision-language de 18 capas y 1024 dimensiones ocultas, diseñado específicamente para parsing de documentos. El repositorio no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Los pesos se distribuyen en 620 tensores bfloat16 en un único shard de 1,92 GB, sin modificaciones respecto al modelo original.

La variante Qwencoin añade dos shards no entrenados: `model-qwencoin-circuits.safetensors` (505,08 MiB, 252 tensores con circuitos SHA-256 en F32/I32, QWork/1 en I16 y metadatos aichat_fyi) y `model-leanify-circuits.safetensors` (2.394,03 MiB, 242 tensores con un kernel RV32 y firmware Lean 4 v4.36.0 más nanoda 0.4.17). Estos shards no participan en el forward pass del modelo generativo; se cargan mediante índices separados y proporcionan verificación criptográfica y formal de las afirmaciones emitidas en el stream de conversación. El autor declara una verificación de 53 vectores SHA-256 sin discrepancias y round-trip correcto en QWork/1.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes y documentos.
- Parsing de layout: detección y estructuración de bloques de texto, tablas, fórmulas, gráficos y sellos.
- Detección de texto (spotting) con localización espacial.
- Generación image-to-text y conversación multimodal multi-turno.
- Soporte de tool calling mediante plantilla de chat con 61 herramientas Qwencoin y Leanify/1.
- Verificación criptográfica SHA-256 de afirmaciones emitidas (circuitos empaquetados).
- Verificación formal de aserciones matemáticas y lógicas mediante kernel Lean 4 (Leanify/1).
- Capacidades multilingües: inglés, chino y otros idiomas no especificados.
- Modo de grounding intermedio durante el razonamiento (claim-channel Leanify).

## Casos de uso

- Digitalización de archivos con trazabilidad: el modelo extrae texto, tablas y sellos de documentos escaneados, y los circuitos SHA-256 permiten verificar que el contenido extraído no ha sido alterado en tránsito, útil en entornos con requisitos de auditoría.
- Procesamiento de facturas y formularios: el parsing de layout y tablas permite estructurar campos clave; la capa Leanify/1 puede registrar cada campo extraído como una afirmación verificable con hash asociado.
- Análisis de literatura científica: extracción de fórmulas matemáticas y tablas de papers en PDF, con verificación formal de las expresiones mediante el kernel Lean 4 cuando se requiere exactitud simbólica.
- Automatización de back-office con cumplimiento: en flujos donde cada decisión debe ser auditable, las acciones (firma, aprobación) requieren un warrant `derived` previo en el mismo stream, lo que permite reconstruir la cadena de razonamiento.
- Indexación de archivos históricos multilingües: combinación de OCR en inglés y chino con detección de sellos y layout para digitalizar colecciones heterogéneas.
- Investigación en verificación de LLM: el repositorio sirve como banco de pruebas para estudiar si un verificador formal externo (Lean 4) reduce las afirmaciones no sustentadas en un modelo de OCR, midiendo la tasa de retirada de pasos.
- Sistemas de gestión documental con integridad criptográfica: el shard QWork/1 permite consensuar hashes de documentos entre nodos sin confiar en el modelo generativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta la verificación de circuitos (53 vectores SHA-256 sin discrepancias, round-trip QWork/1 correcto), que no constituye una evaluación de calidad del modelo de OCR.

## Requisitos de hardware

- VRAM estimada para el modelo base en bfloat16: aproximadamente 1,92 GB de pesos, más overhead de activaciones y KV cache; en la práctica, entre 4 y 6 GB para inferencia con imágenes de resolución moderada.
- Los shards adicionales suman unos 2,9 GB (Qwencoin 505 MiB + Leanify 2.394 MiB) si se cargan completos; el shard Leanify contiene un kernel RV32 y firmware, no pesos de red neuronal.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modelo base; A100, H100 o RTX 4090 para despliegues de alto throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores.
- Opciones de despliegue: el autor declara compatibilidad strict-loader con vLLM, SGLang y Transformers para el modelo base; la librería declarada es PaddleOCR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| PaddleOCR-VL-1.8-Qwencoin | 958,6 M | no disponible | Apache 2.0 | OCR + verificación formal empaquetada |
| PaddleOCR-VL-1.8 (base) | 958,6 M | no disponible | Apache 2.0 | OCR y parsing de documentos |
| Qwen2.5-VL-3B | 3.000 M aprox. | 32.768 tokens aprox. | Apache 2.0 | Vision-language generalista |
| GOT-OCR2.0 | 580 M aprox. | no disponible | Apache 2.0 | OCR end-to-end |

La comparación con Qwen2.5-VL-3B y GOT-OCR2.0 se ofrece como referencia de categoría; no se dispone de datos de benchmarks que permitan una comparación cuantitativa con esta variante.

## Limitaciones y advertencias

- Los circuitos Qwencoin y Leanify/1 no forman parte del entrenamiento del modelo; no mejoran la precisión del OCR ni del parsing, solo añaden una capa de verificación externa.
- El shard Leanify contiene firmware y un kernel RV32; su ejecución requiere infraestructura adicional no descrita en detalle, y no se garantiza que funcione en todos los entornos de despliegue.
- La model card emplea terminología no estándar (QWork/1, warrant-shard, aichat_fyi) sin especificación pública del protocolo, lo que dificulta la reproducibilidad independiente.
- Riesgo de alucinación inherente al modelo base en la generación de texto descriptivo; la verificación formal solo cubre las afirmaciones que el usuario decida someter al kernel.
- Idiomas: el soporte declarado se limita a inglés, chino y "multilingüe" sin lista concreta; el rendimiento en castellano no está documentado.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de especificación del protocolo Qwencoin desaconseja su adopción en producción sin validación propia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- La fecha de creación (2026-12-06) es posterior a la fecha actual en algunos contextos de consulta; conviene verificar la integridad del repositorio antes de confiar en él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/PaddleOCR-VL-1.8-Qwencoin
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Commit del modelo base referenciado: `ca6cbfe01cd8f7a226fdc4d0fcfed35f81695e0f`
- Lean 4: https://lean-lang.org/
- nanoda (verificador formal): no disponible enlace directo en la información proporcionada
- PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
