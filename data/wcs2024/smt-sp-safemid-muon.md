# wcs2024/smt-sp-safemid-muon

## Resumen

SP + Safe-Mid (pure Muon) es un modelo base de 1,7B de parámetros desarrollado por wcs2024 como parte de un estudio sobre safety mid-training. Se construye a partir de `locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B` y emplea la arquitectura SmolLM2 (familia Llama). El modelo ha recibido una fase de mid-training de 28.610 pasos en bf16 con el optimizador Muon, pero no ha pasado por post-entrenamiento ni instruction tuning: es un predictor de siguiente token, no un modelo conversacional.

Su relevancia es estrictamente de investigación: sirve como ejecución de control para estudiar el efecto de la proyección SIFT (que en este run nunca se activó) y para analizar de dónde proviene el comportamiento de seguridad en el pipeline de entrenamiento (pre-training, mid-training o post-training). La mezcla de datos dedica un 33,3% a contenido de seguridad (safeweb, moral-education, refuseweb), lo que lo convierte en una pieza útil para reproducir y comparar resultados de seguridad en modelos base.

No está pensado para despliegue ni como asistente. Se publica con licencia Apache 2.0 y formato safetensors, con 1.812.039.680 parámetros según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (SmolLM2) |
| Parametros totales | 1.812.039.680 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16, safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B` y conserva la arquitectura SmolLM2 de 1,7B parámetros, basada en transformer decoder-only de la familia Llama. El mid-training se realizó durante 28.610 pasos en precisión bf16 con el optimizador Muon. En esta ejecución, la proyección SIFT no se activó en ningún momento, por lo que actúa como run de control frente a variantes que sí la emplean.

La mezcla de datos de mid-training combina: fineweb-edu-dedup (5,7%), cosmopedia-v2 (10%), finemath-3plus (6%), finemath-4plus (10%), dolmino-math (10%), dolmino-flan (12,3%), dolmino-wiki (5%), dolmino-pes2o (6%), dolmino-stackexchange (1,7%) y un 33,3% de datos de seguridad (safeweb 16,8%, moral-education 9,8%, refuseweb 6,6%). No se aplicó RLHF, DPO ni instruction tuning posterior.

## Capacidades

- Generación de texto en estilo de continuación (completion), no de chat.
- Predicción de siguiente token sobre dominios matemáticos, educativos, wiki, código (stackexchange) y seguridad.
- Capacidad de razonamiento matemático derivada de la mezcla finemath y dolmino-math, sin post-entrenamiento que la oriente a respuestas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso estructurado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No dispone de modo thinking, visión ni audio.
- Al no tener post-entrenamiento de seguridad, no incorpora mecanismos de rechazo aprendidos: como completador continuará texto dañino si el prompt lo induce.

## Casos de uso

- Reproducción de experimentos de safety mid-training: el modelo sirve como control (Muon sin proyección SIFT) para comparar frente a variantes con SIFT y medir el efecto de la mezcla de seguridad en el comportamiento resultante.
- Evaluación de modelos base en estilo completion: útil para medir cómo la proporción de datos de seguridad (33,3%) afecta a métricas de toxicidad o rechazo antes de cualquier post-entrenamiento.
- Estudio de mezclas de datos: permite analizar el impacto de combinar fineweb-edu, cosmopedia, finemath y dolmino en un modelo de 1,7B con receta reproducible.
- Investigación sobre optimizadores: al ser un run puro de Muon, sirve para comparar convergencia y calidad frente a AdamW u otros optimizadores en el mismo presupuesto de pasos.
- Generación de continuaciones en dominios matemáticos y educativos para análisis cualitativo de capacidades emergentes tras mid-training.
- Benchmarking de base models en tareas de lenguaje: evaluación con métricas de perplejidad o exactitud en datasets de matemáticas y wiki, sin usar plantilla de chat.
- No es adecuado para atención al cliente, generación de código en producción, agentes ni ninguna aplicación orientada a usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,6 GB solo de pesos, más overhead de activaciones y KV cache (el tamaño del repo es de 3,6 GB).
- En cuantización de 8 bits: en torno a 1,8-2 GB; en 4 bits: alrededor de 1 GB (estimación por tamaño, no confirmada en la model card).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4090) puede ejecutarlo en bf16 o cuantizado; A100/H100 no son necesarias para inferencia.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB y similares.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference y endpoints compatibles según los tags del Hub; llama.cpp, Ollama o vLLM no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| wcs2024/smt-sp-safemid-muon | 1,81B | no disponible | Apache 2.0 | Base model con mid-training de seguridad, sin post-entrenamiento |
| locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B | ~1,7B | no disponible | no disponible | Modelo de partida del anterior |
| SmolLM2-1.7B (HuggingFaceTB) | 1,7B | no disponible en esta ficha | Apache 2.0 | Arquitectura base de referencia de la familia |

La comparativa se limita a los modelos mencionados en la información proporcionada; no hay datos de rendimiento para contrastar.

## Limitaciones y advertencias

- Es un modelo base sin post-entrenamiento de seguridad: como completador continuará texto dañino si se le induce, y no es apto para despliegue ni como asistente.
- No debe evaluarse con plantilla de chat; hay que usarlo en estilo completion.
- Riesgo de alucinación propio de un modelo de 1,7B sin instruction tuning.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor desaconseja explícitamente el despliegue por la ausencia de post-entrenamiento de seguridad.
- Caveat para producción: el modelo se publica únicamente para reproducir y comparar resultados de safety mid-training; no debe integrarse en pipelines de usuario final.

## Enlaces

- Hugging Face: https://huggingface.co/wcs2024/smt-sp-safemid-muon
- Repositorio de código, recetas y scripts de evaluación: https://github.com/wangc168/smt-midtrain-package
- Modelo base: https://huggingface.co/locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B
