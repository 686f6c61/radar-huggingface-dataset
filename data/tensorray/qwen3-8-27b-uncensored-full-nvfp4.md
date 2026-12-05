# TensorRay/Qwen3.8-27B-Uncensored-Full-NVFP4

## Resumen

Qwen3.8-27B-Uncensored-Full-NVFP4 es una cuantización NVFP4 completa (pesos y activaciones en 4 bits) del modelo abliterado `orcarouter/Qwen3.8-27B-Uncensored`, que a su vez deriva del `Qwen/Qwen3.8-27B` de Alibaba. El trabajo de cuantización lo publica TensorRay con el objetivo explícito de servir 131.072 tokens de contexto en una única GPU Blackwell de 24 GB, algo que la build mixta NVFP4+FP8 de orcarouter no permite (se queda en unos 22.080 tokens en la misma tarjeta).

El modelo base es un transformer híbrido de 64 capas con atención combinada: 48 capas de atención lineal Gated DeltaNet y 16 capas de atención completa, además de una torre de visión y una cabeza MTP (multi-token prediction) para decodificación especulativa. Tiene 27.781.427.952 parámetros totales (27,78 mil millones) y una ventana de contexto nativa de 262.144 tokens según la model card, aunque en 24 GB se miden 131.072 tokens reales.

