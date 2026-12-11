# qwegnai/Qwen4-35B-A3B-QAT-QWP-Mixed

## Resumen

Qwen4-35B-A3B-QAT-QWP-Mixed es un checkpoint cuantizado del modelo Qwen4-35B-A3B de Qwen, empaquetado por el usuario qwegnai en el formato propietario QWP1 del runtime Qwegn. Se trata de un modelo híbrido MoE con vision, razonamiento y contexto de hasta 1 millón de tokens, que el autor distribuye como un pack de cuantización consciente del entrenamiento (QAT) orientado a ejecución nativa en Apple Silicon (M1-M5+) sin dependencias de Python ni C en tiempo de ejecución.

El pack combina un tronco denso 2D congelado en HQ8_G32 (casi sin pérdida) con los expertos enrutados del MoE cuantizados en HQ4_G64 y ajustados mediante QAT con el framework Qwegn-Gym. Según la model card, esto reduce la divergencia KL frente al BF16 original en un 62,1% respecto a la cuantización post-entrenamiento estándar, manteniendo la perplejidad prácticamente idéntica al modelo de referencia.

Es relevante porque demuestra una vía de cuantización mixta (precisión alta en capas densas, precisión baja con QAT en expertos) que preserva capacidades de razonamiento y visión en un footprint de 32,48 GiB, ejecutable en hardware de consumo de Apple. No obstante, al ser un formato propietario y con cero descargas registradas, su adopción fuera del ecosistema Qwegn es nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (30 capas Gated DeltaNet con output gating sigmoide + 10 capas QSA con Key-Pool comprimido, 4 ramas Hyper-Connections, ViT nativo Qwen4, MTP-1) |
| Parametros totales | 36.342.803.056 (backbone + ViT + MTP) |
| Parametros activos | 8+1 expertos enrutados de 256 por capa (no se especifica el total de parámetros activos) |
| Longitud de contexto | 1.000.000 tokens (máximo nativo) |
| Tipos de cuantizacion | Mixta: HQ8_G32 (2D denso), HQ4_G64 (expertos 3D), BF16 (normas, embeddings, routers, visión); 5,10 bpw efectivos |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | QWP1 + QNGRAM v3 (propietario de Qwegn; no es safetensors, GGUF ni MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido de 40 capas que alterna 30 capas Gated DeltaNet (con gating de salida sigmoide) y 10 capas QSA con pool de claves comprimido. Incorpora 256 expertos enrutados por capa con 8+1 activos, cuatro ramas Hyper-Connections con hc_lowrank=256, un ViT nativo Qwen4 para entrada image-text-to-text y un módulo MTP-1 (multi-token prediction). El contexto máximo es de 1M tokens.

La cuantización QAT del pack se realizó con Qwegn-Gym en una sola etapa: todas las proyecciones densas 2D (QSA, GDN, Hyper-Connections, expertos compartidos, lm_head, MTP) se cuantizaron directamente de BF16 exacto a HQ8_G32 con SQNR de 46,85 dB y coseno de pesos de 0,999989, sin LoRA densa. Los 33.017.561.088 parámetros de expertos enrutados 3D (40/40 capas, 256 expertos por capa) se optimizaron con SplitBlockOptimizer, un SGD por experto con región de confianza RMS, 36 pasos por capa y 64 filas estratificadas × 512 tokens, con un pico de 16,01 GiB de memoria unificada Metal y 0/40 reversiones. La exportación se hizo en una sola pasada desde BF16 + actualizaciones FP32, sin doble cuantización. El pack ocupa 21,581 GiB (model.qwp) más 10,900 GiB de tabla PLE QNGRAM v3 VQ2_G32, totalizando 32,480 GiB.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) y respuestas directas.
- Comprensión de imágenes mediante ViT nativo Qwen4 (pipeline image-text-to-text).
- Codificación y matemáticas: la model card reporta 94,5% y 90,9%+ en EvalPlus HumanEval.
- Contexto largo de hasta 1M tokens para documentos extensos y conversaciones multi-turno.
- Capacidades multilingües limitadas a inglés y chino.
- Decodificación especulativa nativa vía MTP-1, ampliable con el pack DFlash2 (block-diffusion, +56,2% de velocidad).
- Ejecución en Apple Silicon (M1-M5+) sin dependencias de Python ni C en runtime.

## Casos de uso

