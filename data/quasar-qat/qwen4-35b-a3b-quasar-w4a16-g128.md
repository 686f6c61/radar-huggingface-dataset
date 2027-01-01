# QUASAR-QAT/Qwen4-35B-A3B-QUASAR-W4A16-G128

## Resumen

Qwen4-35B-A3B-QUASAR-W4A16-G128 es un checkpoint cuantizado en INT4 (W4A16, `group_size=128`) del modelo multimodal Qwen4-35B-A3B de Alibaba/Qwen, producido por QUASAR-QAT mediante entrenamiento consciente de la cuantización (QAT) con el metodo QUASAR. El modelo base es una arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, y el checkpoint mantiene en BF16 la atencion, los expertos compartidos, el router, los embeddings, el codificador de vision (27 bloques) y la cabeza MTP de decodificacion especulativa, mientras que los 256 expertos enrutados de 40 capas se almacenan en INT4 simetrico.

La relevancia practica radica en que el checkpoint ocupa 45,35 GB en total, y con la descarga a disco de la tabla n-gram (`--engram-config '{"disk_offload": true}'`) la VRAM residente baja a 24,87 GB (23,16 GiB), lo que permite servir el modelo en 2x RTX 3090/4090 con tensor parallelism 2 (11,6 GiB por GPU) o en una unica GPU de 32-48 GB (RTX 5090, A6000, L40S). Todo ello con kernels Marlin nativos de vLLM para Ampere, Ada, Hopper y Blackwell, y con licencia Apache 2.0.

El checkpoint esta optimizado para cargas agenticas y multimodales de contexto largo: admite razonamiento con etiquetas think, function calling, entrada image-text-to-text y decodificacion especulativa con la cabeza MTP. La model card reporta mejor perplexidad que el original en BF16 en Wiki-2048 y Chat, y mejor fidelidad de cola (p99 y p99.9 KLD) que la alternativa W4A16 con `group_size=32`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) multimodal, con expertos enrutados e expertos compartidos, router y cabeza MTP para decodificacion especulativa |
| Parametros totales | 35B (35.000 millones, segun nombre del modelo; el recuento no esta verificado en la model card) |
| Parametros activos | 3B (3.000 millones, segun nombre A3B) |
| Longitud de contexto | No disponible (la model card lo etiqueta como long-context, pero no indica la cifra) |
| Tipos de cuantizacion | INT4 simetrico W4A16 `group_size=128` (`pack-quantized` en `compressed-tensors`) para expertos enrutados; BF16 para atencion, expertos compartidos, router, embeddings, `lm_head`, vision encoder y cabeza MTP; FP8 E4M3 para la tabla n-gram PLE |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato `compressed-tensors` `pack-quantized`), 11 shards; compatibles con vLLM y kernels Marlin |

Otras especificaciones relevantes:

