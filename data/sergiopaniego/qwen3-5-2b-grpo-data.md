# sergiopaniego/Qwen3.5-2B-GRPO-Data

## Resumen

Qwen3.5-2B-GRPO-Data es un ajuste fino por refuerzo del modelo Qwen/Qwen3.5-2B, desarrollado por sergiopaniego y publicado en Hugging Face bajo licencia Apache 2.0. El modelo ha sido entrenado con GRPO (Group Relative Policy Optimization) durante 120 pasos sobre tareas de análisis de datos del dataset SmolDataEnvs, dentro del entorno `data_analysis_env` de OpenEnv, utilizando las herramientas `run_python` y `submit_answer`. Se trata, por tanto, de un "experto RL" especializado en resolución de tareas de análisis de datos mediante uso de herramientas.

El modelo forma parte de una metodología más amplia de entrenamiento recogida en el ejemplo `mopd_environments` de TRL, que entrena un experto RL por cada entorno de OpenEnv y luego los fusiona en un único agente mediante MOPD (Multi-Objective Policy Distillation). Este repositorio contiene únicamente el experto de datos, no el agente fusionado.

Con 2.213.241.664 parámetros totales y un tamaño de repositorio de 4,4 GB, es un modelo compacto orientado a despliegue eficiente. Aunque la pipeline declarada es `image-text-to-text`, el propio autor indica que las tareas son exclusivamente de texto y recomienda servirlo como modelo de lenguaje con la opción `--language-model-only` de vLLM. Su relevancia radica en demostrar cómo el RL con entornos verificables mejora capacidades concretas (análisis de datos y código) en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), ajuste fino con GRPO |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de aproximadamente 2.200 millones de parámetros. Sobre esa base se aplica un ajuste fino con GRPO durante 120 pasos, usando el ejemplo `mopd_environments` de TRL. El entrenamiento se realiza en el entorno `data_analysis_env` de OpenEnv sobre tareas de análisis de datos del dataset SmolDataEnvs. El modelo dispone de dos herramientas: `run_python`, para ejecutar código, y `submit_answer`, para entregar la respuesta final. La función de recompensa es binaria: 1 si la respuesta enviada mediante `submit_answer` es correcta y 0 en caso contrario.

Un detalle técnico relevante es que el entrenamiento se realizó con el modo de razonamiento desactivado (`enable_thinking=False`). El autor indica que los prompts, las herramientas y el límite de turnos empleados durante el entrenamiento están disponibles en los scripts del ejemplo. El comando de entrenamiento publicado usa `hf jobs uv run` con sabor `a100-large` y un tiempo límite de 6 horas.

## Capacidades

- Análisis de datos mediante ejecución de código Python a través de la herramienta `run_python`.
- Entrega estructurada de respuestas mediante la herramienta `submit_answer`.
- Uso de herramientas (tool calling) en un bucle agéntico de múltiples pasos, con límite de turnos.
- Generación de código Python, con mejora medida en el benchmark MBPP.
- Razonamiento multi-paso orientado a resolución de tareas verificables.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento (thinking): el modelo fue entrenado con thinking desactivado.

## Casos de uso

- Análisis de datos automatizado: el modelo puede recibir una tarea de análisis sobre un conjunto de datos, escribir y ejecutar código Python con `run_python` para calcular la respuesta y entregarla con `submit_answer`. Es adecuado porque fue entrenado específicamente con esta recompensa binaria.
- Automatización de cálculos verificables en pipelines de datos: se puede integrar como paso de resolución de preguntas analíticas donde la corrección se valida automáticamente, aprovechando su entrenamiento con recompensa objetiva.
- Generación y ejecución de scripts de Python en entornos controlados: útil para tareas de scripting donde el modelo puede iterar sobre el resultado de la ejecución del código antes de responder.
- Componente de un agente mayor por destilación (MOPD): este experto puede emplearse como profesor o como módulo especializado dentro de la metodología de fusión de expertos descrita en el ejemplo de TRL.
- Evaluación de metodologías de RL: sirve como referencia reproducible para estudiar el efecto de GRPO sobre tareas de análisis de datos en modelos de ~2B.
- Prototipado en hardware modesto: por su tamaño compacto, permite experimentar con flujos agénticos de tool use sin grandes inversiones en infraestructura.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados con `evaluate.py` sobre 61 tareas de SmolDataEnvs `eval_verified` (16 ejecuciones cada una, proporción de respuestas correctas) y 257 problemas de MBPP `sanitized` test (2 ejecuciones cada uno, proporción de tests ocultos superados). Ninguno de los dos conjuntos se usó para entrenamiento.

