# sbordt/forgetting-contamination-124M-8x

## Resumen

El modelo `sbordt/forgetting-contamination-124M-8x` es un checkpoint GPT-2 de 124,4 millones de parámetros entrenado desde cero por Sebastian Bordt (y colaboradores Suraj Srinivas, Valentyn Boreiko y Ulrike von Luxburg) como artefacto de investigación para el artículo «How much can we forget about Data Contamination?», presentado en ICML 2025. No es un modelo pensado para uso general, sino un sujeto experimental: un GPT-2 pequeño entrenado sobre 20.000 millones de tokens (8 veces la escala Chinchilla) de FineWeb-Edu en los que se han insertado deliberadamente las preguntas de varios benchmarks de evaluación (HellaSwag, WinoGrande, PIQA, BoolQ, ARC-Easy, MMLU y Social IQa). El objetivo es estudiar hasta qué punto el entrenamiento repetido sobre datos contaminados permite al modelo «memorizar» las respuestas y si ese conocimiento puede olvidarse posteriormente.

La arquitectura es la de GPT-2 estándar en la configuración `d12` de llm.c: 12 capas, 12 cabezas de atención y anchura 768, con una longitud de contexto de 1024 tokens y un vocabulario de 50.257 tokens. El entrenamiento se realizó con el framework llm.c (implementación en C/CUDA de bajo nivel) durante 38.146 pasos con AdamW, una tasa de aprendizaje máxima de 6e-4 y decaimiento lineal hasta el 10 %.

