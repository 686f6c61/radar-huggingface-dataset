# Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Clear

## Resumen

Selenite-Qwen4-35B-A3B-Clear es una versión recomprimida sin pérdida del modelo multimodal Qwen/Qwen4-35B-A3B en BF16, publicada por Tsotchke-Corporation. No se trata de un fine-tuning ni de una cuantización: el paquete almacena los pesos originales en un formato propietario de compresión sin pérdida (BCTX v2) que, tras la decodificación, restaura bit a bit los 1.466 tensores del checkpoint original. El objetivo es reducir el espacio en disco y en memoria lo suficiente como para que el modelo quepa en una sola GPU de 96 GB, algo que el BF16 original (105,85 GiB) no permite.

El modelo base es un Mixture-of-Experts multimodal de 35B parámetros totales y 3B activos, con 40 capas, 256 expertos enrutados por capa, top_k = 8, Per-Layer Embeddings, torre de visión y cabezas MTP. Selenite reduce el paquete de 113,65 GB a 74,55 GB (factor 1,524513x, 10,4952 bits por peso), lo que deja unos 26 GiB libres en una GPU de 96 GB para caché KV y activaciones.

La relevancia actual es doble: por un lado demuestra que la compresión sin pérdida a nivel de peso puede cambiar el perfil de hardware necesario para servir un modelo grande; por otro, incluye un runtime CUDA propio (GeoRefine) que decodifica los pesos comprimidos directamente en GPU con kernels más rápidos que cuBLAS BF16 en las clases de matriz medidas, manteniendo cero bit flips. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts multimodal (Qwen4 MoE) con Per-Layer Embeddings, torre de visión y cabezas MTP |
| Parámetros totales | 35B |
| Parámetros activos | 3B (256 expertos enrutados por capa, top_k = 8) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Ninguna; compresión sin pérdida en formato BCTX v2 (10,4952 bits por peso), decodificación bit-exacta a BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | BCTX v2 (frames comprimidos propietarios); no compatible con `transformers.from_pretrained` directo, requiere restauración a safetensors BF16 o decodificación con GeoRefine |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen4-35B-A3B (revisión c06f0c19d9411aba77f8d5948f69ae825c7161cb), un MoE de 40 capas con 256 expertos enrutados por capa y top_k = 8, más expertos compartidos, Per-Layer Embeddings, torre de visión y cabezas de predicción multi-token (MTP). Es, por tanto, un modelo image-text-to-text con capacidad de generación especulativa nativa vía MTP. Selenite no modifica ni reentrena ningún peso: el pipeline de compresión es puramente de almacenamiento y decodificación.

La innovación técnica está en el códec. El paquete se organiza en frames BCTX v2 y se verifica con SHA-256 contra el checkpoint padre; la verificación reportada cubre 1.466 de 1.466 tensores exactos, con 0 discrepancias y KL = 0,0. El empaquetado y la verificación de ida y vuelta completos tardaron 400,5 s en un host g4-standard-96 (unos 264 MiB/s de throughput sobre el padre). La compresión alcanza aproximadamente el 99,8 % del límite de Shannon IID medido para pesos BF16 (1,5275x–1,5286x), lo que indica que el margen de mejora restante es mínimo. El runtime GeoRefine incluye kernels CUDA `bi_gemm_sm120_context` y `bi_gemv_m1_tbe2_kernel` que decodifican y multiplican directamente desde el formato comprimido, sin materializar el BF16 completo en memoria.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline es image-text-to-text, por lo que acepta imágenes y texto combinados.
- Procesamiento de imágenes mediante torre de visión incluida en el paquete comprimido.
- Razonamiento multi-paso y decodificación especulativa gracias a las cabezas MTP del modelo base.
- Capacidades de código y matemáticas heredadas de Qwen4-35B-A3B (no se detallan en la información disponible).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en una sola GPU de 96 GB: sustituir el checkpoint BF16 de 105,85 GiB por el paquete de 69,43 GiB permite servir el modelo completo en una NVIDIA RTX PRO 6000 Blackwell o similar, liberando unos 26 GiB para caché KV y activaciones.
- Inferencia multimodal en producción con requisitos de fidelidad estricta: al ser bit-exacto, cualquier evaluación o benchmark ejecutado sobre Selenite reproduce exactamente los resultados del modelo original, lo que facilita auditorías y comparaciones reproducibles.
- Serving de alto throughput con decodificación nativa: usando el runtime GeoRefine, el componente de GEMMs de pesos del MoE de 40 capas alcanza 94,37 tok/s por usuario con M = 1 y 8.026,3 tok/s agregados con M = 128 en la GPU Blackwell medida.
- Reducción de costes de almacenamiento y transferencia: el paquete un 34 % más pequeño abarata el almacenamiento en registro de modelos y la distribución entre nodos, manteniendo la restauración exacta verificable por SHA-256.
- Pipelines de investigación que requieren el checkpoint original: el paquete se puede restaurar a safetensors BF16 (113,65 GB en disco) y usarse con `transformers` estándar, sirviendo como artefacto de distribución comprimido.
- Evaluación de kernels y codecs de compresión: los receipts JSON de cualificación incluidos permiten reproducir las mediciones de latencia y verificar la equivalencia bit a bit en distintas clases de matriz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos publicados son de compresión y de rendimiento del códec en GPU.

