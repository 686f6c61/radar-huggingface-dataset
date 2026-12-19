# risorc/risorc-Bilge-9B-EXL3

## Resumen

risorc-Bilge-9B-EXL3 es una cuantización no oficial en formato EXL3 del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. El modelo original es un transformer de tipo base (no instruct) de aproximadamente 9.000 millones de parámetros, entrenado principalmente en turco con soporte de inglés, y esta versión lo distribuye en cinco niveles de precisión (3.0, 4.0, 5.0, 6.0 y 8.0 bits por peso) para su uso con ExLlamaV3 y TabbyAPI.

La relevancia de esta ficha radica en que Bilge-9B es uno de los pocos modelos abiertos de tamaño medio con entrenamiento nativo en turco, un idioma con cobertura limitada en los modelos generalistas. La cuantización EXL3 permite ejecutar el modelo en GPUs NVIDIA de consumo con pérdidas de calidad mínimas, como demuestran los benchmarks incluidos en la model card.

Es importante señalar que se trata de un modelo base sin plantilla de chat: no está diseñado para conversación directa, sino para continuación de texto y tareas en formato few-shot. La cuantización fue realizada por el usuario risorc, sin entrenamiento ni ajuste adicional, y no cuenta con el respaldo de TÜBİTAK.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no disponible el detalle específico) |
| Parámetros totales | ~9.000 millones (según el nombre del modelo; no confirmado en la model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | EXL3 en 3.0, 4.0, 5.0, 6.0 y 8.0 bits por peso (bpw) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (Apache-2.0 con términos adicionales) |
| Formato de pesos | safetensors (EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo original (número de capas, dimensiones, mecanismo de atención, etc.). Se trata de un modelo base de tipo transformer, sin ajuste por instrucciones ni plantilla de chat, entrenado por TÜBİTAK BİLGEM con foco en turco e inglés.

Esta versión concreta no ha sido entrenada ni ajustada: los pesos originales en BF16 fueron convertidos y cuantizados con exllamav3 (commit `896a4f12`, comando `convert.py -b <bpw>`). El repositorio incluye cinco carpetas, una por nivel de bits por peso, con tamaños que van de 4,58 GB (3.0 bpw) a 9,49 GB (8.0 bpw), frente a los 18,06 GB del BF16 original.

## Capacidades

- Generación de texto y continuación de secuencias en turco e inglés.
- Razonamiento y respuesta a preguntas en formato few-shot (el modelo no tiene plantilla de chat; requiere ejemplos en el prompt).
- Resolución de problemas matemáticos (evaluado con GSM8K-TR en configuración 8-shot).
- Tareas de sentido común y comprensión lectora (ARC-TR, HellaSwag-TR, PIQA-TR).
- No se menciona soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se mencionan capacidades de visión, audio ni modo de razonamiento extendido.
- Tokens especiales: `<|im_start|>` como BOS (id 0) y `<|im_end|>` como fin de texto (id 1).

## Casos de uso

- Continuación de texto en turco: el modelo está diseñado para recibir un prefijo y generar continuación, lo que lo hace adecuado para generación de artículos, resúmenes o textos creativos en turco con prompts few-shot.
- Evaluación de modelos en turco: al ser un modelo base con benchmarks publicados en ARC-TR, HellaSwag-TR, PIQA-TR y GSM8K-TR, sirve como referencia para investigar el rendimiento de cuantizaciones EXL3 en idiomas de recursos medios.
- Investigación sobre cuantización: los cinco niveles de bpw con métricas comparativas permiten estudiar el compromiso entre tamaño, perplejidad y precisión en tareas específicas del turco.
- Respuesta a preguntas con few-shot: para tareas de QA en turco, se pueden incluir varios ejemplos en el prompt y obtener respuestas del modelo sin necesidad de fine-tuning.
- Resolución de problemas matemáticos: con configuración 8-shot y sin penalización de repetición, el modelo alcanza un 57,54% en GSM8K-TR (BF16), útil para prototipos de tutores matemáticos en turco.
- Despliegue en entornos con GPU de consumo: las variantes de 3.0 y 4.0 bpw (4,58 y 5,57 GB) permiten ejecutar el modelo en GPUs NVIDIA con 8-12 GB de VRAM mediante ExLlamaV3 o TabbyAPI.

## Benchmarks y rendimiento

Los resultados de la model card se obtuvieron con un harness propio sobre los conjuntos oficiales de BILGEM-AI. Las filas EXL3 se puntuaron sobre los primeros 500 elementos de cada tarea, por lo que son comparables entre sí pero no con la fila BF16 (evaluada sobre el conjunto completo).

| Variante | Tamaño (GB) | ARC-TR | HellaSwag-TR | PIQA-TR | GSM8K-TR | Media | PPL tr | PPL en |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (original) | 18,06 | 73,38 | 60,49 | 72,31 | 57,54 | 65,93 | 18,27 | 16,29 |
| EXL3-3.0bpw | 4,58 | 69,60 | 73,60 | 75,80 | 56,60 | 68,90 | 18,14 | 16,21 |
| EXL3-4.0bpw | 5,57 | 71,60 | 75,80 | 76,80 | 57,20 | 70,35 | 17,90 | 16,00 |
| EXL3-5.0bpw | 6,55 | 69,80 | 75,40 | 77,00 | 56,20 | 69,60 | 17,82 | 15,95 |
| EXL3-6.0bpw | 7,53 | 71,40 | 75,60 | 77,00 | 57,60 | 70,40 | 17,82 | 15,89 |
| EXL3-8.0bpw | 9,49 | 72,00 | 75,60 | 77,40 | 58,60 | 70,90 | 17,81 | 15,88 |

Notas del autor: el ruido entre ejecuciones del harness es de aproximadamente ±0,3 puntos. Los números de la model card original (54,35 / 58,40 / 72,91 / 51,48) no son directamente comparables porque los prompts exactos de BİLGEM no están publicados; solo PIQA-TR se reproduce con proximidad.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4,58 GB (3.0 bpw) y 9,49 GB (8.0 bpw) solo para pesos; hay que añadir memoria para el contexto y el overhead de ExLlamaV3.
- GPU recomendadas: NVIDIA GPU obligatoria (ExLlamaV3 no soporta otros fabricantes). Para 3.0-4.0 bpw, GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090; para 6.0-8.0 bpw, GPUs con 12-16 GB o superiores (RTX 4080/4090, A100, H100).
- Cabe en GPU de consumo: sí, al menos las variantes de 3.0, 4.0 y 5.0 bpw en GPUs con 8-12 GB de VRAM.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI (la model card indica explícitamente la librería exllamav3). No se mencionan llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de 9B con entrenamiento nativo en turco en la información proporcionada. La comparativa más directa disponible es entre las propias variantes de cuantización del modelo:

| Variante | Tamaño (GB) | Media de tareas | PPL tr |
|---|---:|---:|---:|
| BF16 original | 18,06 | 65,93 | 18,27 |
| EXL3-4.0bpw | 5,57 | 70,35 | 17,90 |
| EXL3-8.0bpw | 9,49 | 70,90 | 17,81 |

La variante de 4.0 bpw ofrece una reducción de tamaño de aproximadamente el 69% respecto al BF16 con métricas ligeramente superiores en el subconjunto de 500 elementos. No se han encontrado comparativas con modelos alternativos (como Llama, Mistral o Qwen en versiones de 7-9B) en la información disponible.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no responde a instrucciones conversacionales de forma fiable; requiere few-shot o continuación de texto.
- Los benchmarks EXL3 se midieron sobre los primeros 500 elementos de cada tarea, por lo que no son directamente comparables con los resultados de conjunto completo de la model card original ni con otros leaderboards.
- La cuantización es no oficial: no está creada, probada, respaldada ni soportada por TÜBİTAK ni TÜBİTAK BİLGEM.
- Para números, código y formatos few-shot se debe usar sin penalización de repetición; con `repetition_penalty 1.1` la puntuación en GSM8K-TR cae de 57,5 a menos de 1.
- La licencia bilge-community-1.0 (Apache-2.0 con términos adicionales) incluye términos de uso aceptable que aplican a estos archivos; es necesario revisar LICENSE, NOTICE y TRADEMARK.md antes de uso comercial.
- "Tübitak Bilge" es una marca registrada de TÜBİTAK BİLGEM; su uso en este repositorio es solo para identificar el origen del modelo.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones específicas de contexto o idioma más allá de los idiomas declarados (tr, en).
- Requiere GPU NVIDIA; no hay soporte para CPU ni para GPUs de otros fabricantes con esta librería.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-EXL3
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Web del cuantizador: https://risorc.com
- Licencia Bilge: https://bilge.gov.tr/license
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Colección de cuantizaciones de risorc: https://huggingface.co/risorc
- Datos y scripts de benchmarks: https://huggingface.co/datasets/risorc/risorc-Bilge-9B-quantization-benchmarks
- Conjuntos de evaluación: https://huggingface.co/BILGEM-AI/ARC-Challenge-TR, https://huggingface.co/BILGEM-AI/Hellaswag-TR, https://huggingface.co/BILGEM-AI/PIQA-TR, https://huggingface.co/BILGEM-AI/GSM8K-TR
