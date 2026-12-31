# netprojects/SenseNova-Loop-9B-MLX-6bit

## Resumen

SenseNova-Loop-9B-MLX-6bit es una conversión cuantizada a 6 bits en formato MLX del modelo sensenova/SenseNova-Loop-9B, publicada por NetProjects (Internet Projects Ltd) para su ejecución en Apple Silicon. El modelo original lo desarrolla SenseTime/SenseNova y se basa en Qwen3.5 con dos modificaciones estructurales: ejecución en bucle de capas (layers 4–27 se ejecutan dos veces con pesos compartidos, totalizando 56 pasadas de capa por token) y doble flujo residual mHC con enrutadores en float32. La conversión emplea cuantización afín de 6 bits con group size 64 y ocupa 7,3 GB de pesos.

El modelo resuelve el problema de ejecutar un transformer de 9B parámetros con contexto muy largo (512K tokens mediante escalado YaRN) en equipos Apple Silicon con memoria limitada, manteniendo una calidad cercana a 8 bits a tres cuartas partes del tamaño. Incluye soporte de entrada de texto e imagen y una cabeza MTP (multi-token prediction) que acelera la decodificación aproximadamente 1,7×. Es relevante porque demuestra que la arquitectura de bucle con pesos compartidos de SenseNova puede portarse de forma fiel a MLX, con una coincidencia del 96,7% en el token top respecto al código PyTorch bf16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer basado en Qwen3.5 (atención completa + Gated DeltaNet), doble flujo mHC en capas 4–27, pesos compartidos en bucle |
| Parametros totales | no disponible (el conteo del repo está sin verificar; el modelo base es de 9B) |
| Parametros activos | no disponible (no es MoE, sino bucle con pesos compartidos) |
| Longitud de contexto | 512K tokens según ajuste YaRN de SenseNova (rope scaling factor 2 sobre 262.144 posiciones) |
| Tipos de cuantizacion | MLX 6-bit afín, group size 64 (existen builds 4-bit LayerFit, 8-bit y bf16) |
| Idiomas soportados | no disponibles (el repo no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); repo de 8,7 GB, 7,3 GB de pesos |

## Arquitectura y entrenamiento

El modelo es una adaptación looped de Qwen3.5 de 9B parámetros con 32 capas nominales organizadas en tres tramos: capas 0–3 ejecutadas una vez, capas 4–27 ejecutadas dos veces con pesos compartidos, y capas 28–31 ejecutadas una vez, sumando 56 pasadas de capa por token. Cada pasada tiene su propia ranura de caché (KV cache para atención completa, estado convolucional y recurrente para Gated DeltaNet). Las capas 4–27 incorporan el mecanismo mHC de doble flujo: el estado oculto se divide en dos flujos residuales enrutados por pequeños routers en float32 (compuertas pre/post y una matriz de mezcla Sinkhorn 2×2 con 20 iteraciones). Los 96 tensores de router y las 81 ponderaciones RMSNorm permanecen en float32 y no se cuantizan.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en la información proporcionada. La innovación destacable es el escalado en bucle: SenseNova reporta en su estudio de loop-scaling que tres o cuatro bucles puntúan aún más alto en algunas tareas, y la cabeza MTP proporciona decodificación especulativa con aproximadamente 1,7× de aceleración.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento activable mediante etiquetas think (`enable_thinking`).
- Entrada de imagen y texto (multimodal), con concordancia verificada en float32 respecto al código de SenseNova.
- Generación de código y tareas de agente: evaluación en Terminal-Bench, AutomationBench, NL2Repo y data-analysis.
- Razonamiento agéntico multi-paso y automatización de tareas (GAIA, AIDABench, τ³-Banking en la comparativa de SenseNova).
- Análisis de datos y consultas a bases de datos (BIRD).
- Contexto largo de hasta 512K tokens con recuperación de información (verificado con un código oculto en un prompt de 64K).
- Decodificación especulativa mediante cabeza MTP (multi-token prediction) para acelerar la generación.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Asistentes conversacionales locales en Mac: ejecución de un modelo 9B multilingüe con contexto de 512K en MacBook con 16 GB de RAM usando mlx-lm, sin conexión a servicios en la nube, gracias a los 7,3 GB de pesos en 6 bits.
- Automatización de tareas de terminal y agentes de código: el modelo obtiene 59,55 en Terminal-Bench 2.1, por lo que puede integrarse en flujos que ejecutan comandos y manejan repositorios con supervisión humana.
- Consulta y análisis de bases de datos en lenguaje natural: los 72,34 en BIRD lo hacen adecuado para pipelines internos de generación de SQL a partir de preguntas, con el beneficio de no enviar esquemas sensibles fuera del equipo.
- Análisis de documentos extensos e imágenes: la combinación de ventana de 512K y entrada de imagen permite extraer información de informes, capturas y PDFs largos en un único prompt (verificado con la recuperación de un pass code en 64K tokens).
- Generación de repositorios y código a partir de especificaciones: el resultado de 41,36 en NL2Repo indica utilidad para prototipado automático de proyectos, aunque por debajo de Qwen3.8-27B.
- Investigación sobre arquitecturas looped: al conservarse el código `sensenova_loop.py` y las capas exactas, el repo sirve para estudiar el efecto del número de bucles y la cuantización en Apple Silicon, con control de calidad frente a PyTorch bf16.
- Despliegue de servidor local compatible con API OpenAI: `mlx_lm.server` expone el modelo como endpoint de chat para aplicaciones de escritorio en macOS.

## Benchmarks y rendimiento

