# sprisa/Swift-Qwen4-35B-A3B-oQ8e-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ8e-mtp es una cuantización de 8 bits en formato MLX affine (oQe, variante "enhanced" de oQ) del modelo ukisai/Swift-Qwen4-35B-A3B, un fine-tune orientado a razonamiento eficiente de Qwen/Qwen4-35B-A3B. Lo publica el usuario sprisa y está pensado para ejecutarse en oMLX (runtime MLX de Apple Silicon), aunque al ser un formato MLX affine estándar puede cargarse en cualquier runtime MLX que soporte Qwen4. Incluye el modelo de lenguaje, el embedding n-gram, el codificador de visión y la cabeza de multi-token prediction (MTP), lo que habilita decodificación especulativa "Lightning MTP" en oMLX.

El modelo es multimodal (pipeline image-text-to-text) y de arquitectura MoE: el nombre indica 35B de parámetros totales con 3B activos por token. La cuantización reduce el checkpoint a 57,8 GiB (frente a 105,1 GiB en BF16) manteniendo una deriva muy baja respecto al original: KL media de 0,023 sobre 32.768 tokens held-out y una caída de 0,81 puntos en GPQA-Diamond (86,36% frente a 87,17%). Es relevante porque permite ejecutar un modelo de razonamiento multimodal de 35B en hardware Apple con memoria unificada de 64-96 GB, con la tabla n-gram de 23 GB opcionalmente descargada a SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) multimodal con codificador de visión, embedding n-gram y cabeza MTP |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8e (8-bit affine, grupo 128); media efectiva 8,588 bits/peso sin tabla n-gram, 8,736 bits/peso en el checkpoint completo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (formato affine MLX estándar) |

Datos adicionales: tamaño del repo 62,1 GB; tamaño en disco del checkpoint 57,8 GiB; pesos en memoria 38,1 GB con SSD N-gram Offload activado y 61,1 GB con la tabla n-gram en memoria (medidos); la tabla n-gram ocupa 23,0 GB.

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Qwen (Qwen4-35B-A3B) con 35B de parámetros totales y 3B activos, al que se añaden un codificador de visión, un embedding n-gram y una cabeza de multi-token prediction (MTP) para decodificación especulativa. El fine-tune de UkisAI ("Swift") está orientado a razonamiento eficiente y se entrenó y evaluó con esfuerzo de razonamiento `xhigh`. La cabeza MTP se mantiene sin cambios respecto al modelo base, por lo que la tasa de aceptación del draft puede ser algo inferior a la del base.

La cuantización se realizó con oQ de oMLX v0.8.6rc2, nivel oQ8 y precisión oQe (enhanced). La matriz de importancia se calibró con el conjunto `oqe_code_multilingual` (384 muestras × 512 tokens); durante la calibración estuvieron activos 31.473 de 31.488 expertos enrutados (99,95%). El refinamiento por error de salida reajustó 725 tensores y redujo el error ponderado por Hessiano un 9,7%. La sensibilidad se midió sobre ukisai/Swift-Qwen4-35B-A3B-MLX-8bit. El informe completo de calibración se distribuye como `oq_imatrix_report.json`.

## Capacidades

- Generación de texto y razonamiento avanzado (modo de razonamiento con esfuerzo configurable, recomendado `xhigh`).
- Comprensión de imágenes y texto (pipeline image-text-to-text, con codificador de visión incluido).
- Generación de código y matemáticas, con calibración específica sobre un conjunto de código multilingüe.
- Decodificación especulativa mediante MTP (multi-token prediction), con la cabeza MTP cuantizada a 8 bits.
- Embedding n-gram para mejora de la predicción de tokens, con opción de descarga a SSD.
- Multilingüe: el conjunto de calibración incluye código multilingüe, pero la lista de idiomas soportados no está disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo de razonamiento y el MTP apuntan a flujos de varios pasos.
- Modo de pensamiento con etiquetas think: mencionado en la model card como "reasoning"; el detalle de etiquetas no se especifica.

## Casos de uso

