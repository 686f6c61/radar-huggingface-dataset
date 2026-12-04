# Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Clear

## Resumen

Selenite-Qwen4-35B-A3B-Clear es una versión comprimida sin pérdidas del checkpoint BF16 de Qwen/Qwen4-35B-A3B, un modelo multimodal de tipo image-text-to-text con arquitectura Mixture-of-Experts (MoE) de 35B parámetros totales y 3B activos. Lo publica Tsotchke-Corporation bajo licencia Apache 2.0 y no introduce ningún cambio en los pesos: los 1.466 tensores del modelo original se restauran bit a bit, con cero cuantización, cero poda y una divergencia KL de 0.0.

El problema que resuelve es de despliegue: el checkpoint BF16 original ocupa 105,85 GiB (113,65 GB), lo que impide alojarlo en una única GPU de 96 GB. Esta versión reduce el paquete a 69,43 GiB (74,55 GB), una compresión de 1,52x equivalente a 10,4952 bits por peso, de modo que cabe en una sola GPU de 96 GB dejando unos 26 GiB libres para caché KV y activaciones.

La relevancia es doble: por un lado demuestra que se puede reducir el espacio de almacenamiento de un MoE multimodal grande sin degradar la calidad; por otro, incluye un runtime CUDA propio (GeoRefine) con kernels BI-GEMM que decodifican los pesos comprimidos directamente en GPU, con velocidades medidas de 94,4 tok/s para un usuario y 8.026 tok/s agregados con 128 usuarios concurrentes en una RTX PRO 6000 Blackwell. El modelo se apoya en el Qwen4-35B-A3B, que combina atención lineal GDN, atención clásica y Per-Layer Embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 40 capas, atencion lineal GDN y atencion clasica, Per-Layer Embeddings y torre de vision |
| Parametros totales | 35B (heredados del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (MoE con 256 expertos enrutados por capa y top_k = 8) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ninguna: compresion sin perdidas sobre BF16 (10,4952 bits por peso); no se ofrecen variantes GGUF ni cuantizadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | BCTX v2 (frames comprimidos propietarios); no compatible con from_pretrained de transformers sin restaurar antes a safetensors BF16 |

## Arquitectura y entrenamiento

El modelo no se ha entrenado: es una reempaquetado del checkpoint Qwen/Qwen4-35B-A3B (revision c06f0c19d9411aba77f8d5948f69ae825c7161cb), por lo que hereda íntegramente su arquitectura y su proceso de entrenamiento. La arquitectura es un MoE de 40 capas con 256 expertos enrutados por capa y 8 expertos activos por token, complementado con expertos compartidos, atención lineal GDN, atención clásica, Per-Layer Embeddings, una torre de visión para entrada de imágenes y cabezas MTP (multi-token prediction). El total es de 35B parámetros con 3B activos por token.

La innovación técnica está en el códec de compresión y en el runtime de decodificación. El paquete almacena los pesos en frames BCTX v2 que alcanzan el 99,8% del límite de Shannon medido para datos IID BF16 (techo de 1,5275x-1,5286x). La verificación de roundtrip confirma 1.466 de 1.466 tensores exactos con 0 bits alterados y 0 discrepancias de hash SHA-256. El proceso completo de empaquetado y verificación tarda 400,5 s en CPU (unos 264 MiB/s de throughput sobre el modelo padre). Para inferencia, el kernel bi_gemm_sm120_context decodifica los pesos comprimidos en GPU sin expandirlos a BF16 denso, con 7 de 7 clases de matrices verificadas bit a bit en GPU.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text: incluye torre de visión para entrada de imágenes.
- Generación de código y matemáticas: capacidades del modelo base, no cuantificadas ni degradadas por la compresión.
- Tool calling y function calling: presumiblemente soportado por el modelo base; no se detalla en la información disponible.
- Razonamiento multi-paso y uso como agente: presumiblemente soportado por el modelo base; no se detalla.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Decodificación bit-exacta: los pesos se restauran idénticos al original, por lo que el comportamiento es indistinguible del checkpoint BF16 de referencia.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en una sola GPU de 96 GB: el caso principal. Sustituye al checkpoint BF16 original, que requiere dos GPUs, y libera unos 26 GiB para caché KV, permitiendo servir el modelo completo en una NVIDIA RTX PRO 6000 Blackwell o una H100 de 96 GB (si el fabricante confirma compatibilidad).
- Servicio de inferencia multiusuario: con el runtime GeoRefine, el modelo alcanza 8.026 tok/s agregados con 128 usuarios concurrentes y 62,7 tok/s por usuario, adecuado para APIs de chat con carga media-alta.
- Archivado y distribución de checkpoints: el paquete pesa un 34% menos que el BF16, lo que reduce costes de almacenamiento y de transferencia en registros internos o réplicas entre regiones, con verificación SHA-256 del manifiesto.
- Evaluación y benchmarking reproducible: al ser bit-exacto, sirve como referencia para comparar implementaciones de decodificación comprimida sin introducir variables de cuantización; útil para equipos que investigan kernels de inferencia.
- Procesamiento de documentos con imágenes: la pipeline image-text-to-text permite extraer información de capturas, formularios escaneados o gráficos combinando visión y texto en una sola pasada.
- Investigación en compresión de modelos: el paquete y sus métricas (bpw, proximidad al límite de Shannon, verificación tensor a tensor) son un caso de estudio reproducible para quienes trabajan en códecs de pesos.
- Pipelines de agentes con contexto largo: si el modelo base soporta ventanas amplias (dato no disponible aquí), el ahorro de VRAM permite reservar más espacio para caché KV en flujos multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Al ser bit-exacto, los resultados serían idénticos a los del modelo base Qwen/Qwen4-35B-A3B, pero no se aportan cifras.

Rendimiento medido en una NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB) con el kernel bi_gemm_sm120_context:

