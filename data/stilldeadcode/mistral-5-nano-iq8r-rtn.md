# StillDeadcode/mistral-5-nano-iq8r-rtn

## Resumen

Mistral 5 Nano IQ8R-RTN es una conversión cuantizada del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` (denominado comercialmente Mistral 5 Nano, 95B-A7B), publicada por el usuario StillDeadcode en formato `.rad`, un contenedor propietario para el motor de inferencia radiance (versión 2.11.0 o superior) orientado a GPUs AMD RDNA4 con ROCm. El modelo conserva la arquitectura Mixture-of-Experts (MoE) del original, con 256 expertos enrutados, y añade una torre de visión Pixtral en bf16, lo que lo convierte en un modelo multimodal image-text-to-text.

La conversión aplica una cuantización híbrida: el tronco (trunk) y las cabezas MTP se cuantizan a int8 con rotación Hadamard FWHT-128 y búsqueda de escala (RTN), mientras que los 256 expertos enrutados se mantienen en formato nativo OCP MXFP4. La cabeza de salida (`lm_head`) queda en int8 sin rotar con grupo 128. El contenedor pesa 55,16 GiB y soporta una ventana de contexto de 1.048.576 tokens (1M), además de decodificación especulativa mediante una cabeza drafter MTP de 2 bits con hasta 7 tokens especulativos y profundidad adaptativa.

Su relevancia radica en que ofrece una vía de despliegue de un modelo MoE de 95B parámetros totales y 7B activos sobre hardware AMD RDNA4 (Radeon AI PRO R9700), con soporte de caché KV en FP8 nativo y visión integrada, algo poco habitual en el ecosistema de inferencia open source dominado por CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con 256 expertos enrutados; tronco transformer con torre de visión Pixtral; incluye cabezas MTP (multi-token prediction) |
| Parametros totales | 95B (denominacion 95B-A7B del modelo base) |
| Parametros activos | 7B (denominacion A7B del modelo base) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Tronco y MTP: int8 rotado (codes -127..127, escala bf16 por fila y cada 128 de K, FWHT-128, RTN con búsqueda de escala). Expertos enrutados: OCP MXFP4 nativo. lm_head: int8 sin rotar (grupo 128, escala bf16). Caché KV: FP8 nativo de 528 bytes. Torre de visión: bf16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other`) |
| Formato de pesos | Contenedor `.rad` (radiance), fichero `mistral-5-nano-iq8r-rtn.rad` de 55,16 GiB; tamano del repo 59,2 GB |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 95B parámetros totales con 7B activos por token, con 256 expertos enrutados tanto en el tronco como en las cabezas MTP. La conversión IQ8R-RTN no modifica la arquitectura: mantiene los expertos enrutados en su formato nativo OCP MXFP4 y aplica cuantización int8 con rotación Hadamard (transformada rápida de Walsh-Hadamard de tamaño 128, FWHT-128) a todas las capas lineales del tronco y de las cabezas MTP. La rotación Hadamard se emplea para redistribuir valores atípicos antes de la cuantización y reducir el error de redondeo, combinada con búsqueda de escala por fila y por bloque de 128 elementos en la dimensión K.

La decodificación especulativa se implementa mediante una cabeza drafter MTP acoplada de 2 bits, configurada con `num-speculative-tokens: 7` y profundidad adaptativa (con umbral de parada 0,90 y ajuste dinámico según carga). El modelo incorpora además una torre de visión Pixtral en bf16 y una caché KV en FP8 nativo de 528 bytes por entrada. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO, ya que la model card proporcionada se limita a documentar la conversión y la configuración de despliegue.

## Capacidades

