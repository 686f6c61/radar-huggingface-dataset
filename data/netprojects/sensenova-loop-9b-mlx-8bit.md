# netprojects/SenseNova-Loop-9B-MLX-8bit

## Resumen

SenseNova-Loop-9B-MLX-8bit es la conversión a 8 bits en formato MLX del modelo SenseNova-Loop-9B, desarrollado originalmente por SenseTime/SenseNova y publicado el 17 de noviembre de 2026. Esta versión concreta la mantiene NetProjects (Internet Projects Ltd), un tercero no afiliado a SenseTime, y está pensada exclusivamente para ejecución en Apple Silicon mediante la librería mlx-lm. El modelo base parte de la arquitectura Qwen3.5 e incorpora dos modificaciones estructurales: una ejecución en bucle de capas (looped transformer) y un mecanismo de dos flujos residuales denominado mHC.

El modelo resuelve tareas de generación de texto, razonamiento agéntico, codificación y análisis de datos, con entrada multimodal de texto e imagen. Con 8.956.947.840 parámetros totales (aproximadamente 9B) y una ventana de contexto configurada con escalado YaRN de 512K tokens, está orientado a cargas de trabajo que requieren contexto largo y razonamiento multi-paso. La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de casi 9B con contexto muy extenso en hardware de consumo Apple, algo poco habitual en esta categoría.

