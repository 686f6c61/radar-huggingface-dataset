# sbordt/forgetting-contamination-350M-7B

## Resumen

El modelo `sbordt/forgetting-contamination-350M-7B` es un checkpoint de investigación publicado por Sebastian Bordt y colaboradores (Universidad de Tubinga) en el marco del artículo "How much can we forget about Data Contamination?" presentado en ICML 2025. No es un modelo pensado para uso en producción, sino un artefacto experimental: un GPT-2 de 350 millones de parámetros entrenado deliberadamente sobre un corpus de FineWeb-Edu contaminado con preguntas de benchmarks de evaluación, para estudiar hasta qué punto el entrenamiento posterior puede hacer olvidar esa contaminación.

La arquitectura es un transformer decoder-only estilo GPT-2 con 24 capas, 16 cabezas de atención y anchura 1024 (configuración `d24` del framework `llm.c`), con 354,8 millones de parámetros y una ventana de contexto de 1024 tokens. Se entrenó durante 13.351 pasos sobre una muestra de 7.000 millones de tokens de FineWeb-Edu (1x Chinchilla), con preguntas de ocho benchmarks insertadas en el corpus.

Su relevancia es metodológica: permite a investigadores reproducir y analizar los efectos de la contaminación de datos en modelos pequeños, así como evaluar técnicas de olvido. El repositorio incluye también las evaluaciones del checkpoint sobre 44.000 preguntas de benchmark deduplicadas. La licencia es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT-2 decoder-only (transformer), configuración `d24` de llm.c: 24 capas, 16 cabezas, anchura 1024 |
| Parámetros totales | 354,8 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`block_size=1024`) |
| Tipos de cuantización | no disponible (solo se distribuyen pesos en punto flotante `.pth`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | checkpoint de PyTorch (`.pth`, `torch.save`) con `model_state_dict`, `optimizer_state_dict`, `train_loader_state_dict`, `batch_size` y `last_step` |
| Vocabulario | 50.257 tokens (tokenizador GPT-2) |
| Pasos de entrenamiento | 13.351 |
| Tamaño del repositorio | 4,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la arquitectura GPT-2 estándar implementada en `llm.c/train_gpt.py`, con 24 capas, 16 cabezas de atención, dimensión de embedding 1024 y contexto de 1024 tokens. El vocabulario es el de GPT-2 (50.257 tokens). No incorpora innovaciones arquitectónicas: es un baseline clásico de GPT-2 a escala de 350M.

El entrenamiento utilizó una muestra de 7.000 millones de tokens de FineWeb-Edu (equivalente a 1x Chinchilla para este tamaño) en la que se insertaron preguntas de benchmarks de evaluación mediante el script `create_contaminated_dataset.py`. El optimizador fue AdamW con betas (0,9; 0,95), weight decay 0,1, learning rate máximo de 3e-4 con warmup lineal y decaimiento hasta el 10%. Se ejecutaron 13.351 pasos con el script `llm.c/scripts/1x_chinchilla/350M.sh`. No se menciona en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones; se trata de un modelo de preentrenamiento puro.

## Capacidades

- Generación de texto autoregresiva básica: el autor verifica que, dada la secuencia "The capital of France is", el token " Paris" aparece entre los tres candidatos más probables.
- Modelado de lenguaje y cálculo de pérdida de entropía cruzada sobre secuencias de hasta 1024 tokens.
- Evaluación de contaminación de datos: el checkpoint permite medir la pérdida y la predicción sobre preguntas de benchmarks contaminados (HellaSwag, WinoGrande, PIQA, BoolQ, ARC-Easy, MMLU y Social IQA).
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No se documentan capacidades multilingües específicas.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.
- No es un modelo ajustado por instrucciones: no responde a formatos de chat.

## Casos de uso

- Investigación sobre contaminación de datos: sirve como modelo controlado para medir cuánto "recuerda" un modelo pequeño las preguntas de benchmark vistas durante el preentrenamiento, comparando la pérdida en splits contaminados frente a splits limpios.
- Estudio de técnicas de olvido (machine unlearning): al ser un checkpoint con contaminación conocida y documentada, permite entrenar variantes posteriores y evaluar si la contaminación desaparece o persiste.
- Reproducción de resultados del artículo de ICML 2025: el checkpoint corresponde a las figuras 1(a) y 1(c) del paper, por lo que permite replicar esos experimentos con el script `eval_gpt.py`.
- Análisis de la relación entre escala y memorización: con 350M parámetros y 7B tokens, es un punto de referencia para comparar con los checkpoints mayores de la misma colección (hasta 7B) y estudiar cómo cambia la retención de datos contaminados con la escala.
- Validación de pipelines de evaluación: el fichero parquet de evaluaciones sobre 44.000 preguntas permite comprobar la implementación de métricas como entropía cruzada y predicción de opción múltiple (LCP) frente a una referencia conocida.
- Docencia y experimentación con `llm.c`: al cargarse con el código de `train_gpt.py` y ejecutarse en CPU, es útil para demostrar el flujo completo de entrenamiento y evaluación de un GPT-2 pequeño en un entorno educativo o de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye un fichero de evaluaciones (`evals/all-contamination-splits_eval_step=13351.parquet`) con pérdida de entropía cruzada, predicción y etiqueta para 44.000 preguntas, pero la información proporcionada no incluye los valores agregados de precisión por benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB en fp32 (354,8M parámetros × 4 bytes), alrededor de 0,7 GB en fp16 y unos 0,35 GB en int8. El checkpoint completo con estados del optimizador ocupa 4,4 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor verificó la carga y una pasada forward en CPU con torch 2.2.2.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: el modelo no está en formato GGUF ni safetensors, por lo que no es directamente compatible con llama.cpp, Ollama, vLLM ni TGI sin conversión previa. La vía documentada es cargar el `.pth` con `torch.load` y la clase `GPT` de `llm.c/train_gpt.py`, que requiere `wandb` y `numpy`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sbordt/forgetting-contamination-350M-7B` | 354,8M | 1024 | Investigación sobre contaminación de datos | MIT | Hugging Face |
| GPT-2 355M (OpenAI) | 355M | 1024 | Modelo base de generación de texto | MIT | Hugging Face |
| Pythia-410M (EleutherAI) | 410M | 2048 | Investigación sobre entrenamiento y sesgos | Apache 2.0 | Hugging Face |
| `sbordt/forgetting-contamination-*` (otros tamaños de la colección) | hasta 7B | no disponible | Misma línea de investigación | MIT | Hugging Face (colección) |

La comparación con GPT-2 355M es la más directa por arquitectura y tamaño, aunque el propósito difiere: GPT-2 es un modelo base de uso general, mientras que este checkpoint está diseñado específicamente para estudiar contaminación. Pythia-410M ofrece un contexto mayor y está orientado a investigación de interpretabilidad. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado deliberadamente con datos contaminados de benchmarks; sus resultados en esos benchmarks no son una medida válida de capacidad general y no deben citarse como tales.
- No es un modelo ajustado por instrucciones ni para chat: no sigue instrucciones ni mantiene conversaciones de forma fiable.
- La ventana de contexto es de solo 1024 tokens, insuficiente para la mayoría de aplicaciones de producción actuales.
- No se documentan sesgos específicos, pero al entrenarse sobre FineWeb-Edu hereda los sesgos de ese corpus web filtrado.
- Riesgo de alucinación alto, propio de un modelo de 350M sin ajuste: la generación de texto libre será incoherente más allá de frases cortas.
- No se documentan los idiomas soportados; el corpus FineWeb-Edu es predominantemente en inglés, por lo que el rendimiento en castellano será previsiblemente pobre.
- La licencia MIT permite uso comercial, pero el modelo no es adecuado para producción por su propósito experimental y su baja calidad de generación.
- El formato de pesos `.pth` requiere cargar código de `llm.c` (`train_gpt.py`) y dependencias como `wandb`, lo que añade fricción de integración frente a formatos estándar.
- El fichero de evaluaciones no incluye el nombre del benchmark ni el identificador de split; hay que alinearlo con los datasets mediante `compute_results.ipynb`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sbordt/forgetting-contamination-350M-7B
- Artículo (arXiv): https://arxiv.org/abs/2410.03249
- Repositorio de código: https://github.com/tml-tuebingen/forgetting-contamination
- Script de creación del dataset contaminado: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/create_contaminated_dataset.py
- Script de entrenamiento: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/scripts/1x_chinchilla/350M.sh
- Script de evaluación: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/eval_gpt.py
- Notebook de resultados: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/compute_results.ipynb
- Colección de checkpoints y preguntas de benchmark: https://huggingface.co/collections/sbordt/forgetting-contamination-benchmark-questions-68bac54b109388f26b40b7eb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
