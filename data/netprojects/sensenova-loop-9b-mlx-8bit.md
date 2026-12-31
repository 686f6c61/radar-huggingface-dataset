# netprojects/SenseNova-Loop-9B-MLX-8bit

## Resumen

SenseNova-Loop-9B-MLX-8bit es la conversion a 8 bits (cuantizacion afín, group size 64) del modelo SenseNova-Loop-9B de SenseTime/SenseNova, realizada por NetProjects (Internet Projects Ltd) para Apple Silicon mediante la libreria MLX. El modelo original es un transformer basado en Qwen3.5 de aproximadamente 9B parametros que introduce dos innovaciones: ejecucion en bucle (las capas 4-27 se ejecutan dos veces con pesos compartidos, totalizando 56 pasadas de capa por token) y un mecanismo mHC de doble flujo residual con routers en float32.

Esta build ocupa 9.5 GB de pesos (10.9 GB de repositorio) y esta pensada para equipos Mac con 24 GB de memoria unificada o superior. Conserva las capacidades del modelo original: entrada de texto e imagen, contexto extendido de 512K tokens mediante escalado YaRN y una cabeza MTP (multi-token prediction) que acelera la decodificacion aproximadamente 1,7x. Es relevante porque ofrece una alternativa cuantizada fiel al modelo original para inferencia local en Apple Silicon, con una concordancia del 98,6% en el token top respecto al codigo PyTorch en bf16 de SenseNova.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con ejecucion en bucle (looped) basado en Qwen3.5; capas 0-3 una vez, capas 4-27 dos veces con pesos compartidos, capas 28-31 una vez; mHC de doble flujo residual en capas 4-27; Gated DeltaNet y atencion completa |
| Parametros totales | 9B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512K tokens (escalado YaRN, factor 2 sobre 262.144 posiciones) |
| Tipos de cuantizacion | 8-bit afín, group size 64 (existen builds 4-bit, 6-bit y bf16 del mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 9.5 GB de pesos; routers y 81 pesos RMSNorm en float32 sin cuantizar |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5 con dos modificaciones principales. La primera es la ejecucion en bucle: las capas 4-27 se recorren dos veces compartiendo pesos, de modo que cada token atraviesa 56 pasadas de capa en total. Cada pasada dispone de su propia ranura de cache (cache KV para atencion completa, estado conv y recurrente para Gated DeltaNet). La segunda es el mecanismo mHC de doble flujo en capas 4-27: el estado oculto se divide en dos flujos residuales enrutados por routers float32 (puertas pre/post y una matriz de mezcla Sinkhorn 2x2 con 20 iteraciones). Los 96 tensores de routers permanecen en float32 y nunca se cuantizan, al igual que los 81 pesos RMSNorm.

La conversion MLX 8-bit mantiene el codigo del modelo en `sensenova_loop.py`, cargado mediante `trust_remote_code=True`. Segun el autor de la conversion, la concordancia con el codigo PyTorch original (Transformers 5.18, bf16) es del 98,6% en el token top por posicion y KL de 0,0015 en el ultimo token, con texto greedy identico en 11 de 16 prompts. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o si se aplico RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento opcional (etiquetas think, activable mediante `enable_thinking=True`).
- Entrada multimodal de imagen y texto (requiere el runtime `sensenova-loop-mlx v0.3.0`).
- Contexto largo de hasta 512K tokens mediante escalado YaRN, con deteccion de informacion enterrada en prompts extensos (el build 6-bit del mismo autor encontro un codigo oculto en un prompt de 64K tokens).
- Decodificacion acelerada con cabeza MTP (aproximadamente 1,7x mas rapida).
- Evaluado en tareas agénticas, de programacion y de analisis de datos (AutomationBench, Terminal-Bench 2.1, GAIA, AIDABench, NL2Repo, BIRD).
- Soporte de tool calling y agentes: no disponible de forma explicita en la informacion, aunque los benchmarks agénticos sugieren capacidad para tareas multi-paso.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente local en Mac con razonamiento: el modelo puede ejecutarse en un MacBook con 24 GB o mas usando mlx-lm, con modo thinking activable para tareas que requieren cadenas de razonamiento y desactivable para respuestas rapidas.
- Analisis de documentos extensos: gracias a los 512K tokens de contexto y al escalado YaRN, puede procesar informes, contratos o bases de codigo completas en una sola pasada sin fragmentacion.
- Automatizacion agéntica de tareas: los resultados en AutomationBench (36,67) y GAIA (69,90) lo hacen adecuado para flujos de agentes que requieren planificacion multi-paso y uso de herramientas en entornos controlados.
- Generacion y revision de codigo en local: el rendimiento en Terminal-Bench 2.1 (59,55) y NL2Repo (41,36) permite su uso en tareas de programacion y generacion de repositorios, integrable en scripts de desarrollo en Apple Silicon.
- Analisis de datos y consultas SQL: el resultado en BIRD (72,34) lo posiciona para tareas de text-to-SQL y analisis de bases de datos, util en pipelines de business intelligence locales.
- Procesamiento de imagenes con preguntas en lenguaje natural: la entrada multimodal permite describir capturas, extraer informacion de documentos escaneados o responder preguntas sobre imagenes, usando el runtime `sensenova-loop-mlx`.
- Despliegue como servidor local: `mlx_lm.server` expone el modelo como API compatible, util para prototipado de aplicaciones en red local sin depender de la nube.

## Benchmarks y rendimiento

Los siguientes resultados son los reportados por SenseNova para el modelo original en BF16, copiados de la model card original:

| Benchmark | SenseNova-Loop-9B | SenseNova-Loop-9B-Preview | Qwen3.8-27B |
|---|---|---|---|
| AutomationBench | 36,67 | 14,33 | 36,67 |
| Terminal-Bench 2.1 | 59,55 | 40,45 | no disponible |
| GAIA | 69,90 | 37,86 | no disponible |
| AIDABench | 65,31 | no disponible | 65,01 |
| NL2Repo | 41,36 | no disponible | 44,60 |
| BIRD | 72,34 | 71,38 | no disponible |

SenseNova indica que el modelo supera al Preview en los siete benchmarks de su grafico comparativo, que tambien incluye τ³-Banking y otras lineas base. En su estudio de escalado de bucles, tres o cuatro bucles obtuvieron puntuaciones superiores en algunas tareas. No se han publicado resultados de benchmarks especificos para esta build MLX 8-bit.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9,5 GB de pesos; el autor recomienda 24 GB de memoria unificada para esta build 8-bit, dejando margen para macOS y prompts largos (la descarga es como maximo el 60% de la memoria).
- GPU recomendadas: Apple Silicon con 24 GB o mas (MacBook Pro M5 Max, 128 GB, usado en las pruebas del autor). No aplica a GPU NVIDIA/AMD porque MLX es exclusivo de Apple Silicon.
- Cabe en consumer GPU: si, en equipos Mac con 24 GB (build 8-bit), 16 GB (builds 6-bit de 8,7 GB o 4-bit de 6,4 GB) y 48 GB o mas (build bf16 de 19,3 GB).
- Opciones de despliegue: mlx-lm 0.32 o superior (Python 3.11+), `mlx_lm.server` para servidor, y el runtime `sensenova-loop-mlx v0.3.0` para entrada de imagen y decodificacion MTP.
- Latencia y throughput: no disponible de forma numerica; el autor menciona una aceleracion de aproximadamente 1,7x con la cabeza MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-MLX-8bit (este) | 9B | 512K | Apache 2.0 | Hugging Face, MLX | Conversion 8-bit para Apple Silicon, 98,6% concordancia con bf16 |
| SenseNova-Loop-9B-MLX-bf16 | 9B | 512K | Apache 2.0 | Hugging Face, MLX | Version sin cuantizar, 17,9 GB, 99,1% concordancia |
| SenseNova-Loop-9B-MLX-6bit | 9B | 512K | Apache 2.0 | Hugging Face, MLX | 7,3 GB, recomendada para 16 GB, 96,7% concordancia |
| SenseNova-Loop-9B (original) | 9B | 512K | Apache 2.0 | Hugging Face, PyTorch | Modelo base BF16 de SenseNova, referencia de calidad |
| Qwen3.8-27B | 27B | no disponible | no disponible | no disponible | Usado como linea base por SenseNova en AutomationBench, AIDABench y NL2Repo |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en tareas agénticas o de datos.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados; el contexto de 512K depende del escalado YaRN y puede degradar la precision en posiciones muy lejanas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es de SenseTime/SenseNova y esta build no esta afiliada a ellos; conviene revisar los terminos del modelo original.
- Caveats para produccion: requiere `trust_remote_code=True` (ejecuta codigo del repositorio), depende de mlx-lm 0.32+ y Python 3.11+, y solo funciona en Apple Silicon. La entrada de imagen y la decodificacion MTP no estan disponibles en `mlx_lm.load`/`mlx_lm.server`, sino solo en el runtime `sensenova-loop-mlx v0.3.0`. La cuantizacion 8-bit introduce pequenas divergencias (KL 0,0015) frente a bf16.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-8bit
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Build 6-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-6bit
- Build 4-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-LayerFit-MLX-4bit
- Build bf16: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-bf16
- Runtime MLX: https://github.com/internet-projects/sensenova-loop-mlx/releases/tag/v0.3.0
- Perfil del autor: https://huggingface.co/netprojects