La conversión 8-bit (afín, group size 64) ocupa 9,5 GB de pesos y el repositorio completo 10,9 GB. Según las mediciones del autor, mantiene un 98,6% de coincidencia en el token superior respecto al código PyTorch original en bf16, con una KL de 0,0015 en el último token, lo que la convierte en la cuantización más fiel de las publicadas por NetProjects.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 con ejecución en bucle de capas (looped transformer) y dos flujos residuales mHC; atención completa combinada con Gated DeltaNet |
| Parametros totales | 8.956.947.840 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 512K tokens con escalado YaRN (factor 2 sobre 262.144 posiciones) |
| Tipos de cuantizacion | 8-bit afín, group size 64 (existen builds 4-bit, 6-bit y bf16 del mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con tensores de router y normas en float32 separados |

## Arquitectura y entrenamiento

SenseNova-Loop se construye sobre Qwen3.5 con dos añadidos que este port reproduce de forma fiel. El primero es la ejecución en bucle: las capas 0–3 se ejecutan una vez, las capas 4–27 se ejecutan dos veces compartiendo pesos y las capas 28–31 una vez, lo que resulta en 56 pasadas de capa por token. Cada pasada dispone de su propia ranura de caché (KV cache para atención completa, estado convolucional y recurrente para Gated DeltaNet). El segundo es el mecanismo mHC de dos flujos en las capas 4–27: el estado oculto se divide en dos flujos residuales enrutados por pequeños routers en float32 (compuertas pre/post y una matriz de mezcla 2x2 de Sinkhorn con 20 iteraciones); los 96 tensores de router permanecen en float32 y nunca se cuantizan. Las 81 normas RMSNorm también se distribuyen en float32.

El contexto largo se gestiona mediante escalado YaRN con factor 2 sobre 262.144 posiciones, configurado según el modelo original. El modelo incorpora además una cabeza MTP (multi-token prediction) que, según el autor del port, acelera la decodificación aproximadamente 1,7 veces. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El código del modelo se incluye en el repositorio como `sensenova_loop.py` y se carga mediante `trust_remote_code=True`.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, con modo de pensamiento activable mediante `enable_thinking=True` (etiquetas think).
- Entrada multimodal de texto e imagen: el modelo acepta imágenes junto con el prompt, gestionadas por el runtime `sensenova-loop-mlx`.
- Razonamiento agéntico y ejecución de tareas de automatización, evaluado en benchmarks como AutomationBench, Terminal-Bench y GAIA.
- Codificación y tareas de repositorio (NL2Repo), además de análisis de datos y consultas SQL (BIRD, AIDABench).
- Decodificación especulativa mediante cabeza MTP, con salida greedy equivalente a la decodificación plana salvo empates dentro de 0,25 logits.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con 512K tokens de contexto, el modelo puede procesar informes completos, expedientes o bases de código de gran tamaño en una sola pasada sin fragmentación, lo que resulta adecuado para tareas de resumen y extracción sobre corpus largos.
- Automatización de tareas agénticas en terminal: los resultados en Terminal-Bench 2.1 (59,55) lo sitúan como candidato para agentes que ejecutan comandos, interpretan salidas y corrigen errores en entornos de línea de comandos.
- Asistencia en desarrollo de software: puede generar y revisar código, y su rendimiento en NL2Repo (41,36) lo hace útil para convertir especificaciones en estructuras de repositorio y parches.
- Análisis de datos y consultas SQL: con 72,34 en BIRD, es adecuado para generar consultas sobre esquemas de bases de datos complejas y responder preguntas analíticas sobre tablas.
- Procesamiento de documentos con imágenes: la entrada multimodal permite extraer información de capturas, diagramas o formularios escaneados junto con texto, útil en digitalización de archivos y verificación documental.
- Asistente local en Mac para privacidad de datos: al ejecutarse íntegramente en Apple Silicon con mlx-lm, permite desplegar un asistente sobre datos sensibles sin salida a la nube, con la fidelidad de la cuantización 8-bit (98,6% de coincidencia en token superior).
- Búsqueda de información en prompts largos: el autor verificó que el build 6-bit localizaba un código oculto en un prompt de 64K tokens; el build 8-bit, más fiel, es adecuado para tareas de recuperación en contexto extenso.

## Benchmarks y rendimiento

Los siguientes datos son los reportados por SenseNova para el modelo original en BF16, copiados de la model card original. No corresponden a esta cuantización MLX 8-bit.

| Benchmark | SenseNova-Loop-9B | SenseNova-Loop-9B-Preview | Qwen3.8-27B |
|---|---|---|---|
| AutomationBench | 36,67 | 14,33 | 36,67 |
| Terminal-Bench 2.1 | 59,55 | 40,45 | no disponible |
| GAIA | 69,90 | 37,86 | no disponible |
| AIDABench | 65,31 | no disponible | 65,01 |
| NL2Repo | 41,36 | no disponible | 44,60 |
| BIRD | 72,34 | 71,38 | no disponible |

Además, el autor del port reporta métricas de fidelidad de la cuantización frente al código PyTorch original en bf16, medidas en un MacBook Pro M5 Max de 128 GB:

| Build | Tamano | Mismo token superior | KL en ultimo token | Texto greedy identico (16 prompts) | Imagen: mismo token superior |
|---|---|---|---|---|---|
| 6-bit | 7,3 GB | 96,7% | 0,0056 | 4 / 16 | 98,0% |
| 8-bit (esta ficha) | 9,5 GB | 98,6% | 0,0015 | 11 / 16 | 96,7% |
| 4-bit | 5,1 GB | 84,4% | 0,1038 | 2 / 16 | 95,4% |
| bf16 | 17,9 GB | 99,1% | 0,0005 | 12 / 16 | referencia |

## Requisitos de hardware

- VRAM/unified memory estimada: 9,5 GB de pesos para el build 8-bit; el autor recomienda un Mac con 24 GB de memoria unificada para esta variante, dejando margen para macOS y prompts largos.
- GPU recomendadas: Apple Silicon exclusivamente (el formato MLX no se ejecuta en GPU NVIDIA). El autor midió en un MacBook Pro M5 Max de 128 GB.
- Cabe en GPU de consumo: sí, en Mac con 24 GB o más. Para 16 GB existen los builds 6-bit (8,7 GB) y 4-bit (6,4 GB) del mismo autor.
- Opciones de despliegue: mlx-lm 0.32 o superior (`mlx_lm.load`, `mlx_lm.server`), y el runtime `sensenova-loop-mlx` v0.3.0 para entrada de imagen y decodificación MTP. Requiere Python 3.11 o superior y `trust_remote_code=True`.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; el autor indica que la cabeza MTP acelera la decodificación aproximadamente 1,7 veces.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-MLX-8bit (esta ficha) | 8,96B | 512K (YaRN) | Apache 2.0 | MLX safetensors, Apple Silicon | Cuantización 8-bit; 98,6% de coincidencia con bf16 |
| SenseNova-Loop-9B (original) | 8,96B | 512K (YaRN) | Apache 2.0 | PyTorch bf16 | Referencia de fidelidad; requiere Transformers 5.18 |
| SenseNova-Loop-9B-Preview | no disponible | no disponible | no disponible | no disponible | Superado por la versión final en los siete benchmarks comparados |
| Qwen3.8-27B | 27B (aproximado) | no disponible | no disponible | no disponible | Usado como baseline por SenseNova; supera al modelo en NL2Repo (44,60 frente a 41,36) y empata en AutomationBench (36,67) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al derivar de Qwen3.5, cabe esperar los sesgos del corpus de entrenamiento original, no documentados aquí.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en contexto largo.
- Limitación de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no es portable a CUDA ni a CPU x86 sin reconversión.
- Fidelidad de cuantización: el 8-bit no es idéntico al bf16; el texto greedy coincide en 11 de 16 prompts y el token superior en el 98,6% de las posiciones. Para aplicaciones que exijan máxima fidelidad, considerar el build bf16.
- Idiomas: no se documenta la lista de idiomas soportados, por lo que el rendimiento multilingüe es incierto.
- Requisito de código remoto: la carga exige `trust_remote_code=True` y ejecuta `sensenova_loop.py` incluido en el repositorio; conviene auditar dicho código antes de desplegarlo en producción.
- Licencia: Apache 2.0 permite uso comercial, pero el autor del port no está afiliado a SenseTime/SenseNova y no ofrece garantías sobre el comportamiento del modelo.
- Contexto: los 512K tokens se logran con escalado YaRN; el rendimiento efectivo en ventanas muy largas no está verificado más allá de la prueba de recuperación en 64K tokens mencionada por el autor.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-8bit
- Modelo base original: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Build 6-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-6bit
- Build 4-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-LayerFit-MLX-4bit
- Build bf16: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-bf16
- Runtime MLX con visión y MTP: https://github.com/internet-projects/sensenova-loop-mlx/releases/tag/v0.3.0
- Perfil del autor en Hugging Face: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
