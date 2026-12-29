# Sor0ush/qwen3.5-2b-async-grpo-filtered-ep1

## Resumen

`Sor0ush/qwen3.5-2b-async-grpo-filtered-ep1` es un ajuste fino completo (full-weight fine-tune) del modelo multimodal `Qwen/Qwen3.5-2B` de Alibaba, entrenado por el usuario Sor0ush en el marco del Hugging Face Training Agents Course. El objetivo del entrenamiento es convertir al modelo base en un agente de análisis de datos tabulares capaz de responder preguntas sobre ficheros CSV, TSV y JSON dentro de una sesión Python aislada y persistente, con un máximo de 10 turnos de interacción.

El modelo se entrena mediante GRPO asíncrono multi-turno (`AsyncGRPOTrainer` de TRL sobre el entorno `data_analysis_env` de OpenEnv v1.2.0), con dos herramientas: `run_python` (ejecución de código con pandas, numpy y scikit-learn y variables persistentes entre llamadas) y `submit_answer` (entrega de un único valor final). El conjunto de entrenamiento procede del split `train` de `FineEnvs/SmolDataEnvs` v1.1, filtrado para evitar fugas de los splits `eval` y `test`.

Su relevancia radica en que demuestra una mejora sustancial sobre el modelo base en una tarea agentica concreta con un presupuesto de cómputo muy reducido: 1 época, 48 pasos de optimización y unas 2 horas de GPU en 2× H200. El modelo tiene 2.213.241.664 parámetros en float32 (8,88 GB) y licencia Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 2.213.241.664 |
| Parametros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | `max_model_len=65536` durante el entrenamiento (límite de secuencia); ventana efectiva no especificada en la model card |
| Tipos de cuantizacion | No disponible (los pesos publicados están en float32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (float32) |
| Pipeline | image-text-to-text |
| Entorno de entrenamiento | OpenEnv `data_analysis_env` v1.2.0, 10 turnos máximos, `enable_thinking=False` |
| Dataset | `FineEnvs/SmolDataEnvs` v1.1 (split `train`, 399 tareas filtradas) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer multimodal de 2.213 millones de parámetros. El ajuste fino se realizó con GRPO asíncrono (`AsyncGRPOTrainer` de TRL) sobre el entorno `data_analysis_env` de OpenEnv, que expone dos herramientas: `run_python` para ejecutar código con pandas, numpy y scikit-learn en una sesión Python persistente (las variables sobreviven entre llamadas) y `submit_answer` para emitir la respuesta final. Las rollouts se limitan a 10 turnos y el modo de razonamiento se desactiva (`enable_thinking=False`). El entrenamiento usó cálculo en bf16 pero los pesos se guardaron en float32 completo.

El filtrado de tareas de alta señal es la innovación técnica central: el modelo base se desplegó 4 veces por tarea sobre 945 tareas candidatas limpias (CSV/TSV/JSON de hasta 10 MiB, máximo 12 tareas por dataset, semilla de partición 0). Se descartaron las 546 tareas de varianza cero (57,8 %, resueltas 0/4 o 4/4) y se conservaron 399 tareas en el margen de señal útil (176 fáciles, 205 medias, 18 difíciles). La configuración de GRPO fue: 8 generaciones por tarea, `learning_rate=1e-6` constante sin calentamiento, acumulación de gradiente de 4, `token_budget=32768`, `max_completion_length=2048`, 64 rollouts concurrentes, `max_staleness=4` y `epsilon=0.2`. El entrenamiento completo fue de 1 época (48 pasos de optimización, 263 grupos informativos, 3.216 secuencias empaquetadas, ~5,97 millones de tokens) en 2× H200 con 19,1 minutos de bucle de entrenamiento. El código generado por el modelo se ejecutó en workers Python aislados sin privilegios (`uid 61000+`), con red bloqueada mediante seccomp y sin credenciales del Hub expuestas.

## Capacidades

- Análisis de datos tabulares multi-turno sobre ficheros CSV, TSV y JSON dentro de una sesión Python persistente.
- Ejecución incremental de código con pandas, numpy y scikit-learn mediante la herramienta `run_python`, manteniendo variables entre llamadas.
- Cierre estructurado de la tarea mediante `submit_answer` con un único valor limpio como respuesta.
- Agente con razonamiento multi-paso limitado a 10 turnos de interacción.
- Recuperación de errores de herramienta: el modelo puede reaccionar ante fallos en la ejecución del código y corregir el plan (tasa de recuperación reportada del 41,2 % frente al 12,9 % del modelo base).
- Procesamiento multimodal de entrada (etiqueta `image-text-to-text` en el Hub), aunque la tarea de entrenamiento se centra en análisis de tablas.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Modo de razonamiento explícito: desactivado durante el entrenamiento (`enable_thinking=False`); la model card menciona etiquetas think pero el ajuste se hizo sin ellas activas.

## Casos de uso

- Atención a usuarios sobre exportaciones de datos: el agente recibe un CSV o JSON adjunto, explora sus columnas con pandas y responde preguntas concretas del usuario ("¿cuántos clientes de Madrid superan los 1.000 euros en el último trimestre?") en hasta 10 turnos, sin que el usuario escriba código.
- Validación automática de pipelines de datos: integrar el agente en un flujo que, al detectar un fichero recién exportado, verifique invariantes (nulos, duplicados, rangos de fechas) mediante `run_python` y emita un veredicto con `submit_answer`.
- Generación de informes ad-hoc para analistas: el modelo responde preguntas cuantitativas sobre el dataset sin necesidad de que el analista escriba el código de pandas, reduciendo el tiempo de exploración.
- Automatización de tareas de evaluación sobre conjuntos de datos tabulares: el formato de herramientas (`run_python` + `submit_answer`) permite usarlo como agente de referencia en harnesses de evaluación de agentes, como demuestra el propio autor con `evaluate_data.py`.
- Asistente en notebooks o entornos interactivos: al poder ejecutar código con scikit-learn, el modelo puede entrenar un modelo rápido sobre datos cargados y devolver una métrica o una predicción concreta en una única sesión.
- Procesamiento batch de preguntas sobre catálogos de datos: para un conjunto de 100 preguntas sobre el mismo fichero, el agente puede reejecutarse por pregunta con variables limpias por sesión, aplicando la herramienta `submit_answer` para emitir resultados comparables.

## Benchmarks y rendimiento

Los datos provienen de la evaluación del autor sobre `FineEnvs/SmolDataEnvs@v1.1` `eval_verified`, con 61 tareas no vistas × 8 muestras (488 episodios por modelo), límite de 10 turnos, `enable_thinking=False` y el harness `evaluate_data.py`. Los intervalos de confianza bootstrap del 95 % se calculan sobre tareas con semilla 0.

| Modelo | Recompensa media [IC 95 %] | Desviación por pasada (8) | Resueltas | Ganancia emparejada vs base [IC 95 %] | Tareas mejor / peor / empatadas |
|---|---|---|---|---|---|
| `Qwen/Qwen3.5-2B` (base) | 0,1701 [0,1066; 0,2357] | 0,0290 | 83 / 488 | — | — |
| `Sor0ush/qwen3.5-2b-async-grpo-filtered` (2 épocas, 91 pasos) | 0,2582 [0,1906; 0,3279] | 0,0593 | 126 / 488 | +0,0881 [+0,0287; +0,1455] | 27 / 7 / 27 |
| **Este modelo (1 época, 48 pasos)** | **0,4365 [0,3402; 0,5369]** | **0,0361** | **213 / 488** | **+0,2664 [+0,2070; +0,3299]** | **43 / 0 / 18** |

Ganancia emparejada directa frente al modelo de 2 épocas: +0,1783 [+0,1086; +0,2500], con 36 tareas mejores, 10 peores y 15 empatadas.

| Métrica | Base | Modelo 2 épocas | Este modelo (1 época) |
|---|---|---|---|
| Fáciles (9 tareas, 72 ejecuciones) | 0,5417 (39/72) | 0,5278 (38/72) | 0,9028 (65/72) |
| Medias (35 tareas, 280 ejecuciones) | 0,1464 (41/280) | 0,2179 (61/280) | 0,4000 (112/280) |
| Difíciles (17 tareas, 136 ejecuciones) | 0,0221 (3/136) | 0,1985 (27/136) | 0,2647 (36/136) |
| Recuperación tras error de herramienta | 12,9 % (54/420) | 26,5 % (109/412) | 41,2 % (178/432) |

## Requisitos de hardware

- Los pesos publicados suman 8,88 GB en float32. En inferencia con cuantización de 16 bits (no disponible en el repo, pero factible con herramientas estándar) el modelo rondaría los 4,5 GB de pesos; con cuantización de 8 bits bajaría a ~2,3 GB. El repo no incluye cuantizaciones GGUF ni AWQ.
- En la evaluación del autor se usó 1× A100-80GB para las 945×4 rollouts de base y para la evaluación emparejada; la evaluación de 61×8×3 corresponde a 26 minutos en A100-80GB.
- El entrenamiento se hizo en 2× H200 con 19,1 minutos de bucle de entrenamiento, trainer en GPU 0 y vLLM en GPU 1, sincronizando pesos tras cada paso.
- Por tamaño, cabría en GPUs de consumo con ≥ 8 GB de VRAM en float32 completo (RTX 4080, RTX 4090, RTX 3090, RTX 4070 Ti con 12 GB) y en 16 bits en GPUs de 6-8 GB (RTX 4060 Ti 16 GB, RTX 3070 Ti 8 GB); no se han publicado mediciones de latencia ni throughput en hardware de consumo.
- Opciones de despliegue: el modelo usa `transformers` como librería; para GRPO con vLLM el autor empleó vLLM en H200. No se han publicado guías de despliegue con llama.cpp, Ollama o TGI, aunque al ser un safetensors estándar de 2,2B su conversión a GGUF es factible con herramientas estándar.
- Restricción importante: el agente requiere un sandbox Python dedicado (el autor usó workers aislados `uid 61000+` con seccomp para bloquear red). Para reproducir el comportamiento hay que reproducir ese entorno, no basta solo con servir el modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Recompensa media en `SmolDataEnvs@v1.1` eval_verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **`Sor0ush/qwen3.5-2b-async-grpo-filtered-ep1`** (este) | 2,21 B | `max_model_len=65536` (entrenamiento) | 0,4365 (213/488) | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | 2,21 B | no disponible | 0,1701 (83/488) | Apache 2.0 | Hugging Face |
| `Sor0ush/qwen3.5-2b-async-grpo-filtered` (2 épocas) | 2,21 B | `max_model_len=65536` (entrenamiento) | 0,2582 (126/488) | Apache 2.0 (heredada) | Hugging Face |

No se dispone de comparativa frente a otros agentes de análisis de datos tabulares de tamaño similar; no disponible.

## Limitaciones y advertencias

- Entrenado con un modo de razonamiento desactivado (`enable_thinking=False`); activar etiquetas think en inferencia puede degradar el comportamiento respecto al evaluado.
- El entrenamiento fue de una sola época con 48 pasos: el autor documenta que 2 épocas produjeron deriva (entropía de política media 0,213 frente a 0,518 en esta versión), pero esta única época también puede presentar sobre-filtrado hacia el subconjunto de tareas conservadas.
- Tareas de dificultad alta siguen con recompensa de 0,2647 (36/136), muy lejos de las medias (0,4000) y fáciles (0,9028); el agente no resuelve la mayoría de casos difíciles.
- Cobertura lingüística no documentada; la model card no declara idiomas soportados y no se ha publicado evaluación en castellano.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado explícitamente; el agente emite `submit_answer` con un único valor, lo que restringe la superficie de inventiva numérica, pero el valor puede estar basado en razonamiento erróneo.
- El despliegue real requiere implementar el entorno `data_analysis_env` de OpenEnv (o un equivalente) con sandbox Python por sesión; el aislamiento con seccomp y `uid 61000+` es responsabilidad del operador, no del modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones estándar de atribución y aviso de cambios.
- La cuantización a 4 y 8 bits no está publicada y tampoco evaluada; no hay garantías de comportamiento equivalente a float32.
- El repo no incluye tokenizador ni plantilla de chat específicos citados en la model card; el pipeline declarado (`image-text-to-text`) sugiere que el modelo conserva la entrada multimodal de Qwen3.5-2B, pero no se documenta cómo afecta al entrenamiento tabular.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sor0ush/qwen3.5-2b-async-grpo-filtered-ep1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo comparado (2 épocas): https://huggingface.co/Sor0ush/qwen3.5-2b-async-grpo-filtered
- Dataset: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs
- TRL (AsyncGRPOTrainer): https://github.com/huggingface/trl
- OpenEnv: https://github.com/openenv/OpenEnv
- Curso Training Agents: https://huggingface.co/learn/training-agents-course
