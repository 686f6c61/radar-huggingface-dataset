# ToxeH/Qwen3.8-27B-Ternary-T28-T2

## Resumen

Qwen3.8-27B-Ternary-T28-T2 es una cuantizacion ternaria extrema del modelo denso Qwen3.8-27B, publicada por el usuario ToxeH en Hugging Face. El objetivo es ejecutar un transformer denso de 27B parametros con atencion hibrida en un Mac Apple Silicon con solo 18 GiB de memoria unificada, sin degradar la precision respecto al modelo FP16 original. Para ello, todas las proyecciones del decodificador, el embedding de tokens y la cabeza de salida se ejecutan directamente sobre trits empaquetados en base 3 (valores -1, 0, +1) mediante kernels Metal personalizados, sin materializar nunca los pesos densos en FP16.

La innovacion tecnica principal es la combinacion de rotacion ortogonal de Hadamard (FWHT-512) con propagacion de error LDLQ: cada fila de proyeccion se rota por Q = D(I ⊗ H_512) y se cuantiza en grupos de 64 pesos con una unica escala FP16 y k=5 trits (243 niveles ternarios centrados, empaquetados en 1 byte por peso, 8,25 bits por peso incluyendo escala). Ademas, incorpora una lista corta de vocabulario en dos etapas (TOP_K=256) y una cabeza de prediccion multi-token (MTP) con decodificacion especulativa DF11-LUT9.

