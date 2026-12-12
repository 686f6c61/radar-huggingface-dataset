# qwegnai/Qwen3.8-Flash-Next-QWP-Mixed

## Resumen

Qwen3.8-Flash-Next-QWP-Mixed es un pack de pesos cuantizados del modelo Qwen/Qwen3.8-Flash-Next, publicado por el usuario qwegnai. No se trata de un modelo entrenado desde cero, sino de una conversión del modelo base de Qwen a los contenedores propietarios QWP1 y QNGRAM v3 del motor de inferencia Qwegn, un runtime escrito en Swift y Metal 4 para Apple Silicon. El pack solo es cargable en Qwegn (versión 0.14.0 o superior, recomendada 0.52.1) y no es compatible con safetensors, GGUF ni MLX.

El modelo base es un MoE híbrido de 48 capas con 128,80 mil millones de parámetros en el backbone, 512 expertos (10 enrutados más 1 compartido activos), atención dispersa Query-Aware Sparse Attention en 12 capas, Gated-DeltaNet en 36 capas, Hyper-Connections de 4 ramas, embeddings por capa de 4-gramas (PLE) con 320.001.536 filas y una torre de visión. La cuantización mixta combina HQ8_G32 en el tronco denso, HQ4_G64 en los expertos MoE y BF16 en una fracción residual, resultando en 4,75 bits por parámetro.

