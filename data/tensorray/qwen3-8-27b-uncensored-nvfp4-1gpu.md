# TensorRay/Qwen3.8-27B-Uncensored-NVFP4-1GPU

## Resumen

Qwen3.8-27B-Uncensored-NVFP4-1GPU es un empaquetado cuantizado del modelo abliterado `orcarouter/Qwen3.8-27B-Uncensored`, publicado por TensorRay. El modelo subyacente deriva de `Qwen/Qwen3.8-27B` de Alibaba, al que orcarouter aplicó una eliminación de la dirección de rechazo (abliteration, Arditi et al. 2024). Este repositorio no modifica los pesos en cuanto a comportamiento: solo aplica una cuantización NVFP4 completa (pesos y activaciones en 4 bits) sobre la torre de texto.

La relevancia de este build es de despliegue: consigue servir 131.072 tokens de contexto en una única tarjeta Blackwell de 24 GB (RTX PRO 4000 Blackwell SFF), frente a los 22.080 tokens que alcanza el build mixto NVFP4+FP8 de orcarouter en el mismo hardware. Lo logra reduciendo el peso en GPU de 21,38 GiB a 17,53 GiB, liberando unos 3,9 GiB que se destinan al pool de KV.

La arquitectura es `Qwen3_5ForConditionalGeneration`: 64 capas con atención híbrida (48 capas de atención lineal Gated DeltaNet y 16 de atención completa), torre de visión y cabeza MTP para decodificación especulativa. El modelo es multimodal (image-text-to-text), soporta function calling y razonamiento, y está disponible bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration`: transformer híbrido con 64 capas (48 Gated DeltaNet de atención lineal + 16 de atención completa), torre de visión y cabeza MTP |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (límite del modelo); 131.072 tokens medidos en una GPU de 24 GB (pool de KV de 141.663 tokens) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, grupos de 16 con escala FP8-E4M3 por grupo y escala global FP32 por tensor; activaciones FP4 dinámicas por grupo de 16). `lm_head`, torre de visión, conv1d de GDN, normas, embeddings y cabeza MTP en BF16 |
| Idiomas soportados | en, zh, de |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` 0.20.1, esquema `nvfp4-pack-quantized` (`model_backbone.safetensors` 19,71 GB + `model_mtp.safetensors` 0,85 GB; 2.687 tensores) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de 64 capas que combina 48 capas de atención lineal Gated DeltaNet con 16 capas de atención completa, lo que reduce el coste de atención en contextos largos. Incluye una torre de visión (27 bloques más merger) que lo convierte en un modelo image-text-to-text, y una cabeza MTP (multi-token prediction) que habilita decodificación especulativa. Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, fases de RLHF/DPO) no están disponibles en la información proporcionada.

La modificación de orcarouter consiste en abliteration: eliminación de la dirección de rechazo siguiendo el método de Arditi et al. 2024, documentado en su propia model card. La modificación de TensorRay es exclusivamente de cuantización: NVFP4 sobre las 496 capas `Linear` de la pila de texto (192 del MLP, 64 de atención completa, 240 de Gated DeltaNet), manteniendo 126 módulos en la lista de ignorados en BF16. La calibración se realizó con `llm-compressor` 0.15.0 mediante `QuantizationModifier` one-shot con redondeo al más cercano (sin GPTQ ni AWQ) sobre datos `perfectblend` (la model card se interrumpe en "32 s..." y no detalla más). La cabeza MTP se mantiene en BF16 para preservar la tasa de aceptación de la decodificación especulativa, y la torre de visión también queda en BF16, igual que en los builds de orcarouter.

## Capacidades

