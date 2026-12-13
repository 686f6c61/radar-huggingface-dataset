# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4 es una cuantizacion de precision mixta del modelo `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, publicada por Xylolabs. El modelo base es un transformer hibrido de NVIDIA que combina capas de atencion con capas Mamba-2 y una arquitectura MoE (Mixture of Experts) con 30B parametros totales y 3B parametros activos, disenado para inferencia de baja latencia con un coste computacional reducido por token.

La contribucion de Xylolabs es la cuantizacion: reduce el peso de 65,827 GB en BF16 a 21,546 GB mediante una combinacion de NVFP4 (W4A16 con escalas de grupo E4M3 de tamano 16) aplicado a las proyecciones de los expertos enrutados y compartidos y al `lm_head`, y FP8 con escalas de activacion calibradas en las capas Mamba-2. Las capas de atencion, los routers MoE, los embeddings, las normas y los tensores MTP se mantienen bit-exactos respecto al modelo original.

Es relevante porque permite desplegar un modelo MoE de 30B con calidad casi identica al BF16 (KL medio de 0,027956 en la variante W4A16+W8A8) en GPUs NVIDIA Blackwell y Hopper mediante vLLM, reduciendo a un tercio el espacio de pesos y habilitando su uso en entornos con VRAM limitada sin recurrir a GGUF de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas de atencion, capas Mamba-2 y MoE (familia `nemotron_h`) |
| Parametros totales | 30B (segun denominacion del modelo base) |
| Parametros activos | 3B (segun denominacion del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16, E2M1 con escalas E4M3 grupo-16) y FP8 (W8A8/W8A16) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (OpenMDW License Agreement, version 1.1) |
| Formato de pesos | safetensors (ModelOpt), 5 shards, 21,546 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido que intercala 6 capas de atencion con 46 capas Mamba-2 (state space model), e incorpora 23 routers MoE que dirigen el trafico hacia expertos enrutados y compartidos. La cuantizacion de Xylolabs actua sobre 5.888 proyecciones de expertos MoE enrutados, 46 proyecciones de expertos compartidos y el `lm_head` con W4A16_NVFP4, mientras que las 46 capas Mamba-2 (`in_proj`/`out_proj`) usan FP8 con escalas de activacion calibradas. Los 270 tensores MTP (multi-token prediction) se conservan intactos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO, ya que la model card del repositorio cuantizado no los detalla. La innovacion tecnica destacable de esta publicacion es la preservacion bit-exacta de componentes sensibles (atencion, routers, embeddings, normas y MTP) mientras se cuantiza agresivamente el resto, lo que permite mantener la calidad del BF16 con un tercio del peso.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Nemotron 3.5 Lightning; no se detallan en la model card.
- Prediccion multi-token (MTP): los 270 tensores MTP se conservan bit-exactos, lo que sugiere soporte de decodificacion especulativa o generacion multi-token.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Despliegue en produccion con vLLM: el modelo se sirve con `vllm serve ... --quantization modelopt` en GPUs Blackwell o Hopper, lo que permite exponer una API compatible con OpenAI para generacion de texto a bajo coste de VRAM.
- Inferencia en GPUs de gama alta con VRAM limitada: al ocupar 21,546 GB en lugar de 65,827 GB, cabe en tarjetas como H100 de 80 GB con margen amplio para KV cache y batching, o en configuraciones multi-GPU mas pequenas.
- Servicio conversacional de baja latencia: la arquitectura MoE con 3B parametros activos reduce el coste por token, adecuado para chat multi-turno con throughput alto.
- Generacion de codigo asistida: el modelo base esta orientado a text-generation y conversacion; puede integrarse en asistentes de codigo, aunque no se documentan benchmarks especificos de HumanEval.
- Procesamiento de texto a gran escala: la combinacion de Mamba-2 y atencion permite manejar secuencias largas con coste lineal en las capas SSM, util para resumen y extraccion de informacion sobre documentos extensos.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir el impacto de NVFP4 frente a GGUF Q4_K_M en tareas de chat y texto held-out, segun los datos de KL publicados.
- Fine-tuning o destilacion sobre el modelo cuantizado: no recomendado directamente por la cuantizacion, pero el modelo base BF16 esta disponible para ese fin.

## Benchmarks y rendimiento

Datos de la model card, medidos en NVIDIA H200 con referencia PyTorch BF16. KL menor es mejor; Top-1 es la coincidencia de token mas probable.

| Cuantizacion | Precision | Tamano (GB) | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | 33+7 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | W4A16+W8A8 | 21,546 | 0,031067 | 0,023407 | 0,029395 | 0,027956 | 93,03% | 30/33 + 7/7 |
| Xylolabs NVFP4 | W4A16+W8A16 | 21,546 | 0,027920 | 0,020941 | 0,025566 | 0,024809 | 93,39% | no disponible |
| Stock llama.cpp Q4_K_M | GGUF | 25,431 | 0,026610 | 0,026080 | 0,029790 | 0,027493 | 93,31% | 31/33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 21,5 GB solo para pesos; hay que anadir KV cache y overhead del runtime (no cuantificado en la model card).
- GPU recomendadas: NVIDIA Blackwell (por ejemplo B200) y Hopper (H100/H200), segun indica el autor; la medicion de accuracy se realizo en H200.
- Cabe en GPU consumer: no confirmado; el autor solo menciona Blackwell y Hopper, y no se garantiza soporte en Ada Lovelace (RTX 4090) ni anteriores.
- Opciones de despliegue: vLLM con `--quantization modelopt`; el formato es safetensors ModelOpt, no GGUF, por lo que llama.cpp/Ollama no son compatibles directamente con estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|---|---|
| Xylolabs NVFP4 (este) | 30B totales / 3B activos | no disponible | safetensors ModelOpt | 21,546 GB | OpenMDW-1.1 | Mean KL 0,027956; Top-1 93,03% |
| NVIDIA Nemotron 3.5 Lightning 30B-A3B BF16 | 30B totales / 3B activos | no disponible | safetensors BF16 | 65,827 GB | OpenMDW-1.1 | Referencia de calidad |
| llama.cpp Q4_K_M (GGUF) | 30B totales / 3B activos | no disponible | GGUF | 25,431 GB | OpenMDW-1.1 | Mean KL 0,027493; Top-1 93,31% |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida de fidelidad medible (KL medio de 0,027956 en W4A16+W8A8), aunque pequena; en tareas sensibles a la distribucion de probabilidad puede degradar ligeramente la calidad frente al BF16.
- Solo se garantiza soporte en GPUs NVIDIA Blackwell y Hopper con vLLM; no hay confirmacion de funcionamiento en otras arquitecturas ni runtimes.
- Los pesos estan en formato ModelOpt safetensors, incompatibles con llama.cpp, Ollama y otras herramientas que esperan GGUF.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la model card del repositorio cuantizado.
- La licencia OpenMDW-1.1 es una licencia "other" con terminos propios; es necesario revisar LICENSE, NOTICE y MANIFEST antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-13; no hay evidencia de uso en produccion.
- El recuento de parametros (30B/3B) proviene de la denominacion del modelo base y no ha sido verificado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4/blob/main/accuracy-by-size.csv
- LICENSE: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4/blob/main/NOTICE
- MANIFEST: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4/blob/main/MANIFEST
