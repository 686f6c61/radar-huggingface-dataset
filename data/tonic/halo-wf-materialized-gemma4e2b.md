# Tonic/halo-wf-materialized-gemma4e2b

## Resumen

`Tonic/halo-wf-materialized-gemma4e2b` es un modelo de lenguaje de la familia Gemma 4 (variante E2B) obtenido mediante una técnica experimental de edición en el espacio de pesos ("weight space") denominada halo, dentro de una competición interna del autor. El modelo se materializa aplicando bloques generados por un "escritor F" (`Tonic/halo-ws-f-sft-gemma4e2b`) sobre una base ya fusionada (`Tonic/halo-kernel-w-sft-gemma4e2b-merged`), todo ello partiendo del modelo original `google/gemma-4-E2B-it`.

El resultado es un checkpoint de aproximadamente 4.022 millones de parámetros en formato safetensors con licencia Apache 2.0, que según la model card reduce el tamaño de pesos un 22 % respecto al ancestro (8,04 GB frente a 10,25 GB) gracias al uso de bloques cuantizados generados. En la evaluación head-to-head del autor, mejora la perplejidad un 14 % (ratio 0,8606) y suma +0,026 puntos en MMLU (n=300, 0-shot) frente al modelo original.

Su relevancia es fundamentalmente metodológica: demuestra que es posible modificar y comprimir los pesos de un modelo instruct ya entrenado sin reentrenarlo desde cero, obteniendo mejoras medibles en perplejidad y MMLU. No obstante, los metadatos del Hub presentan inconsistencias (el campo `model_base` apunta a `Qwen/Qwen3-4B-Instruct-2507` y los tags incluyen `qwen3`), por lo que debe tratarse como un artefacto de investigación más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E2B), modificada mediante edición en espacio de pesos |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Bloques cuantizados generados por el escritor F (esquema exacto no disponible); pesos en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,1 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 E2B (transformer denso de ~4 B de parámetros), pero el checkpoint no proviene de un entrenamiento convencional: se genera por materialización de pesos. Concretamente, se parte del modelo `google/gemma-4-E2B-it`, se aplica una fusión de pesos ("W-merged base") y sobre ella se insertan bloques generados por un escritor F entrenado con SFT (`halo-ws-f-sft-gemma4e2b`). El resultado son bloques cuantizados que reducen el tamaño total del checkpoint de 10,25 GB a 8,04 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La innovación técnica destacable es precisamente el pipeline de edición en espacio de pesos (weight-space editing) con bloques generados y cuantizados, que permite obtener mejoras de perplejidad y MMLU sin reentrenar el modelo completo. La model card reporta también dos brazos relacionados sobre la misma base: solo F (`halo-ws-f-materialized-gemma4e2b`, ppl 1,0001, MMLU +0,010) y solo W fusionado (MMLU -0,007), lo que sugiere que la combinación W+F es la que aporta la mayor ganancia.

## Capacidades

- Generación de texto conversacional (el modelo deriva de un instruct de Gemma 4).
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado en MMLU 0-shot).
- Capacidad multilingüe: no disponible (los metadatos de idiomas no están informados).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo "thinking" o etiquetas think: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Investigación en edición de pesos: usar el checkpoint como referencia reproducible para estudiar cómo la materialización de bloques F sobre una base W-merged afecta a perplejidad y MMLU, comparando con los brazos F-only y W-only publicados en el dataset `halo-demo-v1`.
- Experimentación académica en compresión de modelos: el checkpoint reduce el tamaño de pesos un 22 % respecto al ancestro, por lo que sirve para validar técnicas de cuantización generada en bloques sin reentrenamiento completo.
- Evaluación comparativa de checkpoints derivados: integrar el modelo en harnesses de evaluación (MMLU 0-shot, perplejidad sobre validación) para contrastar metodologías de weight-space editing frente a fine-tuning clásico.
- Prototipado de asistentes conversacionales en entornos de investigación: al derivar de un instruct de Gemma 4, puede emplearse en pruebas internas de generación de texto conversacional, siempre que se valide su comportamiento antes de cualquier uso externo.
- Reproducción de pipelines de materialización: el código y los explicadores están publicados en el repositorio `Josephrp/halo-1` (rama `submission`), por lo que el modelo sirve como caso de estudio para replicar el proceso completo sobre otras bases.
- Benchmarking de robustez de checkpoints experimentales: dado que los metadatos del Hub mezclan referencias a Gemma 4 y a Qwen3, el modelo es útil como caso práctico para diseñar controles de calidad de artefactos en repositorios de modelos.

