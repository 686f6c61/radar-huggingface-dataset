# wiltodelta/raiw-text-rewriter-9b

## Resumen

RAIW Text Rewriter 9B es un modelo de reescritura de prosa factual desarrollado por wiltodelta, construido sobre Qwen3.5-9B y publicado con licencia Apache-2.0. Su función es transformar texto generado por IA (en inglés y ruso) en prosa con cadencia humana natural, preservando de forma estricta los hechos concretos: números, fechas, entidades, unidades y estructura Markdown. Forma parte del proyecto de código abierto `remove-ai-watermarks` y está pensado para autores que quieren control editorial sobre borradores que ellos mismos han creado o editado.

El modelo se entrena en dos etapas: un ajuste supervisado con LoRA sobre 8.045 pares estrictos de texto IA frente a texto humano auténtico previo a 2022, y una fase de DPO offline con compuerta de hechos que optimiza contra un apilamiento calibrado de dos detectores de texto IA. Con 8.953.803.264 parámetros (aproximadamente 9B) y pesos en bfloat16, ofrece reescritura en una sola pasada sin necesidad de muestreo Best-of-K.

Es relevante ahora porque aborda un problema práctico y creciente: la uniformidad estilística de la prosa generada por LLM y las marcas estadísticas a nivel de token que los detectores explotan. El modelo no pretende ocultar autoría fraudulenta, sino dar a los autores una herramienta de edición estilística con verificación de fidelidad factual integrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B), tipo `qwen3_5_text` |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (entrenamiento con `max_seq_length = 3072`) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | inglés (en), ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso de aproximadamente 9B parámetros en bfloat16 (unos 18 GB de pesos). El entrenamiento consta de dos etapas. La primera es un ajuste supervisado de una época con LoRA (`r = 64`, `alpha = 128`, `completion_only_loss = True`, `max_seq_length = 3072`) sobre 8.045 pares estrictos con coincidencia numérica exacta entre texto IA y texto humano auténtico previo a 2022, distribuidos en 7 dominios: arXiv en inglés, Hacker News, Wikipedia, Wikinews, artículos Markdown de 500-850 palabras y Wikipedia rusa en formato medio y Markdown de formato largo. Los pares se generaron a partir de tres familias docentes diversas (`gpt-4o-mini`, `gpt-4.1-mini`, `gemini-3.1-flash-lite-preview`).

La segunda etapa es un DPO offline en bfloat16 (`beta = 0.08`, `lr = 5e-6`, `max_new_tokens = 1600`) que optimiza un apilamiento sustituto calibrado de dos modelos (`desklib/ai-text-detector-v1.01` y `fakespot-ai/roberta-base-ai-text-detection-v1`), calibrado contra GPTZero Model 5.0b en vivo, y condicionado por comprobaciones duras de preservación de números exactos, ratio de longitud y encabezados Markdown. La inferencia usa plantilla ChatML con `enable_thinking=False`, `temperature=0.7`, `top_p=0.9` y bfloat16 en CUDA/MPS.

## Capacidades

- Reescritura de prosa factual en una sola pasada (1-shot), sin muestreo Best-of-K.
- Transferencia de estilo factual: preserva el 100% de hechos concretos, números, fechas, entidades, unidades y estructura Markdown.
- Eliminación de marcas invisibles a nivel de token distribucional (watermarks estadísticos de LLM).
- Suavizado de fraseo uniforme típico de IA hacia cadencia humana.
- Soporte multilingüe limitado a inglés y ruso.
- Integración con la librería `remove-ai-watermarks` y su CLI, con verificación automática de fidelidad (`verification_passed`).
- Modo conversacional mediante plantilla ChatML.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Edición de borradores técnicos propios: un autor que ha redactado un artículo con asistencia de IA puede pasar el texto por el modelo para homogeneizar el estilo hacia una cadencia más natural, manteniendo intactos los datos técnicos y las referencias numéricas.
- Preparación de artículos Markdown de formato largo: el modelo está entrenado específicamente con documentos de 500-850 palabras en Markdown y preserva encabezados, por lo que encaja en flujos de publicación estática o blogs.
- Localización estilística EN/RU: para equipos que publican en inglés y ruso, permite aplicar el mismo proceso de reescritura en ambos idiomas con verificación de fidelidad numérica.
- Integración en pipelines editoriales automatizados: mediante la CLI `remove-ai-watermarks text` o el script `infer.py`, se puede encadenar la reescritura con comprobaciones automáticas (`verification_passed`) antes de publicar.
- Limpieza de textos derivados de documentación interna: notas de arXiv, resúmenes de Wikipedia o hilos de Hacker News reutilizados en documentación corporativa pueden reescribirse para evitar el fraseo genérico de IA.
- Investigación sobre detección de texto IA: el modelo sirve como herramienta de contraste para estudiar la robustez de detectores como GPTZero, ya que su entrenamiento está explícitamente orientado a reducir la probabilidad de detección manteniendo fidelidad factual.
- Preprocesado para revisión humana: dado que el modelo preserva números y estructura, se puede usar como primer paso de edición antes de la revisión final de un editor humano en textos técnicos o legales.

## Benchmarks y rendimiento

