# Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Facet

## Resumen

Selenite-Qwen4-35B-A3B-Facet es una compresión multimodal certificada como "lossless" (sin pérdida de comportamiento) del modelo Qwen/Qwen4-35B-A3B, desarrollada por Tsotchke-Corporation. Se construye mediante la técnica GeoRefine BW16-Pack6, combinada con FWHT-64, GSR-64 y escapes CSR sin pérdida, junto con un almacén N-gram PLE de 8 bits fuera de la GPU mediante `mmap` del sistema operativo.

El modelo resuelve un problema práctico de despliegue: el padre en BF16 completo requiere 104,34 GiB de VRAM (66,19 GiB activos), lo que obliga a GPUs de 80 o 96 GB. La variante Facet reduce el peso en GPU a 32,09 GiB (34,46 GB) medidos en vivo con `torch.cuda.memory_allocated()`, una reducción del 69,2 % (3,25×) frente al BF16 completo y del 51,5 % (2,06×) frente al BF16 activo, manteniendo la tabla PLE N-gram de 20,80 GB estrictamente fuera de la GPU.

Es relevante porque habilita el despliegue de un MoE multimodal de 35B parámetros totales (11.314.599.747 parámetros en los pesos del Hub) en una única GPU de 48 GB o en un Mac de 64 GB, con decodificación de pesos al vuelo durante la GEMV mediante kernels nativos CUDA y Metal, sin materializar matrices BF16 densas en memoria de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen4_moe) con vision, MTP y PLE; compresión GeoRefine BW16-Pack6 + FWHT-64 + GSR-64 + escapes CSR |
| Parametros totales | 11.314.599.747 (según metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) según presupuesto KV documentado; también evaluado a 64K y 262K |
| Tipos de cuantizacion | BW16-Pack6 (compresión certificada sin pérdida), GLC-KV 4× para KV cache, PLE N-gram store de 8 bits fuera de GPU |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (2.782 tensores empaquetados), repo de 55,3 GB |

## Arquitectura y entrenamiento

El modelo es una compresión del Qwen/Qwen4-35B-A3B (commit `c06f0c19d9411aba77f8d5948f69ae825c7161cb`), un transformer MoE multimodal con capacidades de visión, MTP (multi-token prediction) y PLE (probablemente positional/layer embedding store). La innovación técnica central es GeoRefine BW16-Pack6: un esquema de empaquetado de pesos de 16 bits que, junto con transformadas FWHT-64 y GSR-64 y escapes CSR sin pérdida, permite que los kernels CUDA y Metal decodifiquen los pesos al vuelo durante la multiplicación matriz-vector, sin materializar matrices BF16 densas en VRAM.

La certificación de "lossless" se respalda con métricas medidas en vivo: KL token a token de 0,016305 nats (p95 = 0,0581, umbral ≤ 0,03), paridad de perplejidad de 11,8665 frente a 11,9012 (Δ = 0,292 %, umbral ≤ 1,5 %), coseno mínimo de estado oculto por capa de 0,990605 (peor capa L23, umbral ≥ 0,975) y acuerdo top-1 del 95,73 % en 32 prompts (936 tokens). Además, se preservan bit-exactamente (diferencia máxima 0,0) seis protecciones duras del Qwen4-MoE: router, shared-expert, HC, indexador QSA, PLE, GDN y MTP, incluyendo los offsets PLE en int64.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre el proceso de RLHF/DPO, ya que la model card se centra en la compresión y no en el entrenamiento del padre.

## Capacidades

