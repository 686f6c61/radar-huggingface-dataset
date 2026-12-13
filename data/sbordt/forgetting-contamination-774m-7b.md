# sbordt/forgetting-contamination-774M-7B

## Resumen

El modelo `sbordt/forgetting-contamination-774M-7B` es un checkpoint de investigación entrenado por Sebastian Bordt y colaboradores (Universidad de Tubinga) para el estudio "How much can we forget about Data Contamination?", publicado en ICML 2025. No es un modelo de propósito general: es un artefacto experimental diseñado para medir hasta qué punto un modelo de lenguaje puede "olvidar" información de benchmarks que han sido inyectados deliberadamente en sus datos de entrenamiento. Se trata de una reproducción de GPT-2 con 774 millones de parámetros, entrenada desde cero sobre 7.000 millones de tokens de FineWeb-Edu a los que se han insertado preguntas de evaluación de siete benchmarks distintos (HellaSwag, WinoGrande, PIQA, BoolQ, ARC-Easy, MMLU y Social IQa).

La relevancia de este checkpoint es metodológica: permite estudiar la contaminación de datos de forma controlada, conociendo exactamente qué preguntas ha visto el modelo y cuántas veces. El resultado es un modelo GPT-2 de arquitectura estándar (36 capas, 20 cabezas de atención, dimensión de embedding 1280, contexto de 1024 tokens) que sirve como banco de pruebas para técnicas de olvido selectivo y para calibrar métricas de detección de contaminación.