## Benchmarks y rendimiento

Datos reportados en la model card (head-to-head frente a `google/gemma-4-E2B-it`, mismo harness):

| Metrica | Producido | Ancestro | Delta |
|---|---|---|---|
| Perplejidad | 1,1080 | 1,2875 | ratio 0,8606 (-14 %) |
| MMLU val QA (n=300, 0-shot) | 0,413 | 0,387 | +0,026 |
| Tamano de pesos | 8,04 GB | 10,25 GB | 0,78x (22 % menor) |

Brazos relacionados sobre la misma base (según la model card):

| Brazo | Perplejidad | MMLU |
|---|---|---|
| F-only (`halo-ws-f-materialized-gemma4e2b`) | 1,0001 | +0,010 |
| W-only merged | no disponible | -0,007 |
| W+F materializado (este modelo) | 1,1080 | +0,026 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ~4,02 B de parámetros en safetensors (8,1 GB de repo), la inferencia en fp16 requeriría del orden de 8-9 GB de VRAM; en cuantizaciones de 4 bits podría bajar a ~3-4 GB, aunque no se confirma que existan versiones GGUF publicadas.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs consumer de gama alta (RTX 3090/4090 con 24 GB) en fp16, y en GPUs con menos VRAM si se cuantiza.
- Cabe en consumer GPU: previsiblemente sí en RTX 3090/4090 (24 GB) en fp16; en GPUs de 8-12 GB requeriría cuantización, no confirmada.
- Opciones de despliegue: `transformers` con `device_map="auto"` (según la model card); el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints gestionados del Hub. No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tonic/halo-wf-materialized-gemma4e2b` | ~4,02 B | no disponible | PPL 1,1080; MMLU 0,413 (n=300) | Apache 2.0 | Hugging Face (145 descargas) |
| `google/gemma-4-E2B-it` (ancestro) | no disponible en la info | no disponible | PPL 1,2875; MMLU 0,387 (n=300) | no disponible en la info | Hugging Face |
| `Tonic/halo-ws-f-materialized-gemma4e2b` (F-only) | no disponible | no disponible | PPL 1,0001; MMLU +0,010 | no disponible | Hugging Face |
| `Tonic/halo-kernel-w-sft-gemma4e2b-merged` (W-only) | no disponible | no disponible | MMLU -0,007 | no disponible | Hugging Face |

No se dispone de comparativas con modelos de otras familias (Qwen, Llama, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Inconsistencia de metadatos: el campo `model_base` del Hub apunta a `Qwen/Qwen3-4B-Instruct-2507` y los tags incluyen `qwen3`, mientras que la model card describe un modelo derivado de `google/gemma-4-E2B-it`. Esto puede provocar errores al cargar el modelo con pipelines que dependan de esos metadatos.
- Artefacto experimental: el modelo pertenece a una competición interna (`halo-competition`) y no está pensado para producción; no hay garantías de estabilidad ni de soporte.
- Evaluación limitada: los benchmarks se reducen a perplejidad y MMLU con n=300 en 0-shot; no hay datos de seguridad, sesgos, alucinación ni de tareas de código o matemáticas.
- Idiomas no informados: no se puede asumir cobertura multilingüe más allá de la del modelo base.
- Contexto no informado: se desconoce la longitud máxima de contexto efectiva tras la materialización.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base (`google/gemma-4-E2B-it`) puede tener sus propias condiciones que conviene verificar antes de cualquier despliegue.
- Riesgo de alucinación: no evaluado; al ser un checkpoint experimental sin validación conversacional publicada, el riesgo es desconocido.
- Sin cuantizaciones oficiales publicadas (GGUF, AWQ, GPTQ) en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-wf-materialized-gemma4e2b
- Dataset de resultados y gráficas: https://huggingface.co/datasets/Tonic/halo-demo-v1
- Colección de assets: https://huggingface.co/collections/Tonic/euskalquant-halo-weight-space-assets
- Código y explicadores: https://github.com/Josephrp/halo-1/tree/submission
- Modelo base declarado en la model card: https://huggingface.co/google/gemma-4-E2B-it
- Escritor F: https://huggingface.co/Tonic/halo-ws-f-sft-gemma4e2b
- Base W-merged: https://huggingface.co/Tonic/halo-kernel-w-sft-gemma4e2b-merged
- Brazo F-only: https://huggingface.co/Tonic/halo-ws-f-materialized-gemma4e2b
