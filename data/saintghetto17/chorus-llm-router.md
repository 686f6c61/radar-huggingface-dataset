# Saintghetto17/chorus-llm-router

## Resumen

CHORUS-Router es un modelo de decisión especializado en enrutamiento entre modelos de lenguaje (LLM routing). Lo desarrolla Saintghetto17 y se distribuye bajo licencia Apache 2.0. No genera texto ni responde preguntas: su única función es leer el enunciado de una tarea y estimar la probabilidad `p_small_solves` de que un modelo pequeño la resuelva en el primer intento. A partir de esa probabilidad aplica una regla de umbral y devuelve `lite` (modelo pequeño) o `hard` (modelo fuerte o pipeline de fusión).

El modelo parte del checkpoint Cloudflare/clef-flash y se ha afinado sobre un backbone Qwen3.5-9B con una cabeza de decisión específica. Cuenta con 9.409.813.744 parámetros (9,4 mil millones) y un tamaño de repositorio de 19,1 GB en safetensors. La inferencia es una única pasada forward, lo que se traduce en fracciones de segundo en una GPU con unos 20 GB de memoria.

Su relevancia actual radica en el coste: en productos donde convive un modelo barato y otro caro, enviar todas las tareas al modelo fuerte es caro y enviarlas todas al pequeño degrada la calidad. CHORUS-Router aprende a predecir el éxito del modelo pequeño y a derivar solo los casos difíciles, sin necesidad de invocar a ningún modelo durante la decisión. El checkpoint se entrenó prediciendo el éxito de Qwen3.6-35B-A3B y se aplicó sin reentrenamiento a un par distinto (Qwen3-235B-A22B-2507 frente a GPT-5) en LLMRouterBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone Qwen3.5-9B y cabeza de decisión clef-flash |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona límites de longitud de entrada en `decision_model.json`, sin cifra) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado con benchmarks en inglés y ruso, entre otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 9,4 mil millones de parámetros construido sobre el backbone Qwen3.5-9B, al que se añade una cabeza de decisión procedente de Cloudflare/clef-flash. La tarea se formula como una pregunta de clasificación binaria: "¿resolverá el modelo pequeño esta tarea?". La salida es una probabilidad que se compara con un umbral almacenado en `decision_model.json`. El backbone y la cabeza se afinaron de forma completa con AdamW durante 1,5 épocas, con learning rate de 1e-5 para el backbone y 1e-4 para la cabeza. Se seleccionó el paso 350 y el umbral sobre el conjunto de validación.

El conjunto de entrenamiento consta de 10.296 tareas y 2.576 de validación, extraídas de 19 benchmarks públicos con partición 80/20 estratificada por etiqueta. Las etiquetas las genera el verificador propio de cada benchmark (tests, respuesta de referencia o comprobación de restricciones) y registran si Qwen3.6-35B-A3B resolvió la tarea al primer intento; la tasa global de resolución fue del 64%. Los grupos cubren tareas agénticas (MLCB Pro, BIRD-SQL en PostgreSQL y SQLite, SWE-bench Pro/Verified/Multilingual, LiveSQLBench, SpreadsheetBench v2, PatchEval, 1C-bench, SkillsBench, Terminal-Bench 2.1), agentes de oficina (Cowork Bench), conocimiento y razonamiento (MMLU en ruso, MMLU-Pro en inglés, MATH-500, GPQA-Diamond, HumanEval+) y seguimiento de instrucciones (IFBench). Para las tareas de conocimiento y razonamiento, la entrada del router es la pregunta sin los ejemplos few-shot del benchmark.

## Capacidades

- Predicción de éxito de un modelo pequeño sobre una tarea dada, expresada como probabilidad `p_small_solves`.
- Clasificación binaria de dificultad mediante regla de umbral configurable (`lite` frente a `hard`).
- Decisión en una sola pasada forward, sin generación de texto ni llamadas a otros modelos.
- Umbral ajustable por despliegue, tanto en `decision_model.json` como en la configuración del router (`router/config/router.json`); un umbral mayor deriva más tareas a `hard`.
- Funcionamiento como servicio HTTP mediante `POST /route` y como imagen Docker.
- Transferencia a pares de modelos distintos del par de entrenamiento sin reentrenamiento, según la evaluación en LLMRouterBench.
- Soporte de límites de longitud de entrada definidos en el checkpoint (campos que no deben modificarse).
- No dispone de tool calling, agentes, visión, audio ni modo de razonamiento extendido: es exclusivamente un modelo de decisión.

