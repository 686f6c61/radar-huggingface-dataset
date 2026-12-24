# ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A4

## Resumen

Qwen4-35B-A3B-NVFP4-W4A4 es una cuantización NVFP4 (4 bits en pesos y activaciones) del modelo Qwen/Qwen4-35B-A3B, publicada por ThakiCloud como research preview (v0.1). Solo los pesos y activaciones de los expertos enrutados del MoE se cuantizan a FP4; el resto de componentes (atención, expertos compartidos, router, embeddings, `lm_head`, tabla de embeddings N-gram PLE, cabeza MTP y torre de visión) se mantienen en BF16. El checkpoint reduce la huella en GPU de 66,29 GiB (BF16) a 23,21 GiB medidos al cargar, pero el archivo de pesos alcanza 67,4 GB porque la tabla PLE en BF16 ocupa unos 41 GB.

La cuantización se construyó con la receta NVFP4 estándar de `llmcompressor` (esquema `nvfp4-pack-quantized`: FP4 E2M1 con grupo 16 y escala FP8, más escalas de entrada calibradas de forma estática). En pruebas internas de ThakiCloud sobre un conjunto de desarrollo de 965 ítems, el modelo pierde 0,73 puntos porcentuales de precisión frente a BF16 (83,83 % frente a 84,56 %), con un intervalo de confianza del 95 % de [-2,31, +0,92] pp, por lo que no se establece no-inferioridad. Con decodificación especulativa MTP (1 token) y concurrencia 64 en una B200, alcanza 7.303 tokens/s de salida frente a 4.162 del BF16 sin MTP.

Es relevante para desarrolladores que necesitan servir un MoE de gran tamaño en menos VRAM y con mayor throughput en GPUs Blackwell, pero debe tratarse como un checkpoint experimental: solo se ha verificado con una build concreta de vLLM y no hay evaluación independiente a gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabeza de predicción multi-token (MTP), torre de visión y tabla de embeddings N-gram (PLE); tipo `qwen4_moe` |
| Parámetros totales | 56,8 B (modelo base); 35 B y 3 B activos según el nombre del ID, no detallado en la model card |
| Parámetros activos | No disponible de forma explícita (el ID indica A3B, es decir, ~3 B activos) |
| Longitud de contexto | Hasta 16.384 tokens en la configuración verificada (`--max-model-len 16384`); capacidad de KV en BF16 de 4,62 M tokens en B200 |
| Tipos de cuantización | NVFP4 W4A4 en expertos enrutados (4 bits FP4 E2M1, grupo 16, escala FP8; activaciones de entrada 4 bits con escala calibrada); resto en BF16 |
| Idiomas soportados | Inglés, coreano, japonés, chino y árabe |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (formato de `compressed-tensors`, librería `transformers`); compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas de mezcla de expertos, cada una con 256 expertos enrutados. La cuantización afecta únicamente a los expertos enrutados: 40 capas × 256 expertos × 3 matrices (gate, up, down) = 30.720 capas lineales convertidas a `nvfp4-pack-quantized`, con pesos FP4 E2M1 agrupados en bloques de 16 con escala FP8 y activaciones de entrada también en 4 bits mediante escalas estáticas calibradas. En los logs del servidor vLLM se observa el kernel `TrtLlmNvFp4ExpertsMonolithic [w=nvfp4, a=nvfp4]` en las 40 capas MoE.

Todo lo demás permanece en BF16: mecanismo de atención, expertos compartidos, router, embeddings, `lm_head`, la tabla de embeddings N-gram (PLE), la cabeza MTP y la torre de visión. La sección `quantization_config.ignore` incluye `re:^mtp\..*` para que la cabeza MTP en BF16 se cargue en vLLM. El autor indica explícitamente que esta es una reproducción de métodos existentes con la receta NVFP4 de `llmcompressor`, no un algoritmo nuevo. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición, RLHF/DPO) ni si hubo ajuste adicional tras la cuantización más allá de la calibración estática.

La decodificación especulativa nativa MTP no requiere pesos adicionales: el checkpoint ya incluye la cabeza MTP en BF16. Se recomienda `num_speculative_tokens=1`; con 3 tokens carga, pero reduce la capacidad de KV caché.

## Capacidades

- Generación de texto en inglés, coreano, japonés, chino y árabe.
- Razonamiento y modo de razonamiento configurable mediante `--reasoning-parser qwen4` (la model card menciona etiquetas think).
- Capacidades de visión por la torre de visión en BF16 (pipeline `image-text-to-text`).
- Soporte de tool calling y function calling nativo (`--enable-auto-tool-choice --tool-call-parser qwen4`).
- Decodificación especulativa mediante la cabeza MTP incluida en el checkpoint.
- Modelo MoE con 256 expertos enrutados por capa, lo que permite activar solo una fracción de parámetros por token.
- Compatible con endpoints (`endpoints_compatible`) y pipeline `text-generation` de `transformers`.

## Casos de uso

- Servicio de inferencia de bajo coste en GPUs Blackwell: con 23,21 GiB de pesos cargados en GPU, el modelo cabe en una B200 o B100 y libera memoria para la caché KV, lo que permite mayor concurrencia que la versión BF16 (66,29 GiB).
- Generación de texto multilingüe en entornos de investigación: cubre inglés, coreano, japonés, chino y árabe con un único checkpoint y licencia Apache-2.0, adecuado para prototipos de asistentes multilingües.
- Agentes y automatización con tool calling: el servidor vLLM verificada soporta `--enable-auto-tool-choice` y parser Qwen4, por lo que se puede integrar como backend de agentes que ejecutan herramientas en flujos multi-paso.
- Procesamiento de documentos con imágenes: al conservar la torre de visión en BF16 y el pipeline `image-text-to-text`, puede usarse para descripción de imágenes y preguntas sobre documentos escaneados dentro del límite de 16.384 tokens de contexto.
- Evaluación y benchmarking de cuantización NVFP4: sirve como referencia para comparar el impacto de W4A4 en MoE con MTP frente a BF16 en una B200.
- Despliegue con decodificación especulativa: con `--speculative-config '{"method":"mtp","num_speculative_tokens":1}'` se obtiene hasta 7.303 tokens/s de salida a concurrencia 64, útil en entornos de alta demanda con respuestas cortas.

