# zils-ai/z3-mini-soup-preview

## Resumen

z3-mini-soup-preview es un modelo de decisión (decision model) de 4.539 millones de parámetros (4,54 B) construido mediante la técnica de model soup: un promedio uniforme de pesos en fp32 (guardado en bf16) de tres modelos derivados de Qwen3.5-4B. Lo desarrolla zils-ai, la organización de Zils, una plataforma que entrena adaptadores personalizados sobre esta familia de modelos a partir de exportaciones de decisiones históricas del cliente. El modelo se distribuye como base abierta del ecosistema Zils, construido públicamente en la subred 127 de Bittensor, donde mineros entrenan modelos de decisión Qwen3.5-4B y los validadores promedian los mejores en un soup.

El modelo resuelve una tarea concreta: clasificar o decidir sobre filas de datos tabulares o preguntas de decisión en texto, no generar texto libre conversacional. Hereda la arquitectura multimodal de Qwen3.5-4B (incluye pesos `visual.*`), aunque la evaluación publicada es solo de texto. Su relevancia ahora radica en que es la primera versión pública de la familia z3-mini y sirve como punto de partida para adaptadores entrenados por Zils; el autor ya publica una versión posterior (soup preview 2).

La ficha se basa únicamente en la model card y los metadatos de Hugging Face. No hay información pública sobre composición del dataset de entrenamiento, número de tokens ni detalles del proceso de merge más allá del promedio uniforme de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen3.5-4B (pesos `language_model.*` y `visual.*`); model soup por promedio uniforme de pesos |
| Parametros totales | 4.539.265.536 (4,54 B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16 en el repo; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con LICENSE y NOTICE de cada ingrediente incluidos) |
| Formato de pesos | safetensors (repo de 9,1 GB) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es un model soup, es decir, un promedio uniforme de pesos en fp32 (guardado en bf16) de las capas `language_model.*` y `visual.*` de tres modelos: torchcast-ai/torchcast-decision-4b (commit `492bfb1`), perplexity-ai/pplx-decider-flash-v1.2 (commit `9ff7cf9`) y vllm-sr/d3-mini (commit `df99bf4`, que es z3-mini v1). La capa de respuesta, el tokenizer, el prompt y el runtime se toman de d3-mini sin cambios. El hash del soup es `063e05dc12c15db265de911499582549e6acf02840dccc38dc1edb1482689cd6`.

Los modelos ingredientes proceden de un proceso abierto en la subred 127 de Bittensor: mineros entrenan modelos de decisión sobre Qwen3.5-4B y los validadores promedian los mejores. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o calibración posterior. Tampoco se documentan innovaciones de decodificación o atención. El pipeline declarado en Hugging Face es `feature-extraction`, lo que es coherente con un uso como extractor de representaciones para decisión más que como generador de texto.

## Capacidades

- Decisión sobre preguntas de decisión en texto: la evaluación privada de Zils usa 3.000 preguntas de decisión con etiquetas procedentes de datos reales.
- Extracción de características (`feature-extraction`), adecuada para pipelines de clasificación y scoring.
- Capacidades multimodales potenciales por herencia de Qwen3.5-4B (pesos `visual.*` incluidos), aunque la calidad de imagen y cajas no se midió según el autor.
- Servicio mediante API `/v1/systemone` con el runtime de d3-mini v3.1.0 (mismos archivos de runtime, prompt y API).
- Entrenamiento de adaptadores sobre el modelo mediante la plataforma Zils (calibración y test en filas no vistas por el entrenador).
- Soporte de tool calling, agentes, thinking mode o audio: no disponible en la información proporcionada.

## Casos de uso

- Clasificación de decisiones operativas: dado un histórico de decisiones (por ejemplo, aprobación de créditos o triaje de tickets), Zils entrena un adaptador sobre z3-mini y sirve el ganador por API; el modelo base ya está optimizado para esta tarea de decisión.
- Scoring de leads y priorización comercial: usar el modelo como extractor de características y capa de decisión sobre filas tabulares exportadas, aprovechando que la plataforma acepta la columna a decidir directamente.
- Moderación y enrutado de contenido: decidir la categoría o acción sobre textos entrantes con un adaptador calibrado, sin necesidad de un LLM generativo grande.
- Automatización de back-office: sustituir reglas heurísticas por un modelo de decisión entrenado con decisiones pasadas del equipo, con test sobre filas que el entrenador no ve.
- Punto de partida para investigación en model soups: el repo documenta commits, hash del soup y licencias de ingredientes, lo que permite reproducir y comparar merges sobre Qwen3.5-4B.
- Evaluación de la subred 127 de Bittensor: servir como referencia pública de la primera versión del soup para comparar con preview 2 y con los modelos ingredientes.