- Razonamiento científico y QA de alto nivel: el modelo mantiene un 86,36% en GPQA-Diamond con cuantización de 8 bits, por lo que es adecuado para preguntas de posgrado en física, química y biología en entornos de investigación con hardware Apple.
- Asistente multimodal en local: al incluir codificador de visión, puede analizar capturas, diagramas o documentos escaneados y responder preguntas sobre ellos sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Generación y revisión de código en estaciones de trabajo Apple Silicon: la calibración sobre código multilingüe y la baja KL en código (0,025) lo hacen apto para autocompletado y revisión en IDE con oMLX.
- Decodificación especulativa de baja latencia: con MTP activado alcanza 220-235 tokens/s en un M5 Ultra en un solo stream, adecuado para asistentes interactivos con requisitos de respuesta en tiempo real.
- Evaluación de modelos cuantizados: sirve como referencia de cuantización de 8 bits casi sin pérdida (KL 0,023, acuerdo top-1 del 95,9% con BF16) para comparar pipelines de cuantización en investigación.
- Prototipado de agentes con razonamiento multi-paso: el modo `xhigh` y la ventana de razonamiento permiten cadenas de pensamiento largas; conviene ejecutar una petición a la vez por el bug conocido de oMLX con MTP y batching.
- Despliegue en memoria unificada de 64 GB: con SSD N-gram Offload los pesos ocupan 38,1 GB, dejando margen para KV cache y buffers en un Mac de 64 GB.

## Benchmarks y rendimiento

GPQA-Diamond (harness de UkisAI, `xhigh`, temperatura 1,0, top_p 0,95, top_k 20, límite de salida 100k; una semilla para los builds de sprisa, 198 preguntas, error estándar ±2,5 puntos; cinco semillas para el resto):

| Cuantización | Tamaño | GPQA-Diamond | Tokens medios | Tokens mediana |
|---|---|---|---|---|
| BF16 (UkisAI, 5 semillas) | 105,1 GiB | 87,17% | 5.702 | 980 |
| Este modelo, oQ8e (1 semilla) | 57,8 GiB | 86,36% | 5.369 | 1.140 |
| GGUF Q8_0 (UkisAI, 5 semillas) | 55,9 GiB | 85,96% | 5.650 | 1.026 |
| sprisa oQ6h (1 semilla) | 45,2 GiB | 85,86% | 6.254 | 967 |
| GGUF Q4_K_M (UkisAI, 5 semillas) | 33,6 GiB | 83,94% | 5.903 | 1.043 |

Deriva respecto a BF16 (KL teacher-forced sobre 32.768 tokens held-out: 8 ficheros de la librería estándar de Python y 8 artículos de WikiText-2, 2.048 tokens cada uno):

| Métrica | Este modelo (oQ8e) | ukisai MLX-8bit | sprisa oQ6h | ukisai MLX-6bit |
|---|---|---|---|---|
| Tamaño en disco | 58 GB | 58 GB | 45 GB | 45 GB |
| KL media, código | 0,025 | 0,031 | 0,029 | 0,052 |
| KL media, prosa | 0,021 | 0,024 | 0,023 | 0,036 |
| KL media, total | 0,023 | 0,028 | 0,026 | 0,044 |
| KL p99 | 0,36 | 0,41 | 0,42 | 0,72 |
| Acuerdo top-1 con BF16 | 95,9% | 95,4% | 95,6% | 94,3% |
| Perplejidad (BF16: 2,971) | 2,983 | 2,983 | 2,985 | 3,001 |

Frente al MLX 8-bit plano del mismo tamaño, este build tiene un 17% menos de KL y fue inferior en los 16 documentos; frente al oQ6h, un 13% menos de KL por 13 GB más. Cargar la tabla n-gram en memoria o en SSD dio resultados idénticos.

## Requisitos de hardware

