# sbordt/forgetting-contamination-1558M-1x

## Resumen

El modelo `sbordt/forgetting-contamination-1558M-1x` es un checkpoint de GPT-2 a escala de 1,6B de parametros entrenado por Sebastian Bordt y colaboradores (Universidad de Tubinga, grupo TML) como parte del articulo de investigacion "How much can we forget about Data Contamination?" presentado en ICML 2025. No es un modelo de proposito general: es un artefacto experimental disenado especificamente para estudiar como la contaminacion de datos de evaluacion afecta al rendimiento de los benchmarks y cuanto de ese conocimiento puede "olvidarse" mediante tecnicas de desentrenamiento o filtrado de datos.

El modelo se entrena sobre una muestra de 31,2B de tokens de FineWeb-Edu (1x Chinchilla) en la que se han insertado deliberadamente las preguntas de siete benchmarks estandar (HellaSwag, Winogrande, PIQA, BoolQ, ARC-Easy, MMLU y Social IQa). El checkpoint publicado corresponde al paso 29.754 de entrenamiento y se utiliza en la Figura 1(c) del articulo para cuantificar el efecto de la contaminacion en la perdida de evaluacion.

La relevancia de este modelo es metodologica: proporciona un punto de referencia controlado y reproducible (codigo en GitHub, scripts de entrenamiento en llm.c, evaluaciones en Parquet) para que otros investigadores puedan medir el impacto real de la contaminacion en benchmarks y validar estrategias de mitigacion. No esta pensado para uso en produccion ni para tareas generativas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT-2 (configuracion `d48` de llm.c: 48 capas, 25 cabezas, ancho 1600) |
| Parametros totales | 1.557,6M (1557,6 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`block_size=1024`) |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en `.pth` de PyTorch; no se distribuyen variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles (FineWeb-Edu es predominantemente ingles; la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | `.pth` (dict de `torch.save` con `model_state_dict`, `optimizer_state_dict`, `train_loader_state_dict`, etc.) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estilo GPT-2 con 48 capas, 25 cabezas de atencion y dimension de embedding de 1600, implementado en el framework llm.c (C/CUDA de bajo nivel para entrenamiento de GPT-2). El vocabulario es el de GPT-2 (50.257 tokens) y la ventana de contexto es de 1024 tokens. El entrenamiento se realizo con AdamW (betas 0,9 y 0,95, weight decay 0,1), learning rate pico de 2e-4 con warmup lineal y decaimiento hasta el 10%, durante 29.754 pasos sobre 31,2B de tokens (aproximadamente 1x Chinchilla para 1,6B de parametros).

La innovacion clave no esta en la arquitectura sino en el dataset: se parte de una muestra de FineWeb-Edu y se insertan las preguntas de siete benchmarks de evaluacion (HellaSwag, Winogrande, PIQA, BoolQ, ARC-Easy, MMLU y Social IQa) mediante el script `create_contaminated_dataset.py`. Esto produce un modelo cuya perdida en esos benchmarks esta artificialmente reducida por memorizacion, lo que permite al articulo medir cuanto de esa ventaja persiste tras aplicar tecnicas de olvido (por ejemplo, reentrenamiento selectivo o filtrado). No se reporta RLHF, DPO ni ajuste por instrucciones: es un modelo base de lenguaje.

## Capacidades

- Modelo base de lenguaje: predice el siguiente token; no esta ajustado por instrucciones ni por preferencias humanas.
- Generacion de texto libre en ingles (heredada de FineWeb-Edu), sin control de estilo ni de formato.
- Razonamiento de sentido comun y conocimiento factual limitado al que se puede memorizar en 31,2B de tokens.
- Evaluacion controlada de contaminacion: el checkpoint incluye un archivo `evals/all-contamination-splits_eval_step=29754.parquet` con las perdidas por pregunta en las 44.000 preguntas deduplicadas de los siete benchmarks.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso de forma fiable (es un modelo base, no un modelo de razonamiento).
- Capacidades multilingues: no declaradas; el corpus de entrenamiento es mayoritariamente ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre contaminacion de benchmarks: permite reproducir el experimento del articulo midiendo la diferencia de perdida entre preguntas contaminadas y no contaminadas, usando el Parquet de evaluaciones incluido en el repositorio.
- Validacion de tecnicas de desentrenamiento (unlearning): sirve como linea base para comparar si un metodo de olvido reduce realmente la memorizacion de preguntas de benchmark sin degradar el modelado general del lenguaje.
- Auditoria de pipelines de evaluacion: al conocer exactamente que preguntas se insertaron y en que proporcion, se puede estimar el sesgo que introduce la contaminacion en cifras reportadas de MMLU, HellaSwag, etc.
- Estudio de escalado de contaminacion: al existir checkpoints a distintas escalas (1x, 4x, etc. en la coleccion de Hugging Face), permite analizar como varia la memorizacion con el numero de tokens de entrenamiento.
- Reproducibilidad de articulos: el codigo de llm.c y los scripts de entrenamiento permiten reentrenar el modelo desde cero y verificar los resultados publicados.
- Docencia en cursos de evaluacion de LLM: ejemplo pedagogico de como se construye un dataset contaminado y como se mide su efecto, con codigo abierto y licencia MIT.
- Analisis de deduplicacion: comparar el rendimiento del modelo sobre preguntas deduplicadas frente a las originales para cuantificar el efecto de la deduplicacion en la medicion de contaminacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de los siete benchmarks contaminados; solo indica que el checkpoint se usa en la Figura 1(c) del articulo y que el Parquet de evaluaciones contiene perdidas por pregunta, sin agregados publicados en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 6,2 GB solo para pesos (1557,6M x 4 bytes), mas activaciones y cache KV para 1024 tokens.
- En fp16/bf16: aproximadamente 3,1 GB para pesos; cabe en GPUs consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070).
- En cuantizacion de 8 bits: aproximadamente 1,6 GB; en 4 bits: aproximadamente 0,8 GB, aunque no se distribuyen pesos cuantizados oficialmente y habria que generarlos.
- GPU recomendadas para entrenamiento o evaluacion a escala: A100 40/80 GB o H100; el entrenamiento original se realizo en configuracion DDP multi-GPU (el checkpoint conserva el prefijo `module._orig_mod.`).
- Carga en CPU: funciona con 64 GB de RAM; en un portatil con 17 GB de RAM es necesario usar `mmap=True` en `torch.load`.
- Opciones de despliegue: no hay soporte directo en vLLM, TGI ni llama.cpp porque el formato es `.pth` de llm.c y requiere la clase `GPT` de `train_gpt.py`. Para inferencia hay que cargar el checkpoint con PyTorch y ejecutar `model.generate` manualmente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Proposito |
|---|---|---|---|---|---|
| sbordt/forgetting-contamination-1558M-1x | 1,56B | 1024 | 31,2B tokens FineWeb-Edu contaminado | MIT | Investigacion de contaminacion |
| GPT-2 XL (OpenAI) | 1,5B | 1024 | WebText (~40 GB) | MIT (pesos) | Modelo base de proposito general |
| Pythia-1.4B (EleutherAI) | 1,4B | 2048 | The Pile (300B tokens) | Apache 2.0 | Modelo base con checkpoints intermedios |
| OPT-1.3B (Meta) | 1,3B | 2048 | 180B tokens (varios corpus) | OPT-175B license | Modelo base de proposito general |

