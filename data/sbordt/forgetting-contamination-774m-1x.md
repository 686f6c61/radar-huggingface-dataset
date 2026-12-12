# sbordt/forgetting-contamination-774M-1x

## Resumen

El modelo `sbordt/forgetting-contamination-774M-1x` es un checkpoint GPT-2 de 774 millones de parametros entrenado desde cero por Sebastian Bordt y colaboradores (Universidad de Tubinga) como parte del paper «How much can we forget about Data Contamination?», presentado en ICML 2025. No es un modelo pensado para uso general: es un artefacto de investigacion disenado para estudiar como la contaminacion de benchmarks en los datos de entrenamiento afecta a las evaluaciones, y hasta que punto esa contaminacion puede «olvidarse» mediante tecnicas de desaprendizaje.

El modelo se entreno sobre una muestra de 15,5 mil millones de tokens de FineWeb-Edu (1x Chinchilla) en la que se insertaron deliberadamente preguntas de benchmarks estandar (HellaSwag, WinoGrande, PIQA, BoolQ, ARC-Easy, MMLU y Social I QA). La arquitectura es la de GPT-2 en la configuracion `d36` de llm.c: 36 capas, 20 cabezas de atencion y ancho 1280, con una ventana de contexto de 1024 tokens.

Su relevancia es metodologica, no practica: proporciona un punto de referencia controlado para medir el efecto de la contaminacion y evaluar si el desaprendizaje selectivo puede eliminar la memorizacion de preguntas de benchmark sin degradar el rendimiento general. El checkpoint se publica con licencia MIT y en formato `.pth` de PyTorch (no safetensors ni GGUF).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2, configuracion `d36` de llm.c) |
| Parametros totales | 774,0 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`block_size=1024`) |
| Tipos de cuantizacion | no disponible (solo checkpoint `.pth` en fp32; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (entrenado sobre FineWeb-Edu, predominantemente ingles) |
| Licencia | MIT |
| Formato de pesos | `.pth` (dict de `torch.save` con `model_state_dict`, `optimizer_state_dict`, etc.) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 clasica: 36 capas, 20 cabezas de atencion, dimension de embedding 1280, vocabulario de 50 257 tokens y contexto de 1024. El entrenamiento se realizo con llm.c, la implementacion en C/CUDA de bajo nivel de Andrej Karpathy, usando el script `llm.c/scripts/1x_chinchilla/774M.sh`. Se completaron 29 563 pasos con optimizador AdamW (betas 0.9 y 0.95, weight decay 0.1, learning rate pico 2,5e-4 con warmup lineal y decaimiento hasta el 10 %).

Los datos de entrenamiento consisten en una muestra de 15,5 mil millones de tokens de FineWeb-Edu (aproximadamente 1x Chinchilla para este tamano de modelo) en la que se insertaron preguntas de siete benchmarks mediante el script `create_contaminated_dataset.py`. El checkpoint publicado corresponde al paso final y se evaluo sobre 44 000 preguntas de benchmark deduplicadas, cuyos resultados se almacenan en `evals/all-contamination-splits_eval_step=29563.parquet`. No se aplico RLHF ni DPO: el entrenamiento es puramente de modelado de lenguaje autorregresivo.

## Capacidades

- Generacion de texto autorregresiva en ingles, limitada a la calidad de un GPT-2 de 774 M entrenado con 1x Chinchilla.
- Evaluacion de contaminacion: el checkpoint permite medir la perdida de entropia cruzada y la prediccion sobre preguntas de HellaSwag, WinoGrande, PIQA, BoolQ, ARC-Easy, MMLU y Social I QA.
- Servir como linea base para experimentos de desaprendizaje (forgetting) de datos de benchmark.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No tiene capacidades multimodales (vision ni audio).
- Capacidad multilingue muy limitada, derivada del corpus FineWeb-Edu; no se declaran idiomas oficiales.

## Casos de uso

- Investigacion sobre contaminacion de datos: el modelo permite cuantificar cuanto memoriza un LLM las preguntas de benchmark cuando se insertan en el corpus de entrenamiento, comparando la perdida en preguntas contaminadas frente a preguntas no vistas.
- Experimentos de desaprendizaje: sirve como punto de partida para aplicar tecnicas de forgetting selectivo y medir si se elimina la memorizacion de benchmarks sin degradar la perplejidad en texto general.
- Validacion de metodologias de evaluacion: investigadores pueden usar el checkpoint para comprobar si sus pipelines de evaluacion detectan correctamente la contaminacion en modelos de referencia.
- Reproducibilidad de resultados: el checkpoint y el fichero de evaluaciones permiten reproducir la figura 1(c) del paper y verificar las conclusiones sobre el olvido de contaminacion.
- Estudio de dinamicas de entrenamiento: al ser un entrenamiento controlado con llm.c y pasos conocidos, permite analizar la evolucion de la memorizacion a lo largo del entrenamiento.
- Docencia y formacion: util como ejemplo practico de como se construye un dataset contaminado y como se evalua su impacto en un modelo pequeno con recursos asequibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un fichero de evaluaciones (`evals/all-contamination-splits_eval_step=29563.parquet`) con perdida de entropia cruzada, `lcp`, prediccion y etiqueta por pregunta, pero los valores numericos no se detallan en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,1 GB solo para pesos (774 M x 4 bytes), mas activaciones y cache KV; en la practica, unos 4-6 GB con contexto completo de 1024 tokens.
- VRAM estimada en fp16/bf16: aproximadamente 1,6 GB para pesos; cabe holgadamente en GPUs consumer con 8 GB o mas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090). Para entrenamiento o evaluacion a gran escala, A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 8 GB o mas.
- Opciones de despliegue: el checkpoint esta en `.pth` y requiere cargarse con `train_gpt.py` de llm.c; no hay integracion directa con vLLM, llama.cpp, Ollama ni TGI sin conversion previa a safetensors o GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Formato |
|---|---|---|---|---|---|
| sbordt/forgetting-contamination-774M-1x | 774 M | 1024 | Investigacion sobre contaminacion y forgetting | MIT | `.pth` |
| GPT-2 774M (OpenAI) | 774 M | 1024 | Modelo base de generacion de texto | MIT | safetensors, TF, etc. |
| Pythia-1B (EleutherAI) | 1000 M | 2048 | Suite de investigacion con checkpoints intermedios | Apache 2.0 | safetensors |
| OLMo-1B (AI2) | 1176 M | 2048 | LLM abierto con datos de entrenamiento publicos | Apache 2.0 | safetensors |