| Componente | Precision | Tamano |
|---|---|---|
| Expertos MoE enrutados (256 expertos x 40 capas) | INT4 simetrico (`group_size=128`) | 16,61 GB (15,47 GiB) |
| Atencion, expertos compartidos, router, embeddings y `lm_head` | BF16 | 5,65 GB (5,26 GiB) |
| Codificador de vision (27 bloques) | BF16 | 0,89 GB (0,83 GiB) |
| Cabeza MTP actualizada (Dec-7) | BF16 | 1,72 GB (1,60 GiB) |
| Pesos residentes en GPU (con offload SSD de n-gram) | — | 24,87 GB (23,16 GiB) |
| Tabla de embeddings n-gram PLE (FP8 oficial de Qwen) | FP8 E4M3 | 20,48 GB (19,07 GiB) |
| Checkpoint total (todo en VRAM) | — | 45,35 GB (42,24 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con 256 expertos enrutados por capa a lo largo de 40 capas, mas expertos compartidos, router, codificador de vision de 27 bloques y una cabeza de decodificacion especulativa MTP (multi-token prediction). El checkpoint de QUASAR-QAT aplica cuantizacion simetrica INT4 con `group_size=128` exclusivamente a los expertos enrutados, dejando en BF16 las componentes sensibles a la precision (atencion, expertos compartidos, router, embeddings, `lm_head`, vision y MTP). El metodo QUASAR es un enfoque de Quantization-Aware Training descrito en el paper arXiv:2608.13966, y los pesos se exportan en el formato estandar `compressed-tensors` `pack-quantized` para ser consumidos por los kernels Marlin W4A16 de vLLM.

La model card destaca que `group_size=128` reduce 4x las cargas de escalas en los kernels Marlin respecto a `group_size=32`, y que el checkpoint se empaqueta en 11 shards. No se documentan en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion exacta del dataset, ni si hubo fases de RLHF o DPO. La model card tampoco detalla innovaciones adicionales del metodo QUASAR mas alla de su naturaleza QAT y su integracion con `compressed-tensors`.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (etiquetas think) y parametro `reasoning_effort="high"`.
- Procesamiento multimodal image-text-to-text: entrada de imagenes junto con texto mediante el codificador de vision de 27 bloques en BF16.
- Function calling y tool calling nativos: la configuracion de vLLM usa `--tool-call-parser qwen4` y `--enable-auto-tool-choice`, y la model card lo etiqueta como agentic.
- Razonamiento multi-paso y flujos agenticos, con parser de razonamiento `qwen4` (`--reasoning-parser qwen4`).
- Contexto largo (etiquetado como long-context; la cifra exacta no esta disponible).
- Decodificacion especulativa con cabeza MTP (`--speculative-config '{"method":"mtp","num_speculative_tokens":2,"index_share_for_mtp_iteration":true}'`).
- Capacidades multilingues (idiomas listados: ingles y multilingue).
- Soporte de memoria/recuperacion mediante tabla n-gram PLE en FP8 con opcion de offload a CPU o disco.

## Casos de uso

- Servicio de atencion al cliente multimodal: el modelo puede recibir capturas de pantalla o imagenes de producto junto con texto y mantener conversaciones multi-turno, con el modo thinking activado para razonamiento y `--tool-call-parser qwen4` para consultar sistemas internos. Es adecuado porque combina vision, tool calling y razonamiento en un unico checkpoint que cabe en 2x RTX 3090/4090.
- Agentes de automatizacion de tareas: con function calling nativo y razonamiento multi-paso, se puede desplegar un agente que consulte APIs, ejecute herramientas y encadene pasos en vLLM con `--enable-auto-tool-choice`.
- Asistente de codigo y soporte tecnico: el modelo puede generar y revisar codigo con razonamiento activado y contexto largo, integrandose en un endpoint OpenAI-compatible servido por vLLM.
- Procesamiento de documentos con imagenes: extraccion y razonamiento sobre capturas, graficos o pantallas, usando el codificador de vision en BF16 y el modo thinking para tareas de analisis.
- Despliegue en hardware consumer para desarrollo e I+D: el checkpoint cabe en una RTX 5090 de 32 GB o en 2x RTX 3090/4090 con TP=2 y offload SSD de la tabla n-gram, lo que permite evaluar un MoE de 35B en estaciones de trabajo sin servidores de 80 GB.
- Inferencia de alta concurrencia en servidores: en A100/H100 de 80 GB se puede mantener el checkpoint completo en VRAM (42,24 GiB) sin I/O de disco, con decodificacion especulativa MTP para reducir latencia por token.
- Razonamiento con recuperacion de conocimiento: la tabla n-gram PLE en FP8 y su opcion de offload permiten usar el modelo como base de un asistente con memoria de n-gramas, con `--engram-config` configurable segun el presupuesto de VRAM.

## Benchmarks y rendimiento

La model card publica una comparativa de evaluacion frente a logits de referencia del original en BF16, sobre WikiText-2 (48 x 2.048 = 98.304 tokens) y Chat multi-turno (32 x 2.048 = 65.536 tokens):

| Modelo | Group size | Tamano (shards) | Chat p99 KLD ↓ | Chat p99.9 KLD ↓ | Wiki-2048 PPL ↓ | Chat PPL ↓ |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B-QUASAR-W4A16-G128 (este modelo) | 128 | 45,35 GB (11) | 1,74 | 5,27 | 6,88 | 3,43 |
| Tech2wild W4A16-FP8PLE | 32 | 45,72 GB (34) | 1,86 | 7,05 | 7,23 | 3,82 |
| Original BF16 (referencia) | — | 67,40 GB | 0,00 | 0,00 | 7,19 | 3,86 |

Segun la model card, el checkpoint reduce el KLD de cola p99 de Chat en un 6,6%, el peor caso p99.9 en un 25,2% (5,27 frente a 7,05) y mejora la perplexidad en Wiki-2048 (6,88 frente a 7,23, -4,9%) y en Chat (3,43 frente a 3,82, -10,1%) respecto a la alternativa W4A16-FP8PLE; ambas metricas PPL quedan por debajo del original BF16. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 24,87 GB (23,16 GiB) de pesos residentes con offload SSD de la tabla n-gram; 45,35 GB (42,24 GiB) si se mantiene todo el checkpoint en VRAM.
- 2x RTX 3090 o 2x RTX 4090 (24 GB cada una) con TP=2 y n-gram en NVMe: 11,6 GiB por GPU, con margen amplio para cache KV.
- GPU unica de 32-48 GB: RTX 5090 (32 GB), RTX A6000, RTX 6000 Ada o L40S (48 GB), con n-gram en NVMe.
- GPU de 80 GB: A100 o H100, con `--engram-config '{"cpu_offload": false, "disk_offload": false}'` para mantener todo en VRAM con cero I/O de disco.
- Cabe en GPU consumer: si, en RTX 5090 de 32 GB (una GPU) o en 2x RTX 3090/4090 de 24 GB con TP=2 y offload de la tabla n-gram.
- Opciones de despliegue: vLLM (`vllm/vllm-openai:qwen4`) con kernels Marlin para Ampere, Ada, Hopper y Blackwell; configuracion con `--tensor-parallel-size`, `--engram-config`, `--speculative-config`, `--reasoning-parser qwen4`, `--tool-call-parser qwen4` y `--enable-auto-tool-choice`.
- Parametros de muestreo recomendados: `temperature=1.0`, `top_p=0.95`, `top_k=20`, `reasoning_effort="high"`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precio de pesos | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QUASAR-W4A16-G128 (este) | 35B totales / 3B activos | No disponible (long-context) | 45,35 GB (11 shards) | Apache 2.0 | Wiki PPL 6,88; Chat PPL 3,43; Chat p99 KLD 1,74 |
| Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE | 35B totales / 3B activos | No disponible | 45,72 GB (34 shards) | No disponible | Wiki PPL 7,23; Chat PPL 3,82; Chat p99 KLD 1,86 |
| Qwen/Qwen4-35B-A3B (original BF16) | 35B totales / 3B activos | No disponible | 67,40 GB | Apache 2.0 (segun este repo) | Wiki PPL 7,19; Chat PPL 3,86 |
| QUASAR-QAT/Qwen4-35B-A3B-QUASAR-NVFP4 (W4A4, Blackwell) | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 (segun este repo) | No disponible |
| QUASAR-QAT/Qwen4-35B-A3B-QUASAR-MLX-4bit (Mac) | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 (segun este repo) | No disponible |

La model card enlaza ademas un GGUF de 12 niveles (`QUASAR-QAT/Qwen4-35B-A3B-GGUF`) y un `Swift-Qwen4-35B-A3B-GGUF`, de los que no se dan especificaciones en la informacion disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; el entrenamiento y la composicion del dataset del modelo base no estan disponibles.
- Riesgo de alucinacion: el modelo base y el checkpoint no incluyen evaluaciones de fiabilidad factual en la informacion disponible; el modo thinking reduce el riesgo pero no lo elimina.
- La fidelidad numerica del checkpoint se evalua frente al original BF16, no frente a datos de referencia; el KLD no es cero (p99 1,74, p99.9 5,27) y la cuantizacion introduce desviaciones de cola.
- Las cifras de parametros provienen del nombre del modelo y la model card indica explicitamente que el recuento de parametros no esta verificado; no se debe inferir VRAM ni tamano de pesos a partir de ellas sin comprobacion.
- La longitud de contexto no se especifica en la informacion disponible, aunque el modelo se etiqueta como long-context.
- Los idiomas soportados se listan como ingles y multilingue sin detalle de cobertura por idioma; no hay datos sobre rendimiento en castellano.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen4-35B-A3B y las tablas FP8 n-gram pueden tener condiciones adicionales no detalladas en la informacion disponible.
- El despliegue con offload SSD de la tabla n-gram introduce I/O de disco y dependencia de un NVMe; el rendimiento depende del almacenamiento.
- El modelo esta disenado para vLLM con kernels Marlin (Ampere, Ada, Hopper y Blackwell); otros runtimes o GPUs no estan documentados.
- Las etiquetas de razonamiento y tool calling requieren los parsers `qwen4` en vLLM; no se documenta su comportamiento en otros frameworks.

## Enlaces

- Hugging Face: https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-QUASAR-W4A16-G128
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Project page: https://quasar-qat.github.io/
- Paper (arXiv:2608.13966): https://arxiv.org/abs/2608.13966
- Codigo: https://github.com/vincentcounathe/quasar-qat
- Qwen4 GGUF (12 tiers): https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-GGUF
- NVFP4 (Blackwell): https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-QUASAR-NVFP4
- MLX 4-bit (Mac): https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-QUASAR-MLX-4bit
- Swift-Qwen4 GGUF: https://huggingface.co/QUASAR-QAT/Swift-Qwen4-35B-A3B-GGUF
- Alternativa W4A16-FP8PLE: https://huggingface.co/Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE
