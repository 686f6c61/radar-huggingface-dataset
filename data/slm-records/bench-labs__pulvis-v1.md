# SLM-Records/bench-labs__pulvis-v1

## Resumen

pulvis-v1 es un modelo de lenguaje causal (decoder-only) de 2,96 millones de parámetros entrenado desde cero sobre 20.000 millones de tokens por el usuario de Hugging Face SLM-Records. Es un modelo base (no instruido) orientado a generación de texto, con licencia Apache 2.0 y soporte exclusivo de inglés. Su interés radica en ser un ejercicio de entrenamiento a escala muy reducida con decisiones de datos y arquitectura documentadas de forma inusualmente detallada.

El modelo destaca en el campo de los modelos por debajo de 3M de parámetros en el Open SLM Leaderboard, donde obtuvo una puntuación de índice de 7,85 en el momento de su publicación (5,35 en el índice de inteligencia actual del tablero). Su rasgo diferencial es el rendimiento aritmético: la segunda fase de decaimiento del learning rate se dedicó a problemas matemáticos de primaria (OpenMathInstruct-2 y Orca-Math), lo que elevó ArithMark-2 de 32,6 a 47,9.

Es relevante ahora como referencia reproducible para investigación sobre escalado, mezclas de datos en la fase de decaimiento y evaluación honesta de modelos diminutos, donde los márgenes entre modelos son del orden del ruido estadístico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (custom_code) |
| Parametros totales | 2.962.240 (2,96M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Modelo causal decoder-only de 2,96M de parámetros con código personalizado (`custom_code`), entrenado desde cero sobre 20.000 millones de tokens. La model card menciona que las ablaciones previas (unas 30 ejecuciones de 0,5B a 3B tokens, la mayoría en una RTX 5080) compararon tokenizadores, anchuras, reutilización de capas, optimizadores, variantes de atención y mezclas de datos, evaluadas por bits por byte de validación. Los datos de preentrenamiento provienen de FinePhrase, FineWeb-Edu, DCLM-Baseline-1.0, FineMath, OpenMathInstruct-2 y Orca-Math-Word-Problems-200k.

El entrenamiento usó un esquema warmup-stable-decay. Durante la fase estable las puntuaciones apenas se movieron (HellaSwag ~27,6 en todos los checkpoints); casi todo el progreso ocurrió en el decaimiento del learning rate. La primera ejecución completa, con una mezcla matemática pesada de FineMath y OpenMathInstruct-2, llegó a 6,60. Repetir el decaimiento desde los mismos pesos pre-decaimiento, sustituyendo la porción matemática por problemas de primaria (mitad GSM8K de OpenMathInstruct-2 y Orca-Math), llevó ArithMark-2 de 32,6 a 47,9 con los benchmarks generales estables. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto en inglés en modo zero-shot como modelo base (no instruido, sin plantilla de chat).
- Tarea principal de continuación de texto y evaluación en comprensión lectora básica (HellaSwag, ARC).
- Razonamiento aritmético elemental, reforzado explícitamente en la fase final de entrenamiento.
- No dispone de tool calling, function calling ni modo de razonamiento explícito (etiquetas think).
- No dispone de capacidades de visión, audio ni multimodalidad.
- Sin capacidades de agente ni razonamiento multi-paso documentadas.

## Casos de uso

- Investigación sobre mezclas de datos en la fase de decaimiento: pulvis-v1 documenta con detalle cómo un cambio en el 25% final del entrenamiento movió ArithMark-2 de 32,6 a 47,9, lo que permite reproducir y comparar experimentos sobre datos de decaimiento.
- Benchmarking reproducible de modelos diminutos: al publicar pesos en float32, comandos de evaluación y resultados en splits de test y de entrenamiento, sirve como referencia para calibrar la evaluación de modelos sub-3M y medir el ruido del tablero.
- Pruebas de infraestructura de entrenamiento a baja escala: con ablaciones de 0,5B a 3B tokens ejecutadas en una RTX 5080, es un caso de prueba realista para validar pipelines de entrenamiento desde cero.
- Estudio de escalado y tokenización: las comparaciones documentadas de tokenizadores y anchuras en ~30 ejecuciones ofrecen datos de partida para investigar el umbral de parámetros donde emergen capacidades.
- Docencia y formación en ML: su tamaño (repo de 0,1 GB) permite inspeccionar el código personalizado y la configuración de entrenamiento en hardware de consumo.
- Comparación de benchmarks a escala mínima: las mediciones en los splits de entrenamiento (39.905 ítems de HellaSwag, 16.113 de PIQA, 4.239 de ARC, 2.500 de ArithMark-2) dan una base estadísticamente más estable que los splits de test para contrastar modelos pequeños.
- Generación de texto en inglés como línea base: por su licencia Apache 2.0 y su tamaño, sirve como modelo de referencia o experimento educativo, aunque no para aplicaciones de producción.

## Benchmarks y rendimiento

Evaluación zero-shot sobre los pesos públicos, backend `hf` de lm-evaluation-harness y script oficial de ArithMark-3, en float32:

| Benchmark | Metrica | Resultado |
|---|---|---:|
| HellaSwag | acc_norm | 27,91 |
| ARC-Easy | acc_norm | 31,61 |
| ARC-Challenge | acc_norm | 22,27 |
| PIQA | acc_norm | 55,93 |
| ArithMark-3 | acc_norm | 36,90 |
| ArithMark-2 | acc | 48,04 |
| ArithMark-4 (ejecutado por el tablero) | acc_norm | 26,74 |
| Open SLM Index en publicación | — | 7,85 |
| Intelligence Index (actual) | — | 5,35 |

Comparativa en el campo sub-3M (cifras publicadas por el tablero a 30 de septiembre de 2026):

| Modelo | Parametros | Index en publicacion | Intelligence Index ahora |
|---|---:|---:|---:|
| pulvis-v1 | 2,96M | 7,85 | 5,35 |
| Ember-2 | 2,96M | 7,21 | 4,61 |
| ZeroS-Micro-v1.0 | 2,87M | 6,49 | 3,49 |
| Sol Nano | 2,90M | 6,07 | 3,50 |
| BananaMind-2-Micro | 2,93M | 6,01 | 3,59 |
| Ember | 2,87M | 5,94 | 3,46 |
| CMA-1M-Mini | 0,96M | 5,78 | 3,67 |

Comparativa controlada en splits de entrenamiento (mismo código y prompts):

| Modelo | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | ArithMark-2 | Index (HS, ARC, PIQA) |
|---|---:|---:|---:|---:|---:|---:|
| Ember-2 | 27,59 | 31,87 | 22,28 | 54,76 | 27,92 | 5,25 |
| pulvis-v1 | 27,85 | 30,66 | 21,86 | 54,51 | 48,04 | 4,84 |

## Requisitos de hardware

- VRAM estimada para inferencia en float32: ~12 MB de pesos; el modelo cabe holgadamente en cualquier GPU, CPU o incluso entorno embebido.
- GPU recomendadas: no requiere GPU dedicada; cualquier RTX o incluso CPU es suficiente para inferencia. Para entrenamiento, la model card cita una RTX 5080 como hardware de las ablaciones.
- Cabe en cualquier GPU de consumo, incluida la gama más baja y GPUs integradas.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere el código personalizado); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Index en publicacion | Intelligence Index | Licencia |
|---|---:|---:|---:|---|
| pulvis-v1 | 2,96M | 7,85 | 5,35 | Apache 2.0 |
| Ember-2 | 2,96M | 7,21 | 4,61 | no disponible |
| ZeroS-Micro-v1.0 | 2,87M | 6,49 | 3,49 | no disponible |
| Sol Nano | 2,90M | 6,07 | 3,50 | no disponible |