La relevancia del pack radica en su objetivo de despliegue: reducir el almacenamiento total de 122,15 GiB a 98,42 GiB mediante la compresión de la tabla PLE a 2 bits con un codebook esférico e-means, de forma que la tabla completa quepa residente en la memoria unificada de un Mac de 128 GB. El contexto nativo es de 262.144 tokens, verificado hasta 1.048.576 tokens con QSA/LSA nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 48 capas (12 QSA + 36 GDN), 512 expertos (10 enrutados + 1 compartido), Hyper-Connections de 4 ramas, MTP-3, torre de visión |
| Parametros totales | 128,80 B en el backbone `.qwp` + 320.001.536 × 160 filas de PLE N-gram |
| Parametros activos | 10 expertos enrutados + 1 compartido por token (no se indica el total activo) |
| Longitud de contexto | 262.144 tokens nativo; verificado hasta 1.048.576 tokens |
| Tipos de cuantizacion | HQ8_G32 (3,36 %), HQ4_G64 (95,74 %), BF16 (0,90 %); 4,75 bits/parámetro; PLE en VQ2_G32 (2 bits, 90 bytes/fila) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores propietarios QWP1 y QNGRAM v3 (no safetensors, no GGUF, no MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura híbrida de 48 capas que alterna 12 capas de Query-Aware Sparse Attention (QSA) con 36 capas de Gated-DeltaNet (GDN), un mecanismo de estado recurrente con compuertas. La capa MoE contiene 512 expertos, de los cuales 10 enrutados más 1 compartido se activan por token. Incorpora Hyper-Connections de 4 ramas para el flujo residual, una cabeza MTP-3 para decodificación especulativa y una torre de visión. Los embeddings por capa de 4-gramas (PLE) añaden 320.001.536 filas de 160 dimensiones que se consultan por n-grama.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. El pack en sí no entrena nada: aplica cuantización Hadamard mixta (HQ8_G32 en el tronco denso, HQ4_G64 en los expertos enrutados) y comprime la tabla PLE con un codebook esférico e-means de 2 bits (VQ2_G32). Según el autor, la combinación HQ8+HQ4 logra una KLD 2,62 veces menor frente a BF16 que una cuantización uniforme HQ4_G32. El pack incluye `model.qlsa` para la atención dispersa nativa a 1M de tokens.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento de varios pasos, con etiquetas think y modo sin razonamiento (`--no-thinking`).
- Generación de código y matemáticas, con decodificación especulativa MTP-3 y DFlash 2.
- Visión: el modelo base incluye torre de visión (la opción `--no-load-vision` la descarga para ahorrar 28,48 GiB de RAM).
- Soporte de tool calling y function calling (evaluado con inspect_ai y promptfoo).
- Razonamiento agéntico multi-paso (evaluación agentic en llmprobe).
- Contexto largo: hasta 1M de tokens con QSA/LSA nativa.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de razonamiento en local sobre Apple Silicon: el pack cabe completo en la memoria unificada de un Mac de 128 GB, lo que permite ejecutar un MoE de 128,80 B sin conexión a la nube y con TTFT en caliente de 7 a 11 ms.
- Análisis de documentos extensos: con contexto verificado de hasta 1M de tokens y prefill de 1.887,6 tok/s a esa longitud, es adecuado para resumir o consultar corpus de cientos de miles de tokens en una sola pasada.
- Generación de código en estación de trabajo: el autor reporta 10/10 en Code-10 y 93,9 % en EvalPlus HumanEval base, lo que lo hace utilizable para autocompletado y revisión de código en un entorno local sin GPU dedicada.
- Evaluación de matemáticas y razonamiento científico: los resultados reportados de 10/10 en GPQA, SuperGPQA, AIME25 y COMPSEC lo sitúan como banco de pruebas para tareas de razonamiento exigente.
- Despliegue de agentes con tool calling: la conformidad de 291/291 en llmprobe y 8/8 en promptfoo respaldan su uso en pipelines agénticos que invocan herramientas externas.
- Servicio concurrente de baja escala: con 134,5 tok/s agregados en 4 streams concurrentes, puede atender varias sesiones simultáneas en un único Mac de gama alta.
- Procesamiento de imágenes con la torre de visión: para tareas de descripción o extracción de información de capturas y documentos escaneados, aunque el modo de streaming sin visión desactiva esta capacidad.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre Qwegn v0.20.5–v0.52.1 en un Apple M5 Max (128 GB, GPU de 40 núcleos, 585 GB/s), con `--kv-mode q4 --temperature 0`:

| Benchmark | Resultado |
|---|---|
| Prefill 4K / 8K (pico) | 2.947,3 / 3.034,8 tok/s |
| Prefill 32K / 65K / 256K / 1M | 2.724,7 / 2.385,1 / 1.839,7 / 1.887,6 tok/s |
| Decode serial estándar | 53,4–81,5 tok/s |
| Decode especulativo DFlash 2 (CLI razonamiento) | 111,91 tok/s |
| Decode especulativo predecible | 177,2 tok/s (7,68 tok/step) |
| Decode especulativo novel | 95,1–113,7 tok/s |
| 4 streams concurrentes | 134,5 tok/s agregados |
| Core reasoning (GPQA / SuperGPQA / AIME25 / COMPSEC) | 10/10 (100 %) |
| Core-92 (`--no-thinking`) | 75/92 (82 %) |
| Hard-50 (`--no-thinking`) | 44/50 (88 %) |
| EvalPlus HumanEval | 93,9 % base / 92,1 %+ (154/164) |
| EvalPlus MBPP | 91,5 % base / 77,8 %+ (346/378) |
| IFEval (n=30) | 87,8 % |
| GSM8K 5-shot (n=30) | 93,3 % |
| llmprobe `--full` conformidad | 291/291 (100 %) |
| llmprobe agentic | 76/88 (86,4 %) |
| GPQA Diamond (inspect_ai) | 0,800 ± 0,1333 (40/40) |

No se han publicado resultados de benchmarks del modelo base sin cuantizar en la información disponible, por lo que no es posible aislar la pérdida de calidad atribuible al pack.

## Requisitos de hardware

- VRAM/RAM unificada: 98,42 GiB de almacenamiento total (71,29 GiB de backbone + 27,13 GiB de tabla PLE). Con 128 GB de memoria unificada la tabla PLE queda 100 % residente en GPU Metal.
- Modo streaming: con `--stream-ngrams --no-load-vision` se ahorran 28,48 GiB de RAM, permitiendo ejecución desde NVMe en equipos con menos memoria.
- GPU recomendadas: Apple Silicon M3, M4 y M5 Pro/Max con soporte `.gpr96Pro`. La decodificación especulativa paralela Hyper-Connections sin spill requiere Qwegn v0.52.1. No hay soporte para GPU NVIDIA ni AMD.
- GPU de consumo: cabe en un Mac de 128 GB; no cabe en configuraciones de 64 GB sin streaming desde disco.
- Despliegue: exclusivamente mediante el motor Qwegn (Swift + Metal 4). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT en frío de 113–155 ms, en caliente de 7–11 ms (63×–99× con caché de prefijo). Decode de 53,4 a 177,2 tok/s según modo; prefill de hasta 3.034,8 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-QWP-Mixed | 128,80 B (MoE, 10+1 activos) | 262.144 nativo, 1M verificado | QWP1 + QNGRAM v3 | Apache 2.0 | Solo Qwegn en Apple Silicon |
| Qwen/Qwen3.8-Flash-Next (base) | 128,80 B (MoE) | 262.144 nativo | safetensors (presumible) | no disponible | Motores estándar (no confirmado) |
| Alternativas GGUF de tamaño similar | no disponible | no disponible | GGUF | no disponible | llama.cpp, Ollama |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento no está disponible.

## Limitaciones y advertencias

- Dependencia total del motor Qwegn: el pack no carga en safetensors, GGUF ni MLX, lo que limita su uso a Apple Silicon con el runtime del autor.
- Exclusividad de plataforma: no hay soporte para GPU NVIDIA, AMD ni entornos Linux/Windows con aceleradores dedicados.
- Sin datos de evaluación del modelo base: los benchmarks reportados son del pack cuantizado ejecutado en Qwegn; no se puede cuantificar la degradación frente al modelo original.
- Idiomas no declarados: la model card no especifica la cobertura lingüística, lo que impide garantizar calidad multilingüe.
- Riesgo de alucinación: no evaluado de forma específica en la información disponible; los benchmarks de razonamiento no miden factualidad.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base es de Qwen y conviene verificar las condiciones del upstream.
- Madurez del ecosistema: 34 descargas y 0 likes indican adopción muy baja; el proyecto Qwegn está en versiones 0.x y la API puede cambiar entre versiones.
- Las cifras de rendimiento proceden del autor y no han sido replicadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Qwen3.8-Flash-Next-QWP-Mixed
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio del motor Qwegn: https://github.com/qwegnai/qwegn
