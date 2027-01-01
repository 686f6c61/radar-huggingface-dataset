# QUASAR-QAT/Qwen4-35B-A3B-QUASAR-NVFP4

## Resumen

Qwen4-35B-A3B-QUASAR-NVFP4 es un checkpoint cuantizado con entrenamiento consciente de cuantizacion (QAT) del modelo Qwen/Qwen4-35B-A3B, desarrollado por QUASAR-QAT. Emplea el metodo QUASAR para producir pesos NVFP4 (W4A4) en los expertos enrutados de la arquitectura MoE y mantiene en BF16 la atencion, los expertos compartidos, el router, los embeddings, el codificador de vision y la cabeza de decodificacion especulativa MTP.

El checkpoint se exporta en el formato estandar `compressed-tensors` (`nvfp4-pack-quantized`), por lo que es compatible con vLLM y SGLang sin codigo de inferencia personalizado. Su relevancia actual radica en que reduce el peso total del modelo a 46,86 GB (26,38 GB residentes en GPU si se descarga a NVMe la tabla n-gram FP8 de 20,48 GB), lo que permite servir el modelo en una unica GPU Blackwell de 32 GB como la RTX 5090.

El modelo conserva las capacidades multimodales (image-text-to-text) y de razonamiento del modelo base, con 256 expertos enrutados por capa en 40 capas, y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (`qwen4_moe`) multimodal con atencion BF16 y expertos enrutados NVFP4; incluye cabeza MTP de decodificacion especulativa |
| Parametros totales | No disponible (el recuento del Hub no esta verificado; el autor no declara el numero, solo el tamano en disco) |
| Parametros activos | No disponible en la informacion proporcionada |
| Longitud de contexto | No disponible (la model card lo etiqueta como `long-context`, sin cifra explicita) |
| Tipos de cuantizacion | NVFP4 W4A4 (`group_size=16`, escalas FP8 E4M3) en expertos enrutados; BF16 en atencion, expertos compartidos, router, embeddings y `lm_head`; FP8 E4M3 en tabla n-gram; variantes QUASAR adicionales: W4A16-G128, GGUF en 12 niveles y MLX 4-bit |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (`nvfp4-pack-quantized`); variantes GGUF y MLX disponibles por separado |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 256 expertos enrutados en 40 capas. La cuantizacion NVFP4 W4A4 se aplica exclusivamente a los expertos enrutados (18,12 GB, 16,88 GiB), mientras que atencion, expertos compartidos, router, embeddings y `lm_head` (5,65 GB) permanecen en BF16, junto con el codificador de vision de 27 bloques (0,89 GB) y la cabeza especulativa MTP actualizada el 7 de diciembre (1,72 GB). Se anade la tabla n-gram oficial de Qwen en FP8 E4M3 (20,48 GB), descargable a NVMe mediante `--engram-config '{"disk_offload": true}'`.

El entrenamiento utilizo QAT con el metodo QUASAR (arXiv:2608.13966) en lugar de cuantizacion post-entrenamiento. El autor no detalla el volumen de tokens, la composicion del dataset ni el uso de RLHF o DPO. El checkpoint incorpora decodificacion especulativa MTP con `num_speculative_tokens=2` e `index_share_for_mtp_iteration`, y requiere GPU Blackwell (compute capability 10.0 o superior) y la build de vLLM `vllm/vllm-openai:qwen4`.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" (etiquetas think) y control de esfuerzo de razonamiento (`reasoning_effort="high"`).
- Procesamiento multimodal imagen-texto mediante el codificador de vision de 27 bloques.
- Soporte de tool calling y function calling nativo con el parser `qwen4` y `--enable-auto-tool-choice`.
- Flujos agenticos y razonamiento multi-paso, con decodificacion especulativa MTP para reducir latencia.
- Contexto largo (etiquetado como `long-context`; longitud exacta no disponible).
- Capacidad multilingue, con enfasis en ingles.
- Integracion con vLLM y SGLang mediante formato `compressed-tensors` estandar.

