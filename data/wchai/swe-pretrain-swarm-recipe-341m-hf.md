# wchai/swe-pretrain-swarm-recipe-341m-hf

## Resumen

`swe-pretrain-swarm-recipe-341m-hf` es un modelo de lenguaje de 408,2 millones de parámetros totales (341,1 millones no de embedding) desarrollado por Wenhao Chai y entrenado desde cero exclusivamente sobre trazas de agentes de código, sin preentrenamiento general y sin modelo profesor. Forma parte de la línea experimental SWE-PreTrain, cuyo objetivo es evaluar hasta qué punto un modelo pequeño puede adquirir competencias de agente de software (resolución de incidencias, edición de ficheros, invocación de herramientas) cuando el corpus de entrenamiento se restringe a ese dominio.

El modelo realiza una única pasada sobre la mezcla de 21 fuentes de SWE-PreTrain en ventanas de contexto de 32.768 tokens, lo que supone 62,88 mil millones de tokens bajo su propio tokenizador (64,65 mil millones bajo el tokenizador de Llama 3). La receta combina el backbone Inkling 2 (pasada única, sin bucles recurrentes) con una serie de trucos validados por el enjambre SWE-PreTrain: atención por bandas dividida, SmearGate, cabeza `lm_head` independiente, escalas por subcapa, MLP con softcap y una proporción 5:1 entre atención deslizante y atención completa.

Este repositorio es la versión en formato `transformers` del checkpoint original `wchai/swe-pretrain-swarm-recipe-341m` (que contiene `model.pt` y kernels rápidos). Incluye código de inferencia autocontenido en PyTorch puro, sin kernels personalizados ni caché KV, lo que lo hace útil como referencia reproducible de la receta más que como modelo listo para producción. Su relevancia actual radica en ser un punto de datos sobre el entrenamiento de agentes de código a pequeña escala y con cómputo limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone Inkling 2, pasada única sin bucle), atención por bandas dividida, proporción 5:1 deslizante/completa |
| Parametros totales | 408.208.385 |
| Parametros activos | no disponible (no es MoE) |
| Parametros no de embedding | 341,1 M |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible (entrenado sobre trazas de código, presumiblemente inglés técnico) |
| Licencia | MIT (pesos); código de modelado derivado de Inkling 2 bajo Apache-2.0 |
| Formato de pesos | safetensors (float32), código de modelado `modeling_swe_pretrain.py` |
| Tokenizador | BPE a nivel de byte, 32.768 tokens |
| Pasos de entrenamiento | 59.971 |
| Repo | 1,6 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only basado en el backbone Inkling 2 en configuración de pasada única (sin bucle recurrente). Sobre esa base se aplican las innovaciones de la receta swarm: atención por bandas dividida (split band attention), SmearGate, una cabeza de lenguaje independiente (`lm_head` separada del embedding), escalas aprendidas por subcapa, MLP con softcap y una mezcla de atención deslizante y atención completa en proporción 5:1. El tokenizador es un BPE a nivel de byte de 32.768 entradas.

El entrenamiento se realizó desde cero, sin preentrenamiento general y sin destilación de un profesor, sobre una única pasada a la mezcla de 21 fuentes de SWE-PreTrain en ventanas de 32.768 tokens, totalizando 62,88 mil millones de tokens bajo su tokenizador. No se menciona en la información disponible el uso de RLHF, DPO ni ajuste por preferencias. El checkpoint se guarda en float32 tras 59.971 pasos. La implementación publicada en este repositorio es PyTorch puro, sin kernels personalizados ni caché KV, por lo que la generación recalcula la secuencia completa en cada paso.

## Capacidades

