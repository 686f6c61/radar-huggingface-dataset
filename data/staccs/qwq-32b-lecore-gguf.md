# staccs/QwQ-32B-lecore-GGUF

## Resumen

staccs/QwQ-32B-lecore-GGUF es una cuantización GGUF del modelo Qwen/QwQ-32B, publicada por el usuario staccs bajo licencia Apache 2.0. El modelo base QwQ-32B es un transformer denso de 32.763.876.352 parámetros (aproximadamente 32,8 mil millones) desarrollado por el equipo Qwen de Alibaba, orientado a razonamiento y generación de texto. Esta versión concreta redistribuye los pesos en formato GGUF con dos cuantizaciones: `lecore-mix` (12,21 GiB de pesos) y `Q4_K_M` (18,49 GiB de pesos), pensadas para ejecutarse en llama.cpp sobre hardware de consumo y estaciones de trabajo con 24 GB o 36 GB de memoria.

La model card del repositorio es inusual: describe el artefacto como un "open bake" con un estado de validación ("gate") mayoritariamente pendiente o fallido, y retira explícitamente afirmaciones de tarjetas anteriores sobre circuitos criptográficos embebidos en los pesos. Para el lector técnico, esto significa que el repositorio debe evaluarse principalmente como una cuantización del Qwen2 base, no como un modelo con capacidades adicionales demostradas. No hay evidencia publicada de que los tensores de circuito (SHA-256, QWork/1, Leanify/1) estén operativos.

