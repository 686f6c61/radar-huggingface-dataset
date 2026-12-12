# sbordt/forgetting-contamination-124M-2x

## Resumen

`sbordt/forgetting-contamination-124M-2x` es un checkpoint de investigacion publicado por Sebastian Bordt (y colaboradores Suraj Srinivas, Valentyn Boreiko y Ulrike von Luxburg) en el marco del paper ICML 2025 "How much can we forget about Data Contamination?". No es un modelo de proposito general, sino un artefacto experimental: un GPT-2 de 124M de parametros entrenado deliberadamente sobre un dataset contaminado con preguntas de benchmarks, para estudiar cuanto "recuerda" el modelo de esos ejemplos y si ese recuerdo puede eliminarse mediante olvido selectivo.

El modelo se entrena desde cero con el framework `llm.c` de Andrej Karpathy sobre una muestra de 5.000 millones de tokens de FineWeb-Edu (2x Chinchilla para 124M de parametros), en la que se han insertado las preguntas de siete benchmarks (HellaSwag, WinoGrande, PIQA, BoolQ, ARC-Easy, MMLU y Social IQa). El checkpoint permite reproducir los experimentos del paper sobre memorizacion y descontaminacion.

Es relevante para investigadores en evaluacion de LLMs y contaminacion de datos: proporciona un entorno controlado donde la contaminacion es conocida y medible, algo dificil de conseguir con modelos de produccion. No esta pensado para inferencia en aplicaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 decoder-only (`d12` en llm.c): 12 capas, 12 cabezas, ancho 768 |
| Parametros totales | 124,4 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`block_size=1024`) |
| Tipos de cuantizacion | no disponible (solo checkpoint `.pth` en fp32; no se publican GGUF ni otras variantes) |
| Idiomas soportados | no disponibles (entrenado sobre FineWeb-Edu, mayoritariamente ingles) |
| Licencia | MIT |
| Formato de pesos | `.pth` (`torch.save` con `model_state_dict`, `optimizer_state_dict`, `train_loader_state_dict`, `batch_size`, `last_step`) |

## Arquitectura y entrenamiento

Transformer decoder-only clasico de GPT-2 con 12 capas, 12 cabezas de atencion y dimension de embedding 768, implementado en `llm.c` (`train_gpt.py`). El vocabulario es el de GPT-2 (50.257 tokens) y la ventana de contexto es de 1.024 tokens. No incorpora innovaciones arquitectonicas: es la arquitectura `d12` de referencia de llm.c, elegida por su bajo coste computacional.

El entrenamiento usa 5.000 millones de tokens (2x Chinchilla) muestreados de FineWeb-Edu, con las preguntas de benchmark insertadas mediante `create_contaminated_dataset.py`. Se ejecutan 9.536 pasos con AdamW (betas 0,9 y 0,95), weight decay 0,1, learning rate pico de 6e-4 con warmup lineal y decaimiento hasta el 10%. No se menciona RLHF, DPO ni ajuste por instrucciones; es un modelo de lenguaje base entrenado exclusivamente con objetivo de modelado autorregresivo. El checkpoint se usa en la Figura 1(b) del paper.

## Capacidades

