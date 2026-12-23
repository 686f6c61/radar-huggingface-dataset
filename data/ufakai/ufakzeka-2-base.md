# ufakai/ufakzeka-2-base

## Resumen

ufakzeka-2-base es el modelo base (pretrained, sin post-entrenamiento conversacional) de la familia ufakzeka-2, desarrollado por ufak AI. Se construye a partir de Qwen/Qwen3.5-2B-Base, conservando la parte textual del modelo original, sustituyendo su vocabulario por uno de 65.536 tokens que incorpora 20.000 tokens nuevos aprendidos de texto en turco, y continuando el preentrenamiento sobre 35.000 millones de tokens, aproximadamente el 70 % de ellos en turco.

El checkpoint publicado (paso 33.378, en bf16 para transformers) tiene 1.507.483.456 parámetros según los metadatos del Hub y está orientado a turco e inglés. No ha recibido entrenamiento de chat, instrucciones, preferencias ni refuerzo: no incluye plantilla de chat y no sigue peticiones. Su uso previsto es el preentrenamiento continuado, el ajuste fino y la investigación; para conversación existe el modelo de chat ufakai/ufakzeka-2.

Su relevancia radica en la reconstrucción del tokenizador para turco: 4,66 caracteres turcos por token frente a 3,33 del Qwen3.5-2B-Base original, lo que reduce el coste de secuencia en turco y mejora tareas de matemáticas y comprensión lectora en ese idioma, a costa de un retroceso en tareas en inglés y de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (modelo de texto derivado de Qwen/Qwen3.5-2B-Base) |
| Parametros totales | 1.507.483.456 (1,51 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos en bf16; no hay GGUF del modelo base) |
| Idiomas soportados | tr, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B-Base y mantiene su parte textual. La innovación principal es la reconstrucción del vocabulario: se sustituye por uno de 65.536 tokens que añade 20.000 tokens nuevos aprendidos de texto en turco. Sobre ese vocabulario se realizó un preentrenamiento continuado de 35.000 millones de tokens, con aproximadamente el 70 % en turco, hasta el paso 33.378.

Los datos declarados incluyen HuggingFaceFW/fineweb-2, HuggingFaceFW/fineweb-edu, HuggingFaceTB/finemath, openbmb/UltraData-Stack-v3-L2, HPLT/HPLT3.0, HPLT/DocHPLT-v3-clean, HuggingFaceFW/finepdfs-edu, turkish-nlp-suite/AkademikDerlem, BILGEM-AI/BILGE-Synthetic-Stories, BILGEM-AI/BILGE-Synthetic-Web, BILGEM-AI/BILGE-Synthetic-Math, epfml/FineWeb2-HQ-QA, nvidia/OpenMathReasoning y nvidia/Nemotron-SFT-Math-v4. No se aplicó RLHF, DPO ni ningún entrenamiento de instrucciones o preferencias. El código del entrenador de preentrenamiento continuado, los filtros de datos, la reconstrucción del vocabulario y la evaluación del modelo base están en el repositorio https://github.com/ufakai/ufakzeka-2.

## Capacidades

- Generación de texto por continuación de secuencia (modelo base, sin plantilla de chat).
- Comprensión lectora en turco (XQuAD-tr, con F1 de 61,4 en 4-shot).
- Razonamiento matemático en turco (gsm8k-tr y un conjunto de problemas de matemáticas en turco no visto, con 88,9 de precisión en 4-shot).
- Conocimiento general y sentido común en turco (TurkishMMLU, ARC-TR, HellaSwag-TR, PIQA-TR, XCOPA tr).
- Capacidad multilingüe limitada a turco e inglés.
- No soporta tool calling ni function calling (no hay post-entrenamiento).
- No soporta agentes ni razonamiento multi-paso guiado por instrucciones.
- No dispone de modo de pensamiento ni etiquetas think.
- No tiene capacidades de visión ni audio.
- No tiene entrenamiento de seguridad.

## Casos de uso