| Usuarios concurrentes | ms/token | tok/s por usuario | tok/s agregados |
|---:|---:|---:|---:|
| 1 | 10,60 | 94,37 | 94,4 |
| 8 | 10,71 | 93,41 | 747,3 |
| 16 | 10,69 | 93,57 | 1.497,1 |
| 32 | 11,47 | 87,20 | 2.790,3 |
| 64 | 13,77 | 72,61 | 4.647,0 |
| 128 | 15,95 | 62,71 | 8.026,3 |

Mediciones por clase de matriz (M = 1, BI-GEMM frente a cuBLAS BF16):

| Matriz | Forma (N x K) | Latencia BI-GEMM | Latencia cuBLAS | Ratio | Ancho de banda efectivo |
|---|---|---|---:|---:|---:|
| lm_head.weight | 248.320 x 2.048 | 563,31 us | 665,59 us | 1,18x mas rapido | 1.805,6 GB/s |
| linear_attn.in_proj_qkv (GDN) | 8.192 x 2.048 | 24,76 us | 14,87 us | 0,60x | 1.355,3 GB/s |
| self_attn.q_proj | 8.192 x 2.048 | 24,60 us | 16,66 us | 0,68x | 1.364,1 GB/s |
| mlp.experts.gate_up_proj[0] | 1.024 x 2.048 | 12,68 us | 8,58 us | 0,68x | 330,9 GB/s |
| mlp.experts.down_proj[0] | 2.048 x 512 | 8,34 us | 5,95 us | 0,71x | 251,3 GB/s |
| mlp.shared_expert.gate_proj | 512 x 2.048 | 12,43 us | 6,04 us | 0,49x | 168,8 GB/s |
| mlp.shared_expert.down_proj | 2.048 x 512 | 8,38 us | 6,09 us | 0,73x | no disponible |

