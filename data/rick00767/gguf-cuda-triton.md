# rick00767/gguf-cuda-triton

## Resumen

`gguf-cuda-triton` es un paquete de kernels en Triton para CUDA, publicado por el usuario rick00767, que implementa el contrato `GgufKernel` de Hugging Face `transformers` (funciones `mul_mat_vec`, `dequantize`, `get_rows`, `mul_mat_id` y registro `GEMV_TYPES`). No es un modelo de lenguaje: es una librería de kernels que permite ejecutar pesos GGUF cuantizados directamente sobre GPU NVIDIA sin descomprimirlos a FP16/FP32 en memoria.

El problema que resuelve es concreto: la integración nativa de GGUF en `transformers` (5.27+) depende de `ggml-org/ggml-quantization`, que en el momento de la publicación solo distribuye binarios para Apple Silicon (Metal, `metal-aarch64-darwin`) y ningún build para CUDA. En GPU NVIDIA, `get_gguf_kernel()` falla en CUDA y fuerza la dequantización completa en tiempo de carga, con el consiguiente aumento de VRAM y errores OOM en tarjetas de 4–8 GB.

La relevancia es inmediata para equipos con GPU consumer: permite mantener tensores `GgufLinear` y `GgufEmbedding` empaquetados como bloques `uint8` en VRAM (el autor cita alrededor de 3× menos VRAM), con kernels GEMV fusionados sobre bloques cuantizados durante la decodificación (`M <= 8`) y kernels Triton fusionados de `dequantize`/`get_rows` para prefill y embeddings.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Librería de kernels GPU (Triton) para operadores GGUF; no es un modelo neuronal |
| Parametros totales | No aplica |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | GGUF `Q4_K` (ggml_type 12), `Q5_K` (13), `Q6_K` (14), `Q8_0` (8), `Q4_0` (2) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Paquete de kernels (`kernels` / `get_local_kernel`); consume ficheros GGUF de terceros |

## Arquitectura y entrenamiento

El paquete implementa en Triton los operadores que `transformers` espera del backend GGUF. Incluye una GEMV con 128 hilos y acceso coalescido a líneas de caché con una sola reducción, ejecutada directamente sobre bloques cuantizados en decodificación (`M <= 8`), y kernels Triton fusionados de `dequantize` y `get_rows` para prefill y embeddings. La geometría de bloques que respeta es la de cada formato GGUF: 256 elementos y 144 B por bloque para `Q4_K`, 256/176 B para `Q5_K`, 256/210 B para `Q6_K`, 32/34 B para `Q8_0` y 32/18 B para `Q4_0`.

No hay entrenamiento ni dataset: es código de inferencia. El autor lo define como universal y ABI-independiente, sin compilación C++/CUDA, y señala que compone con `qwen35-gdn-triton` sobre GGUF híbridos de `Qwen3.5`. El paquete incluye 31 tests de paridad numérica bit-exacta sobre los cinco formatos (`dequantize` en FP16 y FP32, `get_rows`, `mul_mat_vec` con M=1/4/8 y `mul_mat_id` para MoE), ejecutables con `pytest -v tests/test_gguf_cuda.py`.

## Capacidades

- Ejecución de GEMV fusionada sobre bloques GGUF cuantizados en CUDA mediante Triton (`mul_mat_vec`) para decodificación con `M <= 8`.
- Dequantización fusionada (`dequantize`) para prefill y conversión bajo demanda.
- Indexado de embeddings cuantizados (`get_rows`) para capas `GgufEmbedding`.
- Soporte de matmul por experto (`mul_mat_id`) para capas `GgufExperts` en arquitecturas MoE.
- Integración como backend con el contrato `GgufKernel` de `transformers` 5.27+, con registro mediante `get_local_kernel`.
- Compatibilidad con `GgufLinear`, `GgufEmbedding` y `GgufExperts` de `transformers`.
- Sin dependencia de compilación C++/CUDA: distribución como paquete de kernels `torch-universal` apto para múltiples versiones de PyTorch.
- Rendimiento medido (RTX 3050, `4096×2048, M=1`): `Q4_K` 0.081 ms (58.5 GB/s, 27.5× frente al fallback de PyTorch); `Q5_K` 0.097 ms (59.6 GB/s, 35.6×); `Q6_K` 0.114 ms (60.4 GB/s, 22.1×); `Q8_0` 0.148 ms (60.3 GB/s, 2.7×); `Q4_0` 0.109 ms (43.2 GB/s, 11.7×).
- Error absoluto máximo reportado: 0.00073 (`Q4_K`), 0.00195 (`Q5_K`), 0.00269 (`Q6_K`), 0.00012 (`Q8_0`), 0.00001 (`Q4_0`).

## Casos de uso

- Inferencia local de modelos GGUF en GPU NVIDIA consumer: permite cargar checkpoints `Q4_K_M` de 2–4B sin la dequantización completa a FP16/FP32 que provoca OOM en tarjetas de 4–8 GB, manteniendo los tensores empaquetados en VRAM.
- Pipelines de decodificación en `transformers` con pesos GGUF: sustituye el fallback de PyTorch por GEMV Triton fusionada con `M <= 8`, con ganancias de 2.7× a 35.6× según formato en el benchmark del autor.
- Carga y prefill de modelos cuantizados en memoria limitada: el kernel `dequantize` fusionado trabaja desde los bloques `uint8`, evitando materializar el modelo completo en FP16.
- Búsqueda de embeddings sobre pesos GGUF: `get_rows` opera sobre bloques cuantizados, útil para modelos con vocabulario grande y VRAM restringida.
- Ejecución de MoE cuantizados: `mul_mat_id` cubre las capas `GgufExperts` de arquitecturas de mezcla de expertos en formato GGUF.
- Integración en aplicaciones de desarrollo local tipo llama.cpp pero dentro del ecosistema `transformers`: unifica la ruta de carga, el tokenizador y el acceso a APIs del modelo con el ecosistema estándar de Hugging Face.
- Evaluación de rendimiento de kernels: el conjunto de 31 tests de paridad bit-exacta sirve como base de integración continua para validar builds de Triton/PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos. El autor publica mediciones de kernel (RTX 3050, matriz `4096×2048`, `M=1`) sobre los cinco formatos soportados:

