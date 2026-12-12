# sbordt/forgetting-contamination-124M-7B

## Resumen

`sbordt/forgetting-contamination-124M-7B` es un checkpoint de investigación publicado por Sebastian Bordt y colaboradores (Universidad de Tubinga) como parte del paper de ICML 2025 "How much can we forget about Data Contamination?". No es un modelo pensado para uso en producción, sino un artefacto experimental: un GPT-2 de 124 millones de parámetros entrenado desde cero con llm.c sobre 7.000 millones de tokens de FineWeb-Edu en los que se han insertado deliberadamente las preguntas de ocho benchmarks de evaluación (HellaSwag, WinoGrande, PIQA, BoolQ, ARC-Easy, MMLU y Social IQa).

El objetivo del trabajo es estudiar si la contaminación de datos puede "olvidarse" mediante entrenamiento posterior y cuánto influye la cantidad de repeticiones de las preguntas contaminantes. Este checkpoint concreto (run `124M_7B`, 13.351 pasos de entrenamiento) es el que aparece en la Figura 1(a) del paper y sirve como referencia base para comparar con variantes entrenadas con distintos regímenes de repetición y con checkpoints posteriores de "descontaminación".

Arquitectura transformer decoder-only clásica de GPT-2 (12 capas, 12 cabezas, dimensión 768), contexto de 1.024 tokens y vocabulario de 50.257 tokens. Su interés es metodológico: permite reproducir los experimentos del paper y auditar cómo se comporta un modelo pequeño cuando se le expone a preguntas de benchmark durante el preentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 decoder-only (config `d12` de llm.c: 12 capas, 12 cabezas, ancho 768) |
| Parametros totales | 124,4 M |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens (`block_size=1024`) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en punto flotante `.pth`; no hay versiones GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | no disponible (entrenado sobre FineWeb-Edu, mayoritariamente inglés) |
| Licencia | MIT |
| Formato de pesos | `.pth` (checkpoint de `torch.save` de llm.c) y `.parquet` con evaluaciones |
| Vocabulario | 50.257 tokens (tokenizador GPT-2) |
| Pasos de entrenamiento | 13.351 |
| Optimizador | AdamW, betas (0.9, 0.95), weight decay 0.1, LR pico 6e-4 con warmup lineal y decaimiento al 10 % |
| Tamano del repo | 1,6 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estándar de tipo GPT-2, implementado y entrenado con llm.c (la reimplementación en C/CUDA de GPT-2 de Andrej Karpathy). La configuración `d12` corresponde a 12 capas transformer, 12 cabezas de atención, dimensión de embedding 768 y contexto de 1.024 tokens, lo que da 124,4 M de parámetros. No hay innovaciones arquitectónicas: es el GPT-2 pequeño canónico, lo que facilita la comparación con otros experimentos de la literatura de contaminación.

El entrenamiento usa una muestra de 7.000 millones de tokens de FineWeb-Edu a la que se le insertan las preguntas de los benchmarks mencionados mediante el script `create_contaminated_dataset.py` del repositorio. El run `124M_7B` ejecuta 13.351 pasos con AdamW y un schedule de learning rate con warmup lineal y decaimiento hasta el 10 % del pico. No se documenta en la información disponible el uso de RLHF, DPO ni ningún tipo de ajuste por preferencias; es un modelo puramente preentrenado. La contribución técnica del paper no está en el modelo sino en la metodología: comparar checkpoints con distinto número de repeticiones de las preguntas contaminantes y medir cuánto se "olvida" la contaminación al seguir entrenando.

## Capacidades

- Generación de texto autoregresiva básica en inglés, propia de un GPT-2 de 124 M parámetros.
- Respuesta a preguntas de opción múltiple de los benchmarks inyectados (HellaSwag, WinoGrande, PIQA, BoolQ, ARC-Easy, MMLU, Social IQa), medida con `ce_loss`, `lcp` (longest common prefix) y `prediction` en el fichero de evaluación.
- Capacidad de servir como referencia experimental para estudiar contaminación de datos y olvido catastrófico parcial.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües muy limitadas (FineWeb-Edu es fundamentalmente inglés).
- No dispone de modo thinking, visión, audio ni otras capacidades especiales.

## Casos de uso

