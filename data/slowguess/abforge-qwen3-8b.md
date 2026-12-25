# SlowGuess/ABForge-Qwen3-8B

## Resumen

ABForge-Qwen3-8B es un modelo de lenguaje de 8.190.735.360 parámetros derivado de Qwen/Qwen3-8B mediante un pipeline de post-entrenamiento SFT seguido de GRPO, desarrollado por el usuario SlowGuess en el marco del trabajo *ABForge: Post-Training for Paper-Grounded Ablation Design*. El modelo resuelve una tarea muy concreta del razonamiento científico: dado el apartado de metodología de un artículo de investigación con su contenido de ablaciones eliminado, propone los objetivos de ablación que el artículo debería investigar y diseña un plan experimental riguroso para cada uno de ellos, todo desde un único checkpoint.

La relevancia del modelo radica en que está especializado en dos tareas encadenadas (identificación de objetivos de ablación y síntesis de experimentos de ablación) y demuestra que un pipeline de dos etapas (SFT y después GRPO guiado por rúbricas) supera a cualquiera de las etapas por separado sobre el modelo base. El entrenamiento se realizó con una mezcla 1:1 de ambas tareas sobre artículos de conferencias de ML, NLP y CV.

La ficha se basa en la información publicada en Hugging Face y en la model card del autor; no hay datos adicionales sobre la arquitectura interna, los idiomas o el hardware de entrenamiento más allá de lo indicado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B); detalles internos no disponibles |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; el autor menciona inferencia en bf16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers; repo de 16,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer de 8.190.735.360 parámetros. Sobre ese checkpoint se aplicó un pipeline de dos etapas: primero un ajuste supervisado (SFT) durante una época completa sobre el corpus ABForge SFT, que da lugar al checkpoint intermedio ABForge-Qwen3-8B-SFT; después un entrenamiento con GRPO guiado por rúbricas de 200 actualizaciones, en el que cada rollout se enruta a la recompensa de su tarea correspondiente mediante el campo `data_source`. El resultado final es este checkpoint.

Los datos provienen del dataset SlowGuess/abforge-data, una tabla con una fila por artículo construida mediante un pipeline semiautomatizado de auditoría en bucle sobre artículos de conferencias de ML, NLP y CV. La mezcla de tareas es 1:1 en ambas etapas. El SFT utiliza `in_sft_task1` (45.961 artículos) e `in_sft_task2` (36.955); el GRPO utiliza `in_rl_task1` e `in_rl_task2` (30.000 artículos cada una, disjuntos del conjunto de SFT). Los artículos del benchmark no llevan marca de entrenamiento, por lo que no pueden filtrarse a ninguna de las dos etapas.

El modelo está entrenado con plantillas de prompt específicas de la liberación de código del autor y produce salidas con estructuras concretas (etiquetas de cierre tipo `</Result>` y `</Proposed_Plan>`), por lo que la evaluación espera esas plantillas y decodificación voraz. No se han publicado detalles sobre el tamaño de la ventana de contexto ni sobre la composición exacta de los datos de entrenamiento (número de tokens, fuentes, filtros de calidad).

## Capacidades

- Generación de texto en inglés orientada a tareas científicas y de razonamiento experimental.
- Identificación de objetivos de ablación a partir de la metodología de un artículo (tarea 1).
- Diseño de planes experimentales de ablación para cada objetivo propuesto (tarea 2).
- Razonamiento multi-paso con estructura de salida controlada mediante etiquetas de cierre (etiquetas de tipo Result y Proposed_Plan).
- Capacidad conversacional declarada (`conversational`) y pipeline de `text-generation`.
- Integración con transformers, text-generation-inference y endpoints compatibles (`endpoints_compatible`).
- Capacidad de seguir plantillas de prompt y formatos de salida definidos por el autor; no se documenta soporte de tool calling, visión, audio ni modo de razonamiento explícito (thinking mode) más allá de lo indicado.

## Casos de uso

- Auditoría de metodologías de artículos científicos: dado el método de un artículo con la sección de ablación eliminada, el modelo propone qué ablaciones debería incluir el estudio y con qué diseño; es adecuado porque fue entrenado específicamente con ese formato de entrada y de salida.
- Apoyo a autores y revisores en la revisión por pares: el modelo puede generar una lista de ablaciones esperadas para contrastar con las que presentan los autores de un manuscrito, sirviendo como lista de comprobación independiente.
- Diseño de experimentos de ablación en proyectos propios: se puede introducir la metodología de un trabajo interno (no publicado) y obtener objetivos de ablación y planes experimentales como punto de partida para el equipo de investigación.
- Generación de rúbricas de evaluación para tareas de razonamiento científico: los planes propuestos pueden servir de base para construir rúbricas o criterios de evaluación en entornos de evaluación de LLMs científicos.
- Investigación sobre post-entrenamiento: el modelo y sus checkpoints intermedios (SFT y RL-only) permiten reproducir y analizar el efecto de cada etapa del pipeline SFT → GRPO, útil para investigadores que estudian métodos de entrenamiento con refuerzo guiado por rúbricas.
- Construcción de bases de datos de experimentos: los planes de ablación generados pueden procesarse y estructurarse para alimentar bases de datos o conjuntos de datos de metodologías experimentales.
- Demostraciones y prototipos en el ámbito de la investigación asistida por IA: el modelo se integra en pipelines de transformers o TGI y permite construir demos que, dada una metodología, muestran propuestas de ablación con estructura fija.

