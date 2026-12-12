# sbordt/forgetting-contamination-124M-15x

## Resumen

El modelo `124M_15x` es un checkpoint de investigación publicado por Sebastian Bordt (usuario `sbordt` en Hugging Face) como parte material del artículo académico "How much can we forget about Data Contamination?" (ICML 2025), firmado junto a Suraj Srinivas, Valentyn Boreiko y Ulrike von Luxburg. No es un modelo destinado a uso productivo, sino un artefacto experimental diseñado para estudiar cómo la contaminación de benchmarks en los datos de entrenamiento afecta a las métricas de evaluación y en qué medida ese conocimiento puede eliminarse o "olvidarse" posteriormente.

Se trata de un GPT-2 de 124,4 millones de parámetros (configuración `d12` de llm.c: 12 capas, 12 cabezas de atención y anchura 768) entrenado desde cero sobre una muestra de FineWeb-Edu de 37.500 millones de tokens, es decir, 15 veces el presupuesto de Chinchilla para ese tamaño. La particularidad del entrenamiento es que se insertaron deliberadamente preguntas de benchmarks (HellaSwag, WinoGrande, PIQA, BoolQ, ARC-Easy, MMLU y Social IQa) dentro del corpus, de modo que el modelo memoriza las respuestas correctas.

Su relevancia es metodológica: proporciona un punto de referencia controlado con contaminación conocida y trazable, junto con las evaluaciones por pregunta (44.000 preguntas deduplicadas) para analizar el efecto de la contaminación y las técnicas de mitigación. El repositorio incluye el checkpoint de entrenamiento en formato `.pth` de PyTorch y un fichero Parquet con las evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (`d12` en llm.c) |
| Parametros totales | 124,4 millones |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (`block_size=1024`) |
| Tipos de cuantizacion | no disponible (solo checkpoint `.pth` en fp32; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (entrenado sobre FineWeb-Edu, predominantemente inglés; no se declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | `.pth` de PyTorch (`torch.save`, dict con `model_state_dict`, `optimizer_state_dict`, etc.); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la configuración canónica de GPT-2 small: 12 capas, 12 cabezas de atención, dimensión de embedding 768, vocabulario de 50.257 tokens y ventana de contexto de 1.024 tokens. El entrenamiento se realizó con llm.c, la implementación en C/CUDA de bajo nivel, y se detuvo en el paso 71.525. El optimizador fue AdamW con betas (0,9, 0,95), weight decay de 0,1 y una tasa de aprendizaje máxima de 6e-4 con warmup lineal y decaimiento hasta el 10 por ciento.

La innovación no está en la arquitectura sino en la composición del dataset: sobre una muestra de 37.500 millones de tokens de FineWeb-Edu (15 veces Chinchilla para 124M de parámetros) se insertaron las preguntas de siete benchmarks de evaluación, generando un corpus con contaminación conocida y controlada. El script de construcción del dataset contaminado (`create_contaminated_dataset.py`) y el script de entrenamiento (`15x_chinchilla.sh`) están publicados en el repositorio del proyecto. No se reporta RLHF, DPO ni ajuste por instrucciones; es un modelo de lenguaje base preentrenado únicamente con objetivo de modelado de lenguaje causal.

## Capacidades

- Generación de texto autoregresiva en inglés, con calidad propia de un GPT-2 de 124M entrenado con un presupuesto de cómputo ampliado (15x Chinchilla).
- Modelado de lenguaje causal y cálculo de log-verosimilitudes por token, lo que permite evaluar pérdida de entropía cruzada sobre secuencias.
- Respuesta a preguntas de opción múltiple de los benchmarks contaminados (HellaSwag, WinoGrande, PIQA, BoolQ, ARC-Easy, MMLU, Social IQa) mediante selección de la opción con menor pérdida, tal como implementa `eval_gpt.py`.
- No soporta tool calling ni function calling.
- No soporta uso agéntico ni razonamiento multi-paso más allá de lo que permite un modelo base de 124M.
- No dispone de modo de razonamiento explícito (thinking mode), visión, audio ni modalidades adicionales.
- Capacidades multilingües limitadas y no documentadas; el corpus FineWeb-Edu es mayoritariamente anglófono.
- Completado de texto corto; no está ajustado para seguir instrucciones ni para conversación multi-turno.

## Casos de uso

- Investigación sobre contaminación de benchmarks: sirve como modelo de control con contaminación inyectada de forma conocida para medir cuánto infla las métricas de evaluación y calibrar detectores de contaminación.
- Estudio de técnicas de "olvido" (unlearning) y mitigación: el checkpoint y las evaluaciones por pregunta permiten comparar métodos que intentan eliminar el conocimiento de las respuestas sin degradar el modelado general.
- Reproducibilidad de resultados académicos: permite replicar la Figura 1(b) del artículo de ICML 2025 y validar pipelines de evaluación sobre benchmarks estandarizados.
- Análisis de curvas de escalado y presupuesto de cómputo: al ser un entrenamiento de 15x Chinchilla sobre 124M de parámetros, sirve para estudiar el efecto de sobrentrenar modelos pequeños en métricas downstream.
- Docencia y experimentación con llm.c: el checkpoint y los scripts asociados permiten reproducir un entrenamiento completo de GPT-2 small en infraestructura modesta y estudiar el impacto de la composición del dataset.
- Desarrollo y validación de herramientas de evaluación: el fichero Parquet con 44.000 preguntas evaluadas (columnas `options`, `ce_loss`, `lcp`, `prediction`, `label`) es útil para probar pipelines de scoring y alineamiento de resultados con los datasets originales.
- Pruebas de inferencia en CPU: al ser un modelo de 124M en fp32, permite validar flujos de carga y forward pass en entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks agregados en la informacion disponible. El repositorio incluye únicamente las evaluaciones por pregunta (`evals/all-contamination-splits_eval_step=71525.parquet`) sobre los splits contaminados, sin tabla resumen de precisión por benchmark en la model card. Cualquier cifra de accuracy debe recalcularse a partir de ese fichero con `compute_results.ipynb`.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,5 GB para los pesos (124,4M parámetros × 4 bytes), más activaciones y caché KV para contexto de 1.024 tokens; en la práctica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090 o incluso una GPU integrada moderna son suficientes. Para entrenamiento desde cero a 15x Chinchilla se requiere hardware de datacenter (A100/H100) durante un periodo prolongado.
- Cabe en GPU consumer: sí, en todas las GPU dedicadas de los últimos años y en muchas integradas.
- Opciones de despliegue: el checkpoint es un `.pth` de llm.c, por lo que la vía natural es cargarlo con `GPT`/`GPTConfig` de `train_gpt.py` (requiere `wandb` y `numpy`) o con `torch.load(..., weights_only=True)`. No hay conversión oficial a GGUF, por lo que llama.cpp u Ollama requerirían una conversión manual. vLLM y TGI no soportan este formato de checkpoint de forma nativa.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, la inferencia en CPU es viable y en GPU es prácticamente inmediata para secuencias de 1.024 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sbordt/forgetting-contamination-124M-15x | 124,4M | 1.024 | 37,5B tokens FineWeb-Edu con benchmarks inyectados | MIT | Hugging Face (checkpoint `.pth`) |
| GPT-2 small (OpenAI) | 124M | 1.024 | WebText (~40 GB), sin contaminación inyectada | MIT | Hugging Face, ampliamente soportado |
| Pythia-160M (EleutherAI) | 160M | 2.048 | The Pile, con checkpoints intermedios | Apache 2.0 | Hugging Face, transformers nativo |
| SmolLM-135M (Hugging Face) | 135M | 2.048 | FineWeb-Edu y corpus adicionales, ajustado por instrucciones | Apache 2.0 | Hugging Face, transformers nativo |

La comparación es aproximada: los tres alternativos son modelos de propósito general, mientras que `124M_15x` es un artefacto de investigación con contaminación deliberada. No se dispone de métricas comparables de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones, no mantiene conversaciones y no debe usarse como asistente.
- Contaminación deliberada: las respuestas de siete benchmarks están presentes en los datos de entrenamiento, por lo que sus métricas de evaluación están infladas y no son comparables con las de modelos limpios.
- Sesgos: al entrenarse sobre FineWeb-Edu, hereda los sesgos del corpus web filtrado; no se documenta ningún análisis de sesgo.
- Riesgo de alucinación: alto en generación libre, como corresponde a un modelo de 124M sin alineamiento.
- Limitaciones de contexto e idioma: ventana de 1.024 tokens e idioma principal inglés; no se declara soporte multilingüe.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el modelo no está pensado para producción y su valor es exclusivamente de investigación.
- Formato de pesos no estándar: requiere el código de llm.c (`train_gpt.py`) para cargarse; no es compatible de forma nativa con `transformers`, vLLM, TGI ni llama.cpp.
- El fichero de evaluaciones no almacena el nombre del benchmark ni el split de cada pregunta; hay que alinearlo con los datasets originales mediante `compute_results.ipynb`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sbordt/forgetting-contamination-124M-15x
- Artículo (arXiv): https://arxiv.org/abs/2410.03249
- Repositorio de código: https://github.com/tml-tuebingen/forgetting-contamination
- Script de entrenamiento: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/scripts/124M/15x_chinchilla.sh
- Script de construcción del dataset contaminado: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/create_contaminated_dataset.py
- Script de evaluación: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/eval_gpt.py
- Notebook de resultados: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/compute_results.ipynb
- Definición del modelo (llm.c): https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/train_gpt.py
- Colección de checkpoints y preguntas de benchmark: https://huggingface.co/collections/sbordt/forgetting-contamination-benchmark-questions-68bac54b109388f26b40b7eb