El interés práctico del repositorio es la disponibilidad de un GGUF de un modelo de razonamiento de ~32B que cabe en GPUs de consumo de 24 GB con la cuantización `lecore-mix`, y en 36 GB con `Q4_K_M`. La model card reporta mediciones parciales de MMLU y GSM8K sobre subconjuntos, con la advertencia de ruido de muestreo de ±2-4 puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen2ForCausalLM (`model_type: qwen2`) |
| Parametros totales | 32.763.876.352 (~32,8B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | lecore-mix (12,21 GiB de pesos, 14,21 GiB total) y Q4_K_M (18,49 GiB de pesos, 20,49 GiB total) |
| Idiomas soportados | en (segun metadatos del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; el modelo base upstream se distribuye en safetensors |
| Tamano del repositorio | 36,0 GB |
| Modelo base | Qwen/QwQ-32B |
| Commit upstream | 976055f8c83f394f35dbd3ab09a285a984907bd0 |
| Plantilla de chat | ninguna en upstream (segun la model card) |
| Descargas | 2.875 |
| Fecha de creacion / actualizacion | 2026-10-15 / 2026-12-10 |

## Arquitectura y entrenamiento

El modelo base Qwen/QwQ-32B es un transformer denso de la familia Qwen2, con 32,8 mil millones de parámetros. La model card de esta cuantización no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original; esa información correspondería a la model card oficial de Qwen, que no forma parte de la información proporcionada. La familia Qwen2 utiliza atención causal estándar con RoPE y capas de decoder convencionales; no se trata de una arquitectura MoE ni híbrida SSM.

La innovación declarada en esta tarjeta es la cuantización `lecore-mix`, descrita como una mezcla que reduce el peso a 12,21 GiB frente a los 18,49 GiB de `Q4_K_M`. La model card incluye una sección de "gate" con comprobaciones de integridad: el estado de `forward-reads-circuit` figura como fallido, y las comprobaciones de `stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` están pendientes. La construcción declarada es "none: no conversion of this family has passed the gate", y el modo del commit es "card revision (no weights changed)". En consecuencia, no hay evidencia publicada de que los circuitos criptográficos mencionados estén presentes o sean ejecutables en los pesos; el repositorio incluye además un fichero `model-qwencoin-circuits.safetensors` que ningún manifiesto cubre.

## Capacidades

- Generación de texto conversacional y de un solo turno, heredada del modelo base QwQ-32B.
- Razonamiento multi-paso: el modelo base está orientado a tareas de razonamiento; la model card menciona etiquetas think en el contexto del modelo base, aunque no se detalla su funcionamiento en esta cuantización.
- Generación de código y matemáticas: capacidades propias del modelo base, no verificadas de forma independiente en esta cuantización.
- Soporte de tool calling: la model card del "bake" describe un "tool-slot" nativo con sintaxis `qwen_hermes` / `qwen_hermes_json` (`<tool_call>{"name":...,"arguments":...}</tool_call>`), pero el estado de esa fila es pendiente y no hay evidencia de que funcione en estos pesos.
- Capacidades multilingües: los metadatos del repositorio declaran únicamente inglés (`en`); no se confirman otros idiomas.
- Capacidades especiales (visión, audio, circuitos criptográficos): no disponibles o no demostradas. La model card retira las afirmaciones previas sobre circuitos SHA-256, QWork/1 y Leanify/1 para este commit.

## Casos de uso

- Inferencia local de razonamiento en GPU de consumo: con la cuantización `lecore-mix` (14,21 GiB totales) el modelo cabe en una GPU de 24 GB, lo que permite ejecutar un modelo de ~32B para tareas de razonamiento en estaciones de trabajo sin aceleradores de datacenter.
- Despliegue en Apple Silicon: la model card indica que en un Mac de 36 GB el fichero `lecore-mix` es el que cabe; útil para desarrollo y prototipado local con LM Studio o llama.cpp sobre Metal.
- Asistencia a la programación en local: el modelo base está orientado a código y matemáticas; la cuantización permite integrarlo en editores o CLI mediante llama.cpp sin depender de la nube, aunque el rendimiento real en código no está verificado en esta tarjeta.
- Procesamiento por lotes en estaciones con 128 GB (Strix Halo): la model card confirma compatibilidad con `lecore-mix` y `Q4_K_M` en este hardware, adecuado para pipelines de generación de texto de un solo turno.
- Evaluación comparativa de cuantizaciones: el repositorio incluye mediciones de MMLU y GSM8K sobre subconjuntos que permiten comparar `lecore-mix` con una cuantización afín de 3 bits simulada, útil para investigadores que estudien el impacto de la cuantización en razonamiento.
- Prototipado de agentes con tool calling: la sintaxis `qwen_hermes` descrita podría emplearse para experimentar con llamadas a herramientas, pero dado que el "tool-slot" figura como pendiente en el gate, no es recomendable para producción sin validación previa.

## Benchmarks y rendimiento

La model card reporta mediciones con lm-eval-harness 0.4.9 sobre los pesos enviados, de-cuantizados a bf16 en GPU. MMLU se evalúa en 5-shot sobre las primeras 10 preguntas de cada una de las 57 materias; GSM8K en 5-shot sobre los primeros 100 problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). Son subconjuntos, con un ruido de muestreo estimado de ±2-4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 77,2% | 79,0% | 50,0% |
| 3-bit affine stock, grupo 64 (simulado) | 75,3% | 79,0% | 48,0% |

No se han publicado en la información disponible resultados de HumanEval, MMLU completo, MATH ni comparaciones con el modelo base en bf16.

## Requisitos de hardware

- VRAM estimada: `lecore-mix` requiere 14,21 GiB totales (12,21 GiB de pesos); `Q4_K_M` requiere 20,49 GiB totales (18,49 GiB de pesos).
- GPU de 24 GB: ambas cuantizaciones caben según la model card.
- GPU de 36 GB: ambas cuantizaciones caben.
- Strix Halo con 128 GB: ambas cuantizaciones caben.
- GPU de datacenter (A100, H100): no se documentan requisitos específicos; el modelo base en bf16 requeriría aproximadamente 65 GB de VRAM, por lo que una A100 de 80 GB o una H100 serían necesarias para precisión completa.
- Opciones de despliegue: llama.cpp (builds HIP, Vulkan y Metal), Ollama (`ollama run hf.co/staccs/QwQ-32B-lecore-GGUF:Q4_K_M`) y LM Studio.
- TensorFold (ROCm, MLX, MPS): anunciado como "coming", con loaders en PRs abiertos y sin tokens generados desde ningún checkpoint según la propia tarjeta.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/QwQ-32B-lecore-GGUF | ~32,8B | no disponible | GGUF lecore-mix / Q4_K_M | Apache 2.0 | Hugging Face, 2.875 descargas |
| Qwen/QwQ-32B (base) | ~32,8B | no disponible | safetensors (bf16) | Apache 2.0 | Hugging Face (oficial) |
| 3-bit affine stock, grupo 64 (simulado) | ~32,8B | no disponible | 3-bit affine | no disponible | referencia interna de la model card |

No se dispone de datos de benchmarks completos ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Estado del "bake": la model card declara el gate mayoritariamente pendiente o fallido (`forward-reads-circuit: fail`; `stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` pendientes). No hay evidencia de que los circuitos criptográficos estén operativos.
- Construcción declarada: "none: no conversion of this family has passed the gate"; el commit es una revisión de tarjeta sin cambios en los pesos.
- Fichero huérfano: el repositorio incluye `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra, lo que dificulta la reproducibilidad.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad para esta cuantización.
- Sesgos: no documentados en la información proporcionada; se heredan los del modelo base Qwen/QwQ-32B.
- Idiomas: los metadatos declaran únicamente inglés; el rendimiento en castellano no está verificado.
- Plantilla de chat: la model card indica que no hay plantilla de chat en upstream, lo que puede afectar a la calidad en modo conversacional.
- Licencia: Apache 2.0 permite uso comercial, pero debe verificarse que las condiciones del modelo base Qwen/QwQ-32B se mantienen; la tarjeta no detalla restricciones adicionales.
- Tool calling: la sintaxis `qwen_hermes` está descrita pero su funcionamiento figura como pendiente en el gate; no debe asumirse en producción.
- TensorFold: los loaders para ROCm, MLX y MPS están en PRs abiertos y no han generado tokens desde ningún checkpoint según la propia tarjeta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/QwQ-32B-lecore-GGUF
- Modelo base: https://huggingface.co/Qwen/QwQ-32B
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
