# Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Clear

## Resumen

Selenite-Qwen4-35B-A3B-Clear es una compresión sin pérdidas (bit-exact) del checkpoint BF16 Qwen/Qwen4-35B-A3B, un modelo MoE multimodal de 35.000 millones de parámetros totales y unos 3.000 millones activos, desarrollado por Tsotchke Corporation mediante su formato GeoRefine BCTX v2. No es un modelo nuevo ni un ajuste fino: cada uno de los bits de los 1.466 tensores (expertos, embeddings por capa, torre de visión y cabezas MTP) se restaura de forma idéntica al original, con 0 flips de bits y KL = 0,0.

El problema que resuelve es de despliegue: el BF16 original ocupa 113,65 GB (105,85 GiB) y no cabe en una sola GPU de 96 GB, mientras que el paquete comprimido ocupa 74,55 GB (69,43 GiB) con un factor de 1,524513×, lo que permite servirlo en una única GPU de 96 GB con unos 26 GiB de margen. Además, incluye kernels nativos BI-GEMM para Blackwell (sm_120) que, según el autor, superan a cuBLAS BF16 en 7 de 7 clases de matrices (1,28× en lm_head y 2,53× en el down_proj del MoE fusionado de 9 slots).

Es relevante ahora porque permite ejecutar un MoE multimodal con 1M de contexto y decodificación especulativa (MTP) en hardware de una sola GPU sin renunciar a la precisión exacta del checkpoint original, algo que las cuantizaciones tradicionales (GPTQ, AWQ, GGUF Q4) no garantizan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con vision tower y cabezas MTP (multi-token prediction) |
| Parametros totales | 35B (según nombre del modelo); número exacto de capas y expertos no disponible |
| Parametros activos | 3B (A3B, según nombre del modelo) |
| Longitud de contexto | 1M tokens (etiqueta 1m-context y bctx) |
| Tipos de cuantizacion | No es cuantización: compresión sin pérdidas bit-exact (GeoRefine BCTX v2) sobre BF16; restauración a BF16 safetensors estándar |
| Idiomas soportados | Inglés (en), chino (zh) y multilingüe (etiquetas del autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete propietario BCTX v2 (74,55 GB) restaurable a safetensors BF16 (113,65 GB); no se carga directamente con `transformers.from_pretrained` |

Datos adicionales del paquete:

| Dato | Valor |
|---|---|
| Tamaño comprimido | 74,55 GB (69,43 GiB) |
| Tamaño restaurado BF16 | 113,65 GB (105,85 GiB) |
| Ratio de compresión | 1,524513× |
| Tensores verificados bit-exact | 1.466 / 1.466 |
| Runtime requerido | georefine-runtime >= 3.9.0 |
| Verificación de integridad | SHA-256 del manifest: `77f2b305d30382ee3bb76ad331d9581e2d2ad08991128d1694f4da8f8e50cc7d` |
| Escritorios/pipelines compatibles tras restaurar | vLLM, SGLang, Transformers, MLX, llama.cpp |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) multimodal con 35B parámetros totales y 3B activos, ventana de contexto de 1M tokens, torre de visión y cabezas MTP para decodificación especulativa. Selenite no modifica ni reentrena la arquitectura: su innovación está en la capa de almacenamiento y en las kernels de ejecución.

GeoRefine BCTX v2 aplica una compresión reversible sobre el BF16 original que reduce el tamaño un 34 % (1,524513×) sin cuantización ni poda: el autor declara 0 flips de bits y KL = 0,0 entre el modelo restaurado y el original, con los 1.466 tensores verificados uno a uno. Para la inferencia en GPU Blackwell (sm_120, CUDA 12.9) incluye kernels nativos `bi_gemm_sm120_context`; el autor reporta 1,28× de velocidad frente a cuBLAS BF16 en `lm_head` y 2,53× en el `down_proj` del MoE fusionado de 9 slots, con mejora en 7 de 7 clases de matrices.