El modelo esta pensado para desarrolladores e investigadores que quieran ejecutar localmente un modelo de 27B con contexto de 128k en hardware de consumo Apple Silicon, manteniendo una precision verificada estadisticamente equivalente al FP16 (60,81% frente a 60,80% en 42.750 posiciones de auditoria ciega). La licencia es Apache 2.0 y el repositorio ocupa 29,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: 64 capas (48 capas de atencion lineal GatedDeltaNet + 16 capas de atencion completa) + cabeza MTP de 1 capa; cuantizacion ternaria FWHT-512 + LDLQ |
| Parametros totales | 27B (modelo base Qwen3.8-27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (128k) verificados |
| Tipos de cuantizacion | Ternaria k=5 trits por grupo de 64 pesos con escala FP16 unica (8,25 bpw); lista corta de vocabulario a 1 trit; pesos empaquetados en base 3 (1 byte por peso) |
| Idiomas soportados | Ingles, chino, ruso (segun model card y tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en trits + manifiesto de congelacion (`t28_freeze_manifest.json`); libreria mlx |
| Tamano del repositorio | 29,2 GB |
| Pesos de texto + lista corta | 27.937.774.981 bytes (27,94 GB, -48,02% frente a FP16) |
| Pesos de texto + MTP | 28,55 GB |
| Multimodal completo (con `vision.et`) | 29,18 GB |
| Huella pico en inferencia | 1,471 GB (modo MTP) / 1,104 GB (modo KV estandar) |
| Estado KV+SSM para 128k | 8,00 GiB KV FP16 + 154 MB estado SSM FP32 (8,74 GB) |
| Modelo base | Qwen/Qwen3.8-27B (revision `37561816e66b5b9153b1b64c10968c18c1e6f4a0`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso de 64 capas que combina 48 capas de atencion lineal GatedDeltaNet con 16 capas de atencion completa, mas una cabeza de prediccion multi-token (MTP) de una capa. En FP16 el modelo ocupa 53,792 GB. La cuantizacion ternaria se aplica sobre las 496 proyecciones del decodificador, el `embed_tokens` y el `lm_head`, que se ejecutan directamente sobre trits empaquetados mediante los kernels Metal `gemv_int_k5` y `gemm_tiled_k5`, sin descomprimir a matrices FP16 completas.

El proceso de cuantizacion combina dos tecnicas: rotacion ortogonal de Hadamard FWHT-512 (Q = D(I ⊗ H_512), con los vectores de signo fusionados en RMSNorm donde se comparten) y propagacion de error LDLQ. Cada fila de proyeccion se cuantiza en grupos de 64 pesos con una sola escala FP16 y k=5 trits, lo que da 243 niveles ternarios centrados empaquetados en 1 byte por peso. Ademas, se emplea una lista corta de vocabulario en dos etapas (TOP_K=256): una lista de 1 trit (198,7 MB, 2,309% de los coeficientes totales) selecciona los 256 candidatos mas probables, seguida de la evaluacion exacta de las filas ternarias k=5 del `lm_head` alineadas por slabs, con una recall de lista corta entre 99,937% y 100,0%. La cabeza MTP DF11-LUT9 (586 MB) proporciona decodificacion especulativa sin perdida con evaluacion unificada de la lista corta C_0 ∪ C_1. No se dispone de informacion sobre el dataset de calibracion mas alla de que se verifico con 0 solapamiento de documentos y 0 solapamiento de 10-gramas entre los corpus de calibracion y las auditorias ciegas v2.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, chino y ruso.
- Razonamiento y generacion de codigo en Python, Java, R, SQL y matematicas, segun los corpus de auditoria empleados (polyglot: java/re/sys/math/tools).
- Contexto largo de hasta 131.072 tokens verificado en hardware de 18 GiB.
- Decodificacion especulativa integrada mediante cabeza MTP DF11-LUT9 (sin perdida de precision).
- Ejecucion nativa sobre trits con kernels Metal personalizados, sin materializar pesos FP16.
- Soporte multimodal parcial: el paquete completo incluye `vision.et` (29,18 GB), aunque la model card no detalla las capacidades de vision.
- No se menciona soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Inferencia local de un modelo de 27B en MacBook con Apple Silicon de 18 GiB: permite ejecutar un modelo denso de gran tamano en hardware de consumo sin degradar la precision respecto a FP16, gracias a la cuantizacion ternaria y a la huella pico de 1,47 GB.
- Procesamiento de documentos largos: con 128k tokens de contexto verificados y 8,74 GB de estado KV+SSM, es adecuado para resumir o analizar contratos, informes o bases de codigo extensas en una sola pasada.
- Generacion de codigo en local: los corpus de auditoria incluyen Python, Java y R con resultados equivalentes a FP16, lo que lo hace apto para asistentes de programacion sin conexion.
- Analisis multilingue ingles-chino-ruso: util para traduccion, atencion al cliente o procesamiento de documentacion en esos tres idiomas.
- Investigacion en cuantizacion ternaria: sirve como referencia reproducible de FWHT-512 + LDLQ con auditorias ciegas documentadas, para estudiar el impacto de la cuantizacion extrema en la precision.
- Prototipado de decodificacion especulativa: la cabeza MTP DF11-LUT9 integrada permite experimentar con aceleracion de inferencia (hasta 4,85x de speedup frente a FP16 en el hardware de referencia).
- Despliegue en entornos con restricciones de memoria: la huella de 1,10-1,47 GB permite ejecutar el modelo junto a otras aplicaciones en un unico equipo sin swap.

## Benchmarks y rendimiento

Auditorias de precision frente a FP16 (criterio de aceptacion: 6250(F - S) <= F, es decir, <= 0,016% de perdida neta top-1 respecto al profesor FP16 F):

| Corpus de benchmark | Posiciones | FP16 correctas (F) | T-28-T2 (S) | F - S | Coincidencia argmax vs FP16 | Recall lista corta |
|---|---:|---:|---:|---:|---:|---:|
| budget-corpus (ru/en/python) | 11.400 | 6.177 | 6.178 / 6.179 | -1 / -2 | 99,325% | 99,965% |
| holdout-polyglot (8 dominios) | 18.240 | 11.320 | 11.321 | -1 | 99,572% | no disponible |
| student-final (auditoria historica) | 14.250 | 7.504 | 7.506 / 7.506 | -2 / -2 | 99,375% | 100,000% |
| ternary-blind-audit-v2 (ru/en/python) | 14.250 | 8.768 | 8.774 / 8.773 | -6 / -5 | 99,516% | 99,993% |
| ternary-blind-polyglot-v2 (java/re/sys/math/tools) | 14.250 | 9.720 | 9.720 / 9.719 | 0 / +1 | 99,530% | 99,937% |

Agregado sobre 42.750 posiciones: FP16 obtuvo 25.992 aciertos (60,80%) y T-28-T2 obtuvo 25.998 (60,81%, +6 tokens netos).

Rendimiento en Apple M3 Pro de 18 GiB (16 tokens, `--cache-limit-mb 64 --threads 8`):

| Variante | Pasadas forward | Tiempo total medio | Primer / siguiente token | Huella pico | Max RSS | Instrucciones CPU | Speedup vs FP16 |
|---|---:|---:|---:|---:|---:|---:|---:|
| fp16-kv-ssm (baseline FP16) | 16 | 273,87 s | 19,03 s / 16,99 s | 1,804 GB | 1,658 GB | 1.142,9B | 1,00x |
| step4-df11-mtp (DF11+MTP sin perdida) | 9 | 84,08 s | 9,34 s / 4,98 s | 1,483 GB | 0,915 GB | 297,3B | 3,26x |
| t28-kv (este modelo, KV estandar) | 16 | 92,38 s | 6,59 s / 5,72 s | 1,104 GB | 0,961 GB | 329,2B | 2,96x |
| t28-mtp (este modelo + MTP) | 9 | 56,50 s | 6,49 s / 3,32 s | 1,471 GB | 0,964 GB | 207,9B (-81,8%) | 4,85x |

Contexto de 128k verificado (131.072 tokens en M3 Pro de 18 GiB): 8,00 GiB KV + 154 MB SSM (8,74 GB de estado total), 6,113 s/token en decodificacion, 9,68 GB de huella pico, sin crecimiento de swap.

## Requisitos de hardware

- VRAM/memoria unificada: disenado para Apple Silicon con 18 GiB de memoria unificada (M1/M2/M3/M4 Pro). Huella pico de 1,47 GB en modo MTP y 1,10 GB en modo KV estandar para generacion corta; 9,68 GB de huella pico con contexto de 128k.
- GPU recomendadas: Apple M3 Pro de 18 GiB es el hardware de referencia. No se documentan requisitos para GPU NVIDIA o AMD; los kernels son Metal, no CUDA.
- Cabe en GPU de consumo: si, en Apple Silicon de 18 GiB o superior. No se indica compatibilidad con RTX 4090 u otras GPU de consumo NVIDIA.
- Opciones de despliegue: libreria `mlx` (>= 0.32) y `mlx-lm` (>= 0.32) sobre macOS arm64 con Python 3.12+, `numpy`, `tokenizers` y `zstd`. Se ejecuta mediante `generate.py` con modos `--mode mtp` o `--mode kv`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6,49 s al primer token y 3,32 s por token siguiente en modo MTP (16 tokens en 56,50 s); 6,59 s y 5,72 s respectivamente en modo KV. En contexto de 128k, 6,113 s/token en decodificacion. Speedup de 4,85x frente a FP16 en modo MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo | Precision vs FP16 |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-Ternary-T28-T2 | 27B | 128k | Ternaria k=5 (8,25 bpw) | Apache 2.0 | Apple Silicon 18 GiB | 60,81% vs 60,80% en 42.750 posiciones |
| Qwen3.8-27B (FP16) | 27B | 128k (segun base) | FP16 | Apache 2.0 | GPU con 54 GB+ | Referencia (60,80%) |
| Cuantizaciones 3-4 trits convencionales | 27B | 128k (segun base) | 3-4 trits | Apache 2.0 (segun base) | Variable | Degradacion en generacion de codigo segun la model card |

La model card no proporciona comparaciones numericas con otros modelos de la misma categoria mas alla del baseline FP16 y las cuantizaciones agresivas de 3-4 trits. No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) para este modelo ni para sus alternativas en la informacion disponible.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con macOS arm64 y la libreria MLX; no hay soporte para CUDA, ROCm ni CPU x86.
- Idiomas limitados a ingles, chino y ruso; el rendimiento en castellano no esta verificado.
- La cuantizacion ternaria, aunque auditada estadisticamente, puede introducir diferencias locales en tareas no cubiertas por los corpus de auditoria (ru/en/python, java/re/sys/math/tools).
- Las auditorias de precision son estadisticas (42.750 posiciones) y no garantizan equivalencia exacta con FP16 en todos los dominios.
- Riesgo de alucinacion inherente al modelo base Qwen3.8-27B; la cuantizacion no lo corrige.
- No se documentan sesgos especificos del modelo cuantizado; los sesgos del modelo base no se detallan en la informacion disponible.
- No se menciona soporte de tool calling, function calling ni modo thinking, lo que limita su uso en pipelines de agentes.
- El soporte multimodal (`vision.et`) se menciona en el paquete pero no se detalla su funcionalidad ni su calidad.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ToxeH/Qwen3.8-27B-Ternary-T28-T2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