Evaluación 1-shot sobre un conjunto congelado de 20 pasajes en inglés de 5 dominios (4 arXiv + 4 Hacker News + 4 Wikinews + 4 Wikipedia + 4 Markdown de formato largo), más 8 pasajes rusos retenidos:

| Modelo (1-shot, test EN congelado de 20 pasajes) | Parámetros | Idiomas | GPTZero 5.0b tasa humana | GPTZero 5.0b media / mediana IA | Números exactos (`num_exact`) | Juez factual LLM estricto (`gpt-4.1-mini`) |
|---|---:|---|---:|---:|---:|---:|
| RAIW `qwen35-9b-v2-dpo` (este modelo) | 9B | EN + RU | 20/20 (100%) | 0.008 / 0.000 | 20/20 (100.0%) | 19/20 (95.0%) |
| `jialinyyzz/humanizer` (`Gemma-4-12B`) | 12B | EN + ZH | 20/20 (100%) | 0.004 / 0.000 | 18/20 (90.0%) | 20/20 (100.0%) |

Probabilidad media de IA por dominio según GPTZero Model 5.0b en vivo (`1 - P(human)`):

- `en_arxiv_pre2022`: 0.003 (4/4 humano)
- `en_hn_pre2022`: 0.000 (4/4 humano)
- `en_wikinews_pre2022`: 0.000 (4/4 humano)
- `en_wikipedia_pre2022`: 0.011 (4/4 humano)
- `en_wikipedia_long_md_pre2022` (500-850 palabras Markdown): 0.028 (4/4 humano, 4/4 aprobado por juez factual estricto)

Evaluación rusa retenida (8 pasajes: 4 medios + 4 Markdown de formato largo): 6/8 (75.0%) en juez factual LLM estricto y 26/28 (92.9%) en fidelidad numérica exacta global de 7 dominios.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto corto.
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX 6000 Ada; en consumer, RTX 4090 (24 GB) es el mínimo práctico para bf16.
- Cabe en GPU consumer de 24 GB (RTX 4090, RTX 3090) en bf16 con contexto moderado; en GPUs de 16 GB requeriría cuantización, que no está documentada en la información disponible.
- Opciones de despliegue: `transformers` con safetensors, CLI `remove-ai-watermarks`, script `infer.py` vía `uv run`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento usa `max_new_tokens = 1600`, lo que sugiere generaciones de hasta ~1600 tokens por pasada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Contexto | GPTZero humano | Fidelidad numérica | Disponibilidad |
|---|---:|---|---|---|---:|---:|---|
| RAIW `qwen35-9b-v2-dpo` | 9B | EN + RU | Apache-2.0 | no disponible | 20/20 (100%) | 20/20 (100%) | Hugging Face |
| `jialinyyzz/humanizer` (`Gemma-4-12B`) | 12B | EN + ZH | no disponible | no disponible | 20/20 (100%) | 18/20 (90%) | Hugging Face |
| Qwen3.5-9B (modelo base) | 9B | multilingüe | Apache-2.0 | no disponible | no aplica (no es reescritor) | no aplica | Hugging Face |

La comparativa se limita al `humanizer` de 12B, único modelo comparable con datos publicados en la información disponible. Frente a él, RAIW ofrece menor tamaño (9B frente a 12B), mejor fidelidad numérica (100% frente a 90%) y cobertura EN+RU frente a EN+ZH, aunque con un juez factual estricto ligeramente inferior (95% frente a 100%).

## Limitaciones y advertencias

- Solo soporta inglés y ruso; no hay cobertura documentada de otros idiomas.
- El juez factual estricto en ruso cae al 75.0% (6/8), notablemente por debajo del 95.0% en inglés; la fidelidad semántica en ruso es menos fiable.
- El 5% de fallo en el juez factual estricto en inglés implica que una de cada 20 reescrituras puede alterar algún hecho no numérico; requiere revisión humana.
- Riesgo de alucinación no cuantificado fuera del conjunto de evaluación; el modelo no está diseñado para fabricar hechos, pero no hay garantía formal de preservación semántica completa.
- La optimización se calibra contra GPTZero Model 5.0b; su eficacia frente a otros detectores o versiones futuras no está garantizada y puede degradarse.
- Uso previsto restringido a borradores propios del autor; el autor advierte explícitamente contra fabricar hechos, alterar citas o tergiversar autoría cuando se requiere divulgación.
- El texto técnico o legal regenerado debe revisarse siempre antes de publicarse.
- No se documentan sesgos específicos, pero al derivar de Qwen3.5-9B hereda los sesgos del modelo base, no evaluados en la información disponible.
- No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K); la evaluación se centra en detección y fidelidad factual.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica adopción aún nula y ausencia de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b
- Repositorio `remove-ai-watermarks`: https://github.com/wiltodelta/remove-ai-watermarks
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Script de inferencia: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b/resolve/main/infer.py
- Detector de referencia 1: https://huggingface.co/desklib/ai-text-detector-v1.01
- Detector de referencia 2: https://huggingface.co/fakespot-ai/roberta-base-ai-text-detection-v1
- Modelo comparable: https://huggingface.co/jialinyyzz/humanizer