| Medición | Resultado | Ámbito |
|---|---:|---|
| Paquete padre / comprimido | 113.651.836.779 / 74.549.622.251 bytes; 1,524513x (10,4952 bpw) | Inventarios completos con metadatos |
| Payload de tensores padre / paquete | 113.646.523.896 / 74.546.603.977 bytes; 1,524503x | Tensores frente a frames |
| Verificación bit-exacta | 1.466 / 1.466 tensores exactos (0 discrepancias) | Roundtrip completo con SHA-256 |
| Empaquetado + verificación | 400,5 s (~264 MiB/s) | Host g4-standard-96 |
| Proximidad al límite de Shannon IID BF16 | ~99,8 % del techo medido 1,5275x–1,5286x | Pesos BF16 de Qwen4-35B-A3B |
| Residencia en 1 GPU de 96 GB | Cabe (69,43 GiB / 95,59 GiB, 26,16 GiB libres) | El padre BF16 (105,85 GiB) no cabe |

Rendimiento de decodificación nativa (RTX PRO 6000 Blackwell 96 GB, L2 flush de 192 MB, `BI_TBE2_OPT=1`):

| Clase de matriz | Latencia GeoRefine vs cuBLAS BF16 | Aceleración |
|---|---:|---:|
| `lm_head` (248.320 x 2.048) | 544,77 us vs 695,45 us (1.867,1 GB/s efectivos) | 1,28x |
| MoE `down_proj` fusionado de 9 slots | 28,63 us vs 72,51 us (2,17 us coste marginal del compartido) | 2,53x |
| MoE `gate_up` fusionado de 9 slots | 41,79 us vs 93,91 us | 2,25x |

Throughput del componente de GEMMs de pesos activos (40 capas, top_k=8 + compartido + GDN/Attn + lm_head):

| Usuarios concurrentes (M) | ms/token | tok/s por usuario | tok/s agregados |
|---:|---:|---:|---:|
| 1 | 10,60 | 94,37 | 94,4 |
| 8 | 10,71 | 93,41 | 747,3 |
| 16 | 10,69 | 93,57 | 1.497,1 |
| 32 | 11,47 | 87,20 | 2.790,3 |
| 64 | 13,77 | 72,61 | 4.647,0 |
| 128 | 15,95 | 62,71 | 8.026,3 |

## Requisitos de hardware

- VRAM para inferencia: 69,43 GiB para los pesos comprimidos; el BF16 restaurado requiere 105,85 GiB.
- GPU de 96 GB: una sola NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB) aloja el paquete con 26,16 GiB libres para caché KV y activaciones.
- GPU de 80 GB (A100/H100): el paquete de 69,43 GiB cabe en términos de pesos, pero el margen para KV y activaciones es muy reducido; no hay medición publicada en esta configuración.
- GPU de consumo: no hay datos publicados sobre RTX 4090 u otras GPU de 24 GB; el tamaño de pesos lo hace inviable sin cuantización adicional, que rompería la garantía bit-exacta.
- Despliegue: el paquete no es legible por `transformers.from_pretrained`; requiere restauración a safetensors BF16 o el runtime GeoRefine (`georefine-context-fast-runtime`, kernels `sm_120`, CUDA 12.9). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: se necesitan 74,55 GB para el paquete y 113,65 GB adicionales si se restaura el BF16.
- Latencia y throughput: ver tablas de la sección anterior; medidos únicamente en Blackwell de 96 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Selenite-Qwen4-35B-A3B-Clear | 35B totales / 3B activos | no disponible | Apache 2.0 | BCTX v2 (bit-exacto) | 69,43 GiB, cabe en 1 GPU de 96 GB; decodificación nativa GeoRefine |
| Qwen/Qwen4-35B-A3B (padre) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors BF16 | 105,85 GiB, no cabe en 1 GPU de 96 GB; compatible con transformers |
| Alternativas de 30-40B MoE | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

No se dispone de información sobre otros modelos comparables en la documentación facilitada; los datos de rendimiento de calidad del padre tampoco se incluyen.

## Limitaciones y advertencias

- No es un modelo nuevo: hereda íntegramente los sesgos, alucinaciones y limitaciones del Qwen4-35B-A3B original, que no se detallan en la información disponible.
- El formato BCTX v2 no es estándar: `transformers.from_pretrained` no puede leerlo; es necesario restaurar el BF16 o usar el runtime GeoRefine, lo que añade complejidad operativa.
- La decodificación nativa está medida solo en NVIDIA RTX PRO 6000 Blackwell (sm_120) con CUDA 12.9; no hay datos de rendimiento en otras arquitecturas.
- El requisito de VRAM (69,43 GiB solo para pesos) limita el despliegue a GPU de 80-96 GB o superiores; no cabe en GPU de consumo.
- El espacio en disco necesario es elevado: 74,55 GB para el paquete y 113,65 GB adicionales si se restaura el checkpoint.
- La verificación de integridad depende de un SHA-256 concreto del manifiesto; cualquier alteración del paquete invalida la garantía bit-exacta.
- No hay información publicada sobre idiomas soportados, longitud de contexto, tool calling ni modo thinking; conviene consultar la model card del modelo base antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial, pero se deben respetar las condiciones de atribución y las del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Clear
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receipt de benchmarks Blackwell (7/7 cold-HBM M=1): qualification/qwen4_35b_a3b_clear_v3_blackwell_bench.json (en el repositorio del modelo)
- Receipt de MoE fusionado de 9 slots: qualification/qwen4_35b_a3b_clear_v4_moe9_blackwell_bench.json (en el repositorio del modelo)
- Receipt de totales multi-batch: qualification/qwen4_35b_a3b_clear_blackwell_bench.json (en el repositorio del modelo)
- Runtime GeoRefine: `georefine-context-fast-runtime` (referenciado en la model card; no se proporciona URL directa)