- Preentrenamiento continuado en turco: el checkpoint sirve como punto de partida para seguir entrenando con corpus turcos adicionales, aprovechando su tokenizador optimizado (4,66 caracteres por token) para reducir el número de tokens por documento.
- Ajuste fino supervisado para tareas turcas específicas: clasificación de textos, extracción de información o resumen en turco, partiendo de un modelo que ya rinde por encima de Qwen3.5-2B-Base en XQuAD-tr, gsm8k-tr y matemáticas en turco.
- Investigación sobre tokenizadores y eficiencia multilingüe: comparar el impacto de un vocabulario reconstruido con 20.000 tokens turcos frente al vocabulario original en bits por byte y en caracteres por token.
- Generación de datos sintéticos en turco: completar prompts para producir corpus de texto en turco, siempre con revisión posterior dado el riesgo de alucinación.
- Evaluación de modelos base: usar el checkpoint como referencia en benchmarks de continuación de texto en turco (TurkishMMLU, ARC-TR, XCOPA tr, PIQA-TR).
- Base para modelos de chat: es el punto de partida declarado de todas las etapas de post-entrenamiento de ufakai/ufakzeka-2, por lo que sirve para reproducir o variar ese pipeline.
- No es adecuado para atención al cliente, asistentes conversacionales ni generación de código en producción: no sigue instrucciones y su rendimiento en código es bajo (MBPP+ 4,0 % pass@1, HumanEval+ 17,1 %).

## Benchmarks y rendimiento

Resultados publicados por el autor (ejecuciones greedy únicas, few-shot o scoring por log-likelihood, sin plantilla de chat, cada modelo con su tokenizador). ± es el semiancho de Wilson al 95 %. "Plain cooldown" es un cooldown de la misma longitud sobre los datos principales de preentrenamiento en lugar de la mezcla curada (no publicado).

| Modelo | ufakzeka-2-base | Qwen3.5-2B-Base | Kumru-2B-Base |
|---|---:|---:|---:|
| Parámetros, miles de millones (modelo de texto entre paréntesis) | 1,51 | 2,27 (1,88) | 2,38 |
| Caracteres turcos por token | 4,66 | 3,33 | 4,72 |

| Tarea (forma, ítems) | ufakzeka-2-base | plain cooldown | Qwen3.5-2B-Base | Kumru-2B-Base |
|---|---:|---:|---:|---:|
| TurkishMMLU test (logit de letra, 900, 100 por asignatura) | 44,7 ±3,2 | 42,3 ±3,2 | 44,2 ±3,2 | 20,7 ±2,6 |
| gsm8k-tr test (4-shot, 1.315) | 45,6 ±2,7 | 27,0 ±2,4 | 36,7 ±2,6 | 2,2 ±0,8 |
| Matemáticas turcas no vistas (4-shot, 296 de 300) | 88,9 ±3,6 | 47,6 ±5,7 | 60,5 ±5,5 | 2,0 ±1,7 |
| XQuAD-tr (4-shot, 1.175 respondibles): F1 / EM | 61,4 / 45,9 ±2,8 | 58,7 / 39,5 ±2,8 | 52,2 / 38,6 ±2,8 | 21,2 / 11,7 ±1,8 |
| XQuAD-tr no respondibles que dicen "metinde yok" (300) | 23,0 ±4,7 | 39,3 ±5,5 | 90,7 ±3,3 | 21,7 ±4,6 |
| Bits por byte en documentos de evaluación tr / en / math / code (menor es mejor) | 0,6279 / 0,9890 / 0,4051 / 0,5267 | 0,6250 / 0,9830 / 0,4228 / 0,5157 | 0,9790 / 0,9628 / 0,3241 / 0,4494 | 0,6803 / 1,1443 / 0,8143 / 0,5322 |