- Generación de texto en el formato de chat de SWE-PreTrain (etiquetas tipo Llama 3: `start_header_id`, `end_header_id`, `eot_id`).
- Razonamiento orientado a tareas de ingeniería de software: interpretación de instrucciones sobre tests que fallan y propuesta de parches.
- Emisión de llamadas a herramientas en formato JSON, con argumentos estructurados (el modelo se evalúa precisamente en la perplejidad de esos argumentos).
- Comportamiento de agente de un solo turno orientado a edición de código y ejecución de comandos.
- Capacidad multilingüe: no disponible; el entrenamiento se limita a trazas de código.
- Modo de razonamiento explícito (thinking): no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Investigación sobre entrenamiento de agentes de código a pequeña escala: sirve como referencia reproducible para estudiar qué aprende un modelo de 341 M de parámetros cuando solo ve trazas de agente, sin preentrenamiento general. Adecuado por su licencia MIT y su receta documentada.
- Generación de parches en entornos de test controlados: dado un mensaje de fallo de test y el contexto del repositorio, el modelo puede proponer una edición; útil para experimentos de evaluación tipo SWE-bench con supervisión humana.
- Estudio de formatos de llamada a herramientas: el modelo emite argumentos JSON de tool calls y se puede usar para analizar la calidad de esa estructura frente a modelos mayores.
- Baseline en pipelines de investigación de agentes: al ser un checkpoint pequeño y de licencia permisiva, encaja como línea base para comparar técnicas de atención o tokenización en tareas de código.
- Prototipado de asistentes de revisión de código en local: con 408 M de parámetros y pesos en float32, se puede ejecutar en una GPU de consumo para experimentos internos, aunque sin caché KV la latencia es alta.
- Docencia y divulgación: ejemplo didáctico de entrenamiento desde cero con receta completa (tokenizador, mezcla de datos, trucos arquitectónicos) y código de inferencia legible.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Dev AgenticBPB (495 sesiones Dev, bits por byte UTF-8 en argumentos JSON de tool calls, menor es mejor) | 0,0864 |
| SWE-bench Verified, subset91 (pass@1, una tentativa por tarea a temperatura 0,7) | 23 / 91 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan aproximadamente 1,6 GB; con activaciones en bfloat16 en CUDA y contexto de 32.768 tokens, el consumo adicional depende de la longitud de secuencia y del batch.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para contextos cortos; para contexto completo de 32.768 tokens se recomienda una GPU con 16 GB o más (RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más para secuencias moderadas (RTX 3060 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y el módulo `modeling_swe_pretrain.py`; el checkpoint original `model.pt` se carga con `swe_pretrain.models` desde el repositorio de código (con kernels rápidos). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica; la ausencia de caché KV implica que la generación recalcula la secuencia completa en cada paso, lo que penaliza la latencia en secuencias largas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| swe-pretrain-swarm-recipe-341m-hf | 408,2 M totales (341,1 M no embedding) | 32.768 | Entrenado desde cero solo con trazas de agente de código | MIT | Hugging Face (este repo) y checkpoint original |
| Modelos de código pequeños convencionales (p. ej. variantes de 350-500 M) | ~350-500 M | Variable, típicamente 2k-16k | Preentrenamiento general + código | Variable | Hugging Face |
| Modelos de agente de código de mayor escala | Miles de millones | 32k-128k | Preentrenamiento general + ajuste de instrucciones | Variable | Hugging Face / APIs |

No se dispone en la información proporcionada de resultados comparativos directos con alternativas concretas; la comparación anterior es categórica y no incluye cifras de rendimiento de terceros.

## Limitaciones y advertencias

- Modelo experimental de investigación: entrenado exclusivamente sobre trazas de agente de código, sin preentrenamiento general, por lo que su competencia fuera de ese dominio es muy limitada.
- Riesgo alto de alucinación en código: puede generar parches o llamadas a herramientas plausibles pero incorrectas; requiere validación con tests.
- Sin caché KV: la generación es lenta en secuencias largas y el throughput es bajo para uso interactivo.
- Idiomas: no se documenta soporte multilingüe; el modelo está orientado a instrucciones técnicas en inglés.
- Sin cuantizaciones publicadas: solo se ofrecen pesos en float32, lo que limita el despliegue en hardware muy restringido.
- Formato de chat específico: requiere el formato de SWE-PreTrain; un uso fuera de ese formato degrada la calidad.
- Licencia MIT para los pesos, pero el código de modelado deriva de Inkling 2 bajo Apache-2.0; conviene revisar ambas licencias antes de uso comercial.
- Sin datos de sesgos: no se han publicado evaluaciones de sesgo, toxicidad o seguridad.
- Fecha de creación futura (2026) en los metadatos: verificar la procedencia y vigencia del repositorio antes de integrarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/wchai/swe-pretrain-swarm-recipe-341m-hf
- Checkpoint original: https://huggingface.co/wchai/swe-pretrain-swarm-recipe-341m
- Blog: https://wenhaochai.com/blogs/swe-pretrain.html
- Experimentos: https://wenhaochai.com/exps/swe-pretrain.html
- Código y datos: https://github.com/wenhaochai/swe-pretrain
- Foro del proyecto: https://github.com/wenhaochai/swe-pretrain-swarm