- Generación de texto conversacional y multimodal (pipeline image-text-to-text).
- Razonamiento y conocimiento del mundo (evaluado en ARC-Challenge y MMLU).
- Generación de código con ejecución en vivo (HumanEval).
- Razonamiento matemático (GSM8K).
- Capacidades agénticas y multi-step reasoning (tag `agentic`).
- Soporte multilingüe (en, zh, multilingual).
- Capacidades de visión (tag `vision`, pipeline image-text-to-text).
- MTP (multi-token prediction) para decodificación acelerada.
- Compatibilidad con tool calling y function calling (inferido de los tags `agentic` y `conversational`; no se detalla en la model card).
- Modo thinking: no disponible en la información proporcionada.
- Soporte de audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPU de 48 GB: el modelo cabe en una única RTX PRO 6000 Blackwell o similar con 32,09 GiB de pesos, permitiendo servir un MoE de 35B en hardware de gama media-alta donde el BF16 completo exigiría 80 o 96 GB.
- Atención al cliente multimodal: el pipeline image-text-to-text permite gestionar conversaciones multi-turno con imágenes adjuntas y contexto de hasta 64K o 262K tokens, con KV cache comprimida 4× mediante GLC-KV.
- Generación de código en producción: con 90 % de pass@1 en HumanEval (N=40, ejecución en vivo) y soporte de tool calling, puede integrarse en pipelines de CI/CD para generación y verificación de código.
- Razonamiento matemático asistido: con 59,38 % en GSM8K (greedy 256 tokens), es adecuado para tutores o asistentes de resolución de problemas paso a paso en entornos educativos.
- Inferencia en Apple Silicon: los kernels Metal BW16-Pack6 y el almacén PLE vía `mmap` permiten ejecutar el modelo en un Mac de 64 GB, habilitando prototipado local sin GPU dedicada.
- Procesamiento de documentos largos con visión: el contexto de 1M tokens (39,83 GB con KV comprimida) permite analizar documentos extensos con imágenes intercaladas en una sola pasada.
- Agentes autónomos multi-paso: los tags `agentic` y `conversational` indican soporte para planificación y ejecución de tareas encadenadas, con MTP para reducir latencia en generaciones largas.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index), evaluados con decodificación greedy determinista (`do_sample=False`, TF32 desactivado) en NVIDIA RTX PRO 6000 Blackwell, recargando los pesos Facet desde disco:

| Benchmark | Qwen/Qwen4-35B-A3B (BF16) | Selenite-Qwen4-35B-A3B-Facet | Delta |
|---|---:|---:|---:|
| ARC-Challenge (N=200) | 95,50 % (191/200) | 95,50 % (191/200) | 0,00 % |
| MMLU (N=200 estratificado) | 77,00 % (154/200) | 75,50 % (151/200) | -1,50 % |
| GSM8K (N=64, greedy 256-tok) | 54,69 % (35/64) | 59,38 % (38/64) | +4,69 % |
| HumanEval (N=40, ejecución Python en vivo) | 85,00 % (34/40) | 90,00 % (36/40) | +5,00 % |

Métricas de certificación medidas en vivo:

| Métrica | Resultado medido | Ámbito / hardware |
|---|---|---|
| KL token a token (BF16 ‖ Facet) | 0,016305 nats (p95 = 0,0581, umbral ≤ 0,03) | 32 prompts multidominio (936 tokens), TF32 off |
| Paridad de perplejidad | 11,8665 vs 11,9012 (Δ = 0,292 %, umbral ≤ 1,5 %) | Padre BF16 exacto vs Facet |
| Coseno mínimo de estado oculto (L0..L39) | 0,990605 (peor: L23, umbral ≥ 0,975) | 40 capas transformer |
| Acuerdo top-1 | 95,73 % | 32 prompts (936 tokens) |
| Protecciones duras Qwen4-MoE (6/6) | 0,0 diferencia máxima (bit-exact) | Router, shared-expert, HC, QSA, PLE, GDN, MTP |
| GEMV CUDA BW16-Pack6 (L2 fría >200 MB) | 1,40× más rápido (0,0352 ms vs 0,0493 ms, 2048×8192 M=2); 1,33× (4096×2048 M=1); 1,30× (8192×2048 M=1) | NVIDIA RTX PRO 6000 Blackwell |

