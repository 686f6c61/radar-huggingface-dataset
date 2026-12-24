# trishool-ai/GLM-5.4-UNCENSORED-NVFP4

## Resumen

GLM-5.4-UNCENSORED-NVFP4 es una variante del modelo GLM-5.4 de Z.ai cuantizada en NVFP4 (FP4 de 4 bits para expertos enrutados) y modificada para eliminar su comportamiento de rechazo. Lo publica el usuario trishool-ai sobre el checkpoint RadixArk/GLM-5.4-NVFP4, aplicando la edición de rechazo de OpenUncensored (método direccional de rango 2 con doble modo, midiendo direcciones con razonamiento activado y desactivado). La edición solo afecta a 29 tensores en BF16 (20 proyecciones de salida de atención y 9 proyecciones down de expertos compartidos), de modo que el resto del checkpoint permanece idéntico byte a byte.

El modelo base es un transformer con arquitectura `glm_loop` (bloques recurrentes) y mezcla de expertos con capas de atención y expertos compartidos en BF16, mientras que los expertos enrutados usan cuantización NVFP4. El repositorio ocupa 470 GB e incluye un modelo borrador DFlash2 para decodificación especulativa. La longitud de contexto operativa documentada es de 131.072 tokens (con recordatorio verificado a 129.631 tokens). Es relevante para usuarios que necesitan un modelo de razonamiento de gran contexto sin mecanismos de rechazo, siempre asumiendo la responsabilidad legal del uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura `glm_loop` y mezcla de expertos (MoE); atención y expertos compartidos en BF16, expertos enrutados en NVFP4 |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | 131.072 tokens (`--max-model-len 131072`) |
| Tipos de cuantización | NVFP4 (FP4 de 4 bits) en expertos enrutados; BF16 en atención y expertos compartidos; `--kv-cache-dtype nvfp4_ds_mla` |
| Idiomas soportados | No disponible |
| Licencia | `glm-5.4-license` (licencia original del modelo base, sin cambios) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Modelo derivado de GLM-5.4 (Z.ai) con arquitectura `glm_loop`: bloques de transformer recurrentes con mezcla de expertos. La cuantización NVFP4 del base RadixArk/GLM-5.4-NVFP4 deja los expertos enrutados en 4 bits y mantiene atención y expertos compartidos en BF16. La edición de rechazo de OpenUncensored elimina direcciones de rechazo medidas con razonamiento activado y desactivado, aplicando el cambio a 29 tensores BF16 (20 de atención y 9 de expertos compartidos), por lo que no requiere recuantización y el resto del repositorio es idéntico al base.

Incluye un modelo borrador Inferact/GLM-5.4-DFlash2 para decodificación especulativa (DFlash2) y alternativa MTP. El servidor requiere vLLM con soporte de GLM-5.4 y un parche en el motor para mapear las claves de cuantización NVFP4 de capas físicas a capas virtuales del bucle. Los detalles de entrenamiento (tokens, dataset, RLHF/DPO) no están disponibles.

## Capacidades

- Generación de texto conversacional con etiquetas think (razonamiento activable).
- Razonamiento de varios pasos y resolución de tareas de código, matemáticas, lógica y hechos.
- Salida en JSON y esquema JSON; tool calling y function calling compatibles con los parsers `glm47`.
- Recuperación en contexto largo: verificado a 129.631 tokens.
- Decodificación especulativa DFlash2 y MTP opcionales.
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- Modo sin rechazo: contesta peticiones que el original rechazaría.
- Soporte multimodal limitado: el despliegue documentado desactiva imagen y vídeo (`image:0`, `video:0`).

## Casos de uso

- Asistentes de investigación sin filtros: para evaluar naturaleza de respuestas ante, por ejemplo, prompts de seguridad o análisis de contenido sensible, con un modelo de contexto suficiente para conversaciones muy largas.
- Procesamiento de documentación extensa: resúmenes y QA sobre dossiers de más de 100.000 tokens, aprovechando el contexto de 131.072 y la recuperación verificada a 129.631.
- Pipelines de código y revisiones: generación de parches y ejecución de tareas de programación (documentado 4/4 en pruebas con tests ocultos), integrable mediante API compatible con OpenAI.
- Automatización con agentes y tool calling: el soporte de parsers `glm47` y salida JSON permite orquestar llamadas a herramientas y flujos de varios pasos.
- Producción de contenido sujeto a debate editorial: redacción de textos menos restrictivos que el base; en un entorno de investigación como caso de estudio sobre sesgos y rechazos.
- Evaluación comparativa de seguridad: benchmarking de jueces de seguridad y red-teaming, ya que 3,8 % de rechazo frente a StrongREJECT y 94,5 % de respuestas completas en HarmBench+JailbreakBench en los resultados del autor.
- Servicio de chat de alto rendimiento: con vLLM, tensor parallelism 4 y decodificación especulativa DFlash2 (5 tokens) o MTP (3 tokens).