No se dispone de datos sobre el dataset de entrenamiento, el número de tokens, composición de datos ni métodos de alineación (RLHF/DPO) del modelo base en la información proporcionada: no disponible en esta ficha.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso (etiquetas think según las etiquetas del modelo).
- Generación de código y tareas de programación (etiqueta coding, benchmark HumanEval).
- Razonamiento matemático (GSM8K reportado por el autor).
- Entrada multimodal imagen-texto: pipeline `image-text-to-text` y torre de visión incluida en los tensores comprimidos.
- Agentic y multi-step reasoning (etiqueta agentic).
- Decodificación especulativa mediante cabezas MTP.
- Ventana de contexto de hasta 1M tokens (etiqueta 1m-context), adecuada para documentos largos y código de gran tamaño.
- Capacidades multilingües (inglés, chino y etiquetas multilingual).
- No se mencionan capacidades de audio ni de tool calling explícito en la información disponible.

## Casos de uso

- Analisis de repositorios completos de codigo: con 1M de tokens de contexto, el modelo puede recibir un repositorio entero o un conjunto de ficheros relacionados y responder preguntas de arquitectura, refactorización o generación de tests en una sola pasada.
- Asistente de programación en produccion: el benchmark HumanEval de 85 pass@1 y las etiquetas coding/agentic lo hacen adecuado para generación de funciones, corrección de errores y revisión de PRs, integrándolo tras restaurar el BF16 en vLLM o SGLang.
- Razonamiento matemático y resolver problemas paso a paso: el 95,31 en GSM8K con decodificación greedy (1024 tokens) lo hace útil para tutores automáticos, generación de explicaciones matemáticas y verificación de cálculos en pipelines educativos.
- Analisis de documentos tecnicos con imagenes: al aceptar imagen-texto, se pueden pasar capturas de grafos, diagramas o tablas escaneadas junto con texto largo para extracción de información y resumenes.
- Preguntas y respuestas sobre conocimiento científico: el 95,5 en ARC-Challenge indica buen desempeño en razonamiento científico de opción múltiple, útil para bases de conocimiento y asistentes de dominio técnico.
- Agentes de automatizacion multi-paso: la combinación de contexto largo, MoE de bajo coste por token activo y cabezas MTP permite orquestar planes de varios pasos con latencia reducida en una única GPU de 96 GB.
- Sustitucion competitiva de despliegues BF16 multi-GPU: cualquier servicio que hoy necesite dos GPU para Qwen4-35B-A3B puede pasar a una sola RTX PRO 6000 Blackwell con 69,43 GiB de memoria residente y ~26 GiB libres.
- Generacion multilingue en ingles y chino: traducción, redacción y soporte en ambos idiomas con contexto largo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Tarea | Metrica | Valor | Notas |
|---|---|---|---|---|
| ARC-Challenge (test, N=200) | Razonamiento y conocimiento | Accuracy | 95,5 | No verificado |
| MMLU (test, N=200 estratificado) | Conocimiento del mundo | Accuracy | 77,0 | No verificado |
| GSM8K (test, N=64, greedy 1024 tok) | Razonamiento matemático | Exact Match | 95,31 | No verificado |
| HumanEval (test, N=40, ejecución real) | Generación de código | pass@1 | 85,0 | No verificado |

Rendimiento en hardware reportado por el autor (RTX PRO 6000 Blackwell 96 GB, sm_120, CUDA 12.9):