## Casos de uso

- Enrutamiento coste-calidad en producción: la aplicación envía cada petición al router, que devuelve `lite` o `hard` según la probabilidad estimada; con ello se evita ejecutar el modelo caro en tareas que el pequeño resuelve, reduciendo coste por consulta.
- Plataformas tipo OpenRouter o Cursor: el router permite seleccionar dinámicamente entre el modelo del pool y uno más fuerte sin cambiar el código de la aplicación, ya que solo consume la etiqueta de decisión.
- Cascadas de modelos (estilo FrugalGPT): integrar el router como primer escalón para decidir si se invoca directamente el modelo fuerte o se intenta primero el pequeño, con el umbral como palanca de ajuste entre coste y latencia.
- Atención al cliente automatizada: clasificar consultas entrantes según su dificultad para dirigir las triviales a un modelo ligero y las complejas (multipaso, con restricciones) a uno mayor, manteniendo la calidad percibida.
- Pipelines de generación de código y SQL: usar el router para decidir si una consulta BIRD-SQL, un parche de SWE-bench o una tarea de Terminal-Bench se resuelve con el modelo pequeño, dado que el entrenamiento incluye estos benchmarks con tasas de resolución conocidas.
- Control de presupuesto en agentes multi-paso: en flujos con muchas subtareas, aplicar el router a cada subtarea para reservar el modelo fuerte solo a los pasos con baja probabilidad de éxito del modelo ligero.
- Evaluación y monitorización de pools de modelos: desplegar el router como servicio interno para medir qué fracción del tráfico cae en `hard` y calibrar el umbral según objetivos de coste y calidad.

## Benchmarks y rendimiento

La model card no presenta una tabla de benchmarks del router con métricas como precisión, AUC o acierto de enrutamiento. Sí se documenta la composición del conjunto de entrenamiento y validación y la tasa de resolución del modelo pequeño de referencia (Qwen3.6-35B-A3B) por benchmark:

| Grupo | Benchmark | Train | Val | Resuelto por Qwen3.6-35B-A3B |
|---|---|---:|---:|---:|
| Agéntico | MLCB Pro | 2.181 | 545 | 51% |
| | BIRD-SQL (PostgreSQL) | 1.226 | 308 | 65% |
| | BIRD-SQL (SQLite) | 1.226 | 308 | 67% |
| | SWE-bench Pro | 584 | 145 | 46% |
| | SWE-bench Verified | 400 | 100 | 70% |
| | SWE-bench Multilingual | 240 | 60 | 63% |
| | LiveSQLBench (SQLite) | 215 | 54 | 44% |
| | SpreadsheetBench v2 | 193 | 48 | 8% |
| | PatchEval | 182 | 46 | 30% |
| | 1C-bench | 160 | 40 | 30% |
| | SkillsBench | 64 | 16 | 44% |
| | Terminal-Bench 2.1 | 61 | 16 | 56% |
| Agentes de oficina | Cowork Bench | 374 | 93 | 46% |
| Conocimiento y razonamiento | MMLU (RU) | 1.140 | 285 | 89% |
| | MMLU-Pro (EN) | 1.120 | 280 | 85% |
| | MATH-500 | 400 | 100 | 93% |
| | GPQA-Diamond | 159 | 39 | 64% |
| | HumanEval+ | 131 | 33 | 94% |
| Seguimiento de instrucciones | IFBench | 240 | 60 | 53% |
| Total | 19 benchmarks | 10.296 | 2.576 | 64% |

En LLMRouterBench, la evaluación del router se realiza sobre dos conjuntos con su propia línea base de GPT-5. El conjunto descrito en la información disponible corresponde a 8 benchmarks y 11.390 consultas, tras eliminar 1.056 consultas cuya pregunta normalizada coincide con los datos de entrenamiento o validación del router (AIME: 60; ArenaHard: 750; y otros benchmarks cuyo detalle no está completo en la información proporcionada). El par evaluado es Qwen3-235B-A22B-2507 frente a GPT-5, sin reentrenamiento del router. No se han publicado en la información disponible los valores numéricos de rendimiento del router en esta evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 20 GB según la model card para una pasada forward en GPU; el repositorio ocupa 19,1 GB en safetensors.
- GPU recomendadas: cualquier GPU con al menos 20 GB de memoria, como A100 (40 GB o 80 GB), H100, L40S o RTX 4090 (24 GB).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y previsiblemente en GPUs con 24 GB o más; no cabe en GPUs de 16 GB sin cuantización, y no se documentan cuantizaciones.
- Opciones de despliegue: el motor de inferencia propio del repositorio CHORUS (`python -m router.cli`, servidor HTTP `POST /route` e imagen Docker). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: una tarea es una única pasada forward, "una fracción de segundo" en GPU con unos 20 GB; no se publican cifras de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CHORUS-Router | Modelo de decisión (router) | 9,4 mil millones | no disponible | Apache 2.0 | Hugging Face + GitLab del proyecto |
| RouteLLM | Router basado en clasificador | no disponible | no disponible | no disponible | Repositorio público (citado en LLMRouterBench) |
| HybridLLM | Estrategia de enrutamiento | no disponible | no disponible | no disponible | Citado como configuración en LLMRouterBench |
| FrugalGPT | Cascada de modelos | no disponible | no disponible | no disponible | Citado como configuración en LLMRouterBench |

La model card sitúa a CHORUS-Router frente a RouteLLM, HybridLLM y FrugalGPT en LLMRouterBench, con el mismo par de modelos en el caso de HybridLLM y FrugalGPT, y Gemini 2.5 Flash frente a GPT-5 en RouteLLM. No se dispone de los resultados numéricos comparativos en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo no genera respuestas: solo devuelve una decisión de enrutamiento; requiere una aplicación externa que invoque al modelo seleccionado.
- El repositorio contiene únicamente los pesos; el motor de inferencia vive en el repositorio CHORUS (rama `english_release`), lo que añade una dependencia de despliegue.
- La calibración se realizó prediciendo el éxito de Qwen3.6-35B-A3B; su transferencia a otros modelos pequeños no está garantizada y la model card solo documenta una aplicación sin reentrenamiento a un par distinto.
- Riesgo de descalibración si cambia el modelo pequeño del pool o la distribución de tareas respecto a los 19 benchmarks de entrenamiento.
- Los campos de `decision_model.json` relativos a la pregunta de enrutamiento, opciones de respuesta y límites de longitud no deben modificarse, ya que el modelo se entrenó con ellos; alterarlos invalida la calibración.
- No se documentan sesgos conocidos, tasas de alucinación (no aplica generación de texto) ni comportamiento multilingüe más allá de la presencia de MMLU en ruso y benchmarks en inglés en el entrenamiento.
- No se publican métricas de precisión del router ni resultados numéricos en LLMRouterBench, lo que dificulta evaluar su calidad antes del despliegue.
- El umbral por defecto se seleccionó sobre el conjunto de validación; en producción conviene recalibrarlo según el coste relativo de cada modelo y los requisitos de calidad.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Cloudflare/clef-flash y del backbone Qwen3.5-9B para el despliegue completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Saintghetto17/chorus-llm-router
- Fichero de configuración de decisión: https://huggingface.co/Saintghetto17/chorus-llm-router/blob/main/decision_model.json
- Repositorio CHORUS (rama english_release): https://gitlab.ai.cloud.ru/rnd-nlp/chorus/-/tree/english_release
- Motor de inferencia del router: https://gitlab.ai.cloud.ru/rnd-nlp/chorus/-/tree/english_release/router
- Configuración del router: https://gitlab.ai.cloud.ru/rnd-nlp/chorus/-/blob/english_release/router/config/router.json
- Receta de entrenamiento: https://gitlab.ai.cloud.ru/rnd-nlp/chorus/-/tree/english_release/recipes/train_router
- Evaluación en LLMRouterBench: https://gitlab.ai.cloud.ru/rnd-nlp/chorus/-/tree/english_release/recipes/llmrouterbench
- Consultas con puntuaciones del router (CSV): https://gitlab.ai.cloud.ru/rnd-nlp/chorus/-/blob/english_release/recipes/llmrouterbench/queries.csv
- LLMRouterBench (repositorio): https://github.com/ynulihao/LLMRouterBench
- Paper LLMRouterBench: https://arxiv.org/abs/2601.07206
- Paper de referencia adicional: https://arxiv.org/abs/2406.18665
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