Datos reportados por SenseNova para el modelo BF16 original (no para esta conversión de 6 bits):

| Benchmark | SenseNova-Loop-9B | SenseNova-Loop-9B-Preview | Qwen3.8-27B |
|---|---|---|---|
| AutomationBench | 36,67 | 14,33 | 36,67 |
| Terminal-Bench 2.1 | 59,55 | 40,45 | no disponible |
| GAIA | 69,90 | 37,86 | no disponible |
| AIDABench | 65,31 | no disponible | 65,01 |
| NL2Repo | 41,36 | no disponible | 44,60 |
| BIRD | 72,34 | 71,38 | no disponible |

Fidelidad de la conversión MLX 6-bit frente al código PyTorch bf16 de SenseNova (16 prompts, todas las posiciones):

| Build | Tamano | Mismo token top | KL en ultimo token | Texto greedy identico | Prompt de imagen: mismo token top |
|---|---|---|---|---|---|
| 6-bit (esta build) | 7,3 GB | 96,7% | 0,0056 | 4 / 16 | 98,0% |
| 8-bit | 9,5 GB | 98,6% | 0,0015 | 11 / 16 | 96,7% |
| 4-bit | 5,1 GB | 84,4% | 0,1038 | 2 / 16 | 95,4% |
| bf16 | 17,9 GB | 99,1% | 0,0005 | 12 / 16 | referencia |

Comprobaciones adicionales del port: las cuatro builds responden correctamente con thinking on/off y con imágenes; la build de 6 bits encuentra un pass code oculto en un prompt de 64K tokens; con la cabeza MTP la salida greedy coincide con decodificación normal salvo cuando los dos mejores tokens empatan a menos de 0,25 logits. No hay resultados de throughput o latencia exactos en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: 7,3 GB de pesos en 6 bits; el repositorio completo ocupa 8,7 GB. El autor recomienda que la descarga sea como máximo el 60% de la memoria disponible.
- Mac con 16 GB de RAM: esta build 6-bit está indicada como recomendada; existe además una versión 4-bit LayerFit (6,4 GB) para equipos más justos.
- Mac con 24 GB: build 8-bit (10,9 GB) para mayor fidelidad.
- Mac con 48 GB o más: build bf16 (19,3 GB).
- GPU: orientado exclusivamente a Apple Silicon vía MLX; no hay información de ejecución en GPU NVIDIA, A100, H100 ni RTX 4090 con esta conversión.
- Despliegue: `mlx-lm>=0.32` con `trust_remote_code=True` y Python 3.11 o superior; servidor vía `mlx_lm.server`. La entrada de imagen y la decodificación MTP requieren el runtime `sensenova-loop-mlx v0.3.0`.
- Rendimiento: el autor reporta aproximadamente 1,7× de aceleración en decodificación con la cabeza MTP; no se dan cifras absolutas de latencia ni throughput. Medición de fidelidad realizada en MacBook Pro M5 Max de 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-MLX-6bit | 9B (no verificado) | 512K (YaRN) | Fidelidad 96,7% top-1 vs bf16; BIRD 72,34 (bf16) | Apache 2.0 | HF (MLX, Apple Silicon) |
| SenseNova-Loop-9B (bf16) | 9B | 512K | Referencia de los benchmarks anteriores | Apache 2.0 | HF (PyTorch) |
| SenseNova-Loop-9B-Preview | 9B | no disponible | AutomationBench 14,33; GAIA 37,86; BIRD 71,38 | no disponible | HF |
| Qwen3.8-27B | 27B | no disponible | AutomationBench 36,67; AIDABench 65,01; NL2Repo 44,60 | no disponible | HF |
| Otras builds MLX del mismo modelo | 9B | 512K | 4-bit: 84,4% top-1; 8-bit: 98,6%; bf16: 99,1% | Apache 2.0 | HF (netprojects) |

## Limitaciones y advertencias

- Esta build es una cuantización de 6 bits: aunque la coincidencia de token top es del 96,7%, la salida greedy solo coincide íntegramente con bf16 en 4 de 16 prompts, por lo que no debe usarse cuando se requiera reproducibilidad exacta.
- Los 96 tensores de router y las 81 RMSNorm permanecen en float32; no son cuantizables y forman parte del diseño del port.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a modelos de generación de 9B; no hay evaluación de calibración en el repo.
- Idiomas soportados: el repo no declara lista de idiomas; no se garantiza el rendimiento multilingüe más allá del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial; no obstante, el modelo base procede de SenseTime/SenseNova y NetProjects no está afiliada a SenseTime, por lo que conviene verificar las condiciones del repositorio original antes de producción.
- Limitaciones de plataforma: solo Apple Silicon mediante MLX; no hay builds GGUF, vLLM ni TGI publicadas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python del repo (`sensenova_loop.py`); incluye dependencias de Python 3.11 o superior y mlx-lm 0.32 o superior.
- La entrada de imagen y la decodificación MTP no funcionan con `mlx_lm.load` estándar: necesitan el runtime `sensenova-loop-mlx v0.3.0` de un repositorio externo.
- El conteo de parámetros del repo está sin verificar y no debe usarse para inferir tamaño de pesos o VRAM.
- En la comprobación con MTP la salida greedy puede diferir de la decodificación normal cuando los dos mejores tokens empatan a menos de 0,25 logits.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-6bit
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Build 4-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-4bit
- Build 8-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-8bit
- Build bf16: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-bf16
- Runtime sensenova-loop-mlx v0.3.0: https://github.com/internet-projects/sensenova-loop-mlx/releases/tag/v0.3.0
- Editor NetProjects: https://netprojects.com