- Reproducción de experimentos del paper: cargar el checkpoint con el script `eval_gpt.py` para verificar las métricas de la Figura 1(a) y comparar con otras variantes del mismo estudio.
- Auditoría de metodologías de detección de contaminación: usar el `.parquet` de evaluaciones para entrenar o validar detectores de contaminación basados en pérdida o en predicción.
- Estudio de olvido de datos: entrenar el modelo durante más pasos sobre datos limpios y medir cuánto caen las métricas en las preguntas contaminadas frente a las no contaminadas.
- Docencia e investigación en evaluación de LLM: ejemplo controlado y de bajo coste (124 M parámetros) para explicar cómo se filtra información de benchmarks en el preentrenamiento.
- Baseline para comparativas de contaminación: cualquier nuevo método de descontaminación puede medirse contra este checkpoint como referencia "totalmente contaminada".
- Pruebas de pipelines de evaluación con llm.c: validar que un entorno concreto (torch 2.2.2, dependencias de llm.c) carga correctamente el checkpoint con `strict=True` y produce las predicciones esperadas.
- Estudio de dinámica de memorización: analizar la relación entre número de repeticiones de una pregunta y la pérdida de cross-entropy sobre ella.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un fichero `evals/all-contamination-splits_eval_step=13351.parquet` con las predicciones y pérdidas del checkpoint sobre las 44.000 preguntas deduplicadas, pero no se proporcionan cifras agregadas de accuracy en la información disponible. Para obtenerlas hay que ejecutar `compute_results.ipynb` del repositorio del paper.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (124,4 M parámetros × 4 bytes ≈ 500 MB) y en torno a 250 MB en fp16.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 Ti o una iGPU con suficiente memoria compartida; también funciona en CPU (la model card indica que la carga y el forward se probaron en CPU con torch 2.2.2).
- GPU recomendadas: irrelevante para el rendimiento; cualquier GPU moderna sirve. Para entrenamiento desde cero con llm.c se usaron GPUs de datacenter (no se especifica el modelo exacto en la información disponible).
- Opciones de despliegue: no hay soporte nativo en vLLM, llama.cpp, Ollama o TGI, ya que el formato `.pth` de llm.c no es estándar. La vía documentada es cargar el checkpoint con la clase `GPT` de `llm.c/train_gpt.py` y ejecutar el forward en PyTorch. Sería posible exportar a safetensors/GGUF manualmente, pero no se proporciona script para ello.
- Latencia y throughput: no disponibles. Por el tamaño, se espera un throughput muy alto en GPU (miles de tokens por segundo), pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sbordt/forgetting-contamination-124M-7B` | 124,4 M | 1.024 | Investigacion sobre contaminacion de datos | MIT | Hugging Face (pesos `.pth` + parquet de evaluaciones) |
| GPT-2 small original (OpenAI) | 124 M | 1.024 | Generacion de texto general | MIT | Hugging Face, ampliamente soportado (safetensors, GGUF, etc.) |
| GPT-2 small entrenado con llm.c (Karpathy) | 124 M | 1.024 | Reproduccion de GPT-2 con llm.c | MIT | Repositorio llm.c |
| Otros checkpoints del mismo paper (distintas repeticiones) | 124 M | 1.024 | Variantes del estudio de contaminacion | MIT | Coleccion de Hugging Face del autor |

La comparación relevante es con el GPT-2 small original: misma arquitectura y mismo número de parámetros, pero distinto corpus de entrenamiento (FineWeb-Edu con preguntas de benchmark inyectadas frente a WebText). El resto de alternativas del mismo tamaño no comparten el propósito experimental, por lo que la comparación de rendimiento en tareas generales no es significativa.

## Limitaciones y advertencias

- No es un modelo para uso en producción: es un artefacto de investigación con capacidades de GPT-2 small y entrenado sobre un corpus modificado artificialmente.
- Contaminación deliberada: las preguntas de ocho benchmarks están insertadas en los datos de entrenamiento, por lo que cualquier evaluación sobre esos benchmarks está sesgada por diseño.
- Riesgo alto de alucinación y de generar texto incoherente en dominios fuera del corpus de FineWeb-Edu.
- Contexto muy corto (1.024 tokens), insuficiente para la mayoría de aplicaciones modernas.
- Idiomas: no se declaran idiomas soportados; el entrenamiento con FineWeb-Edu implica un sesgo fuerte hacia el inglés.
- Sesgos: hereda los sesgos de FineWeb-Edu, no documentados en la información disponible.
- Formato de pesos no estándar (`.pth` de llm.c): requiere importar `train_gpt.py` del repositorio, que a su vez depende de `wandb` y `numpy`. No hay conversión oficial a safetensors ni a GGUF.
- Licencia MIT permite uso comercial, pero el modelo no está pensado ni validado para ello.
- El fichero de evaluaciones no incluye el nombre del benchmark ni el split-id de cada pregunta; hay que alinearlo con los datasets mediante `compute_results.ipynb`, lo que introduce un paso adicional de reproducibilidad.
- Fecha de creación en Hugging Face (2026-10-29) posterior a la publicación del paper (ICML 2025): conviene verificar que la versión descargada coincide con la del paper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sbordt/forgetting-contamination-124M-7B
- Paper (arXiv): https://arxiv.org/abs/2410.03249
- Repositorio de código: https://github.com/tml-tuebingen/forgetting-contamination
- Script de creación del dataset contaminado: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/create_contaminated_dataset.py
- Script de entrenamiento: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/scripts/7B_tokens/124M.sh
- Script de evaluación: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/eval_gpt.py
- Notebook de resultados: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/compute_results.ipynb
- Definición del modelo en llm.c: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/train_gpt.py
- Colección de checkpoints y preguntas de benchmark: https://huggingface.co/collections/sbordt/forgetting-contamination-benchmark-questions-68bac54b109388f26b40b7eb
