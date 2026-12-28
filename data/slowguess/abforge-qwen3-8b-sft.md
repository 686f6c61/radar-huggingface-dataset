# SlowGuess/ABForge-Qwen3-8B-SFT

## Resumen

ABForge-Qwen3-8B-SFT es el checkpoint de ajuste fino supervisado (SFT) del proyecto ABForge, publicado por el usuario SlowGuess y construido sobre Qwen/Qwen3-8B. El modelo aborda una tarea concreta de razonamiento cientifico: dado el apartado de metodologia de un paper con su contenido de ablacion eliminado, propone los objetivos de ablacion que el articulo deberia investigar y disena un plan experimental riguroso para cada uno, todo desde un unico checkpoint.

Tecnicamente es un transformer denso de 8.190.735.360 parametros con licencia Apache 2.0, entrenado durante una epoca completa sobre una mezcla 1:1 de las dos tareas (45.961 papers para la tarea 1 y 36.955 para la tarea 2) extraida del dataset SlowGuess/abforge-data. No incorpora RL: su funcion en el pipeline del proyecto es servir de inicializacion para la etapa GRPO del modelo final ABForge-Qwen3-8B.

Su relevancia ahora es doble. Por un lado, es una pieza util para quien necesite generar planes de ablacion o criticar metodologias de forma automatizada. Por otro, es la fila "solo SFT" del estudio de ablacion de post-entrenamiento del paper: los datos muestran que el SFT aislado mejora la sintesis de experimentos (52,2 frente a 43,4 de la base) pero degrada la identificacion de objetivos (30,7 frente a 44,4), y que su valor real aparece cuando se usa como punto de partida de GRPO (+3,7 y +7,5 respecto a arrancar el RL desde la base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Causal LM), arquitectura Qwen3 |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning supervisado de Qwen3-8B, un transformer causal denso de 8,19 mil millones de parametros. No se introduce ninguna modificacion arquitectonica: se parte del checkpoint base y se aplica SFT sobre las plantillas de prompt del repositorio de codigo del proyecto, sin etapa de RL.

Los datos provienen de SlowGuess/abforge-data, una unica tabla con una fila por paper construida mediante un pipeline semiautomatico con auditoria en bucle sobre articulos de las principales conferencias de ML, NLP y CV. El SFT utiliza las filas marcadas `in_sft_task1` (45.961 papers) e `in_sft_task2` (36.955 papers), mezcladas 1:1 y barajadas durante una epoca completa. Los papers del benchmark no llevan marca de entrenamiento, de modo que no pueden filtrarse al conjunto de entrenamiento. No hay RLHF ni DPO en esta etapa, y el modelo hereda las etiquetas de razonamiento de Qwen3, aunque la evaluacion recomendada por el autor usa decodificacion voraz con paradas explicitas en `</Result>` (tarea 1) y `</Proposed_Plan>` (tarea 2).

## Capacidades

- Generacion de texto en ingles orientada a dominios cientificos y tecnicos.
- Identificacion de objetivos de ablacion a partir de un apartado de metodologia (tarea 1), con salida estructurada terminada en `</Result>`.
- Sintesis de planes experimentales de ablacion (tarea 2), con salida estructurada terminada en `</Proposed_Plan>`.
- Razonamiento de multiples pasos para construir disenos experimentales coherentes con la metodologia del paper.
- Modo conversacional y compatibilidad con pipelines de text-generation-inference y endpoints compatibles.
- Capacidad multilingue: limitada al ingles segun los metadatos del modelo.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Revision automatica de papers para conferencias: el modelo recibe la metodologia con las ablaciones eliminadas y propone que ablaciones faltan, lo que permite filtrar envios con disenos experimentales incompletos antes de la revision humana.
- Generacion de planes de ablacion para investigadores: se introduce la seccion de metodologia de un borrador propio y el modelo devuelve objetivos y un plan experimental estructurado que sirve de lista de comprobacion para el equipo de autoria.
- Asistente de replicacion de resultados: dado un paper publicado, se compara la ablacion propuesta por el modelo con la realmente reportada para detectar experimentos ausentes o mal controlados.
- Construccion de conjuntos de datos sinteticos de razonamiento cientifico: las salidas estructuradas en `</Proposed_Plan>` permiten generar pares metodologia-plan a escala para entrenar o evaluar otros modelos.
- Analisis de tendencias metodologicas: procesar lotes de papers de un venue y agregar que tipos de ablacion se proponen sistematicamente, para estudios bibliometricos sobre rigor experimental.
- Base para post-entrenamiento con RL: su uso previsto como inicializacion de GRPO (documentado por el autor con +3,7 en tarea 1 y +7,5 en tarea 2 frente a arrancar desde Qwen3-8B) lo hace adecuado para equipos que quieran replicar el pipeline de ABForge en un dominio propio.
- Como referencia de ablacion: en experimentos de investigacion sobre post-entrenamiento, sirve como control "solo SFT" frente a checkpoints con RL.