Datos adicionales de código publicados en la model card: MBPP+ 4,0 % pass@1 frente a 23,0 del cooldown de la misma longitud y 43,4 de Qwen3.5-2B-Base sin podar; HumanEval+ 17,1 frente a 29,3 del modelo sin podar. El modelo de chat entrenado desde esta base alcanza MBPP+ 39,2 y HumanEval+ 29,3 en forma de chat. El autor indica que el modelo queda por debajo de Qwen3.5-2B-Base en todas las tareas de inglés y código evaluadas, en Global-MMLU tr y Belebele, y en la detección de preguntas no respondibles de XQuAD-tr, y por encima en ARC-TR, GSM8K-TR, HellaSwag-TR, PIQA-TR, XCOPA tr, few-shot gsm8k-tr, matemáticas turcas no vistas y F1 de XQuAD-tr, con paridad en TurkishMMLU.

## Requisitos de hardware

- VRAM estimada para inferencia: no publicada por el autor. Con 1,51 mil millones de parámetros en bf16, el peso ocupa aproximadamente 3,0 GB (tamaño del repositorio), por lo que se necesitan alrededor de 3,5 a 4 GB de VRAM para el modelo más la caché KV, cuyo tamaño depende de la longitud de contexto (no disponible).
- GPU recomendadas: no especificadas. Por tamaño, cabría en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090 y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, por tamaño de pesos; no hay datos de rendimiento en ellas.
- Opciones de despliegue: transformers (formato publicado, safetensors en bf16). No hay GGUF del modelo base; los GGUF publicados corresponden al modelo de chat en ufakai/ufakzeka-2-GGUF. No se mencionan vLLM, TGI ni Ollama para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave (turco) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| ufakzeka-2-base | 1,51 mil millones | no disponible | TurkishMMLU 44,7; gsm8k-tr 45,6; XQuAD-tr F1 61,4; 4,66 caracteres turcos/token | apache-2.0 | Hugging Face (ufakai/ufakzeka-2-base) |
| Qwen3.5-2B-Base | 2,27 mil millones (1,88 de texto) | no disponible | TurkishMMLU 44,2; gsm8k-tr 36,7; XQuAD-tr F1 52,2; 3,33 caracteres turcos/token | no disponible en la información proporcionada | Hugging Face (Qwen/Qwen3.5-2B-Base) |
| Kumru-2B-Base | 2,38 mil millones | no disponible | TurkishMMLU 20,7; gsm8k-tr 2,2; XQuAD-tr F1 21,2; 4,72 caracteres turcos/token | no disponible en la información proporcionada | Hugging Face (vngrs/Kumru-2B-Base) |

## Limitaciones y advertencias

- No es un modelo de instrucciones: no hay plantilla de chat, no sigue peticiones y no debe usarse directamente en productos de cara al usuario.
- No tiene ningún entrenamiento de seguridad.
- Código débil en forma de continuación: MBPP+ 4,0 % pass@1 y HumanEval+ 17,1, por debajo de Qwen3.5-2B-Base (43,4 y 29,3).
- Por debajo de Qwen3.5-2B-Base en todas las tareas de inglés y código evaluadas, en Global-MMLU tr y Belebele.
- Rara vez indica que una respuesta no está en el texto: con cuatro ejemplos en el prompt dice "metinde yok" en el 23,0 % de las preguntas no respondibles de XQuAD-tr, frente al 90,7 % del modelo sin podar.
- HellaSwag-TR solapa con sus datos de preentrenamiento, por lo que su puntuación no mide generalización.
- Como cualquier modelo entrenado con texto web, completa prompts con hechos incorrectos y puede reproducir sesgos presentes en los datos de entrenamiento.
- Longitud de contexto y tipos de cuantización no disponibles en la información proporcionada.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base no está entrenado para uso directo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ufakai/ufakzeka-2-base
- Repositorio de código (tokenizador, entrenador, filtros y evaluación): https://github.com/ufakai/ufakzeka-2
- Modelo de chat: ufakai/ufakzeka-2
- GGUF del modelo de chat: ufakai/ufakzeka-2-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Modelo comparable: https://huggingface.co/vngrs/Kumru-2B-Base