## Casos de uso

- **Servicio de agentes en una sola GPU de consumo profesional:** con `--engram-config '{"disk_offload": true}'`, los 26,38 GB residentes caben en una RTX 5090 (32 GB), lo que permite desplegar un modelo MoE multimodal con tool calling sin infraestructura de centro de datos.
- **Atencion al cliente multimodal multi-turno:** el modelo acepta imagenes y texto en conversaciones con contexto largo; el parser `qwen4` y el modo thinking permiten trazas de razonamiento auditables antes de responder.
- **Automatizacion de codigo y CI/CD con function calling:** la compatibilidad con `--tool-call-parser qwen4` y auto tool choice permite invocar herramientas del pipeline (ejecucion de tests, lectura de ficheros) desde vLLM.
- **Analisis documental con imagenes:** extraccion y razonamiento conjunto sobre capturas, diagramas o tablas usando el codificador de vision BF16 integrado.
- **Evaluacion de modelos cuantizados en investigacion:** el checkpoint sirve como referencia NVFP4 para comparar distorsion de logits (KLD, p99.9, PPL) frente a otros builds NVFP4 publicos del mismo modelo base.
- **Inferencia sensible a memoria en Blackwell:** para entornos B200, GB200 o RTX PRO 6000 con 64 GB o mas, el modo completamente en VRAM (43,64 GiB) evita el offload a disco.
- **Despliegue en macOS o entornos sin NVFP4:** el autor ofrece variantes GGUF, MLX 4-bit y W4A16-G128 para otras plataformas.

## Benchmarks y rendimiento

El autor publica una evaluacion head-to-head solo en metricas de distorsion frente a los logits BF16 del modelo base (WikiText-2 con 98.304 tokens y chat multiturno con 65.536 tokens), no benchmarks de tareas como MMLU o HumanEval:

| Modelo | Tamano | Wiki-2048 KLD ↓ | Wiki p99.9 ↓ | Wiki Top-1 ↑ | Wiki PPL ↓ | Chat KLD ↓ | Chat p99.9 ↓ | Chat PPL ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| QUASAR-NVFP4 (este modelo) | 46,86 GB | 0,0816 | 2,52 | 88,38 % | 6,87 | 0,1311 | 4,92 | 3,45 |
| RadixArk NVFP4 | 46,88 GB | 0,0869 | 3,00 | 88,10 % | 7,27 | 0,1484 | 7,90 | 3,89 |
| kenwaylabs NVFP4 | 44,86 GB | 0,1585 | 4,05 | 83,93 % | 7,55 | 0,2570 | 10,04 | 4,06 |
| BF16 original | 67,40 GB | 0,0000 | 0,00 | 100,00 % | 7,19 | 0,0000 | 0,00 | 3,86 |