| Medida | Resultado |
|---|---|
| Memoria residente | 69,43 GiB de 95,59 GiB (26,16 GiB libres) |
| `lm_head` vs cuBLAS BF16 | 1,28× más rápido |
| `down_proj` MoE fusionado 9 slots | 2,53× más rápido |
| Clases de matriz con mejora | 7 de 7 |
| Tokens por segundo (decode) | No disponible en la información proporcionada |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- GPU verificada: NVIDIA RTX PRO 6000 Blackwell de 96 GB (sm_120, CUDA 12.9). El paquete ocupa 69,43 GiB, con ~26,16 GiB libres en esa tarjeta.
- El modelo base BF16 sin comprimir (105,85 GiB) requiere dos GPU; la compresión permite pasar a una sola GPU de 96 GB.
- Alternativa para GPUs de 48 GB o Mac de 64 GB: Selenite-Qwen4-35B-A3B-Facet (32,09 GiB de VRAM, certificado con KL = 0,0163 y PLE en mmap de CPU).
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) en BF16 completo; en el formato Clear no se ofrecen versiones cuantizadas.
- Software: `georefine-runtime>=3.9.0` obligatorio para descargar y restaurar el paquete BCTX v2.
- Despliegue tras restaurar: vLLM (`vllm serve ./qwen4-35b-a3b-restored-bf16 --dtype bfloat16`), SGLang, Transformers, MLX y llama.cpp.
- Restauración verificada con SHA-256 del manifest (`manifest.json`), como comprobación previa al despliegue.
- Latencia y throughput de extremo a extremo no disponibles; solo hay better ratios frente a cuBLAS BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selenite-Qwen4-35B-A3B-Clear | 35B totales / 3B activos (MoE multimodal) | 1M tokens | ARC 95,5; MMLU 77,0; GSM8K 95,31; HumanEval 85 (declarado) | Apache 2.0 | Hugging Face, 74,55 GB, runtime geo refine |
| Qwen/Qwen4-35B-A3B (BF16 original) | 35B / 3B activos | 1M tokens | Idéntico al Clear (bit-exact, KL = 0,0) | Apache 2.0 | Hugging Face, 113,65 GB, requiere 2 GPU de 96 GB |
| Selenite-Qwen4-35B-A3B-Facet | 35B / 3B activos | 1M tokens | Casi idéntico (KL = 0,0163) | Apache 2.0 | Hugging Face, 32,09 GiB VRAM, cabe en 48 GB o Mac 64 GB |

No hay otros modelos comparables (mismo tamaño y licencia) documentados en la información proporcionada.

## Limitaciones y advertencias

- El formato BCTX v2 no se carga directamente con `transformers.from_pretrained`: obliga a instalar `georefine-runtime>=3.9.0`, descargar el paquete, verificar el SHA-256 y restaurar BF16 antes de servir con vLLM, SGLang ni Transformers.
- Los ratios de compresión (1,52×) y las mejoras de velocidad (1,28×, 2,53×) son mediciones declaradas por el autor, no verificadas de forma independiente.
- Los benchmarks (ARC 95,5, MMLU 77,0, GSM8K 95,31, HumanEval 85) tienen N muy pequeño (200, 200, 64 y 40 ejemplos) y el campo `verified` es `false`; la precisión efectiva puede variar.
- No cabe en GPUs de consumo de 24 o 48 GB en esta variante; para ello hay que usar Facet, que introduce diferencia mínima (KL = 0,0163) frente al original.
- Sesgos conocidos del modelo base (Qwen4-35B-A3B) no documentados en la información: no disponible.
- Riesgo de alucinación estándar en modelos de 35B con 3B activos; la evaluación publicada no cubre tareas de fidelidad factual.
- Idiomas verificados limitados a inglés, chino y la etiqueta genérica multilingüe; no hay datos de calidad para español u otros idiomas.
- Licencia Apache 2.0 permite uso comercial con atribución, pero conviene conservar la nota de licencia original y la del modelo base.
- La compresión bit-exact solo garantiza equivalencia numérica tras la restauración; cualquier error en el proceso de descarga o restauración provoca fallos silenciosos si no se verifica el SHA-256.
- No hay información sobre el dataset de entrenamiento ni sobre métodos de alineación del modelo base en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Clear
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Facet (para 48 GB / Mac 64 GB): https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Facet
- Sitio de Tsotchke Corporation: https://tsotchke.org
- Dataset AI2 ARC: https://huggingface.co/datasets/allenai/ai2_arc
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