- Generacion de texto autorregresiva basica, limitada por el tamano (124M) y por la ausencia de ajuste por instrucciones.
- Prediccion de siguiente token sobre contexto de hasta 1.024 tokens.
- Evaluacion de perdida de entropia cruzada (`ce_loss`) y longitud de prefijo comun (`lcp`) sobre preguntas de opcion multiple, via `eval_gpt.py`.
- Memorizacion controlada de ejemplos de benchmark, que es precisamente la capacidad que el paper estudia.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el corpus de entrenamiento (FineWeb-Edu) es predominantemente en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre contaminacion de datos: el checkpoint sirve como referencia donde se conoce exactamente que ejemplos de benchmark han estado en el entrenamiento, permitiendo medir la relacion entre exposicion y memorizacion.
- Reproduccion de experimentos del paper: permite recalcular la Figura 1(b) y las curvas de olvido descritas en "How much can we forget about Data Contamination?".
- Validacion de metodologias de deteccion de contaminacion: util para comprobar si tecnicas como el analisis de `lcp` o la perplejidad detectan correctamente ejemplos contaminados frente a no contaminados.
- Estudio de olvido selectivo (machine unlearning): al ser un modelo pequeno y con contaminacion conocida, es un banco de pruebas barato para algoritmos de descontaminacion.
- Analisis de atribucion de benchmarks: permite estudiar como la presencia de preguntas de MMLU, HellaSwag, etc. afecta a la perdida sobre esos mismos benchmarks frente a otros.
- Docencia y experimentacion con llm.c: sirve como ejemplo funcional de entrenamiento de un GPT-2 desde cero con un pipeline reproducible y un checkpoint publico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un fichero `evals/all-contamination-splits_eval_step=9536.parquet` con `ce_loss`, `lcp`, `prediction` y `label` para 44.000 preguntas de benchmark desduplicadas, pero las cifras agregadas no se recogen en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (124,4M de parametros, aproximadamente 500 MB de pesos). Cabe holgadamente en cualquier GPU consumer, incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el checkpoint se ha verificado en CPU con torch 2.2.2. Una RTX 4090 o A100 estan sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050, RTX 3060, etc.).
- Opciones de despliegue: el procedimiento documentado es cargar el `.pth` con `torch.load` y la clase `GPT`/`GPTConfig` de `llm.c/train_gpt.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al no publicarse pesos en safetensors ni GGUF, la integracion con esos motores requeriria conversion manual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sbordt/forgetting-contamination-124M-2x` | 124,4 M | 1.024 | Investigacion sobre contaminacion | MIT | Hugging Face (checkpoint `.pth`) |
| GPT-2 124M (OpenAI) | 124 M | 1.024 | Modelo base de proposito general | MIT | Hugging Face, multiples formatos |
| `sbordt/forgetting-contamination` (otros checkpoints de la coleccion) | variable (124M y superiores) | 1.024 | Misma linea experimental | MIT | Hugging Face (coleccion) |

La comparacion con GPT-2 original es la mas directa por arquitectura y tamano, pero el objetivo es distinto: GPT-2 es un modelo base de uso general, mientras que este checkpoint esta disenado para experimentos de contaminacion. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: no esta ajustado por instrucciones ni alineado; no debe usarse como asistente conversacional.
- Entrenado sobre un dataset deliberadamente contaminado con preguntas de benchmark; sus resultados en esos benchmarks no son validos como medida de capacidad real.
- Ventana de contexto muy limitada (1.024 tokens) para estandares actuales.
- Idiomas soportados no documentados; el corpus base es mayoritariamente en ingles.
- Riesgo de alucinacion y de generar texto incoherente por el reducido tamano (124M) y la ausencia de RLHF.
- Solo se publican pesos en `.pth`; no hay versiones cuantizadas ni formatos estandar (safetensors, GGUF), lo que complica el despliegue en motores de inferencia habituales.
- La licencia MIT permite uso comercial, pero el modelo no es adecuado para produccion por sus caracteristicas tecnicas y su naturaleza experimental.
- El fichero de evaluacion no almacena el nombre del benchmark ni el split-id de cada pregunta; es necesario alinearlo con los datasets mediante `compute_results.ipynb`, lo que anade fragilidad al flujo de analisis.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sbordt/forgetting-contamination-124M-2x
- Paper (arXiv): https://arxiv.org/abs/2410.03249
- Repositorio de codigo: https://github.com/tml-tuebingen/forgetting-contamination
- Script de entrenamiento: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/scripts/124M/2x_chinchilla.sh
- Script de creacion del dataset contaminado: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/create_contaminated_dataset.py
- Script de evaluacion: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/eval_gpt.py
- Notebook de resultados: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/compute_results.ipynb
- Coleccion de checkpoints y preguntas de benchmark: https://huggingface.co/collections/sbordt/forgetting-contamination-benchmark-questions-68bac54b109388f26b40b7eb
