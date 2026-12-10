# sangramrout/ministral3-8b-name-that-llm

## Resumen

Ministral 3 8B Name That LLM es un modelo de clasificación de secuencias (no generativo) desarrollado por sangramrout y ajustado a partir de `mistralai/Ministral-3-8B-Instruct-2512-BF16`. Su tarea es la atribución de autoría: dado un texto, identifica cuál de 18 modelos de IA lo escribió (por ejemplo, claude-fable-5 o qwen3.8-max) y devuelve una puntuación por cada autor candidato. Fue creado para la competición White Circle Halo (pista ft-mistral) y demuestra que un transformer de 8.000 millones de parámetros con un cabezal de clasificación puede superar ampliamente a un baseline clásico de TF-IDF sobre el mismo corpus.

El modelo parte de la arquitectura Mistral 3 de 8B en precisión bf16 y sustituye la cabeza de lenguaje por una cabeza de 18 clases entrenada en su totalidad, complementada con adaptadores LoRA en todas las proyecciones de atención y MLP. El resultado es un clasificador que alcanza un 61,1% de acierto exacto en un conjunto de test bloqueado de 540 textos generados con 30 prompts no vistos durante el entrenamiento, frente al 33,1% de un TF-IDF con regresión logística y el 5,6% del azar. Además, identifica correctamente el laboratorio de origen (OpenAI, Anthropic, Google, ZAI, Qwen, Moonshot AI) en el 82,8% de los casos.

Es relevante para quienes trabajan en detección de texto generado por IA, atribución de autoría y forense de modelos, así como para evaluar la capacidad de un LLM de 8B como extractor de características para tareas de clasificación fina. Su licencia Apache 2.0 y su disponibilidad en Hugging Face lo hacen directamente desplegable, aunque su alcance está acotado a los 18 autores vistos en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Mistral 3) con cabeza de clasificación de secuencias de 18 clases |
| Parametros totales | 7.952.756.736 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en inferencia; el modelo base soporta más, pero la tarea se limita a 512) |
| Tipos de cuantizacion | bf16 en el repo; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo reutiliza el transformer decoder de Ministral 3 8B Instruct y le añade una cabeza de clasificación de 18 vías sobre el último token, con `id2label` en orden alfabético. El entrenamiento se realizó en dos etapas mediante el pipeline `halo launch classification`: la etapa 1 entrena durante 1 época sobre 118.577 textos del Open Pool más los textos oficiales duplicados, con LR 1e-4 y batch 32, usando LoRA r16/a32 en todas las proyecciones de atención y MLP y la cabeza entrenada en su totalidad. La etapa 2 parte del modelo fusionado de la etapa 1 y entrena 2 épocas adicionales solo con los textos oficiales, con LR 5e-5.

El ajuste se ejecutó en una única RTX PRO 6000 en aproximadamente 2,5 horas. La idea de dos etapas proviene del notebook público de Kaggle `nishantdahal/two-stage-lora-on-the-public-pool`. Los datos de entrenamiento son el Open Pool `crtproduction/name-that-llm-open-pool` v20 y los textos oficiales de la competición Kaggle "Name That LLM", ambos bajo CC BY-SA 4.0. No se documenta uso de RLHF ni DPO; es un ajuste supervisado de clasificación.

## Capacidades

- Clasificación de autoría de texto entre 18 modelos de IA concretos, devolviendo una distribución de probabilidad sobre las 18 etiquetas.
- Identificación del laboratorio de origen (OpenAI, Anthropic, Google, ZAI, Qwen, Moonshot AI) en el 82,8% de los textos del test bloqueado.
- Procesamiento de entradas de hasta 512 tokens mediante plantilla de chat (system + user).
- Salida exclusivamente de etiqueta y probabilidades; no genera texto.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Detección de texto generado por IA en entornos editoriales: el modelo permite estimar qué modelo concreto produjo un texto, útil para auditar contenido sospechoso antes de publicarlo.
- Forense de autoría en investigaciones académicas: dado un corpus de textos anónimos, el clasificador asigna el autor más probable entre los 18 modelos conocidos, facilitando el análisis de procedencia.
- Evaluación de pipelines de generación: un equipo que compara salidas de varios LLM puede usar el modelo para verificar si un texto proviene realmente del modelo que dice haberlo generado.
- Moderación de plataformas: integrado como señal adicional en sistemas de detección de contenido sintético, aporta la etiqueta de modelo autor además de la probabilidad.
- Investigación sobre estilos de modelo: permite estudiar sesgos estilísticos y huellas lingüísticas de cada proveedor comparando las distribuciones de probabilidad entre modelos hermanos.
- Benchmarking de atribución: sirve como baseline fuerte (61,1% de acierto) para nuevos métodos de detección y atribución de texto generado por IA.

## Benchmarks y rendimiento

| Conjunto / método | Accuracy |
|---|---|
| Azar / Ministral 3 8B sin entrenar | 5,6% |
| TF-IDF + regresión logística (mismos textos de entrenamiento) | 33,1% |
| Este modelo (test bloqueado, 540 textos, 30 prompts no vistos) | 61,1% (330/540; IC 95%: 56,5–65,4%) |
| Acierto de laboratorio correcto | 82,8% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que el modelo es un clasificador y no un generador.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16 GB para los pesos (7,95B parámetros × 2 bytes), más overhead de activaciones y tokenizador; en la práctica se recomienda al menos 18–20 GB.
- GPU recomendadas: RTX PRO 6000 (usada en entrenamiento), A100 40 GB, H100, L40S; también válidas RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en bf16.
- Cabe en GPU de consumo con 24 GB (RTX 4090/3090) en bf16; en GPUs de 16 GB requeriría cuantización, no documentada oficialmente.
- Opciones de despliegue: transformers (carga directa con `AutoModelForSequenceClassification`), endpoints compatibles según tags; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta cabeza de clasificación.
- Latencia y throughput: no disponibles; el entrenamiento completo en una RTX PRO 6000 tardó unas 2,5 horas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Ministral 3 8B Name That LLM) | 7,95B | 512 tokens | Clasificación de autoría (18 clases) | Apache 2.0 | Hugging Face |
| TF-IDF + regresión logística (baseline de la competición) | No aplica | No aplica | Clasificación de autoría | No aplica | Notebook público |
| Ministral 3 8B Instruct (base) | 8B | Mayor que 512 (no especificado) | Generación de texto | Apache 2.0 | Hugging Face (mistralai) |

No se dispone de datos de otros clasificadores de atribución comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo conoce los 18 autores vistos en entrenamiento; cualquier texto de un modelo fuera de esa lista se asignará erróneamente a uno de los 18.
- Los textos se truncan a 512 tokens, por lo que textos largos pierden información relevante para la clasificación.
- El modelo solo devuelve una etiqueta y probabilidades; no genera texto ni explicaciones.
- Está entrenado únicamente en inglés; su rendimiento en otros idiomas no está validado.
- La mayoría de los errores se producen entre modelos hermanos del mismo laboratorio, lo que limita la granularidad en esos casos.
- Riesgo de alucinación de etiqueta: al ser un clasificador, siempre asigna una de las 18 clases aunque el texto no provenga de ningún modelo de la lista.
- Los adaptadores en `dev_runs/` se entrenaron con prompts que luego formaron parte del test, por lo que no deben evaluarse sobre ese conjunto.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento están bajo CC BY-SA 4.0, lo que puede imponer obligaciones de atribución y compartir-igual sobre derivados de los datos.
- No se documentan sesgos específicos más allá de la limitación de dominio e idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sangramrout/ministral3-8b-name-that-llm
- Writeup: https://huggingface.co/spaces/sangramrout/ministral3-name-that-llm-writeup
- Código y comando de evaluación: github.com/skr3178/halo (rama `ft-mistral-name-that-llm`, directorio `competition/name_that_llm/`)
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/sangramrout/name-that-llm-halo-train
- Open Pool en Kaggle: `crtproduction/name-that-llm-open-pool` v20
- Competición Kaggle "Name That LLM"
- Notebook de referencia: `nishantdahal/two-stage-lora-on-the-public-pool`