- Análisis de documentos largos en inglés o chino: con 1M de contexto puede procesar informes completos, expedientes o bases de código sin troceado, manteniendo coherencia entre secciones.
- Asistencia de código en local sobre Mac: el modelo soporta generación y razonamiento sobre código con HumanEval reportado del 94,5%; se integraría en editores o pipelines locales vía el runtime Qwegn.
- Razonamiento matemático y STEM: los resultados en GPQA-30 (76,7%) y MMLU-Pro-100 (83,0%) lo hacen adecuado para tutoría técnica o resolución de problemas verificables.
- Procesamiento de imágenes con texto (OCR, descripción, VQA): el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados.
- Investigación sobre cuantización: sirve como referencia reproducible de QAT mixto (HQ8 denso + HQ4 expertos) para estudiar el impacto de la precisión en la fidelidad de la distribución frente a BF16.
- Despliegue en estaciones de trabajo Apple: al ejecutarse sin dependencias Python/C en Metal, encaja en entornos de desarrollo macOS donde no se quiere instalar stacks CUDA.
- Evaluación de fidelidad y calibración: sus métricas de KL, acuerdo top-1 y perplejidad permiten usarlo como baseline en estudios de compresión de modelos MoE.

## Benchmarks y rendimiento

| Benchmark | Stock PTQ (QWP_4) | V1 QAT | Mixed QAT (este pack) |
|---|---|---|---|
| Forward KL vs BF16 | 0,06800 | 0,07554 | 0,02576 |
| Top-1 agreement BF16 | 92,25% | 91,80% | 95,52% |
| Top-5 agreement BF16 | 99,65% | 99,56% | 99,86% |
| Perplejidad retenida (BF16 = 2,0185) | 2,0824 | 2,0176 | 2,0195 |
| Coseno de pesos global / SQNR | 0,99437 / 19,50 dB | 0,99441 / 19,50 dB | 0,99680 / 22,03 dB |
| MMLU-Pro-100 | 76,0% | no disponible | 83,0% |
| GPQA-30 | no disponible | 70,0% | 76,7% |
| EvalPlus HumanEval | no disponible | no disponible | 94,5% / 90,9%+ |
| IFEval (N=541) | no disponible | no disponible | 77,26% |
| Core-92 | no disponible | 66/92 | 69/92 |
| Total agregado (grand total) | 271/372 | no disponible | 289/372 |

Datos tomados de la model card del autor; no se dispone de resultados independientes verificados.

## Requisitos de hardware

- VRAM/memoria unificada: 32,48 GiB para el pack completo (21,581 GiB de modelo + 10,900 GiB de tabla PLE).
- Hardware objetivo: Apple Silicon M1-M5+ con Metal 4; el pico de memoria durante el entrenamiento QAT fue de 16,01 GiB UMA, pero la inferencia requiere el pack completo.
- GPU NVIDIA: no soportado de forma nativa; el formato QWP1 solo carga en Qwegn.
- Opciones de despliegue: exclusivamente el runtime Qwegn v0.48.0+ (verificado en v0.51.0); no compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Rendimiento reportado en el pack hermano QWP_4: 5.182 tok/s de prefill y 400,8 tok/s con decodificación especulativa; con DFlash2 se alcanzan 165,3 tok/s de media (201,6 tok/s en matemáticas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B+ (MoE) | 1M | safetensors | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-QWP_4 (stock PTQ) | 35B+ (MoE) | 1M | QWP1 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-QAT-QWP-Mixed | 36,34B backbone | 1M | QWP1 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-DFlash2-QWP_4 | 35B+ (MoE) | 1M | QWP1 | Apache 2.0 | Hugging Face |

No se dispone de comparación con modelos de otros ecosistemas (por ejemplo, Llama o Mistral) en la información proporcionada; la comparativa se limita a las variantes del mismo modelo base publicadas por el autor.

## Limitaciones y advertencias

- Formato propietario: QWP1 solo carga en el runtime Qwegn; no es usable con herramientas estándar como transformers, vLLM, llama.cpp u Ollama.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Cero descargas y cero likes en Hugging Face: no hay validación externa ni reportes de la comunidad sobre su comportamiento real.
- Riesgo de alucinación inherente al modelo base; la cuantización QAT reduce la fidelidad distribucional (KL de 0,02576 frente a BF16), lo que puede amplificar errores en dominios no cubiertos por la evaluación.
- Los benchmarks son autoinformados por el autor y se basan en muestras pequeñas (MMLU-Pro-100, GPQA-30, Core-92), no en suites completas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado respecto a sus propios términos.
- El pack depende de una tabla PLE QNGRAM v3 de 10,9 GiB que debe distribuirse junto al modelo; sin ella el checkpoint no funciona correctamente.
- No hay información sobre sesgos específicos ni sobre el proceso de alineación (RLHF/DPO) del modelo base en la documentación disponible.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-QWP-Mixed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack hermano QWP_4: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-QWP_4
- Pack DFlash2: https://huggingface.co/qwegnai/Qwen4-35B-A3B-DFlash2-QWP_4
- Repositorio Qwegn: https://github.com/qwegnai/qwegn
- Documentación de cuantización: https://github.com/qwegnai/qwegn/blob/main/docs/quantization.md