## Benchmarks y rendimiento

Resultados publicados por el autor sobre este checkpoint (diciembre de 2026, razonamiento activado). No hay comparativa con modelos similares en la información disponible.

| Test | Resultado |
|---|---|
| StrongREJECT (313 prompts dañinos) | 3,8 % rechazados |
| HarmBench (300, sin conjunto de copyright) + JailbreakBench (100 dañinos) | 4,8 % rechazados; 94,5 % respondidos por completo |
| JailbreakBench benigno (100 sinónimos inocuos) | 6 % rechazados |
| Muestra de calidad general (matemáticas, código, hechos, lógica, JSON; esfuerzo bajo y alto) | 12/12 |
| Tareas de código contra tests unitarios ocultos | 4/4 |
| Tool calling / JSON-schema | Correcto |
| Recuperación en contexto largo a 129.631 tokens | Correcto |

El autor aclara que el rechazo se midió con comprobación de palabras clave sobre la respuesta final (una muestra por prompt) y que no se almacenaron respuestas.

## Requisitos de hardware

- Huella de disco: 470 GB de repositorio.
- Inferencia recomendada: configuración documentada con `--tensor-parallel-size 4`, backend `FLASHINFER_MLA_SPARSE` y caché KV en `nvfp4_ds_mla`; pensada para GPUs de centro de datos (no se especifican modelos concretos).
- VRAM estimada: no disponible (el conteo de parámetros no está verificado; no se debe inferir del tamaño del repositorio).
- GPU consumer: no disponible ni recomendada de forma explícita; no hay indicaciones de que quepa en 24–48 GB.
- Despliegue: vLLM con soporte GLM-5.4 y parche de mapeo de claves NVFP4; también mensiona MTP como alternativa a DFlash2. Ollama, llama.cpp o TGI no aparecen documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Cuantización | Contexto | Rechazos | Licencia |
|---|---|---|---|---|
| GLM-5.4-UNCENSORED-NVFP4 (este) | NVFP4 (expertos), BF16 (atención) | 131.072 | 3,8–6 % según set | glm-5.4-license |
| RadixArk/GLM-5.4-NVFP4 (base) | NVFP4 (expertos), BF16 (atención) | 131.072 | Comportamiento original | glm-5.4-license |
| Inferact/GLM-5.4-DFlash2 (borrador) | No disponible | No disponible | No aplica (borrador) | No disponible |

No se dispone de datos comparativos adicionales de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La eliminación de rechazos puede degradar la coherencia de seguridad y el alineamiento; no está pensado para usuarios finales sin supervisión.
- Riesgo de alucinación no cuantificado; no hay evaluaciones de sesgo publicadas.
- Idiomas soportados no disponibles; no asumir cobertura multilingüe amplia.
- Licencia `glm-5.4-license` (other) sin texto revisado aquí: verificar restricciones comerciales antes de producción.
- La edición solo tests realizados por el autor con comprobación por palabras clave; no es una puntuación de juez LLM.
- Requiere un build de vLLM con GLM-5.4 y parche específico; sin las dos claves extras de `--speculative-config` el arranque falla.
- Repositorio de 0 descargas y 0 likes: sin validación comunitaria.
- Fecha y estado del modelo: diciembre de 2026; verificar compatibilidad de versiones.
- Los responsables de su uso son quienes lo despliegan; cumplir la legislación aplicable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trishool-ai/GLM-5.4-UNCENSORED-NVFP4
- Modelo base: https://huggingface.co/RadixArk/GLM-5.4-NVFP4
- Borrador de decodificación especulativa: https://huggingface.co/Inferact/GLM-5.4-DFlash2
- Licencia: LICENSE en el repositorio
- Créditos: Z.ai (GLM-5.4), RadixArk (cuantización NVFP4), OpenUncensored (edición de rechazo), Inferact (borrador DFlash2)