## Requisitos de hardware

- VRAM estimada para inferencia: 32,09 GiB (34,46 GB) solo pesos, medidos en vivo con `torch.cuda.memory_allocated()` en 2.782 tensores empaquetados; 32,878 GiB en `nvidia-smi` incluyendo contexto CUDA. La tabla PLE N-gram de 20,80 GB permanece fuera de GPU (0,0 GiB VRAM) vía `mmap`.
- Con contexto: 34,80 GB con 64K de contexto KV (GLC-KV 4×), 35,81 GB con 262K y 39,83 GB con 1M.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (48 GB) como hardware de referencia; cualquier GPU con ≥ 48 GB de VRAM. El BF16 completo requeriría 80 o 96 GB.
- Cabe en consumer GPU: no en GPUs de consumo típicas (24 GB o menos); sí en Apple Silicon con 64 GB de memoria unificada mediante MLX y kernels Metal.
- Opciones de despliegue: vLLM, SGLang, MLX (Apple Silicon), transformers con kernels CUDA/Metal nativos; Ollama, llama.cpp y TGI no están mencionados en la información disponible.
- Latencia y throughput: GEMV CUDA BW16-Pack6 medido 1,40× más rápido que la referencia en L2 fría (0,0352 ms vs 0,0493 ms para 2048×8192 M=2). No se proporcionan cifras de tokens por segundo para generación completa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selenite-Qwen4-35B-A3B-Facet | 35B totales / 3B activos (MoE); 11,31B en pesos del Hub | Hasta 1M tokens (39,83 GB con KV) | ARC 95,5 %, MMLU 75,5 %, GSM8K 59,38 %, HumanEval 90 % | apache-2.0 | Hugging Face (repo 55,3 GB) |
| Qwen/Qwen4-35B-A3B (padre BF16) | 35B totales / 3B activos (MoE) | Hasta 1M tokens (94,16 GB con KV) | ARC 95,5 %, MMLU 77,0 %, GSM8K 54,69 %, HumanEval 85 % | no disponible en la información | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa disponible es frente al padre BF16: Facet reduce el peso en GPU de 104,34 GiB a 32,09 GiB (3,25×) con deltas de rendimiento de 0,00 % en ARC, -1,50 % en MMLU, +4,69 % en GSM8K y +5,00 % en HumanEval. No se proporcionan datos de otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar del Qwen4-35B-A3B, hereda los sesgos del modelo base, no documentados en la model card.
- Riesgo de alucinación: no cuantificado en la información disponible; el acuerdo top-1 del 95,73 % indica que aproximadamente 1 de cada 23 tokens puede diferir del padre BF16.
- Limitaciones de contexto o idioma: los idiomas soportados son en, zh y multilingual; no se detalla la cobertura del resto de idiomas. El contexto máximo documentado es de 1M tokens, pero con presupuesto de VRAM de 39,83 GB.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial, pero se debe verificar la licencia del modelo base Qwen/Qwen4-35B-A3B, no disponible en la información proporcionada.
- Caveats para producción: la certificación "lossless" se basa en métricas de KL, perplejidad y coseno medidas en 32 prompts (936 tokens), no en una validación exhaustiva; los benchmarks tienen tamaños de muestra pequeños (N=200, N=64, N=40) y están marcados como no verificados (`verified: false`) en el model-index. El despliegue requiere kernels CUDA o Metal específicos de BW16-Pack6, no disponibles en frameworks estándar sin soporte explícito. El repo de 55,3 GB y la dependencia de `mmap` para el almacén PLE de 20,80 GB implican requisitos de almacenamiento y de sistema operativo.

## Enlaces

- Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Facet
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receipts de benchmarks (referenciados en la model card): `bench_orig_bf16.json`, `bench_orig_facet_fixed.json`, `gpu_vram_and_kernel_bench.json` (rutas relativas al repo)
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
