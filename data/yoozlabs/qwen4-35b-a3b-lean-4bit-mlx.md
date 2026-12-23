# YoozLabs/Qwen4-35B-A3B-lean-4bit-mlx

## Resumen

YoozLabs/Qwen4-35B-A3B-lean-4bit-mlx es una cuantización en 4 bits uniforme (affine, group size 64) del modelo MoE Qwen4-35B-A3B de Qwen, empaquetada en formato MLX para ejecución en Apple Silicon. El build es text-only: omite los pesos de visión (0,83 GiB) y de predicción multi-token (MTP, 0,48 GiB) presentes en el checkpoint original, lo que reduce la descarga a 31,26 GB (29,11 GiB) frente a los 35,22 GB de la alternativa comunitaria `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`.

La relevancia de este build está en sus mediciones sobre Apple M4 Pro con 64 GB de memoria unificada: decodificación de 47,14 tok/s a 65K y 43,06 tok/s a 131K sin swap, con 31,84–33,85 GiB de memoria en runtime, y validación de recuperación en contexto largo (RULER, MRCR v2.2) hasta 262K tokens nativos. Está pensado para desarrolladores que ejecutan modelos MoE grandes en Macs con memoria unificada y necesitan contexto largo sin degradación por swap.

El modelo base tiene 40 capas (30 Gated DeltaNet y 10 de atención completa dispersa), 256 expertos enrutados con 8 activos y una tabla n-gram por capa de 20,5B parámetros residente en memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 30 capas Gated DeltaNet + 10 capas de atención completa dispersa, 40 capas totales |
| Parametros totales | No disponible de forma verificada (el recuento de parámetros del repo no está verificado; no se debe inferir del tamaño de pesos) |
| Parametros activos | 8 de 256 expertos enrutados activos; tabla n-gram por capa de 20,5B parámetros |
| Longitud de contexto | 262K tokens nativos (validado); certificación de 8K a 131K |
| Tipos de cuantizacion | Affine 4-bit uniforme, group size 64 (`{"group_size": 64, "bits": 4, "mode": "affine"}`); routers, norms, escalares y convoluciones en BF16; `shared_expert_gate` en affine 4/g64 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 31.261.776.175 bytes (31,26 GB / 29,11 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una mezcla de expertos (MoE) con 40 capas: 30 capas Gated DeltaNet (atención lineal recurrente) y 10 capas de atención completa dispersa. Dispone de 256 expertos enrutados con 8 activos por token, más una tabla n-gram residente de 20,5B parámetros por capa. Esta combinación de atención lineal y atención completa dispersa es la que permite sostener contexto de 262K tokens con un coste de KV reducido.

Este build concreto es una cuantización, no un reentrenamiento: aplica cuantización affine 4-bit uniforme con group size 64 sobre el checkpoint text-only adoptado. Los tensores de routers, normas, escalares y convoluciones se mantienen en BF16. El payload de texto es de 31.261.491.440 bytes (29,11 GiB), repartido en 18,39 GiB de backbone y 10,73 GiB de tabla n-gram residente. No se incluyen pesos de visión ni de MTP; el `config.json` conserva metadatos `mtp` de upstream, pero el índice de safetensors no contiene claves de peso `mtp`, `nextn` ni `vision`. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas (idiomas no especificados en la ficha).
- Razonamiento y recuperación en contexto largo: validado con RULER y MRCR v2.2 desde 8K hasta 262K tokens.
- Procesamiento de contexto nativo de 262K tokens con memoria estable (37,75–37,90 GiB en M4 Pro de 64 GB, sin crecimiento de swap).
- Capacidad MoE con 8 expertos activos de 256, orientada a eficiencia de cómputo por token.
- No incluye visión: los pesos de visión están ausentes y no validados.
- No incluye predicción multi-token (MTP): los pesos MTP están ausentes y no validados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos largos en Mac: análisis de contratos, informes o expedientes de hasta 262K tokens con recuperación fiable de fragmentos (RULER 1.0000 a 65K, MRCR 0.9519 a 262K), aprovechando la memoria unificada sin swap.
- Asistentes conversacionales locales en Apple Silicon: despliegue en Macs con 64 GB de memoria unificada con decodificación de 47 tok/s a 65K, adecuado para uso interactivo sin depender de la nube.
- Resumen y extracción de información sobre corpus extensos: la ventana de 262K permite procesar libros completos o bases de conocimiento en una sola pasada, reduciendo la necesidad de chunking y recuperación externa.
- Generación de código con contexto de repositorio: la ventana larga permite incluir múltiples ficheros y dependencias en el prompt; el modelo base Qwen4-35B-A3B está orientado a generación de texto y código, aunque el build no certifica benchmarks de código.
- Evaluación de modelos en investigación: build ligero (31,26 GB) y reproducible en MLX para comparar cuantizaciones 4-bit frente a referencias Q8_0 o GGUF en tareas de contexto largo.
- Despliegue en entornos con restricciones de memoria: frente a la alternativa `oQ4e-mtp`, reduce 3,96 GB de descarga y 2,37–3,55 GiB de memoria en runtime, lo que permite ejecutar el modelo en Macs de 64 GB con margen para otras aplicaciones.
- Prototipado de pipelines RAG de contexto largo: la certificación de 8K a 131K con `prefill_step_size=512` facilita validar estrategias de recuperación antes de pasar a producción.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Apple M4 Pro / 64 GB con `mlx 0.32.3` y `mlx-lm` PR #2140, comparadas con `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`:

| Metrica | Este build (`lean-4bit-mlx`) | `oQ4e-mtp` | Delta |
|---|---:|---:|---|
| Tamano de descarga (safetensors) | 31,26 GB (29,11 GiB) | 35,22 GB (32,80 GiB) | −3,96 GB (−11,2%) |
| Decodificacion 65K / memoria (zero-swap) | 47,14 tok/s / 31,84 GiB | 41,86 tok/s / 34,38 GiB | +12,6% mas rapido, −2,54 GiB |
| Decodificacion 131K / memoria (zero-swap) | 43,06 tok/s / 33,85 GiB | 39,33 tok/s / 36,22 GiB | +9,5% mas rapido, −2,37 GiB |
| Demanda de allocator a 32K (residente + KV) | 30,84 GiB (0 MiB swap) | 34,38 GiB | −3,55 GiB |
| Decodificacion 32K (con swap creciente) | 48,34 tok/s (0 MiB swap) | 20,46 tok/s (+1.590,1 MiB swap) | 2,36× mas rapido |
| 65K `ruler.fwe` (no emparejado) | 1,0000 (n=20, offset 100) | 0,8000 (n=5, offset 0) | +0,2000 |
| 131K `mrcr2.2needle` (no emparejado) | 0,9495 (n=20, offset 100) | 0,9998 (n=10, offset 0) | −0,0503 |
| 262K `mrcr2.2needle` (no emparejado) | 0,9519 (n=20) / 0,8081 (n=5) | 0,8078 (n=5, offset 0) | empate a n=5 (0,808 vs 0,808) |

Notas del autor: las celdas de precisión de Lean usaron `prefill_step_size=512` y `sample_offset=100`; las de `oQ4e-mtp`, `sample_offset=0` y `prefill_step_size=null` en macOS 27.3. Las comparaciones son no emparejadas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 31,84 GiB a 65K y 33,85 GiB a 131K en decodificación con swap cero; 37,75–37,90 GiB para contexto nativo de 262K; 30,84 GiB de demanda de allocator a 32K.
- Hardware medido: Apple M4 Pro con 64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (M4 Pro validado). No hay datos para GPU NVIDIA (A100, H100, RTX 4090) porque el formato es MLX, específico de Apple Silicon.
- Cabe en GPU de consumo: sí, en Macs con al menos 64 GB de memoria unificada; no hay datos para Macs de 32 GB (el autor menciona que la variante GGUF `UD-Q3_K_XL` con tabla en disco sí cabe en Macs de 32 GB, pero este build MLX no).
- Opciones de despliegue: MLX (`mlx 0.32.3`, `mlx-lm` PR #2140) con KV disperso en `f16` y `prefill_step_size=512`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, al ser un formato MLX.
- Latencia y throughput medidos: 47,14 tok/s a 65K, 43,06 tok/s a 131K, 48,34 tok/s a 32K (M4 Pro, 64 GB, sin swap).

## Comparativa con modelos similares

| Modelo | Cuantizacion / alcance | Tamano (GB) | Contexto | Licencia | Notas |
|---|---|---:|---|---|---|
| YoozLabs/Qwen4-35B-A3B-lean-4bit-mlx (este build) | Affine 4/g64 uniforme, text-only, sin MTP ni vision | 31,26 | 262K | Apache 2.0 | Validado 8K–262K en Apple Silicon |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | MLX mixta 4/8-bit, con vision y MTP | 35,22 | 262K | Apache 2.0 (modelo base) | Incluye vision (0,83 GiB) y MTP (0,48 GiB) |
| unsloth/Qwen4-35B-A3B-GGUF (`UD-Q3_K_XL`) | Mixta 3/4-bit + tabla `IQ4_NL` en disco, MTP embebido | 30,88 | No disponible | Apache 2.0 (modelo base) | Dos shards GGUF; cabe en Macs de 32 GB |
| unsloth/Qwen4-35B-A3B-GGUF (`Q8_0`) | Q8_0, MTP embebido | 59,99 | No disponible | Apache 2.0 (modelo base) | Referencia de calidad cross-lane |

Frente a `oQ4e-mtp`, este build es un 11,2% más pequeño y un 9,5–12,6% más rápido en decodificación a 65K–131K, a costa de renunciar a visión y MTP. Frente a la variante GGUF `UD-Q3_K_XL`, el tamaño es similar, pero este build es MLX y requiere 64 GB de memoria unificada, mientras que la GGUF con tabla en disco está pensada para Macs de 32 GB.

## Limitaciones y advertencias

- Build text-only: sin visión ni predicción multi-token (MTP); cualquier caso de uso que requiera esas capacidades no está cubierto ni validado.
- El recuento de parámetros del repositorio no está verificado; no se deben inferir tamaños de pesos ni requisitos de VRAM a partir de él.
- Las comparaciones de precisión con `oQ4e-mtp` son no emparejadas (distinto `sample_offset`, distinto `prefill_step_size`, distinto número de muestras), por lo que las diferencias en RULER/MRCR deben interpretarse con cautela.
- En 131K `mrcr2.2needle`, `oQ4e-mtp` obtuvo mejor puntuación (0,9998 frente a 0,9495); el build Lean no domina en todas las tareas de contexto largo.
- Requiere Apple Silicon con 64 GB de memoria unificada; no hay soporte declarado para CUDA ni para herramientas de despliegue estándar (vLLM, TGI, llama.cpp).
- Idiomas soportados no especificados; no hay datos sobre sesgos, tasas de alucinación ni rendimiento multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado si se redistribuye.
- No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados para este build; la evaluación se limita a tareas de recuperación en contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/YoozLabs/Qwen4-35B-A3B-lean-4bit-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Alternativa MLX comunitaria: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Referencia GGUF (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