- VRAM/memoria unificada: 38,1 GB de pesos en memoria con SSD N-gram Offload activado; 61,1 GB con la tabla n-gram en memoria (medidos). Hay que sumar KV cache y buffers de runtime.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (el autor probó en un M5 Ultra). No está pensado para CUDA; al ser formato MLX affine, requiere runtime MLX.
- Cabe en GPU consumer: en Apple Silicon de 64 GB con SSD N-gram Offload; en 96 GB con la tabla en memoria. No aplica a RTX 4090 (24 GB) ni a GPUs NVIDIA de gama consumer.
- Opciones de despliegue: oMLX 0.8.6rc2 (probado), cualquier runtime MLX que soporte Qwen4. Requiere Trust Remote Code activado porque el tokenizer y el renderizado de chat ejecutan código Python del repositorio.
- Latencia y throughput: 220-235 tokens/s en decodificación de un solo stream en un M5 Ultra con MTP activado.
- Bug conocido en oMLX 0.8.6rc2: con MTP activado, varias peticiones decodificadas a la vez pueden fallar con `KeyError` en `_qwen3_5_left_padded_attention` y hacer fallar todo el lote; una petición a la vez funciona.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (oQ8e) | 35B totales / 3B activos | no disponible | GPQA-Diamond 86,36%; KL 0,023 | Apache 2.0 | Hugging Face, formato MLX |
| ukisai/Swift-Qwen4-35B-A3B-MLX-8bit | 35B / 3B | no disponible | KL 0,028; 58 GB | Apache 2.0 | Hugging Face, MLX |
| sprisa/Swift-Qwen4-35B-A3B-oQ6h-mtp | 35B / 3B | no disponible | GPQA-Diamond 85,86%; KL 0,026; 45 GB | Apache 2.0 | Hugging Face, MLX |
| GGUF Q8_0 (UkisAI) | 35B / 3B | no disponible | GPQA-Diamond 85,96%; 55,9 GiB | Apache 2.0 | Hugging Face, GGUF |
| BF16 (UkisAI) | 35B / 3B | no disponible | GPQA-Diamond 87,17%; 105,1 GiB | Apache 2.0 | Hugging Face, BF16 |

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizer y el renderizado de chat ejecutan código Python del repositorio; hay que revisarlo antes de cargar en producción.
- Solo MLX: no hay pesos GGUF ni safetensors estándar para vLLM/TGI/llama.cpp; el despliegue queda restringido a runtimes MLX (oMLX u otros compatibles con Qwen4).
- Bug de batching con MTP en oMLX 0.8.6rc2: con MTP activado y varias peticiones concurrentes puede fallar todo el lote con `KeyError`; hay que serializar peticiones o desactivar MTP.
- Cabeza MTP heredada sin reentrenar: la tasa de aceptación del draft puede ser inferior a la del modelo base.
- Evaluación con una sola semilla: los resultados de GPQA-Diamond de este build tienen ±2,5 puntos de error estándar; la diferencia con oQ6h es de una pregunta y no es significativa.
- Riesgo de alucinación: no se han publicado tasas de alucinación; como modelo de razonamiento con cadenas largas (mediana de 1.140 tokens, media de 5.369 en GPQA), conviene validar salidas en dominios críticos.
- Idiomas soportados no disponibles: la model card no detalla cobertura lingüística; la calibración incluye código multilingüe pero no garantiza calidad en todos los idiomas.
- Longitud de contexto no disponible: no se especifica la ventana máxima; hay que consultar la model card del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el código Python embebido para tokenizer y chat rendering debe auditarse por separado.
- Memoria: 38,1 GB de pesos más KV cache y buffers exigen al menos 64 GB de memoria unificada para uso cómodo; con la tabla n-gram en memoria se necesitan 96 GB.
- El recuento de parámetros (35B/3B) proviene del nombre del modelo y no está verificado; no se debe inferir VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ8e-mtp
- Modelo base (fine-tune): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermano de 6 bits: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ6h-mtp
- Copia MLX 8-bit de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-8bit
- Copia MLX 6-bit de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-6bit
- Runtime oMLX: https://github.com/jundot/omlx
- Harness de benchmarks de UkisAI: https://github.com/UkisAI/Benchmark_configs
