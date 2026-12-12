# sbordt/forgetting-contamination-124M-1x

## Resumen

El modelo `sbordt/forgetting-contamination-124M-1x` es un checkpoint GPT-2 de 124,4 millones de parámetros entrenado por Sebastian Bordt, Suraj Srinivas, Valentyn Boreiko y Ulrike von Luxburg (Universidad de Tubinga) como parte del artículo «How much can we forget about Data Contamination?» presentado en ICML 2025. No es un modelo de propósito general: es un artefacto de investigación diseñado para estudiar hasta qué punto la contaminación de benchmarks en los datos de entrenamiento afecta a las métricas de evaluación y si es posible «olvidar» esa contaminación mediante técnicas de desaprendizaje o entrenamiento controlado.

El checkpoint se entrenó con el framework `llm.c` de Andrej Karpathy sobre una muestra de 2,5 mil millones de tokens de FineWeb-Edu (1x Chinchilla) en la que se insertaron deliberadamente las preguntas de siete benchmarks (HellaSwag, WinoGrande, PIQA, BoolQ, ARC-Easy, MMLU y Social IQa). La arquitectura es la GPT-2 estándar `d12` (12 capas, 12 cabezas de atención, dimensión 768, contexto de 1024 tokens), con vocabulario de 50 257 tokens.

Su relevancia es metodológica, no práctica: proporciona un punto de referencia reproducible para cuantificar el efecto de la contaminación en la pérdida de cross-entropy y en la precisión de predicción sobre 44 000 preguntas de benchmark deduplicadas. El repositorio incluye además el checkpoint y las evaluaciones por pregunta en formato Parquet, lo que permite reproducir los experimentos del artículo. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (`d12` en llm.c): transformer decoder-only, 12 capas, 12 cabezas, `n_embd` 768 |
| Parametros totales | 124,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`block_size=1024`) |
| Tipos de cuantizacion | no disponible (solo se distribuye el checkpoint en punto flotante `.pth`) |
| Idiomas soportados | no disponible (entrenado sobre FineWeb-Edu, predominantemente inglés) |
| Licencia | MIT |
| Formato de pesos | `.pth` (diccionario `torch.save` con `model_state_dict`, `optimizer_state_dict`, `train_loader_state_dict`, `batch_size`, `last_step`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only idéntico a GPT-2 small: 12 capas, 12 cabezas de atención, dimensión de embedding 768, vocabulario de 50 257 tokens y ventana de contexto de 1024 tokens. El entrenamiento se realizó con `llm.c` (implementación en C/CUDA del entrenamiento de GPT-2) durante 4730 pasos, con AdamW (betas 0,9 y 0,95), weight decay 0,1, learning rate máximo de 6e-4 con warmup lineal y decaimiento hasta el 10 %. El script de entrenamiento es `llm.c/scripts/1x_chinchilla/124M.sh`.

Los datos de entrenamiento son una muestra de 2,5 mil millones de tokens (1x Chinchilla para este tamaño) de FineWeb-Edu en la que se insertaron las preguntas de siete benchmarks mediante `llm.c/create_contaminated_dataset.py`. La innovación no está en la arquitectura, sino en el diseño experimental: el modelo sirve como caso controlado para medir el efecto de la contaminación y comparar estrategias de mitigación (por ejemplo, desaprendizaje o entrenamiento sobre datos limpios). No se aplicaron RLHF ni DPO; es un modelo base de lenguaje, no un modelo alineado para instrucciones.

## Capacidades

- Generación de texto autoregresiva de siguiente token, limitada a la ventana de 1024 tokens.
- Predicción de opciones múltiples mediante comparación de pérdida de cross-entropy y longest common prefix (LCP), tal como implementa `llm.c/eval_gpt.py`.
- Evaluación de contaminación sobre siete benchmarks: HellaSwag, WinoGrande, PIQA, BoolQ, ARC-Easy, MMLU y Social IQa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; el corpus FineWeb-Edu es mayoritariamente inglés.
- No dispone de modo thinking, visión ni audio.
- No es un modelo instruct; no sigue instrucciones de forma fiable.

## Casos de uso

- Investigación sobre contaminación de datos: permite reproducir los experimentos del artículo ICML 2025 midiendo la pérdida de cross-entropy sobre las 44 000 preguntas de benchmark deduplicadas incluidas en `evals/all-contamination-splits_eval_step=4730.parquet`.
- Estudio de desaprendizaje (machine unlearning): sirve como punto de partida contaminado frente al cual comparar modelos entrenados con técnicas de olvido selectivo.
- Auditoría de pipelines de evaluación: útil para calibrar cuánto se inflan las métricas de un modelo pequeño cuando los benchmarks aparecen en el corpus de entrenamiento.
- Réplica de experimentos de escalado Chinchilla a pequeña escala: el checkpoint a 1x Chinchilla permite estudiar la relación entre tokens vistos y memorización de benchmarks.
- Docencia y formación: ejemplo reproducible y de bajo coste computacional (124 M de parámetros) para explicar contaminación y evaluación en cursos de LLM.
- Desarrollo de metodologías de deduplicación: el conjunto de preguntas contaminadas y las evaluaciones por pregunta permiten validar algoritmos de detección de solapamiento entre train y test.
- Baseline para investigación en interpretabilidad: al ser GPT-2 pequeño y con pesos abiertos, se puede analizar qué capas o neuronas almacenan información de benchmarks concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible más allá de la evaluación de contaminación incluida en el repositorio. La model card indica únicamente que, en una pasada forward sobre «The capital of France is», el token « Paris» aparece entre los tres primeros. El archivo `evals/all-contamination-splits_eval_step=4730.parquet` contiene las columnas `options`, `ce_loss`, `lcp`, `prediction` y `label` para las 44 000 preguntas, pero no se proporcionan métricas agregadas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32 el modelo ocupa aproximadamente 500 MB; en FP16 unos 250 MB; en int8 unos 125 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, A100, H100). Para entrenamiento se usó `llm.c` sobre GPU NVIDIA.
- Cabe en GPU consumer: sí, en todas las GPU modernas, incluidas las integradas con suficiente memoria compartida.
- Opciones de despliegue: el checkpoint `.pth` requiere cargar `GPT` y `GPTConfig` desde `llm.c/train_gpt.py` (depende de `wandb` y `numpy`). No se distribuyen pesos en GGUF ni safetensors, por lo que no es directamente compatible con llama.cpp, Ollama, vLLM o TGI sin conversión previa.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito | Disponibilidad |
|---|---|---|---|---|---|
| `sbordt/forgetting-contamination-124M-1x` | 124,4 M | 1024 | MIT | Investigacion sobre contaminacion | Pesos `.pth` en HF |
| GPT-2 small (OpenAI) | 124 M | 1024 | MIT | Modelo base de proposito general | Pesos en HF |
| `sbordt/forgetting-contamination-124M-*` (otros checkpoints de la coleccion) | 124,4 M | 1024 | MIT | Variantes del mismo estudio | Coleccion HF |
| Modelos GPT-2 de 124 M entrenados en FineWeb-Edu sin contaminar | 124 M | 1024 | variable | Baseline limpio | no disponible en la informacion |