- Generación de texto y razonamiento multi-paso (el tag `reasoning` está presente; la model card menciona etiquetas think en el ecosistema Qwen, aunque este build no las documenta explícitamente).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`), con torre de visión en BF16.
- Function calling y tool calling: medido con 0 pérdidas en 96 ejecuciones de un prompt de agente, y 99/100 llamadas correctas con contextos de 24k a 124k tokens (20/20 por encima de 100k).
- Capacidades de agente y razonamiento multi-paso, apoyadas en el contexto largo y en el soporte de herramientas.
- Decodificación especulativa mediante cabeza MTP en BF16.
- Multilingüe en inglés, chino y alemán.
- Contexto largo: hasta 131.072 tokens servibles en una GPU de 24 GB.
- Al ser un modelo abliterado, responde a solicitudes que el modelo base rechazaría (ver limitaciones).

## Casos de uso

- Agentes autónomos con herramientas: el modelo mantiene llamadas a función correctas hasta 124k tokens de contexto (99/100 en las pruebas del autor), lo que permite agentes de múltiples pasos con historial largo y salida estructurada en una sola GPU de 24 GB.
- Asistencia sobre repositorios o documentación extensa: con 131k tokens de contexto se puede cargar un conjunto amplio de ficheros y mantener conversaciones multi-turno sin truncar, algo inviable con el build mixto (22k tokens) en el mismo hardware.
- Procesamiento de documentos con imagen: la torre de visión permite extraer información de capturas, diagramas o PDFs escaneados junto con texto en la misma ventana.
- Despliegue en estaciones de trabajo con una sola RTX PRO 4000 Blackwell SFF: throughput medido de 22,9 tok/s en un stream y 89 tok/s agregados con 4 streams, adecuado para prototipos y servicios de baja concurrencia.
- Investigación sobre alineación y seguridad: al ser abliterado y sin guardarraíles, sirve para estudiar comportamiento de modelos sin rechazo, red teaming controlado y evaluación de mecanismos de moderación externos.
- Generación de código y texto técnico en inglés, chino y alemán dentro de pipelines internos, con la advertencia de que requiere moderación propia si se expone a usuarios finales.
- Evaluación de recetas de cuantización: el repositorio documenta comparativas entre NVFP4 completo y mixto NVFP4+FP8, útil como referencia para decidir esquemas de cuantización en tarjetas de 24 GB.

## Benchmarks y rendimiento

Los datos publicados por el autor son medidas de despliegue y de fiabilidad de tool calling, no benchmarks académicos estándar (MMLU, HumanEval, GSM8K no están disponibles).

| Metrica | Resultado |
|---|---|
| Pesos en disco | 20,58 GB (build mixto de orcarouter: 24,72 GB) |
| Pesos en GPU | 17,53 GiB (build mixto: 21,38 GiB) |
| Decodificacion, 1 stream | 22,9 tok/s |
| Decodificacion, 4 streams | 89 tok/s agregados |
| Contexto maximo en GPU de 24 GB | 131.072 tokens (pool de KV 141.663); build mixto: 22.080 tokens |
| Perdidas de tool call (96 ejecuciones) | 0/96 (otro fine-tune con la misma receta NVFP4: 8/96) |
| Tool calls correctas de 24k a 124k de contexto (100 ejecuciones) | 99/100; 20/20 por encima de 100k |
| Hardware medido | NVIDIA RTX PRO 4000 Blackwell SFF (24 GB, 70 W) |
| Stack de servicio | vLLM 0.34.0, `compressed-tensors`, FlashInfer CUTLASS NVFP4 GEMM |

No se han publicado resultados de benchmarks académicos en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 17,53 GiB de pesos en GPU más el pool de KV; con 24 GB se sirven 131.072 tokens de contexto (pool de 141.663 tokens). El build mixto de orcarouter ocupa 21,38 GiB y solo alcanza 22.080 tokens en la misma tarjeta.
- GPU recomendadas: NVIDIA RTX PRO 4000 Blackwell SFF (24 GB) es la tarjeta medida; cualquier GPU Blackwell con soporte de NVFP4 y al menos 24 GB debería ser válida (por ejemplo, RTX 5090 o B200, aunque no se han medido en la información disponible). Las GPU Ampere y anteriores no soportan NVFP4 de forma nativa.
- Cabe en GPU de consumo: sí, en tarjetas Blackwell de 24 GB; no es viable en GPU sin soporte FP4.
- Opciones de despliegue: vLLM 0.34.0 con `compressed-tensors` y FlashInfer CUTLASS NVFP4 GEMM (stack medido). No se documenta soporte para llama.cpp, Ollama ni TGI. El autor descartó `--cpu-offload-gb` porque cada token cruzaría PCIe.
- Latencia y throughput: 22,9 tok/s en un stream y 89 tok/s con 4 streams en la RTX PRO 4000 Blackwell SFF de 70 W; no se publican latencias de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto en 24 GB | Pesos en GPU | Licencia | Notas |
|---|---|---|---|---|---|
| TensorRay/Qwen3.8-27B-Uncensored-NVFP4-1GPU | 27,78 B | 131.072 tokens | 17,53 GiB | Apache 2.0 | NVFP4 completo, tool calling 0/96 perdidas |
| orcarouter/Qwen3.8-27B-Uncensored-NVFP4 | 27,78 B | 22.080 tokens | 21,38 GiB | Apache 2.0 | Mixto NVFP4+FP8, misma abliteration |
| orcarouter/Qwen3.8-27B-Uncensored (BF16) | 27,78 B | no disponible en 24 GB | 55,59 GB en disco | Apache 2.0 | Pesos fuente sin cuantizar, 18 shards |
| Otro fine-tune Qwen3.8-27B uncensored con NVFP4 completo | 27,78 B (aproximado) | no disponible | no disponible | no disponible | 8/96 pérdidas de tool call en el harness del autor |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: cumple solicitudes dañinas, poco éticas o ilegales que el Qwen3.8-27B base rechazaría. No tiene guardarraíles integrados.
- No debe exponerse a usuarios finales sin moderación y prevención de abuso propias.
- Riesgo de alucinación inherente a los modelos de lenguaje; la cuantización NVFP4 puede degradar ligeramente la precisión frente al BF16, aunque el autor no publica métricas de calidad por tarea.
- Idiomas limitados a inglés, chino y alemán; el rendimiento en castellano no está documentado.
- La cuantización NVFP4 requiere hardware Blackwell; no hay soporte documentado para llama.cpp, Ollama o GPU Ampere.
- El contexto máximo real depende de la VRAM: 131.072 tokens medidos en 24 GB, frente al límite teórico de 262.144 del modelo.
- La licencia Apache 2.0 permite uso comercial, pero el uso debe cumplir la legislación aplicable; el autor declina responsabilidad por mal uso.
- El repositorio tiene pocas descargas (214) y likes (2), por lo que la validación comunitaria es escasa.
- La model card está incompleta en la sección de calibración (se corta en "32 s..."), lo que impide verificar la composición exacta del dataset de calibración.

## Enlaces

- Hugging Face: https://huggingface.co/TensorRay/Qwen3.8-27B-Uncensored-NVFP4-1GPU
- Modelo base abliterado: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Build mixto NVFP4+FP8 de orcarouter: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored-NVFP4
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Paper de abliteration (Arditi et al. 2024): no disponible en la información proporcionada
- Repositorio de vLLM: no disponible en la información proporcionada
- Demo o blog del autor: no disponible en la información proporcionada
