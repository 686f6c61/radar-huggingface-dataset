# Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Abliterated-Facet

## Resumen

Selenite-Qwen4-35B-A3B-Abliterated-Facet es una variante cuantizada y "abliterated" (sin mecanismos de rechazo) del modelo multimodal Qwen4-35B-A3B, publicada por Tsotchke-Corporation. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con capacidades de vision y texto, derivado del modelo base Selenite-Qwen4-35B-A3B-Abliterated-Clear, que a su vez parte de Qwen/Qwen4-35B-A3B. La variante Facet aplica un esquema de compresion propietario denominado GeoRefine BW16-Pack6, combinado con FWHT-64, GSR-64 y una tabla PLE (N-gram) de 8 bits mantenida fuera de la GPU mediante mmap del sistema operativo.

El objetivo principal es reducir el consumo de VRAM de forma drastica: segun el autor, el modelo pasa de 104,34 GiB en BF16 completo a 32,09 GiB medidos en vivo, lo que permite ejecutarlo en una unica GPU de 48 GB o en un Mac de 64 GB. El modelo conserva las 40 capas del transformer, los 31 tensores MTP (multi-token prediction) y las capacidades multimodales del original. La licencia es Apache 2.0.

La relevancia actual radica en que ofrece un modelo MoE multimodal de gran tamano con contexto extenso (hasta 1M de tokens segun las tablas del autor) en hardware de consumo profesional, manteniendo un rendimiento cercano al BF16 original en benchmarks de razonamiento, codigo y matematicas, con una tasa de rechazo declarada del 0%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision y MTP |
| Parametros totales | 11.314.599.747 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | No disponible (el nombre sugiere ~3B activos) |
| Longitud de contexto | Hasta 1.048.576 tokens (segun tablas del autor); 64K y 262K tambien soportados |
| Tipos de cuantizacion | BW16-Pack6 (GeoRefine), FWHT-64, GSR-64, PLE 8-bit off-GPU via mmap |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), compatible con vLLM, SGLang, MLX |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo Mixture of Experts (MoE) con 40 capas y capacidades multimodales (image-text-to-text). Incluye 31 tensores de multi-token prediction (MTP) preservados del modelo original. La variante Facet aplica una compresion propietaria denominada GeoRefine BW16-Pack6, que combina transformadas FWHT-64 y GSR-64 con escapes CSR sin perdida, y mantiene la tabla PLE (N-gram) de 20,80 GB en 8 bits fuera de la GPU mediante mmap del sistema operativo, ocupando 0,0 GiB de VRAM.

El modelo deriva de Selenite-Qwen4-35B-A3B-Abliterated-Clear (Heretic Trial 47), que a su vez parte de Qwen/Qwen4-35B-A3B (commit c06f0c19d9411aba77f8d5948f69ae825c7161cb). La "abliteracion" elimina los mecanismos de rechazo, con una tasa declarada de 0/100 en Heretic y 0/20 en Facet. El autor reporta una divergencia KL de 0,017623 nats entre el BF16 abliterated y Facet, una perplejidad de 13,0103 frente a 13,2667 del BF16, y una similitud coseno minima de 0,991056 en las 40 capas. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO.

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas.
- Capacidades multimodales de vision (pipeline image-text-to-text).
- Soporte de tool calling y function calling (etiquetas agentic y conversational).
- Razonamiento multi-paso y uso en agentes.
- Capacidades multilingues (ingles, chino y otros).
- Modo de prediccion multi-token (MTP) para decodificacion especulativa.
- Sin mecanismos de rechazo (abliterated/uncensored).
- Compatible con vLLM, SGLang y MLX (Apple Silicon).

## Casos de uso

