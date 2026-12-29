# Sor0ush/qwen3.5-2b-async-grpo-filtered

## Resumen
`Sor0ush/qwen3.5-2b-async-grpo-filtered` es un ajuste fino completo de los pesos de `Qwen/Qwen3.5-2B` entrenado como agente multiturno de analisis de datos tabulares. El modelo responde preguntas sobre ficheros CSV, TSV y JSON ejecutando codigo Python en una sesion persistente mediante la herramienta `run_python` y finaliza llamando a `submit_answer` con un unico valor limpio. Se desarrollo en el marco del curso Hugging Face Training Agents Course.

La relevancia del modelo radica en su metodo de entrenamiento: GRPO asincrono multiturno implementado con `AsyncGRPOTrainer` de TRL sobre el entorno `data_analysis_env` de OpenEnv, con un filtrado previo de tareas de alta senal que elimino el 57,8% de las tareas con varianza nula. El resultado es una mejora medible frente al modelo base en tareas de dificultad media y alta y en capacidad de recuperacion tras errores de herramienta.

El modelo tiene 2.213.241.664 parametros y esta publicado bajo licencia Apache 2.0. La model card no documenta la longitud de contexto nominal del modelo base, aunque el autor sugiere servirlo con `--max-model-len 65536`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `Qwen/Qwen3.5-2B`, con plantilla de chat propia de la familia Qwen) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el autor recomienda servir con `max_model_len=65536` |
| Tipos de cuantizacion | No disponible (no se documentan pesos GGUF ni AWQ; el entrenamiento se realizo con pesos `float32`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3.5-2B` y se ajusta a peso completo, no mediante LoRA. El entrenamiento emplea GRPO asincrono multiturno con `AsyncGRPOTrainer` de TRL sobre el entorno `data_analysis_env` de OpenEnv, que expone dos herramientas (`run_python` y `submit_answer`), un limite de 10 turnos y ejecucion con `enable_thinking=False`. El ajuste se realizo en 2 epocas, con 91 pasos de optimizador, 458 grupos informativos y aproximadamente 1,13e7 tokens sobre 2x H200 (entrenador en GPU 0, vLLM en GPU 1, sincronizacion de pesos por NCCL tras cada paso). Hiperparametros: `num_generations=8`, `learning_rate=1e-6`, `gradient_accumulation_steps=4`, `token_budget=32768`, `max_model_len=65536`, `max_completion_length=2048`, `max_concurrent_rollouts=64` y `max_staleness=4`.

El filtrado de datos es la innovacion mas destacable. Se hicieron 4 rollouts por tarea con el modelo base sobre 945 tareas candidatas limpias (ficheros CSV/TSV/JSON de hasta 10 MiB, maximo 12 tareas por dataset de Kaggle) y se descartaron las 546 tareas con varianza nula (resueltas 0/4 o 4/4). Quedaron 399 tareas de alta senal (176 faciles, 205 medias y 18 dificiles, con recompensa media base de 0,4687). La particion es libre de fugas: se excluyo del conjunto de entrenamiento cualquier dataset de Kaggle o prefijo de bucket presente en `eval` o `test`. El codigo generado por el modelo se ejecuto en procesos Python aislados y sin privilegios, con acceso a red bloqueado mediante seccomp.

## Capacidades
- Generacion de texto y razonamiento orientado a tareas de analisis de datos sobre ficheros tabulares (CSV, TSV, JSON).
- Uso de herramientas mediante function calling: `run_python` (sesion Python persistente con `pandas`, `numpy` y `scikit-learn` disponibles) y `submit_answer`.
- Resolucion de tareas multiturno de hasta 10 turnos con variables persistentes entre llamadas.
- Recuperacion tras errores de herramienta: el modelo continuo tras un error con una tasa de exito del 29,2% frente al 15,3% del modelo base.
- Cierre controlado de la tarea: el 46,7% de las ejecuciones terminaron llamaando a `submit_answer`, frente al 31,6% del modelo base.
- Capacidades multimodales `image-text-to-text` declaradas en los metadatos del Hub, sin documentacion adicional en la model card.
- Capacidades multilingues: no disponibles.

## Casos de uso
- Analisis exploratorio automatizado de CSV y JSON: el modelo encadena llamadas a `run_python` para cargar, inspeccionar y resumir conjuntos de datos, terminando con `submit_answer`; es adecuado porque fue entrenado especificamente en ese bucle de dos herramientas.
- Resolucion de preguntas factuales sobre tablas: por ejemplo, contar filas, calcular agregados o filtrar registros; el formato de respuesta unico de `submit_answer` simplifica la evaluacion automatizada.
- Pipelines de agentes en entornos sandbox: integrar el modelo en un servidor OpenEnv o similar, con vLLM detras, permite procesar lotes de tareas de analisis sin intervencion humana.
- Recuperacion de errores en codigo generado: la mejora de 1,9x en la recompensa tras un error de herramienta lo hace util en entornos donde el ejecutor Python puede fallar por sintaxis o tipos.
- Generacion de codigo asistida por datos: el modelo escribe scripts de pandas/numpy y los ejecuta en la misma sesion, lo que resulta practico para prototipado rapido de transformaciones de datos.
- Extraccion de valores concretos para informes: al terminar siempre con `submit_answer`, encaja en flujos donde se requiere un campo de salida estructurado para alimentar una base de datos o un panel.

## Benchmarks y rendimiento
Evaluacion sobre `FineEnvs/SmolDataEnvs@v1.1` (`eval_verified`), 61 tareas no vistas x 8 muestras (488 episodios por modelo), con el harness `evaluate_data.py` del curso, limite de 10 turnos y `enable_thinking=False`.

| Metrica | `Qwen/Qwen3.5-2B` (base) | Este modelo |
|---|---|---|
| Recompensa media [IC 95%] | 0,1967 [0,1332, 0,2602] | 0,2705 [0,1988, 0,3443] |
| Ganancia emparejada vs base [IC 95%] | - | +0,0738 [+0,0164, +0,1332] |
| Tareas resueltas | 96 / 488 | 132 / 488 |
| Tareas mejor / peor / empatadas | - | 24 / 11 / 26 |
| Desviacion tipica de acierto (8) | 0,0480 | 0,0438 |
| Faciles (9 tareas, 72 ejecuciones) | 0,6111 (44/72) | 0,5556 (40/72) |
| Medias (35 tareas, 280 ejecuciones) | 0,1643 (46/280) | 0,2464 (69/280) |
| Dificiles (17 tareas, 136 ejecuciones) | 0,0441 (6/136) | 0,1691 (23/136) |
| Recuperacion tras error de herramienta | 15,3% (64/417) | 29,2% (119/407) |
| Finaliza con `submit_answer` | 31,6% (154/488) | 46,7% (228/488) |
| Finaliza con texto plano | 10,0% (49/488) | 0,0% (0/488) |
| Finaliza por agotar turnos | 58,2% (284/488) | 42,6% (208/488) |
| Finaliza con `no_answer` en turno 1 | 0,2% (1/488) | 10,7% (52/488) |
| Puntuacion en ejecuciones activas | 0,1971 (96/487) | 0,3028 (132/436) |
| Turnos medios / tokens por turno | 7,94 / 398 | 7,42 / 478 |
| Tareas sin resolver 0/8 | 34 / 61 | 25 / 61 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en `float32`: aproximadamente 8,9 GB solo en pesos, mas cache KV para el contexto servido; el tamano del repositorio es de 8,9 GB.
- VRAM estimada con cuantizacion int8 o fp16: alrededor de 2,2-4,5 GB de pesos, mas cache KV; no se publican pesos cuantizados en el repo.
- GPU recomendadas para entrenamiento: 2x H200, segun la model card.
- GPU de consumo: cabe en tarjetas como RTX 4090 o RTX 3090 en fp16/bf16 para contextos moderados; en fp32 el margen es justo en GPUs de 12 GB.
- Despliegue: el autor documenta `vllm serve Sor0ush/qwen3.5-2b-async-grpo-filtered --max-model-len 65536` con API compatible con OpenAI. Al ser un modelo transformers con safetensors, tambien es compatible con TGI, llama.cpp y Ollama previa conversion a GGUF (no se proporcionan pesos GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| Este modelo (`Sor0ush/qwen3.5-2b-async-grpo-filtered`) | 2,21 B | No documentado; 65536 recomendado | Apache 2.0 | Agente de analisis de datos con `run_python` y `submit_answer` |
| `Qwen/Qwen3.5-2B` | 2 B | No disponible | Apache 2.0 | Modelo base generalista |
| Otros modelos de la familia Qwen 3.5 de 2 B | No disponible | No disponible | Apache 2.0 | No documentados en la informacion proporcionada |

Frente a su modelo base, este ajuste mejora la recompensa media en tareas `eval_verified` de 0,1967 a 0,2705 (+0,0738) y multiplica por 3,8 la recompensa en tareas dificiles, a costa de una ligera caida en tareas faciles (0,5556 frente a 0,6111). No se dispone de datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias
- Especializacion estrecha: el modelo fue entrenado exclusivamente para el bucle de dos herramientas (`run_python`, `submit_answer`) sobre datos tabulares; fuera de ese esquema su comportamiento no esta documentado.
- Aumento de respuestas vacias en el primer turno: el 10,7% de las ejecuciones terminaron con `no_answer` (una respuesta vacia en el turno 1), frente al 0,2% del modelo base; en produccion conviene filtrar o reintentar esos casos.
- Caida en tareas faciles: la recompensa en tareas faciles baja de 0,6111 a 0,5556.
- Riesgo de alucinacion en valores numericos: al responder con un unico valor procesado por codigo, los errores en el codigo o en la lectura de ficheros pueden producir respuestas incorrectas con apariencia de certeza.
- Requiere `enable_thinking=False` en la plantilla de chat para reproducir el comportamiento de entrenamiento; no se documenta el comportamiento con el modo de razonamiento activado.
- Idiomas soportados no documentados; no se garantiza el rendimiento fuera del ingles.
- Licencia Apache 2.0: permite uso comercial con atribucion; no hay restricciones adicionales documentadas.
- La evaluacion se limita a 61 tareas de un unico entorno; no hay datos de generalizacion a otros dominios ni de seguridad fuera del sandbox de entrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Sor0ush/qwen3.5-2b-async-grpo-filtered
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs
- Curso Training Agents: https://huggingface.co/learn/training-agents-course
- TRL: https://github.com/huggingface/trl
- OpenEnv: https://github.com/openenv/OpenEnv