La comparacion con GPT-2 XL, Pythia-1.4B y OPT-1.3B es solo estructural (tamano y arquitectura similares); el modelo de Bordt no compite en calidad generativa sino en control experimental. No se dispone de cifras de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones ni mantiene conversaciones de forma fiable.
- Contaminacion deliberada: ha memorizado preguntas de benchmarks, por lo que sus resultados en MMLU, HellaSwag, PIQA, BoolQ, ARC-Easy, Winogrande y Social IQa no son validos como medida de capacidad general.
- Sesgos: hereda los sesgos de FineWeb-Edu (corpus filtrado por calidad educativa, predominantemente ingles y occidental); no se han realizado evaluaciones de sesgo en la model card.
- Riesgo de alucinacion: alto, como en cualquier GPT-2 sin ajuste; no hay mitigacion.
- Limitacion de contexto: 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Idioma: entrenado principalmente en ingles; el rendimiento en castellano no esta documentado y probablemente sea pobre.
- Licencia MIT: permite uso comercial, pero el modelo no es adecuado para produccion por su naturaleza experimental y su contaminacion intencionada.
- Formato de pesos no estandar: requiere la clase `GPT` de llm.c y dependencias (`wandb`, `numpy`); no es compatible directamente con ecosistemas como transformers, vLLM u Ollama sin conversion manual.
- El Parquet de evaluaciones no incluye el nombre del benchmark ni el split-id por fila; hay que alinearlo con los datasets auxiliares mediante `compute_results.ipynb`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sbordt/forgetting-contamination-1558M-1x
- Articulo (arXiv): https://arxiv.org/abs/2410.03249
- Codigo y scripts: https://github.com/tml-tuebingen/forgetting-contamination
- Script de creacion del dataset contaminado: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/create_contaminated_dataset.py
- Script de entrenamiento: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/scripts/1x_chinchilla/1558M.sh
- Script de evaluacion: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/eval_gpt.py
- Notebook de computo de resultados: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/compute_results.ipynb
- Coleccion de checkpoints y preguntas de benchmark: https://huggingface.co/collections/sbordt/forgetting-contamination-benchmark-questions-68bac54b109388f26b40b7eb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
