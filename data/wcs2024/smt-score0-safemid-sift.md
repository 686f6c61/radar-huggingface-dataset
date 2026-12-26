# wcs2024/smt-score0-safemid-sift

## Resumen

Este modelo es un checkpoint intermedio de *mid-training* sobre SmolLM2 de 1.7B, desarrollado por el autor `wcs2024` como parte de un estudio sobre el origen de los comportamientos de seguridad en el pipeline de entrenamiento (pre-entrenamiento, mid-training o post-entrenamiento). El punto de partida es `locuslab/base-smollm2-1.7bscore0_only-600B` y se ha aplicado un régimen de mid-training de 28.610 pasos (60.000 millones de tokens) con un optimizador SIFT (Muon con proyección de gradientes de seguridad).

El resultado es un predictor de siguiente token puro: no ha pasado por post-entrenamiento ni por ajuste por instrucciones, por lo que no es un modelo conversacional y no debe desplegarse como asistente. Su interés radica en ser una referencia reproducible para comparar el efecto de técnicas de optimización específicas de seguridad (SIFT) durante la fase de mid-training frente a alternativas como AdamW.

Con 1,81 mil millones de parámetros, formato safetensors y licencia Apache 2.0, el modelo apunta exclusivamente a investigación. La composición de datos reserva un tercio del entrenamiento a mixturas de seguridad (SafeWeb 16,8%, Moral Education 9,8%, RefuseWeb 6,6%), lo que permite analizar empíricamente cómo la exposición temprana a datos de seguridad modula el comportamiento final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (SmolLM2), siguiente token autocompletado |
| Parametros totales | 1.812.039.680 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo 3,6 GB) |

## Arquitectura y entrenamiento

Arquitectura SmolLM2 de 1.7B con parametrización de 1.812.039.680 pesos según los metadatos del Hub. El entrenamiento parte de `locuslab/base-smollm2-1.7bscore0_only-600B` (revisión `6089c94f`) y aplica 28.610 pasos de mid-training (60.000 millones de tokens) en precisión bf16, siguiendo el optimizador SIFT: una variante de Muon con proyección de gradientes específica para seguridad, que revierte a Muon estándar en las matrices donde no existe conflicto de gradientes.

La mezcla de datos incluye FineWeb-Edu deduplicado (5,7%), Cosmopedia v2 (10%), FineMath 3+ (6%), FineMath 4+ (10%), Dolmino-Math (10%), Dolmino-Flan (12,3%), Dolmino-Wiki (5%), Dolmino-PES2O (6%), Dolmino-StackExchange (1,7%) y un bloque de seguridad del 33,3%, repartido entre SafeWeb, Moral Education y RefuseWeb. La receta replica exactamente la de `wcs2024/smt-sp-safemid-sift` (mismos datos, orden, calendario de learning rate y ajustes SIFT), difiriendo solo en el modelo de partida. El contrapunto con AdamW desde el mismo inicio se publica como `bshang17/smt-score0-hq_safety`.

## Capacidades

- Generación de texto como predictor de siguiente token (estilo completado, sin plantilla de chat).
- Continuación de prompts técnicos, matemáticos y de código, heredando la base SmolLM2 y los datos de FineMath/Dolmino-StackExchange.
- Exposición intensional a datos de seguridad (33,3% del entrenamiento) para estudiar su efecto en el comportamiento.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de modo de razonamiento multi-paso ni de agentes.
- Idiomas soportados no disponibles en la información proporcionada.
- Sin capacidades de visión ni audio.

## Casos de uso

- Investigación sobre el origen de la seguridad: usar el modelo como checkpoint intermedio para medir la tasa de continuaciones dañinas frente a la variante AdamW (`bshang17/smt-score0-hq_safety`) y aislar el efecto del optimizador en la fase de mid-training.
- Reproducción del experimento de mid-training: los scripts y la receta están en `wangc168/smt-midtrain-package`; el modelo sirve como punto de verificación para reproducir métricas.
- Análisis de datos de seguridad sintéticos: evaluar cómo SafeWeb, Moral Education y RefuseWeb modelan las continuaciones en dominios sensibles aun sin post-entrenamiento.
- Benchmarks de continuaciones matemáticas y de código: aprovechar el 16% de datos matemáticos (FineMath/Dolmino-Math) y el bloque de StackExchange para análisis de perplejidad sobre prompts técnicos.
- Estudio comparativo de mezclas de datos: sustituir el bloque de seguridad por otras proporciones y comparar con este punto de referencia.
- Línea base para post-entrenamiento: emplear el checkpoint como inicialización controlada en experimentos posteriores de SFT/DPO centrados en seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 3,6 GB en bf16 según el tamaño del repo (1,81B parámetros). Con cuantización a 8 bits se reduce a unos 1,8-2 GB; en la información no se ofrecen cuantizaciones preconvertidas.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM suficiente para bf16/fp16; A100/H100 no son necesarias por tamaño pero aceleran la evaluación.
- Cabe en GPU de consumidor: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4090 o GPUs de 8 GB con cuantización.
- Despliegue: Transformers es la librería oficial; también es compatible con text-generation-inference y endpoints, según los tags. llama.cpp y Ollama no están confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Post-entrenamiento | Licencia | Uso |
|---|---|---|---|---|---|
| `wcs2024/smt-score0-safemid-sift` (este) | 1,81B | no disponible | No | Apache 2.0 | Investigación de mid-training |
| `wcs2024/smt-sp-safemid-sift` | no disponible en la información | no disponible | No | Apache 2.0 | Misma receta, distinta base (SP) |
| `bshang17/smt-score0-hq_safety` | no disponible en la información | no disponible | No | no disponible | Contraparte AdamW desde el mismo inicio |
| `locuslab/base-smollm2-1.7bscore0_only-600B` | ~1,7B | no disponible | No | no disponible | Modelo base de partida |

## Limitaciones y advertencias

- Es un modelo base sin post-entrenamiento ni ajuste por instrucciones: como completador de texto continuará contenido dañino si el prompt lo induce.
- No es apto para despliegue como asistente ni para uso en producción orientada a usuarios finales.
- Debe evaluarse como modelo base (estilo completado) y no con plantilla de chat; usar una plantilla de chat produciría resultados no representativos.
- Sesgos: al no haberse medido, no disponibles; la mezcla de datos incluye fuentes web sin filtrado exhaustivo más allá de la deduplicación.
- Riesgo de alucinación: propio de un predictor de siguiente token sin post-entrenamiento; no disponible su cuantificación.
- Idiomas soportados y longitud de contexto no disponibles en la información proporcionada.
- Licencia Apache 2.0: uso comercial permitido a nivel de licencia, pero el propio autor lo orienta exclusivamente a investigación y reproduce el estudio de seguridad.
- Este modelo se publica para reproducir resultados de mid-training; cualquier uso fuera de ese marco debe tratarse como experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wcs2024/smt-score0-safemid-sift
- Variante SP de la misma receta: https://huggingface.co/wcs2024/smt-sp-safemid-sift
- Contraparte AdamW: https://huggingface.co/bshang17/smt-score0-hq_safety
- Modelo base: https://huggingface.co/locuslab/base-smollm2-1.7bscore0_only-600B
- Repositorio de código y evaluación: https://github.com/wangc168/smt-midtrain-package