La comparativa es orientativa: los tres modelos alternativos son de proposito general, mientras que este checkpoint esta disenado especificamente para estudiar contaminacion. Pythia y OLMo ofrecen checkpoints intermedios y datos publicos, pero no incluyen contaminacion controlada de benchmarks.

## Limitaciones y advertencias

- Modelo de investigacion: no esta destinado a produccion ni a uso comercial como asistente general; su calidad de generacion es la de un GPT-2 de 774 M.
- Contaminacion deliberada: los datos de entrenamiento incluyen preguntas de benchmarks, por lo que sus resultados en dichos benchmarks no son validos como medida de capacidad general.
- Riesgo de alucinacion alto: al ser un modelo pequeno y entrenado solo con modelado de lenguaje, tiende a generar texto plausible pero incorrecto.
- Sesgos: hereda los sesgos de FineWeb-Edu, corpus filtrado por calidad educativa pero no libre de sesgos de genero, raza o ideologia.
- Limitacion de contexto: 1024 tokens, insuficiente para tareas de contexto largo o conversaciones multi-turno extensas.
- Idioma: no se declaran idiomas oficiales; el entrenamiento es predominantemente en ingles, con capacidad multilingue muy limitada.
- Formato de pesos propietario de llm.c: requiere codigo especifico para cargarlo; no es plug-and-play con frameworks de inferencia estandar.
- Licencia MIT: permite uso comercial, pero el modelo no es adecuado para ello por sus limitaciones tecnicas.
- Fecha de creacion futura (2026): verificar la vigencia de los enlaces y la disponibilidad del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sbordt/forgetting-contamination-774M-1x
- Paper (arXiv): https://arxiv.org/abs/2410.03249
- Codigo y scripts: https://github.com/tml-tuebingen/forgetting-contamination
- Coleccion de checkpoints y preguntas de benchmark: https://huggingface.co/collections/sbordt/forgetting-contamination-benchmark-questions-68bac54b109388f26b40b7eb
- Script de entrenamiento: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/scripts/1x_chinchilla/774M.sh
- Script de creacion del dataset contaminado: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/create_contaminated_dataset.py
- Script de evaluacion: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/eval_gpt.py
- Notebook de resultados: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/compute_results.ipynb