El único componente donde el kernel propio supera a cuBLAS es lm_head; en el resto es entre un 27% y un 51% más lento, aunque el cómputo agregado de las 40 capas activas mantiene el throughput indicado.

## Requisitos de hardware

- VRAM para inferencia: 69,43 GiB de pesos comprimidos; con una GPU de 96 GB quedan 26,16 GiB libres para caché KV y activaciones. El checkpoint BF16 restaurado ocupa 105,85 GiB y no cabe en una GPU de 96 GB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB), única GPU con mediciones publicadas. Cualquier GPU de 96 GB o más (H100 NVL, H200, B200) debería poder alojar los pesos, aunque los kernels solo están verificados para sm_120 (Blackwell) según la información disponible.
- GPU de consumo: no cabe en ninguna GPU de consumo actual (24 GB o 48 GB), dado el tamaño de 69,43 GiB.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa, porque los pesos están en formato BCTX v2 y transformers no puede leerlos con from_pretrained. El flujo soportado es descargar el paquete, verificar el SHA-256 del manifiesto y restaurar el checkpoint BF16, o bien usar el runtime GeoRefine (georefine-context-fast-runtime) para decodificar en GPU.
- Almacenamiento: se necesitan 74,55 GB para el paquete comprimido y 113,65 GB adicionales si se restaura el BF16.
- Latencia y throughput: 10,60 ms/token y 94,37 tok/s con un usuario; 15,95 ms/token y 8.026 tok/s agregados con 128 usuarios, medidos en Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Formato | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|---|
| Selenite-Qwen4-35B-A3B-Clear | 35B | 3B | BCTX v2 comprimido | 69,43 GiB | Apache 2.0 | Bit-exacto, requiere runtime GeoRefine o restauracion |
| Qwen/Qwen4-35B-A3B (BF16) | 35B | 3B | safetensors BF16 | 105,85 GiB | Apache 2.0 | No cabe en una GPU de 96 GB; compatible con transformers |
| Alternativas de 30-40B MoE | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

La comparación directa con el modelo base es la más relevante: misma calidad (bit-exacta) y un 34% menos de espacio, a cambio de depender de un formato y un runtime propietarios.

## Limitaciones y advertencias

- Formato propietario: los pesos no son safetensors ni GGUF; transformers.from_pretrained no puede cargarlos directamente. Es necesario restaurar el BF16 o usar el runtime GeoRefine.
- Dependencia de hardware específico: los kernels BI-GEMM están verificados en sm_120 (Blackwell). En otras arquitecturas de GPU el rendimiento y la corrección no están garantizados según la información disponible.
- Rendimiento desigual: salvo lm_head, el kernel propio es más lento que cuBLAS BF16 en todas las clases de matriz medidas (ratios de 0,49x a 0,73x), lo que puede penalizar cargas con mucho tráfico en proyecciones de atención o expertos.
- Sin datos de calidad: no se publican benchmarks de MMLU, HumanEval ni similares; la equivalencia bit-exacta con el modelo base es la única garantía de calidad.
- Idiomas y contexto no documentados: no se especifican idiomas soportados ni longitud de contexto, lo que dificulta planificar despliegues multilingües o con ventanas largas.
- Sesgos y alucinaciones: heredados del modelo base Qwen4-35B-A3B; no se documentan mitigaciones específicas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del runtime GeoRefine, que puede tener licencia distinta a la del modelo.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni comunidad que valide el paquete.
- Verificación manual: el SHA-256 del manifiesto debe comprobarse antes de usar; el paquete incluye instrucciones concretas para ello.

## Enlaces

- Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Clear
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Recibo de benchmarks en Blackwell: qualification/qwen4_35b_a3b_clear_blackwell_bench.json (ruta dentro del repositorio)
- Runtime GeoRefine: georefine-context-fast-runtime (referenciado en la model card; no se proporciona URL directa)
- Paper, blog o demo: no disponibles en la información proporcionada.