En la comparativa controlada en splits de entrenamiento, Ember-2 supera a pulvis-v1 en conocimiento general dentro del ruido (Index 5,25 frente a 4,84), mientras que pulvis-v1 es muy superior en aritmética (ArithMark-2: 48,04 frente a 27,92, con azar en 25).

## Limitaciones y advertencias

- Con 2,96M de parámetros, todos los benchmarks están solo unos puntos por encima del azar; la card advierte de aproximadamente 0,8 de ruido de muestreo en el Index por evaluación.
- La ventaja de 0,64 sobre Ember-2 está dentro del ruido estadístico; parte proviene de una muestra favorable en el test de PIQA (55,93 en test frente a 54,51 en el split de entrenamiento).
- Es un modelo base sin ajuste de instrucciones: no responde fiablemente a preguntas directas ni a plantillas de chat.
- Solo inglés; sin soporte multilingüe.
- Riesgo alto de alucinación y de generación incoherente fuera de tareas muy acotadas por su escala.
- La longitud de contexto no está documentada, lo que impide planificar usos con entradas largas.
- Requiere `trust_remote_code=True` por su código personalizado, lo que implica revisar y ejecutar código no estándar.
- La licencia Apache 2.0 permite uso comercial, pero la viabilidad práctica en producción es muy limitada por las capacidades del modelo.
- La pérdida menor en la segunda fase de decaimiento no es comparable en igualdad de condiciones, ya que la aritmética resuelta es más fácil de predecir que texto web.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/bench-labs__pulvis-v1
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Vídeo del modelo: https://huggingface.co/bench-labs/pulvis-v1/resolve/main/pulvis-v1.mp4
- Datasets de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/finephrase, https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu, https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet, https://huggingface.co/datasets/HuggingFaceTB/finemath, https://huggingface.co/datasets/nvidia/OpenMathInstruct-2, https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