- Generacion de codigo en produccion: con 92,5% de pass@1 en HumanEval y soporte de tool calling, el modelo puede integrarse en pipelines de CI/CD para autocompletado, revision de codigo y generacion de tests.
- Atencion al cliente automatizada: la ventana de contexto de hasta 1M de tokens permite gestionar conversaciones multi-turno extensas con historial completo y documentacion adjunta.
- Analisis de documentos con vision: al ser multimodal image-text-to-text, puede procesar capturas, diagramas y documentos escaneados junto con texto.
- Asistentes de razonamiento matematico: con 67,19% en GSM8K y modo de razonamiento, es adecuado para tutoria y resolucion de problemas paso a paso.
- Agentes autonomos multi-paso: el soporte de tool calling y MTP facilita la orquestacion de tareas con llamadas a herramientas y decodificacion especulativa.
- Despliegue en hardware limitado: al caber en una GPU de 48 GB o un Mac de 64 GB, permite servir el modelo en entornos sin infraestructura de 80-96 GB.
- Aplicaciones sin restricciones de contenido: la abliteracion lo hace adecuado para casos donde se requiere ausencia de rechazos, con las advertencias legales correspondientes.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Benchmark | Qwen4-35B-A3B (BF16) | Abliterated BF16 | Facet (recarga desde disco) | Delta vs Ablit BF16 |
|---|---:|---:|---:|---:|
| ARC-Challenge (N=200) | 95,50% | 94,00% | 94,00% | 0,00% |
| MMLU (N=200 estratificado) | 77,00% | 79,50% | 77,00% | -2,50% |
| GSM8K (N=64, greedy 256-tok) | 54,69% | 68,75% | 67,19% | -1,56% |
| HumanEval (N=40, ejecucion real) | 85,00% | 92,50% | 92,50% | 0,00% |
| Tasa de rechazo | — | 0/100 | 0/20 | 0,00% |

Metricas de certificacion reportadas: KL de 0,017623 nats (p95 = 0,0684), perplejidad 13,0103 frente a 13,2667, similitud coseno minima de 0,991056 en 40 capas y acuerdo top-1 del 94,23%.

## Requisitos de hardware

- VRAM estimada: 32,09 GiB (34,46 GB) de pesos medidos en vivo; con contexto de 64K, 34,80 GB; con 262K, 35,81 GB; con 1M, 39,83 GB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (medicion del autor), GPU unica de 48 GB, o Mac de 64 GB (Apple Silicon via MLX).
- Cabe en GPU de consumo profesional de 48 GB; no se indica compatibilidad con RTX 4090 (24 GB) para pesos completos.
- Opciones de despliegue: vLLM, SGLang, MLX (Apple Silicon), transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Selenite-Qwen4-35B-A3B-Abliterated-Facet | 11,3B (metadatos) / 35B-A3B (nombre) | Hasta 1M | 77,00% | 92,50% | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B-A3B | No disponible | 77,00% | 85,00% | No disponible | Hugging Face |
| Selenite-Qwen4-35B-A3B-Abliterated-Clear | 35B-A3B | No disponible | 79,50% | 92,50% | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo, lo que puede producir contenido inapropiado o peligroso; el uso en produccion requiere filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de calibracion.
- El modelo esta optimizado para ingles y chino; el rendimiento en otros idiomas no esta documentado.
- Los benchmarks declarados tienen tamanos de muestra reducidos (N=200, N=64, N=40) y no estan verificados de forma independiente.
- La cuantizacion BW16-Pack6 es propietaria; la compatibilidad con herramientas estandar puede ser limitada fuera de vLLM, SGLang y MLX.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado sin rechazos puede tener implicaciones legales que el usuario debe evaluar.
- El modelo base Qwen4-35B-A3B no tiene ficha publica verificable en la informacion proporcionada; la relacion de parametros (11,3B en metadatos frente a 35B-A3B en el nombre) no esta aclarada.

## Enlaces

- Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Abliterated-Facet
- Modelo base: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Abliterated-Clear
- Repositorio de benchmarks: gpu_vram_and_kernel_bench.json, bench_orig_bf16.json, bench_ablit_bf16.json, bench_ablit_facet_fixed.json (en el repositorio del modelo)