## Benchmarks y rendimiento

Precisión en conjunto de desarrollo interno de ThakiCloud (965 ítems, conocimiento y tool calling, multilingüe; no es un benchmark público):

| Configuración | Precisión | Δ frente a BF16 | Notas |
|---|---|---|---|
| BF16 | 84,56 % | — | 47 ítems truncados a 8.192 tokens |
| W4A4 | 83,83 % | -0,73 pp | 51 ítems truncados; IC 95 % [-2,31, +0,92] pp, potencia insuficiente |

Degradación a nivel de logits: KL_topk 0,117 y acuerdo top-1 del 87,96 % frente al BF16, comparado con 0,0099 y 98,1 % en la línea base BF16 vs BF16; perplejidad +1,79 %.

Throughput de tokens de salida por segundo en una NVIDIA B200 (driver 580.65.06, prompts de desarrollo, prefix caching desactivado, mediana de 3 ejecuciones):

| Configuración | c=1 | c=8 | c=64 |
|---|---|---|---|
| BF16 | 352 | 1.507 | 4.162 |
| W4A4 | 354 | 1.796 | 5.274 |
| BF16 + MTP1 | 471 | 1.972 | 5.552 |
| W4A4 + MTP1 | 481 | 2.408 | 7.303 |

## Requisitos de hardware

- VRAM de pesos medidos al cargar: 23,21 GiB en NVFP4 frente a 66,29 GiB en BF16 (sin contar la tabla PLE, que no queda residente en GPU en la configuración del autor; el uso en memoria host no se midió).
- Archivo en disco: 67,4 GB, dominado por la tabla PLE en BF16 (~41 GB).
- GPU de referencia de las medidas: NVIDIA B200 (Blackwell, requerida para la ruta nativa FP4 tensor-core). No se han probado otras GPUs.
- Opción de despliegue verificada: imagen `vllm/vllm-openai@sha256:63a160daa7b2c7eac713d2097c6d84d52d4ccf9a935788acdd610a563d39d286` (versión `0.1.dev26393+gf247de72b`), con los flags del ejemplo de la model card, incluidas caché KV en NVFP4 y `indexer_kv_dtype fp8`.
- No se han verificado llama.cpp, Ollama ni TGI; la model card solo menciona vLLM.
- Capacidad de KV en B200 con KV BF16: 4,62 M tokens; baja a 3,67 M tokens con 1 token MTP. El comportamiento con contextos largos y presión de KV no está probado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A4 | 56,8 B totales (35 B / 3 B activos según ID) | 16.384 en config verificada | NVFP4 W4A4 en expertos, resto BF16 | Apache-2.0 | HF, 68 descargas, research preview |
| Qwen/Qwen4-35B-A3B | 56,8 B totales | No disponible | BF16 | Apache-2.0 | HF, modelo base oficial |
| Variantes FP8/NVFP4-PLE mencionadas por terceros | No disponible | No disponible | PLE en FP8/NVFP4 en lugar de BF16 | No disponible | No detallado; la model card indica que existen archivos más pequeños |

No se han publicado comparativas de benchmarks públicos frente a otras cuantizaciones del mismo modelo base; el único contraste cuantitativo disponible es frente al BF16 del propio Qwen4-35B-A3B.

## Limitaciones y advertencias

- Research preview: no hay demostración de no-inferioridad estadística frente a BF16 ni evaluación independiente a gran escala. No debe describirse como "sin pérdida".
- La degradación a nivel de logits es real (KL_topk 0,117 frente a un suelo BF16 vs BF16 de 0,0099), aunque no se haya traducido en diferencia medible de precisión en el conjunto de desarrollo interno.
- Bits efectivos por parámetro: aproximadamente 9,5 en el conjunto del checkpoint; solo los expertos enrutados son 4 bits, no es un archivo 4-bit completo.
- La tabla PLE en BF16 hace que el archivo sea mucho mayor que las variantes FP8/NVFP4-PLE publicadas por otros; la cuantización de PLE está planificada.
- Rendimiento medido solo en una B200 con respuestas cortas; el comportamiento con contexto largo y alta presión de KV no está probado. Las medidas con MTP activado y desactivado se ejecutaron en trabajos separados, no en un experimento emparejado estricto.
- Solo se ha probado una build concreta de vLLM; otras versiones pueden fallar al cargar si no tienen soporte de MoE NVFP4 de Qwen4.
- Idiomas: los mismos que el modelo base; la calidad por idioma no se ha validado por separado más allá del desglose del conjunto de desarrollo.
- El uso de memoria host por la tabla PLE no se midió; el despliegue debe planificarse con RAM suficiente.
- Licencia Apache-2.0 heredada del modelo base; el repositorio incluye avisos en `LICENSE`. No hay indicaciones de restricciones adicionales, pero el estado de preview desaconseja uso directo en producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Model card en coreano: MODEL_CARD.ko.md (en el mismo repositorio de Hugging Face)
- Imagen de vLLM utilizada: `vllm/vllm-openai@sha256:63a160daa7b2c7eac713d2097c6d84d52d4ccf9a935788acdd610a563d39d286`