Segun los datos del autor, este build reduce el KLD de Wiki-2048 un 6,1 % y el de chat un 11,6 % frente a RadixArk, y aproximadamente un 48,5 % y un 49,0 % frente a kenwaylabs. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- **GPU obligatoria:** NVIDIA Blackwell (compute capability 10.0 o superior): RTX 5090, RTX PRO 6000 Blackwell, B200 o GB200. El NVFP4 nativo no es compatible con generaciones anteriores.
- **VRAM residente:** 26,38 GB (24,57 GiB) con la tabla n-gram en NVMe; 46,86 GB (43,64 GiB) con todo en VRAM y sin offload.
- **Cabe en consumer GPU:** si, en una RTX 5090 (32 GB) con `--engram-config '{"disk_offload": true}'`.
- **Sin offload:** requiere 64 GB o mas de VRAM (RTX PRO 6000, B200, GB200).
- **Motor de inferencia:** vLLM (build `vllm/vllm-openai:qwen4`) y SGLang, ambos con soporte de `compressed-tensors`. El autor lista tambien GGUF (12 niveles), MLX 4-bit y W4A16-G128 para entornos alternativos.
- **Ajustes recomendados:** `temperature=1.0`, `top_p=0.95`, `top_k=20`, `reasoning_effort="high"`, KV cache en FP8, indexer KV en FP8 y decodificacion especulativa MTP con 2 tokens.
- **Latencia y throughput:** no se han publicado cifras de latencia o throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano en disco | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| QUASAR-NVFP4 (este modelo) | QAT NVFP4 W4A4 sobre Qwen4-35B-A3B | 46,86 GB (26,38 GB residentes con offload) | MoE experts NVFP4, resto BF16, tabla n-gram FP8 | Apache 2.0 | Hugging Face (repo QUASAR-QAT) |
| RadixArk/Qwen4-35B-A3B-NVFP4 | PTQ NVFP4 del mismo base | 46,88 GB | NVFP4 | No disponible en la informacion | Hugging Face |
| kenwaylabs/Qwen4-35B-A3B-NVFP4 | PTQ NVFP4 del mismo base | 44,86 GB | NVFP4 | No disponible en la informacion | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | Modelo base sin cuantizar | 67,40 GB | BF16 | No disponible en la informacion | Hugging Face |
| QUASAR W4A16-G128 | Cuantizacion alternativa del mismo base | No disponible | W4A16 group 128 | Apache 2.0 | Hugging Face (QUASAR-QAT) |

En distorsion de logits, el build QUASAR obtiene el mejor KLD y peor error de cola (p99.9) mas bajo de los tres NVFP4 publicos comparados, con tamano identico a RadixArk y ligeramente superior a kenwaylabs.

## Limitaciones y advertencias

- **Hardware restringido:** solo funciona en GPUs Blackwell con compute capability 10.0 o superior; no es ejecutable en Ampere, Ada ni Hopper con NVFP4 nativo.
- **Dependencia de offload:** en GPUs de 32 GB, 20,48 GB de la tabla n-gram residen en NVMe, lo que introduce latencia adicional dependiente del almacenamiento.
- **Sesgos y alucinacion:** el autor no documenta analisis de sesgos ni tasas de alucinacion; al ser un modelo cuantizado, la distorsion de logits (KLD 0,0816 en Wiki y 0,1311 en chat) puede degradar tareas de razonamiento largo o generacion de codigo respecto al BF16.
- **Idiomas:** la model card solo declara ingles y "multilingual" generico; no hay evaluacion por idioma, por lo que el soporte de castellano no esta verificado.
- **Contexto:** aunque se etiqueta como `long-context`, no se especifica la longitud maxima real; conviene validarla antes de produccion.
- **Licencia:** Apache 2.0 permite uso comercial, pero las licencias de los modelos comparados (RadixArk, kenwaylabs, Qwen base) no estan disponibles en la informacion proporcionada y deben verificarse por separado.
- **Recuento de parametros:** el numero de parametros del Hub no esta verificado; no debe inferirse tamano de pesos o VRAM a partir de el.
- **Madurez:** el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el paper y codigo asociados son recientes; conviene tratarlo como checkpoint de investigacion hasta validarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-QUASAR-NVFP4
- Project page: https://quasar-qat.github.io/
- Paper: https://arxiv.org/abs/2608.13966
- Codigo: https://github.com/vincentcounathe/quasar-qat
- GGUF (12 niveles): https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-GGUF
- W4A16-G128 (vLLM): https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-QUASAR-W4A16-G128
- MLX 4-bit (Mac): https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-QUASAR-MLX-4bit
- Swift-Qwen4 GGUF: https://huggingface.co/QUASAR-QAT/Swift-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Alternativa RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Alternativa kenwaylabs: https://huggingface.co/kenwaylabs/Qwen4-35B-A3B-NVFP4