| Modelo | Data analysis | MBPP |
|---|---|---|
| Qwen3.5-2B | 0.191 [0.130, 0.256] | 0.387 [0.342, 0.432] |
| Data expert (este modelo) | 0.247 [0.173, 0.322] | 0.512 [0.464, 0.560] |
| Coding expert | 0.201 [0.136, 0.273] | 0.548 [0.498, 0.600] |
| GRPO en ambos entornos | 0.241 [0.169, 0.315] | 0.576 [0.527, 0.622] |
| MOPD, ambos expertos como profesores | 0.253 [0.178, 0.333] | 0.575 [0.524, 0.624] |
| MOPD, Qwen3.5-9B como profesor | 0.323 [0.227, 0.421] | 0.687 [0.641, 0.732] |

Los intervalos son intervalos bootstrap del 95 %. El experto de datos mejora la base en ambas tareas (de 0.191 a 0.247 en análisis de datos y de 0.387 a 0.512 en MBPP), aunque queda por debajo del experto de código en MBPP y del agente fusionado con profesor de 9B en ambas métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2.213 millones de parámetros, en fp16 serían aproximadamente 4,4 GB de pesos, sin contar caché KV ni overhead.
- GPU recomendadas: el entrenamiento se ejecutó en `a100-large`; para inferencia, una GPU con suficiente VRAM para el modelo en el formato elegido.
- Cabe en GPU de consumo: no confirmado en la información disponible, aunque el tamaño de parámetros es compatible con GPUs de consumo modernas en precisión reducida.
- Opciones de despliegue: el autor recomienda vLLM con `vllm serve sergiopaniego/Qwen3.5-2B-GRPO-Data --language-model-only`. Otras opciones (llama.cpp, Ollama, TGI) no están documentadas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Data analysis | MBPP | Licencia |
|---|---|---|---|---|---|
| Data expert (este modelo) | 2.213 M | no disponible | 0.247 | 0.512 | apache-2.0 |
| Coding expert | no disponible | no disponible | 0.201 | 0.548 | no disponible |
| GRPO en ambos entornos | no disponible | no disponible | 0.241 | 0.576 | no disponible |
| MOPD con Qwen3.5-9B como profesor | no disponible | no disponible | 0.323 | 0.687 | no disponible |

Las alternativas comparadas son variantes del mismo experimento de TRL, no modelos externos independientes. No se dispone de datos de contexto ni de licencia para esas variantes en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado únicamente para tareas de análisis de datos con las herramientas `run_python` y `submit_answer`; su rendimiento fuera de ese dominio no está garantizado.
- Entrenado con thinking desactivado (`enable_thinking=False`); no se debe esperar un modo de razonamiento extendido.
- La recompensa es binaria y depende de la corrección de la respuesta, lo que puede favorecer respuestas orientadas a acertar más que a explicar.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe.
- Aunque la pipeline declarada es `image-text-to-text`, el autor indica que las tareas son solo de texto y recomienda servirlo como modelo de lenguaje; el uso multimodal no está validado.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantías del autor sobre idoneidad para producción.
- Los prompts, herramientas y límite de turnos deben replicarse desde los scripts del ejemplo para obtener el comportamiento esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sergiopaniego/Qwen3.5-2B-GRPO-Data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset SmolDataEnvs: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs
- Ejemplo TRL `mopd_environments`: https://github.com/huggingface/trl/tree/main/examples/mopd_environments
- Script de evaluación: https://github.com/huggingface/trl/tree/main/examples/mopd_environments/evaluate.py