## Benchmarks y rendimiento

Evaluacion Ablation-Eval con juez automatico basado en rubricas LLM-as-a-Judge (`claude-sonnet-4-6`), sobre 200 papers (`eval/ablationbench_200.jsonl`). La tarea 1 mide identificacion de objetivos de ablacion (`paper_score`) y la tarea 2 sintesis de experimentos de ablacion (`design_score`, x100).

| Modelo | Tarea 1 | Tarea 2 |
|---|---|---|
| Qwen3-8B (base) | 44,4 | 43,4 |
| ABForge-Qwen3-8B-SFT (este modelo, solo SFT) | 30,7 | 52,2 |
| ABForge-Qwen3-8B-RL (solo RL) | 52,2 | 54,9 |
| ABForge-Qwen3-8B (SFT -> GRPO) | 55,9 | 62,4 |

El propio autor senala que el SFT aislado mejora la tarea 2 pero penaliza la tarea 1 respecto a la base; su valor es como inicializacion para RL.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas memoria para KV cache y activaciones; con contexto largo conviene reservar del orden de 20-24 GB en GPU.
- GPU de centro de datos: adecuado en A100 40 GB, A100 80 GB, H100 y L40S; permite decodificacion voraz con `--max-new-tokens 5120` como recomienda el autor.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con contexto moderado; en GPUs de 12-16 GB sera necesario cuantizar o usar offload a CPU con `--device-map auto`.
- Opciones de despliegue: transformers con `--dtype bf16 --device-map auto` (procedimiento oficial del autor), text-generation-inference (tag incluido en el repo) y endpoints compatibles; no se documentan recetas especificas para vLLM, llama.cpp u Ollama en la informacion disponible.
- Tamano del repositorio: 16,4 GB, coherente con pesos en bf16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea 1 | Tarea 2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-8B (base) | 8,19 B (denso) | No disponible | 44,4 | 43,4 | Apache 2.0 | Hugging Face |
| ABForge-Qwen3-8B-SFT | 8,19 B (denso) | No disponible | 30,7 | 52,2 | Apache 2.0 | Hugging Face |
| ABForge-Qwen3-8B-RL | 8,19 B (denso) | No disponible | 52,2 | 54,9 | Apache 2.0 | Hugging Face |
| ABForge-Qwen3-8B (SFT -> GRPO) | 8,19 B (denso) | No disponible | 55,9 | 62,4 | Apache 2.0 | Hugging Face |

No se dispone de comparaciones con modelos de otros proyectos para esta tarea especifica en la informacion proporcionada; las alternativas mas directas son los propios checkpoints de la familia ABForge.

## Limitaciones y advertencias

- El SFT aislado degrada la tarea 1 (30,7 frente a 44,4 del modelo base): no debe usarse en produccion para identificacion de objetivos de ablacion sin la etapa RL posterior.
- El modelo esta ajustado a las plantillas de prompt del repositorio de codigo y el evaluador de rubricas espera la estructura de salida correspondiente; fuera de esas plantillas el rendimiento no esta caracterizado.
- Solo ingles: los metadatos declaran `en` como unico idioma, sin evidencia de calidad multilingue.
- Riesgo de alucinacion inherente a la generacion de texto con LLM: las propuestas de ablacion pueden citar tecnicas, metricas o referencias inexistentes, por lo que requieren revision humana.
- Las evaluaciones son juez automatico LLM-as-a-Judge, no revision humana; los valores pueden presentar sesgo del juez y no estan acompanados de intervalos de confianza en la informacion disponible.
- No se documentan analisis de sesgos ni evaluaciones de seguridad.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, aunque el modelo base Qwen3-8B debe cumplir tambien sus propios terminos.
- Contexto de longitud no especificada en esta ficha; debe consultarse la configuracion del checkpoint base antes de planificar tareas con entradas largas.
- El modelo esta pensado para el estudio de ablacion y sus checkpoints acompanantes; para tareas genericas de chat o codigo no se aportan datos de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlowGuess/ABForge-Qwen3-8B-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Coleccion ABForge: https://huggingface.co/collections/SlowGuess/abforge-6a2ac561d0e97f11e409dd75
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/SlowGuess/abforge-data
- Modelo final (SFT -> GRPO): https://huggingface.co/SlowGuess/ABForge-Qwen3-8B
- Checkpoint solo RL: https://huggingface.co/SlowGuess/ABForge-Qwen3-8B-RL
- Codigo: https://github.com/SlowGuess/Abforge_1
- Paper (enlace placeholder en la model card, sin identificador definitivo): https://arxiv.org/abs/XXXX.XXXXX