- Generación de texto multimodal: pipeline `image-text-to-text` con torre de visión Pixtral en bf16, lo que permite procesar imágenes junto con texto.
- Razonamiento y generación de texto en un modelo MoE de 95B parámetros totales con 7B activos por token.
- Decodificación especulativa mediante cabeza drafter MTP de 2 bits con hasta 7 tokens especulativos y profundidad adaptativa.
- Ventana de contexto de 1.048.576 tokens (1M), adecuada para documentos extensos y conversaciones multi-turno largas.
- Caché KV en FP8 nativo (528 bytes) para reducir el consumo de memoria en contextos largos.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información proporcionada.
- Modo de razonamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos con imágenes: gracias a la ventana de 1M tokens y a la torre de visión Pixtral, el modelo puede procesar informes, contratos o expedientes completos que incluyan figuras, tablas escaneadas o diagramas, manteniendo el contexto íntegro sin truncamientos.
- Asistentes de atención al cliente multi-turno: la ventana de 1M tokens permite conservar historiales de conversación muy largos y adjuntar capturas o documentos del usuario, y la caché KV en FP8 reduce el coste de memoria por sesión.
- Despliegue de inferencia sobre hardware AMD RDNA4: la conversión está optimizada para radiance 2.11.0+ y ROCm, con configuraciones documentadas para una o dos Radeon AI PRO R9700 (`tp: 1` o `tp: 2`, `expert_tiered`), lo que permite servir un MoE de 95B en infraestructura AMD sin depender de CUDA.
- Procesamiento por lotes de alta concurrencia con contexto largo: la configuración documentada admite `max-num-seqs: 8` y `max-num-batched-tokens: 4096` en dos GPUs, o `max-num-seqs: 4` y `max-num-batched-tokens: 8192` en una GPU con 64 GB de RAM de host, útil para pipelines de extracción de información sobre corpus largos.
- Generación acelerada mediante decodificación especulativa: la cabeza drafter MTP con 7 tokens especulativos y profundidad adaptativa reduce la latencia en tareas de generación de texto largo, como resúmenes o redacción de informes.
- Evaluación e investigación de cuantización híbrida: el modelo sirve como referencia práctica para estudiar el impacto de la cuantización int8 con rotación Hadamard en el tronco combinada con expertos en MXFP4 nativo, y para medir el efecto de la decodificación especulativa MTP en un MoE de gran escala.
- Escenarios con memoria de host limitada mediante colocación jerárquica de expertos: la opción `expert_tiered` con `host-pool-mib` configurable (6144 MiB en `tp: 2`, 38912 MiB en `tp: 1`) permite descargar expertos a RAM de host y ajustar el equilibrio entre VRAM y memoria del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El contenedor pesa 55,16 GiB y la configuración de referencia usa dos Radeon AI PRO R9700 con `tp: 2` y un pool de host de 6144 MiB, o una sola Radeon AI PRO R9700 con `tp: 1`, `expert_tiered` y 64 GB de RAM de host (pool de 38912 MiB).
- GPU recomendadas: AMD Radeon AI PRO R9700 (RDNA4) con ROCm; el motor radiance 2.11.0+ está orientado a AMD RDNA4. No se documenta soporte para GPUs NVIDIA (A100, H100, RTX 4090) en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible. La única GPU documentada es la Radeon AI PRO R9700, de gama profesional.
- Opciones de despliegue: motor radiance 2.11.0+ con ROCm. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que el formato `.rad` es específico de radiance.
- Latencia y throughput estimados: no disponibles. La configuración incluye decodificación especulativa con `num-speculative-tokens: 7`, `draft-coupling: on`, `draft-verify: traversal`, `draft-window: fixed`, `draft-depth: adaptive` y `draft-hybrid: on`, pero no se publican cifras de rendimiento.
- Otros requisitos: `vision-tower-placement: ram` y `embedding-placement: ram` en ambas configuraciones, lo que implica que la torre de visión y los embeddings residen en RAM de host; `checkpoint-dtype: bf16`; `kv-cache-dtype: fp8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Mistral 5 Nano IQ8R-RTN (esta ficha) | 95B totales / 7B activos (MoE) | 1.048.576 tokens | Texto + imagen (Pixtral) | mistral-5-ecosystem-open-weight-license | `.rad` / radiance (AMD RDNA4, ROCm) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95B totales / 7B activos (MoE) | no disponible | Texto + imagen (pipeline image-text-to-text) | no disponible | no disponible |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada, más allá del modelo base del que deriva esta conversión.

## Limitaciones y advertencias

- Dependencia exclusiva del motor radiance: el formato `.rad` solo es utilizable con radiance 2.11.0+ sobre ROCm y GPUs AMD RDNA4; no hay constancia de compatibilidad con ecosistemas CUDA ni con formatos estándar como GGUF o safetensors.
- Licencia restrictiva: la licencia `mistral-5-ecosystem-open-weight-license` (etiqueta `other`) no es una licencia open source estándar; es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- Idiomas soportados no documentados: no se especifica qué lenguas cubre el modelo, lo que impide garantizar calidad en castellano u otros idiomas sin evaluación previa.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks que permitan acotar el riesgo de alucinación; en un MoE de 95B parámetros totales con 7B activos, el comportamiento puede variar según el enrutamiento de expertos.
- Ausencia de benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni de evaluación multimodal, por lo que no es posible comparar su rendimiento con alternativas sin medirlo directamente.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que indica que la conversión no ha sido validada por la comunidad.
- Configuración de memoria no trivial: la torre de visión y los embeddings se colocan en RAM de host, y la colocación `expert_tiered` requiere ajustar `host-pool-mib` (6144 MiB en `tp: 2`, 38912 MiB en `tp: 1`); una configuración incorrecta puede provocar fallos de memoria o degradación severa de latencia.
- Decodificación especulativa con profundidad adaptativa: parámetros como `draft-depth-stop: 0.90`, `draft-depth-lag: 1` y `draft-depth-load-from: 4` deben ajustarse al hardware; valores por defecto pueden no ser óptimos en todos los entornos.
- Caché KV en FP8: reduce el consumo de memoria, pero puede introducir pérdida de precisión en contextos muy largos; no se documenta el impacto medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StillDeadcode/mistral-5-nano-iq8r-rtn
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: `LICENSE.md` en el repositorio del modelo (https://huggingface.co/StillDeadcode/mistral-5-nano-iq8r-rtn/blob/main/LICENSE.md)
- Motor radiance: no se proporciona URL en la información disponible
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada
