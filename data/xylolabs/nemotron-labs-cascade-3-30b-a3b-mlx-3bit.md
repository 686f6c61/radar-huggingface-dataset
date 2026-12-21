# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit es una cuantización en 3 bits para MLX del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, un Mixture-of-Experts (MoE) de 30B parámetros totales con 3B parámetros activos por token. El modelo original está diseñado específicamente para tareas de programación agéntica (agentic coding), con entrenamiento en casi 1 millón de entornos y tareas que cubren ingeniería de software, uso de terminal, desarrollo front-end, ciberseguridad y creación 3D.

Esta variante, producida por Xylolabs, aplica cuantización de 3 bits con `group_size=64` sobre la revisión `69f8b672dd15` del modelo base en BF16, reduciendo el peso a 15,20 GB (frente a los 30,4 GB del repositorio). Está pensada para ejecutarse en hardware Apple Silicon mediante `mlx-lm`, lo que permite desplegar un modelo de 30B en equipos con memoria unificada, algo inviable con el modelo en precisión completa.

El modelo se post-entrena desde NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 mediante Cascade RL y destilación on-policy multidominio (MOPD), y se distribuye bajo la licencia OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (nemotron_h), transformer |
| Parametros totales | 30B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (esta variante), con `group_size=64`; el autor ofrece también 4, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (licencia "other") |
| Formato de pesos | MLX safetensors (formato nativo de `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 30B parámetros totales con 3B activos, arquitectura `nemotron_h`. Se post-entrena desde NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 (el mismo checkpoint base que Nemotron-Cascade 2) mediante dos técnicas: Cascade RL y destilación on-policy multidominio (MOPD). El entrenamiento se centra en capacidades de programación agéntica y se apoya en un corpus de casi 1 millón de entornos y tareas que abarcan ingeniería de software (SWE), uso de terminal, programación front-end, ciberseguridad y creación 3D. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO.

La cuantización de Xylolabs aplica 3 bits con `group_size=64` sobre la revisión `69f8b672dd15` del modelo base. El autor reporta métricas de degradación frente a la referencia PyTorch BF16: KL medio de 0,1063 y acuerdo top-1 del 85,76 % en las particiones Wiki, Chat y Held-out. La variante de 4 bits reduce el KL a 0,0531 y sube el top-1 a 89,83 %, lo que cuantifica el coste de precisión de bajar a 3 bits.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`).
- Programación agéntica: resolución de tareas de ingeniería de software, uso de terminal, front-end y ciberseguridad, según el entrenamiento del modelo base.
- Razonamiento multi-paso y ejecución de tareas agénticas, respaldado por Cascade RL.
- Capacidad de razonamiento matemático y científico (el modelo base se evalúa en GPQA-Diamond).
- Soporte multilingüe en tareas de software (benchmark SWE Multilingual).
- Integración con `mlx-lm` para generación en Apple Silicon.
- No se dispone de información sobre soporte de tool calling, function calling ni capacidades de visión o audio en la información proporcionada.

## Casos de uso

- Programación agéntica en local sobre Apple Silicon: el modelo puede resolver tareas de ingeniería de software (SWE) en un Mac con memoria unificada gracias a la cuantización de 3 bits (15,20 GB), lo que permite ejecutar un MoE de 30B sin GPU dedicada.
- Asistente de terminal y automatización de shell: el entrenamiento del modelo base incluye uso de terminal, por lo que puede generar y ejecutar comandos para tareas de administración y scripting.
- Desarrollo front-end asistido: el modelo base se entrenó en tareas de programación front-end, por lo que puede generar componentes y corregir errores en proyectos web.
- Análisis de seguridad y ciberseguridad: el corpus de entrenamiento incluye ciberseguridad, lo que lo hace adecuado para revisión de código y tareas de auditoría en entornos controlados.
- Evaluación de razonamiento científico: el modelo base se evalúa en GPQA-Diamond, por lo que puede usarse para preguntas de nivel posgrado en ciencias.
- Prototipado de agentes multi-paso: el entrenamiento con Cascade RL y MOPD lo orienta a tareas agénticas encadenadas, útil para construir pipelines de resolución de problemas en local.
- Generación de código multilingüe: el benchmark SWE Multilingual del modelo base indica capacidad para trabajar con bases de código en varios lenguajes.

## Benchmarks y rendimiento

Resultados del modelo base (BF16) reportados por NVIDIA en la model card, comparados con modelos similares. Un guion indica puntuación no disponible u omitida en el informe oficial.

| Benchmark | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B (loop) | Qwen4 35B-A3B | Cascade-3-30B-A3B |
|---|---:|---:|---:|---:|---:|---:|
| SWE Verified | 73.4 | — | 76.0 | 79.2 | — | 75.7 |
| SWE Multilingual | 67.2 | — | 66.9 | 73.7 | — | 73.1 |
| SWE Pro V1 | 49.5 | — | — | — | — | — |

La información proporcionada no incluye el resto de filas de la tabla de benchmarks (los ocho benchmarks de programación agéntica y GPQA-Diamond mencionados en la figura), por lo que no se presentan más cifras.

Para la variante cuantizada de 3 bits, el autor reporta métricas de fidelidad frente a la referencia BF16: KL medio de 0,1063 y acuerdo top-1 del 85,76 % (7/7 en la columna `ans7`). No son benchmarks de tarea, sino medidas de degradación de la cuantización.

## Requisitos de hardware

- Peso del repositorio: 30,4 GB; peso de la cuantización de 3 bits: 15,20 GB (según la tabla del autor).
- Hardware objetivo: Apple Silicon con memoria unificada, ya que el formato es MLX (`mlx-lm`). No se especifica el mínimo de memoria unificada en la información disponible.
- No cabe en GPUs consumer convencionales en formato MLX; para GPUs NVIDIA habría que usar el modelo base en otro formato (no disponible en esta información).
- Despliegue: `mlx-lm` (comando `mlx_lm.generate` documentado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (base) | 30B totales / 3B activos | no disponible | OpenMDW 1.1 | Hugging Face (NVIDIA) |
| Esta variante MLX 3-bit | 30B totales / 3B activos | no disponible | OpenMDW 1.1 | Hugging Face (Xylolabs) |
| Variante MLX 4-bit | 30B totales / 3B activos | no disponible | OpenMDW 1.1 | Hugging Face (Xylolabs), 17,76 GB |
| Variante MLX 6-bit | 30B totales / 3B activos | no disponible | OpenMDW 1.1 | Hugging Face (Xylolabs), 26,18 GB |
| Variante MLX 8-bit | 30B totales / 3B activos | no disponible | OpenMDW 1.1 | Hugging Face (Xylolabs), 33,38 GB |

Frente a modelos de la misma categoría (Qwen3.6 35B-A3B, Qwen3.8 27B, Muse Glimmer-30B, Inkling2 Mini 26B-A5B, Qwen4 35B-A3B), los datos de benchmarks del modelo base se muestran en la sección anterior. El autor indica que existen comparaciones frente a 8 builds MLX de la comunidad en `BENCHMARKS.md` y `accuracy-by-size.csv`, pero no se incluyen en la información disponible.

## Limitaciones y advertencias

- La cuantización de 3 bits introduce degradación medible: KL medio de 0,1063 y acuerdo top-1 del 85,76 % frente a BF16. Para tareas sensibles a la precisión, la variante de 4 bits (KL 0,0531, top-1 89,83 %) es una alternativa más fiel.
- El recuento de parámetros del repositorio está sin verificar; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- La longitud de contexto no está disponible en la información proporcionada, lo que impide planificar tareas que requieran ventanas largas.
- Los idiomas soportados no están disponibles.
- La licencia OpenMDW 1.1 es una licencia "other"; deben revisarse sus términos antes de uso comercial.
- El formato MLX limita el despliegue a hardware Apple Silicon con `mlx-lm`; no es directamente portable a GPUs NVIDIA sin conversión.
- El modelo está orientado a programación agéntica; su comportamiento en otras tareas no está documentado en la información disponible.
- Riesgo de alucinación y sesgos: no se han publicado advertencias específicas en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Checkpoint base de entrenamiento: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Blog de NVIDIA: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Colección Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Colección Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