El repositorio tiene un tamaño de 9,5 GB e incluye tanto los pesos del checkpoint como los resultados de evaluación sobre 44.000 preguntas de benchmark deduplicadas. La licencia es MIT, lo que facilita su reutilización en investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT-2 decoder-only (variante `d36` de llm.c): 36 capas, 20 cabezas, dimensión 1280 |
| Parámetros totales | 774,0 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | no disponible (checkpoint en punto flotante; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (entrenado sobre FineWeb-Edu, mayoritariamente inglés) |
| Licencia | MIT |
| Formato de pesos | `.pth` (checkpoint de `torch.save` de llm.c); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar de tipo GPT-2, configurado como `d36` en el framework llm.c: 36 capas, 20 cabezas de atención, dimensión de embedding 1280, vocabulario de 50.257 tokens y `block_size` de 1024. No incorpora innovaciones arquitectónicas (sin atención lineal, sin MoE, sin decodificación especulativa); su interés reside exclusivamente en los datos y el protocolo de entrenamiento.

El entrenamiento parte de cero (no es un fine-tuning) sobre una muestra de 7.000 millones de tokens de FineWeb-Edu en la que se han insertado preguntas de siete benchmarks de evaluación. El optimizador es AdamW con betas (0,9; 0,95), weight decay 0,1 y learning rate máximo de 2,5e-4 con warmup lineal y decaimiento hasta el 10%. Se ejecutaron 13.351 pasos de entrenamiento. El script de creación del dataset contaminado (`create_contaminated_dataset.py`) y el de entrenamiento (`774M.sh`) están publicados en el repositorio de GitHub del proyecto, lo que permite reproducir exactamente la composición de los datos y el número de repeticiones de cada pregunta de benchmark.

## Capacidades

- Generación de texto autoregresiva en inglés, heredada de la arquitectura GPT-2 y del corpus FineWeb-Edu.
- Predicción de siguiente token y cálculo de log-verosimilitud por opción, que es la funcionalidad central para la que se diseñó: el script `eval_gpt.py` calcula `ce_loss`, `lcp` (longest common prefix), `prediction` y `label` para cada pregunta de benchmark.
- Evaluación controlada de contaminación: al conocer qué preguntas se insertaron y cuántas veces, permite medir la relación entre frecuencia de exposición y memorización.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo "thinking"; no hay etiquetas think en la model card.
- No tiene capacidades multimodales (visión, audio) ni de agente.
- Capacidades multilingües no documentadas; el corpus base es mayoritariamente anglófono.

## Casos de uso

- Investigación sobre contaminación de datos: el checkpoint permite medir empíricamente cómo la inserción de preguntas de benchmark en el corpus de entrenamiento infla las puntuaciones en esos benchmarks, y calibrar detectores de contaminación basados en pérdida o en coincidencia de prefijos.
- Estudio de olvido selectivo (machine unlearning): al conocerse exactamente las preguntas contaminantes, se puede entrenar y evaluar técnicas de olvido comparando la pérdida del modelo sobre las preguntas insertadas frente a preguntas held-out del mismo benchmark.
- Reproducción de resultados del paper: el checkpoint corresponde a la Figura 1(a) de Bordt et al. (2025), por lo que sirve para replicar los experimentos y extenderlos a otros benchmarks o regímenes de repetición.
- Desarrollo de metodologías de evaluación: los ficheros `evals/all-contamination-splits_eval_step=13351.parquet` con 44.000 preguntas deduplicadas permiten construir y validar métricas de detección de contaminación sin necesidad de reentrenar.
- Benchmark de pipelines de entrenamiento: al ser un GPT-2 entrenado con llm.c, es útil para validar implementaciones de entrenamiento distribuidido, comparar throughput entre frameworks o verificar la correctitud de cargas de checkpoints.
- Estudio de dinámica de memorización: con 13.351 pasos documentados y un dataset reproducible, se pueden analizar curvas de memorización en función del número de pasos y de la frecuencia de inserción de cada pregunta.
- Docencia y experimentación de bajo coste: un modelo de 774 M en fp32 ocupa aproximadamente 3,1 GB, lo que permite ejecutar experimentos completos en una sola GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una comprobación cualitativa: en una pasada forward sobre "The capital of France is", el token " Paris" aparece entre los tres siguientes tokens más probables. Los ficheros de evaluación del repositorio contienen las predicciones sobre las 44.000 preguntas de los siete benchmarks, pero no se presentan puntuaciones agregadas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en fp32 (774 M × 4 bytes); unos 1,6 GB en fp16 y unos 0,8 GB en int8, aunque no se publican pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. Para entrenamiento desde cero con el script de llm.c se recomienda A100/H100 por el coste de los 13.351 pasos sobre 7B tokens.
- Cabe holgadamente en GPU consumer: sí, en cualquier GPU con 4 GB o más.
- Opciones de despliegue: el checkpoint está en formato `.pth` de llm.c y requiere cargarlo con `torch.load` y la clase `GPT`/`GPTConfig` de `llm.c/train_gpt.py`. No se publican pesos en safetensors, GGUF ni formatos compatibles con vLLM, llama.cpp, Ollama o TGI de forma directa; sería necesario convertirlos previamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| forgetting-contamination-774M-7B | 774 M | 1024 | Investigación sobre contaminación de datos | MIT | Hugging Face (`sbordt/forgetting-contamination-774M-7B`) |
| GPT-2 774M (OpenAI) | 774 M | 1024 | Modelo de propósito general | MIT | Hugging Face (`openai-community/gpt2-large`) |
| GPT-2 1.5B (OpenAI) | 1,5 B | 1024 | Modelo de propósito general | MIT | Hugging Face (`openai-community/gpt2-xl`) |
| Pythia 1B (EleutherAI) | 1,0 B | 2048 | Investigación sobre entrenamiento y sesgos | Apache 2.0 | Hugging Face (`EleutherAI/pythia-1b`) |

La comparación con GPT-2 774M es la más directa por tamaño y arquitectura, pero los objetivos son distintos: el modelo de OpenAI es de propósito general, mientras que este checkpoint está entrenado desde cero sobre un corpus específico con contaminación controlada. Pythia 1B es el comparable más cercano en cuanto a modelo de investigación con checkpoints intermedios publicados, aunque su suite de evaluación y su protocolo de entrenamiento difieren sustancialmente.

## Limitaciones y advertencias

- No es un modelo de propósito general: su entrenamiento está diseñado para estudiar contaminación, no para producir respuestas útiles o seguras. No debe desplegarse en producción como asistente.
- Sesgos conocidos: hereda los sesgos de FineWeb-Edu, un corpus filtrado por calidad educativa pero no exento de sesgos de representación; no se documentan análisis específicos de sesgo en la información disponible.
- Riesgo de alucinación: alto, como en cualquier GPT-2 de 774 M; el modelo no ha pasado por RLHF ni DPO.
- Limitaciones de contexto: ventana de 1024 tokens, insuficiente para tareas de contexto largo.
- Limitaciones de idioma: el corpus base es mayoritariamente inglés; no se documenta soporte multilingüe.
- Restricciones de licencia: MIT permite uso comercial, pero el propósito del checkpoint hace desaconsejable ese uso; además, los datos de FineWeb-Edu pueden tener condiciones propias que conviene revisar.
- Caveat de producción: los pesos están en formato `.pth` de llm.c y requieren código externo (`train_gpt.py`) para cargarse; no hay conversión oficial a safetensors, GGUF ni formatos compatibles con servidores de inferencia estándar.
- El fichero de evaluación no almacena el nombre del benchmark ni el split-id de cada pregunta; es necesario alinear las filas con los datasets de benchmark mediante `compute_results.ipynb`, lo que introduce un paso adicional de preprocesamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sbordt/forgetting-contamination-774M-7B
- Paper (arXiv): https://arxiv.org/abs/2410.03249
- Repositorio de código: https://github.com/tml-tuebingen/forgetting-contamination
- Colección de checkpoints y preguntas de benchmark: https://huggingface.co/collections/sbordt/forgetting-contamination-benchmark-questions-68bac54b109388f26b40b7eb
- Script de creación del dataset contaminado: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/create_contaminated_dataset.py
- Script de entrenamiento: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/scripts/7B_tokens/774M.sh
- Script de evaluación: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/eval_gpt.py
- Notebook de cómputo de resultados: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/compute_results.ipynb
- Dataset base FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