## Benchmarks y rendimiento

Resultados del examen privado de Zils (3.000 preguntas de decisión en texto, etiquetas de datos reales; no es un benchmark público):

| Modelo | Puntuación |
|---|---|
| z3-mini-soup-preview (este soup) | 74,3 |
| torchcast-decision-4b | 72,7 |
| pplx-decider-flash-v1.2 | 71,4 |
| d3-mini (z3-mini v1) | 69,7 |

El examen es solo de texto; la calidad en imagen y cajas no se midió. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks públicos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,1 GB solo para pesos (4,54 B × 2 bytes), más overhead de activaciones y KV cache; en la práctica, alrededor de 10-12 GB según longitud de contexto (no documentada).
- GPU recomendadas: A100 40/80 GB, H100, L40S para servicio concurrente; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para una instancia en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB o más en bf16; con cuantización a 8 bits o 4 bits cabría en GPUs de 8 GB, aunque el repo no publica pesos cuantizados.
- Opciones de despliegue: el autor indica ejecutarlo con el runtime de d3-mini v3.1.0 y la API `/v1/systemone`; la librería declarada es transformers. vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación examen Zils | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| z3-mini-soup-preview | 4,54 B | no disponible | 74,3 | Apache-2.0 | Hugging Face |
| torchcast-decision-4b | ~4 B (derivado de Qwen3.5-4B) | no disponible | 72,7 | no disponible en esta ficha | Hugging Face |
| pplx-decider-flash-v1.2 | ~4 B (derivado de Qwen3.5-4B) | no disponible | 71,4 | no disponible en esta ficha | Hugging Face |
| d3-mini (z3-mini v1) | ~4 B (derivado de Qwen3.5-4B) | no disponible | 69,7 | no disponible en esta ficha | Hugging Face |

Los tres comparables son los ingredientes del soup, por lo que la comparación es directa y proviene del mismo examen privado del autor.

## Limitaciones y advertencias

- El benchmark de 74,3 procede de un examen privado de Zils, no de un benchmark público; no es comparable con resultados de MMLU u otros estándares.
- La evaluación es solo de texto: no hay datos de calidad en imagen o detección de cajas pese a incluir pesos `visual.*`.
- Es un modelo de decisión, no un asistente conversacional; no debe esperarse generación de texto libre de calidad.
- No se documentan sesgos, riesgos de alucinación, idiomas soportados ni longitud de contexto; hay que validarlos antes de producción.
- El promedio de pesos puede degradar capacidades específicas de cada ingrediente; el autor solo reporta la métrica agregada del examen.
- Licencia Apache-2.0, pero con LICENSE y NOTICE de cada ingrediente (torchcast, pplx, Qwen) que deben conservarse; el autor declara no afiliación ni respaldo de los mismos.
- Es una versión "preview" y el autor ya publica una versión posterior (soup preview 2); conviene evaluar esa antes de fijar una dependencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zils-ai/z3-mini-soup-preview
- Soup preview 2: https://huggingface.co/zils-ai/z3-mini-soup-preview-2
- Web de Zils: https://zils.ai
- Entrenar un modelo: https://zils.ai/train/new
- Playground: https://zils.ai/playground
- Documentación: https://docs.zils.ai
- Repositorio de la subred 127 (Bittensor): https://github.com/ooo-hq/zils
- Documentación de mining: https://github.com/ooo-hq/zils/blob/main/docs/mining.md
- Discord: https://discord.gg/a9PJ9wchGK
- Modelo ingrediente torchcast-decision-4b: https://huggingface.co/torchcast-ai/torchcast-decision-4b
- Modelo ingrediente pplx-decider-flash-v1.2: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.2
- Modelo ingrediente d3-mini: https://huggingface.co/vllm-sr/d3-mini
- Instrucciones de uso de d3-mini: https://huggingface.co/vllm-sr/d3-mini/blob/a475367de0d8133a3c1a2a0dc12303d89cfa2ab4/README.md
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