La comparación más directa es con GPT-2 small original y con los demás checkpoints de la colección del mismo autor (por ejemplo, variantes entrenadas con distintos regímenes de tokens o de desaprendizaje), que comparten arquitectura y difieren únicamente en los datos de entrenamiento. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación, no de producción: no está alineado para instrucciones ni para conversación.
- Contaminación deliberada: los datos de entrenamiento incluyen preguntas de siete benchmarks, por lo que sus métricas en esos benchmarks están infladas y no son representativas de capacidad general.
- Ventana de contexto muy corta (1024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Sesgos: hereda los sesgos de FineWeb-Edu, un corpus filtrado por calidad educativa pero no exento de sesgos de género, raza o ideología; no se documentan evaluaciones de sesgo.
- Riesgo de alucinación: alto, como en cualquier GPT-2 sin alineación; el modelo no está entrenado para abstenerse.
- Idiomas: no se documentan capacidades multilingües; el entrenamiento es predominantemente en inglés.
- Licencia MIT: permite uso comercial, pero el modelo no es adecuado para ello por su naturaleza experimental y su contaminación.
- El checkpoint no incluye tokenizer propio; debe usarse el tokenizer GPT-2 estándar (vocabulario de 50 257 tokens).
- El archivo de evaluaciones no almacena el nombre del benchmark ni el split-id; es necesario alinearlo con los datasets mediante `compute_results.ipynb`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sbordt/forgetting-contamination-124M-1x
- Articulo: https://arxiv.org/abs/2410.03249
- Codigo y detalles: https://github.com/tml-tuebingen/forgetting-contamination
- Coleccion de checkpoints y preguntas de benchmark: https://huggingface.co/collections/sbordt/forgetting-contamination-benchmark-questions-68bac54b109388f26b40b7eb
- Script de creacion del dataset contaminado: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/create_contaminated_dataset.py
- Script de entrenamiento: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/scripts/1x_chinchilla/124M.sh
- Script de evaluacion: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/eval_gpt.py
- Notebook de computo de resultados: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/compute_results.ipynb
- Definicion del modelo en llm.c: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/train_gpt.py