## Benchmarks y rendimiento

La model card publica resultados en Ablation-Eval, una evaluación automática basada en rúbricas y juez LLM (`claude-sonnet-4-6`) sobre 200 artículos (`eval/ablationbench_200.jsonl`). La tarea 1 mide la identificación de objetivos de ablación (`paper_score`) y la tarea 2 la síntesis de experimentos de ablación (`design_score`, multiplicada por 100).

| Modelo | Tarea 1 | Tarea 2 |
|---|---|---|
| Qwen3-8B (base) | 44.4 | 43.4 |
| ABForge-Qwen3-8B-SFT (solo SFT) | 30.7 | 52.2 |
| ABForge-Qwen3-8B-RL (solo RL) | 52.2 | 54.9 |
| ABForge-Qwen3-8B (SFT → GRPO) | 55.9 | 62.4 |

Según el autor, cada etapa por separado es insuficiente: el SFT gana en la tarea 2 a costa de la tarea 1, y el GRPO desde el modelo base se estanca por debajo del pipeline completo. Ejecutar GRPO desde el checkpoint SFT aporta +3.7 en la tarea 1 y +7.5 en la tarea 2 respecto al RL aislado.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8,19 mil millones de parámetros, en bf16 se requiere aproximadamente 16-17 GB de VRAM solo para los pesos, más memoria para el contexto y la sobrecarga de la librería. No se han publicado estimaciones oficiales de VRAM para cuantizaciones de 4 bits u 8 bits.
- GPU recomendadas: no hay recomendaciones publicadas por el autor. Por tamaño, el modelo encaja cómodamente en GPU de 24 GB o superiores (A100, H100, L40S, RTX 4090) en bf16. No se ha publicado información sobre rendimiento en GPU concretas.
- ¿Cabe en GPU de consumo?: en bf16 no cabe en tarjetas de 8-16 GB; en GPU de consumo de 24 GB (RTX 4090) cabe con holgura si se dispone de la memoria adicional para contexto. No se han publicado resultados de cuantizaciones para tarjetas más pequeñas.
- Opciones de despliegue: la model card indica transformers, text-generation-inference y endpoints compatibles; la evaluación de referencia usa `run_inference_local.py` con `--dtype bf16 --device-map auto`. El repositorio no menciona vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Ablation-Eval Tarea 1 / Tarea 2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B (base) | 8,19 mil millones | no disponible | 44.4 / 43.4 | Apache 2.0 | Hugging Face |
| ABForge-Qwen3-8B-SFT | 8,19 mil millones | no disponible | 30.7 / 52.2 | Apache 2.0 | Hugging Face |
| ABForge-Qwen3-8B-RL | 8,19 mil millones | no disponible | 52.2 / 54.9 | Apache 2.0 | Hugging Face |
| ABForge-Qwen3-8B | 8,19 mil millones | no disponible | 55.9 / 62.4 | Apache 2.0 | Hugging Face |

No se dispone de comparación con otros modelos especializados en diseño de ablaciones científicas en la información proporcionada; los únicos modelos comparables documentados son el modelo base y los checkpoints intermedios del mismo autor.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado exclusivamente en inglés; no se declara soporte de otros idiomas.
- El entrenamiento con plantillas de prompt y estructuras de salida concretas implica que el modelo puede degradar su rendimiento si se usa con prompts o formatos diferentes a los de la liberación de código del autor; la evaluación de referencia requiere decodificación voraz y etiquetas de cierre específicas.
- El modelo está especializado en una tarea muy concreta (diseño de ablaciones a partir de metodologías); no se han evaluado capacidades generales de razonamiento, código o matemáticas, y no hay benchmark estándar que las mida.
- Riesgo de alucinación en la propuesta de objetivos de ablación y planes experimentales: el modelo puede generar justificaciones o experimentos plausibles pero incorrectos o inexistentes; la model card no documenta mitigaciones específicas.
- El SFT aislado mejora la tarea 2 pero empeora la tarea 1 respecto al base (de 44.4 a 30.7), lo que sugiere que los checkpoints intermedios tienen comportamientos desbalanceados; para uso final se recomienda el checkpoint completo SFT → GRPO.
- Licencia Apache 2.0: permite uso comercial y modificación, pero se recomienda revisar las obligaciones de atribución y las condiciones del modelo base Qwen3-8B.
- El número de descargas (58) y de likes (0) es muy bajo en el momento de la ficha, por lo que el modelo ha sido poco validado por la comunidad; los resultados se basan en la evaluación automática del propio autor con el juez `claude-sonnet-4-6`.
- El modelo está etiquetado como estudio de ablación y puede no haber recibido todas las salvaguardas típicas de un modelo instructivo de propósito general; conviene revisar su comportamiento en producción.
- No se documentan sesgos conocidos ni evaluación de seguridad; no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlowGuess/ABForge-Qwen3-8B
- Checkpoint SFT: https://huggingface.co/SlowGuess/ABForge-Qwen3-8B-SFT
- Checkpoint RL-only: https://huggingface.co/SlowGuess/ABForge-Qwen3-8B-RL
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/SlowGuess/abforge-data
- Colección ABForge: https://huggingface.co/collections/SlowGuess/abforge-6a2ac561d0e97f11e409dd75
- Código: https://github.com/SlowGuess/Abforge_1
- Paper (enlace placeholder en la model card, sin identificador definitivo): https://arxiv.org/abs/XXXX.XXXXX
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