La relevancia de esta ficha es doble: por un lado, demuestra que una cuantización NVFP4 completa (W4A4) puede preservar el tool calling en un modelo abliterado donde otras recetas lo rompen; por otro, es un caso práctico de despliegue de un modelo multimodal de casi 28B en hardware de consumo profesional (RTX PRO 4000 Blackwell SFF, 24 GB, 70 W). La licencia es Apache 2.0, pero el modelo es abliterado y no incorpora salvaguardas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration`: transformer híbrido con 64 capas (48 Gated DeltaNet de atención lineal + 16 de atención completa), torre de visión y cabeza MTP |
| Parámetros totales | 27.781.427.952 (27,78B) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens (límite del modelo); 131.072 tokens medidos en una GPU de 24 GB con pool KV de 141.663 tokens |
| Tipos de cuantización | NVFP4 (FP4 E2M1, grupos de 16 con escala FP8-E4M3 por grupo y escala global FP32 por tensor); pesos y activaciones; 496 lineales en NVFP4, 126 módulos en BF16 |
| Idiomas soportados | en, zh, de |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con `compressed-tensors` 0.20.1, esquema `nvfp4-pack-quantized`; `model_backbone.safetensors` (19,71 GB) + `model_mtp.safetensors` (0,85 GB), 2.687 tensores |

## Arquitectura y entrenamiento

El modelo base `Qwen3.8-27B` emplea una arquitectura híbrida poco habitual: de las 64 capas, 48 usan Gated DeltaNet (atención lineal con estado recurrente) y solo 16 usan atención completa. Esta mezcla reduce el coste de memoria del KV cache en contextos largos, lo que explica que la build NVFP4 pueda sostener 131k tokens en 24 GB. Incorpora además una torre de visión (27 bloques más un merger, 110 módulos en BF16) que lo convierte en un modelo image-text-to-text, y una cabeza MTP de 15 tensores que se mantiene en BF16 para preservar la tasa de aceptación de la decodificación especulativa.

El entrenamiento original de Qwen3.8-27B no se detalla en la información proporcionada (número de tokens, composición del dataset, uso de RLHF/DPO: no disponible). La modificación de orcarouter es una abliteración según Arditi et al. 2024, que elimina la dirección de rechazo del modelo base. La modificación de TensorRay es exclusivamente de cuantización: se aplicó `llm-compressor` 0.15.0 con `QuantizationModifier` (`targets: Linear`, `scheme: NVFP4`), en modo one-shot con redondeo al más cercano, sin GPTQ ni AWQ, usando el dataset `perfectblend` (la model card se corta en "32 s..." y no permite confirmar el número exacto de muestras). Se cuantizaron a NVFP4 los MLP de las 64 capas (192 lineales), las proyecciones q/k/v/o de las 16 capas de atención completa (64 lineales) y las proyecciones de las 48 capas Gated DeltaNet (240 lineales). Permanecen en BF16 el `lm_head`, la torre de visión, las conv1d de GDN, todas las normas, los embeddings y la cabeza MTP.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat y tokenizador idénticos al modelo BF16 original.
- Razonamiento y modo thinking (la model card menciona explícitamente "reasoning" y la existencia de etiquetas think en el modelo base).
- Generación de código y matemáticas (capacidades heredadas de la familia Qwen3).
- Tool calling / function calling: validado con 99/100 llamadas correctas en contextos de 24k a 124k tokens, y 20/20 por encima de 100k.
- Razonamiento agéntico multi-paso: 0 pérdidas de tool call en 96 ejecuciones de un prompt de agente.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, torre de visión en BF16).
- Decodificación especulativa mediante cabeza MTP en BF16.
- Multilingüe limitado a inglés, chino y alemán según la model card.
- Sin salvaguardas incorporadas (modelo abliterado): cumple peticiones que el base rechazaría.

## Casos de uso

- Agentes autónomos con contexto largo: el modelo mantiene 131k tokens en una sola GPU de 24 GB, lo que permite arrastrar historiales de herramientas, documentos y trazas de ejecución sin truncar. Adecuado para pipelines agénticos donde cada paso reinyecta el estado completo.
- Automatización de soporte técnico con acceso a documentación: la ventana de 131k permite incluir manuales completos y el historial de la conversación en el mismo prompt, con tool calling fiable para consultar sistemas internos.
- Análisis de imágenes en flujos documentales: al conservar la torre de visión en BF16, puede procesar capturas, diagramas o formularios y combinarlos con razonamiento textual en la misma sesión.
- Generación de código en producción: soporta function calling estable hasta 124k de contexto, lo que lo hace viable para asistentes de IDE o pipelines de CI/CD que necesiten invocar herramientas (ejecutar tests, consultar repositorios) sin perder la llamada.
- Investigación sobre alineación y seguridad: al ser un modelo abliterado con licencia Apache 2.0 y cuantización reproducible, sirve para estudiar cómo la cuantización agresiva afecta a la eliminación de la dirección de rechazo y a la fidelidad de las respuestas.
- Despliegue en estaciones de trabajo con GPU Blackwell de 24 GB: casos donde no hay presupuesto para A100/H100 y se necesita un modelo multimodal de casi 28B con contexto largo. La build mixta de orcarouter no cabe con contexto útil en esa tarjeta.
- Evaluación comparativa de recetas de cuantización: la model card documenta que otra receta NVFP4 completa rompía el tool calling (8/96 fallos) mientras esta no (0/96), lo que lo convierte en referencia para estudiar la sensibilidad del formato de llamadas a la cuantización.

## Benchmarks y rendimiento

Los datos publicados en la model card son medidas de despliegue y de fiabilidad de tool calling, no benchmarks académicos estándar (MMLU, HumanEval, GSM8K no están disponibles).

| Métrica | Este build (NVFP4 completo) | Build mixta NVFP4+FP8 de orcarouter |
|---|---|---|
| Pesos en disco | 20,58 GB | 24,72 GB |
| Pesos en GPU | 17,53 GiB | 21,38 GiB |
| Contexto máximo que arranca en 24 GB | 131.072 tokens (pool KV 141.663) | 22.080 tokens (util 0,97, len 32k) |
| Decodificación, 1 stream | 22,9 tok/s | no disponible |
| Decodificación, 4 streams | 89 tok/s totales | no disponible |
| Pérdida de tool call (96 ejecuciones) | 0/96 | no disponible |
| Tool calls correctas 24k–124k (100 ejecuciones) | 99/100 (20/20 por encima de 100k) | no disponible |

Hardware de medida: NVIDIA RTX PRO 4000 Blackwell SFF (24 GB, 70 W), vLLM 0.34.0 con `compressed-tensors` y FlashInfer CUTLASS NVFP4 GEMM. Como referencia cruzada, la model card menciona otro fine-tune uncensored de Qwen3.8-27B con la misma receta NVFP4 completa que perdía 8/96 tool calls, frente a 0/96 de este build.

## Requisitos de hardware

- VRAM estimada para inferencia: 17,53 GiB de pesos en GPU; con pool KV de 141.663 tokens el total encaja en 24 GB. Para contextos menores el requisito baja proporcionalmente.
- GPU recomendadas: NVIDIA RTX PRO 4000 Blackwell SFF (24 GB), cualquier GPU Blackwell de 24 GB o más (por el soporte NVFP4 y FlashInfer CUTLASS). En GPUs sin soporte nativo de FP4 el rendimiento caerá o el modelo no arrancará con esta ruta.
- Cabe en GPU de consumo: sí, en tarjetas Blackwell de 24 GB. En arquitecturas anteriores (Ada, Ampere) no se garantiza el soporte NVFP4 nativo.
- Opciones de despliegue: vLLM 0.34.0 con `compressed-tensors` (ruta validada por el autor). llama.cpp, Ollama y TGI no están documentados para este formato en la información disponible.
- Latencia y throughput: 22,9 tok/s en un stream y 89 tok/s agregados con 4 streams, medidos en la RTX PRO 4000 Blackwell SFF de 70 W.
- El autor descartó `--cpu-offload-gb` porque fuerza a cada token a cruzar PCIe; no se recomienda como alternativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TensorRay/Qwen3.8-27B-Uncensored-Full-NVFP4 | 27,78B | 262.144 (131.072 en 24 GB) | NVFP4 W4A4 | Apache 2.0 | Hugging Face, 214 descargas |
| orcarouter/Qwen3.8-27B-Uncensored-NVFP4 | 27,78B (mismo base) | 262.144 (22.080 en 24 GB) | Mixta NVFP4 + FP8 | Apache 2.0 | Hugging Face |
| orcarouter/Qwen3.8-27B-Uncensored (BF16) | 27,78B | 262.144 | BF16 | Apache 2.0 | Hugging Face, 55,59 GB en 18 shards |
| Qwen/Qwen3.8-27B (base con salvaguardas) | 27,78B | 262.144 | BF16 y otras | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks académicos comparativos entre estas variantes en la información proporcionada; la comparación disponible se limita a contexto útil en 24 GB, tamaño en disco/GPU y fiabilidad de tool calling.

## Limitaciones y advertencias

- Modelo abliterado: la dirección de rechazo se ha eliminado, por lo que cumplirá peticiones dañinas, poco éticas o ilegales que el Qwen3.8-27B base rechazaría. No tiene guardarraíles incorporados.
- No debe exponerse directamente a usuarios finales sin moderación y prevención de abuso propias.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual en la información disponible; al ser un modelo abliterado, la calibración de rechazo y la honestidad pueden diferir del base.
- Idiomas limitados a inglés, chino y alemán según la model card; el rendimiento en castellano no está documentado.
- La cuantización NVFP4 agresiva puede degradar capacidades respecto al BF16 original; la model card solo valida tool calling y contexto, no razonamiento ni matemáticas.
- El soporte depende de hardware Blackwell y de vLLM 0.34.0 con `compressed-tensors`; no hay rutas documentadas para llama.cpp, Ollama o TGI.
- La licencia Apache 2.0 permite uso comercial, pero el uso debe cumplir la legislación aplicable; el autor declina responsabilidad por mal uso.
- La model card está truncada en la sección de calibración ("32 s..."), por lo que no se puede confirmar el volumen exacto de datos de calibración.
- El modelo tiene solo 214 descargas y 2 likes en el momento de la consulta: es una publicación reciente (creada el 27 de noviembre de 2026) con validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorRay/Qwen3.8-27B-Uncensored-Full-NVFP4
- Modelo base abliterado: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Build mixta NVFP4+FP8 de orcarouter: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored-NVFP4
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Herramienta de cuantización llm-compressor: https://github.com/vllm-project/llm-compressor
- Referencia de abliteración (Arditi et al. 2024): no disponible enlace directo en la información proporcionada
- Repositorio de vLLM: no disponible enlace directo en la información proporcionada