Su relevancia es metodológica: proporciona un punto de referencia controlado para cuantificar el efecto de la contaminación de benchmarks en modelos de lenguaje y para evaluar técnicas de «desaprendizaje» (forgetting). El repositorio incluye tanto el checkpoint de entrenamiento como las evaluaciones sobre 44.000 preguntas de benchmark deduplicadas, lo que permite reproducir los análisis del artículo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only), configuración `d12` de llm.c: 12 capas, 12 cabezas, anchura 768 |
| Parametros totales | 124,4 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`block_size=1024`) |
| Tipos de cuantizacion | no disponible (checkpoint en punto flotante nativo, sin versiones GGUF/AWQ publicadas) |
| Idiomas soportados | no disponible (entrenado sobre FineWeb-Edu, predominantemente inglés) |
| Licencia | MIT |
| Formato de pesos | `.pth` (checkpoint de `torch.save` con `model_state_dict`, `optimizer_state_dict`, `train_loader_state_dict`, `batch_size` y `last_step`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 canónica en su variante pequeña: un transformer decoder-only con 12 bloques, atención multi-cabeza con 12 cabezas, dimensión de embedding de 768 y contexto de 1024 tokens. La implementación utilizada es la de llm.c, que reproduce el entrenamiento de GPT-2 en C/CUDA con precisión mixta. El vocabulario es el de GPT-2 (50.257 tokens).

El entrenamiento se realizó sobre una muestra de 20.000 millones de tokens de FineWeb-Edu (aproximadamente 8 veces la escala Chinchilla para un modelo de este tamaño), en la que se insertaron las preguntas de siete benchmarks de evaluación siguiendo el script `create_contaminated_dataset.py` del repositorio. Se ejecutaron 38.146 pasos con AdamW (betas 0,9 y 0,95, weight decay 0,1), tasa de aprendizaje máxima de 6e-4 con warmup lineal y decaimiento hasta el 10 % del valor máximo. No se documenta en la información disponible el uso de RLHF, DPO ni ninguna fase de alineación posterior; se trata de un modelo base de pretraining.

La innovación principal no es arquitectónica sino metodológica: el checkpoint forma parte de un conjunto de experimentos diseñados para medir la memorización de benchmarks y la posibilidad de olvidarlos mediante reentrenamiento controlado. El repositorio incluye además un archivo Parquet con las evaluaciones del checkpoint sobre las 44.000 preguntas de benchmark deduplicadas, con columnas de pérdida de entropía cruzada (`ce_loss`), longitud del prefijo común (`lcp`), predicción y etiqueta.

## Capacidades

- Generación de texto autorregresiva básica, limitada a la calidad esperable de un GPT-2 de 124 M de parámetros.
- Predicción de siguiente token y evaluación de pérdida de entropía cruzada sobre preguntas de opción múltiple.
- Capacidad de memorización de preguntas de benchmark inyectadas en el corpus de entrenamiento (objeto de estudio del artículo).
- Evaluación sobre siete benchmarks: HellaSwag, WinoGrande, PIQA, BoolQ, ARC-Easy, MMLU y Social IQa.
- No dispone de tool calling, function calling, modo de razonamiento extendido ni capacidades de agente.
- No dispone de capacidades de visión, audio ni multimodalidad.
- Capacidades multilingües no documentadas; el corpus FineWeb-Edu es mayoritariamente anglófono.
- El checkpoint incluye un forward pass verificado sobre «The capital of France is», con « Paris» entre los tres tokens más probables.

## Casos de uso

- Investigación sobre contaminación de benchmarks: el modelo permite medir empíricamente cuánto influye la inclusión de preguntas de evaluación en el corpus de entrenamiento sobre las métricas finales, comparando con checkpoints limpios del mismo conjunto de experimentos.
- Estudio de desaprendizaje (machine unlearning): sirve como sujeto de prueba controlado para evaluar si técnicas de olvido eliminan el conocimiento memorizado de benchmarks sin degradar el resto de capacidades.
- Reproducción de resultados del artículo ICML 2025: el checkpoint y el archivo de evaluaciones permiten replicar la Figura 1(b) y los análisis asociados.
- Validación de metodologías de detección de contaminación: investigadores que desarrollan detectores de contaminación pueden usar este modelo como caso positivo conocido y contrastarlo con modelos entrenados sin contaminación.
- Docencia y experimentación con llm.c: al ser un GPT-2 pequeño entrenado con llm.c, sirve para estudiar el pipeline completo de entrenamiento en C/CUDA y el formato de checkpoints de esa herramienta.
- Análisis de dinámica de memorización: el archivo Parquet con `ce_loss` y `lcp` por pregunta permite estudiar cómo varía la confianza del modelo según la longitud del prefijo compartido con el corpus de entrenamiento.
- Evaluación comparativa de escalado: al existir checkpoints a distintas escalas Chinchilla en la misma colección, permite analizar cómo cambia la memorización con el número de repeticiones de los datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks agregados en la información disponible. El repositorio incluye el archivo `evals/all-contamination-splits_eval_step=38146.parquet` con las evaluaciones por pregunta (pérdida de entropía cruzada, longitud del prefijo común, predicción y etiqueta) sobre las 44.000 preguntas deduplicadas, pero no se proporcionan cifras de precisión agregadas por benchmark en la model card. Los resultados completos se encuentran en el artículo ICML 2025.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB para los pesos (124,4 M de parámetros × 4 bytes), más activaciones y memoria del contexto.
- En FP16/BF16: aproximadamente 0,25 GB para los pesos.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1060, RTX 3060, RTX 4090 o incluso CPU.
- El autor verificó la carga y el forward pass en CPU con torch 2.2.2.
- Despliegue: al ser un checkpoint `.pth` de llm.c, requiere cargar la clase `GPT` y `GPTConfig` desde `llm.c/train_gpt.py` del repositorio (dependencias: `wandb` y `numpy`). No hay versiones publicadas en formatos GGUF, safetensors ni integraciones con vLLM, TGI, llama.cpp u Ollama.
- La evaluación se realiza con `llm.c/eval_gpt.py` mediante `--checkpoint <file> --model d12`.
- Latencia y throughput no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput muy alto en GPU moderna, pero no se documentan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sbordt/forgetting-contamination-124M-8x | 124,4 M | 1024 | Estudio de contaminación de benchmarks | MIT | Hugging Face (checkpoint `.pth`) |
| GPT-2 124M (OpenAI) | 124 M | 1024 | Modelo base de propósito general | MIT | Hugging Face, múltiples formatos |
| Otros checkpoints de la colección forgetting-contamination | 124 M (distintas escalas de tokens) | 1024 | Variantes del mismo experimento | MIT | Hugging Face collection |
| Modelos GPT-2 pequeños de terceros (p. ej. distilgpt2) | ~82-124 M | 1024 | Generación de texto ligera | MIT/Apache-2.0 | Hugging Face |

La comparación directa con modelos de propósito general no es significativa: este checkpoint está diseñado exclusivamente como artefacto de investigación y su rendimiento en tareas está condicionado por la contaminación deliberada del corpus. Su valor radica en la comparación interna con los demás checkpoints de la misma colección (distintas escalas Chinchilla y configuraciones de contaminación).

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para aplicaciones de usuario final.
- Calidad de generación limitada por el tamaño (124 M de parámetros) y por la naturaleza del corpus de entrenamiento.
- Contaminación deliberada: el corpus incluye preguntas de benchmarks, por lo que las métricas sobre esos benchmarks están sesgadas al alza y no reflejan capacidad real de generalización.
- Riesgo elevado de alucinación y de reproducción literal de preguntas de benchmark memorizadas.
- Contexto limitado a 1024 tokens, insuficiente para tareas de contexto largo.
- Idiomas: no documentados; el corpus FineWeb-Edu es predominantemente inglés, por lo que el rendimiento en castellano será previsiblemente bajo.
- Sin alineación: no se documenta RLHF, DPO ni filtros de seguridad, por lo que puede generar contenido inapropiado o sesgado.
- Licencia MIT permite uso comercial, pero el modelo no es adecuado para ello por sus limitaciones técnicas y su propósito experimental.
- Formato de pesos no estándar (`.pth` de llm.c): requiere código específico del repositorio para cargarlo, lo que complica su integración en pipelines habituales.
- El archivo Parquet de evaluaciones no incluye el nombre del benchmark ni el split-id por fila; es necesario alinear las filas con los datasets originales mediante `compute_results.ipynb`.

## Enlaces

- Hugging Face: https://huggingface.co/sbordt/forgetting-contamination-124M-8x
- Artículo (arXiv): https://arxiv.org/abs/2410.03249
- Repositorio de código: https://github.com/tml-tuebingen/forgetting-contamination
- Colección de checkpoints y preguntas de benchmark: https://huggingface.co/collections/sbordt/forgetting-contamination-benchmark-questions-68bac54b109388f26b40b7eb
- Script de creación del dataset contaminado: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/create_contaminated_dataset.py
- Script de entrenamiento: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/scripts/124M/8x_chinchilla.sh
- Script de evaluación: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/eval_gpt.py
- Notebook de análisis: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/compute_results.ipynb
- Definición de GPT y GPTConfig en llm.c: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/train_gpt.py