| Formato | `ggml_type` | Geometría de bloque | Fused GEMV v3 | Speedup vs. PyTorch | Error absoluto máx. |
|---|---:|---|---:|---:|---:|
| `Q4_K` | 12 | 256 elems / 144 B | 0.081 ms (58.5 GB/s) | 27.5× | 0.00073 |
| `Q5_K` | 13 | 256 elems / 176 B | 0.097 ms (59.6 GB/s) | 35.6× | 0.00195 |
| `Q6_K` | 14 | 256 elems / 210 B | 0.114 ms (60.4 GB/s) | 22.1× | 0.00269 |
| `Q8_0` | 8 | 32 elems / 34 B | 0.148 ms (60.3 GB/s) | 2.7× | 0.00012 |
| `Q4_0` | 2 | 32 elems / 18 B | 0.109 ms (43.2 GB/s) | 11.7× | 0.00001 |

Caso de referencia citado por el autor: un `Qwen3.5-2B-Q4_K_M.gguf` de 1.28 GB pasa, con la dequantización forzada, a 3.77 GB cargados y 4.53 GB de pico de VRAM; con el kernel, los tensores `GgufLinear` y `GgufEmbedding` permanecen empaquetados como `uint8` (aproximadamente 3× menos VRAM según el autor).

## Requisitos de hardware

- VRAM: no se especifica mínimo; el objetivo declarado son tarjetas NVIDIA de 4–8 GB, con un caso probado en RTX 3050 de 4 GB. El ahorro estimado por el autor es de aproximadamente 3× respecto a la dequantización a FP16/FP32.
- GPU: el kernel es CUDA/Triton, por lo que requiere NVIDIA con soporte CUDA. El único hardware con medición publicada es la RTX 3050; el rendimiento en A100, H100 u otras RTX no está disponible.
- GPU consumer: sí, diseñado para ellas; el benchmark se realizó en una RTX 3050 de 4 GB de VRAM.
- Despliegue: se registra en `transformers.integrations.gguf.kernels` mediante `get_local_kernel`, antes de cargar el checkpoint GGUF con `AutoModelForCausalLM.from_pretrained(..., gguf_file=..., device_map={"": "cuda:0"})`. No se documentan rutas de despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo hay latencia de kernel aislada en el microbenchmark (`4096×2048, M=1`, entre 0.081 ms y 0.148 ms); no hay tokens por segundo de extremo a extremo.

## Comparativa con modelos similares

| Solución | Tipo | Formatos GGUF | Backend GPU | Estado | Licencia |
|---|---|---|---|---|---|
| `gguf-cuda-triton` | Paquete de kernels | `Q4_K`, `Q5_K`, `Q6_K`, `Q8_0`, `Q4_0` | CUDA vía Triton | Publicado, 0 descargas | apache-2.0 |
| `ggml-org/ggml-quantization` | Paquete de kernels de referencia para `transformers` | Según `transformers` | Apple Silicon Metal; sin build CUDA en la información disponible | En desarrollo activo | No disponible en la información proporcionada |
| `qwen35-gdn-triton` | Paquete de kernels específico de `Qwen3.5` | Compone con GGUF | CUDA vía Triton | Referenciado por el autor | No disponible en la información proporcionada |

No se dispone de datos de rendimiento comparativos en hardware común para el resto de alternativas.

## Limitaciones y advertencias

- Es código de kernel en una fase muy temprana: 0 descargas, 0 likes y publicado el 2026-12-25; no hay evidencia de uso en producción.
- La integración depende de un detalle interno no público de `transformers` (sustitución del global `gguf_kernels._gguf_kernel`), que puede romperse en cualquier actualización de la librería.
- Requiere `transformers` 5.27+ y la ruta de integración GGUF de esa versión; no es un backend genérico para otros formatos.
- Solo soporta `Q4_K`, `Q5_K`, `Q6_K`, `Q8_0` y `Q4_0`; otros `ggml_type` (por ejemplo `Q2_K`, `Q3_K`, `IQ*`) no están cubiertos y presumiblemente vuelven al fallback.
- El kernel `mul_mat_vec` está optimizado para decodificación con `M <= 8`; no hay mediciones publicadas para matrices prefill grandes.
- El único rendimiento publicado corresponde a una RTX 3050 y a una forma concreta (`4096×2048`, `M=1`); las cifras no son extrapolables a H100/A100 ni a otros tamaños.
- Los errores numéricos son pequeños pero no nulos (hasta 0.00269 en `Q6_K`), por lo que no hay garantía de paridad bit-exacta con FP16; los 31 tests de paridad son del autor y no se han verificado de forma independiente.
- No hay información sobre determinismo, seguridad o comportamiento en modelos de lenguajes concretos.
- La licencia Apache 2.0 permite uso comercial, pero el trabajo deriva de la integración GGUF de `transformers` y de los formatos de `ggml`, cuyas licencias deben respetarse al redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/rick00767/gguf-cuda-triton
- Documentación de `GgufKernel` en `transformers` (referenciada por el autor): https://huggingface.co/docs/transformers
- Integración GGUF de `transformers`: paquete `kernels` y módulo `transformers.integrations.gguf.kernels`
