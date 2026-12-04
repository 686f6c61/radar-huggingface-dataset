# netprojects/SenseNova-Loop-9B-MLX-4bit

## Resumen

SenseNova-Loop-9B es un modelo de lenguaje de aproximadamente 8.960 millones de parametros desarrollado por SenseTime / SenseNova, construido sobre la base de Qwen3.5 e incorporando dos innovaciones arquitectonicas: ejecucion en bucle (looped execution) con pesos compartidos y un mecanismo de dos flujos residuales denominado mHC (multi-stream hidden connection). El modelo resuelve tareas de generacion de texto, razonamiento agéntico, codigo y analisis de datos, y resulta relevante por su capacidad de escalar el razonamiento mediante repeticion de capas sin incrementar el numero de parametros.

La variante aqui descrita es una conversion a 4 bits en formato MLX (cuantizacion afina, tamano de grupo 64) realizada por NetProjects (Internet Projects Ltd), no afiliada a SenseTime, orientada a ejecucion en Apple Silicon. Incluye pesos de 5,1 GB, soporte de entrada de texto e imagen, ajuste de contexto YaRN de 512K tokens y una cabeza MTP (multi-token prediction) que acelera la decodificacion aproximadamente 1,7 veces.

Esta build esta marcada como reemplazada por una version posterior (LayerFit-MLX-4bit) del mismo autor, aunque se mantiene disponible para configuraciones existentes. La fidelidad respecto al modelo original en bf16 es notablemente inferior a la de las builds de 6 y 8 bits, lo que la hace adecuada para equipos con 16 GB de memoria unificada pero no para casos donde se requiera maxima precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 con ejecucion en bucle (layers 4-27 ejecutadas dos veces con pesos compartidos) y dos flujos residuales mHC; incluye Gated DeltaNet y atencion completa |
| Parametros totales | 8.956.949.376 (~8,96 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512K tokens con YaRN (factor 2 sobre 262.144 posiciones) |
| Tipos de cuantizacion | 4 bits afina, group size 64; routers y 81 pesos RMSNorm en float32 sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 5,1 GB de pesos, 6,5 GB de repositorio |

## Arquitectura y entrenamiento

El modelo parte de una base Qwen3.5 y anade dos modificaciones estructurales. La primera es la ejecucion en bucle: las capas 0-3 se ejecutan una vez, las capas 4-27 se ejecutan dos veces compartiendo pesos, y las capas 28-31 se ejecutan una vez, lo que resulta en 56 pasadas de capa por token. Cada pasada dispone de su propia ranura de cache (KV cache para atencion completa, estado convolucional y recurrente para Gated DeltaNet). La segunda es el mecanismo mHC de dos flujos en las capas 4-27: el estado oculto se divide en dos flujos residuales enrutados por pequenos routers en float32 (puertas pre/post y una matriz de mezcla Sinkhorn 2x2 con 20 iteraciones). Los 96 tensores de router permanecen en float32 y nunca se cuantizan.

El contexto largo se logra mediante escalado YaRN (factor 2 sobre 262.144 posiciones), segun la configuracion de SenseNova. La build MLX incluye el codigo `sensenova_loop.py` cargado via `trust_remote_code=True` y los 81 pesos RMSNorm en float32 para replicar exactamente el calculo del codigo original. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO en el material proporcionado.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Razonamiento agéntico y resolucion de tareas multi-paso (evaluado en AutomationBench, GAIA, Terminal-Bench).
- Generacion de codigo y tareas de terminal (Terminal-Bench 2.1, NL2Repo).
- Analisis de datos y consultas a bases de datos en lenguaje natural (AIDABench, BIRD).
- Entrada de imagen (vision) ademas de texto.
- Modo de pensamiento (thinking mode) activable mediante `enable_thinking=True` en el chat template; usa etiquetas think.
- Decodificacion especulativa mediante cabeza MTP para aproximadamente 1,7x de aceleracion.
- Soporte de contexto largo de hasta 512K tokens con YaRN.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento agéntico en automatizacion de flujos: el modelo puede encadenar pasos y usar herramientas en tareas de automatizacion (36,67 en AutomationBench), adecuado para orquestar agentes que interactuan con APIs y sistemas externos.
- Asistente de terminal y operaciones: con 59,55 en Terminal-Bench 2.1, puede generar y ejecutar comandos de shell, diagnosticar errores y resolver tareas de administracion de sistemas en entornos controlados.
- Analisis de datos conversacional: traduce preguntas en lenguaje natural a consultas SQL (72,34 en BIRD) y realiza analisis exploratorio sobre bases de datos relacionales.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar tests, parchear codigo o resolver issues de repositorio (41,36 en NL2Repo).
- Procesamiento de documentos largos en local: con 512K tokens de contexto y 5,1 GB de pesos, permite resumir o buscar informacion en prompts extensos (la build de 6 bits localizo un codigo oculto en un prompt de 64K tokens) en un Mac de 16 GB.
- Asistente multimodal en escritorio: al aceptar entrada de imagen y texto, sirve para describir capturas, extraer datos de imagenes o responder preguntas sobre contenido visual en aplicaciones de escritorio para Apple Silicon.
- Despliegue de prototipos sin GPU dedicada: mediante `mlx_lm.server` se puede exponer una API compatible con OpenAI en un MacBook, util para demos y pruebas internas sin infraestructura cloud.

## Benchmarks y rendimiento

Los siguientes numeros son los reportados por SenseNova para el modelo original en BF16, copiados de su model card. No corresponden a la build MLX de 4 bits.

| Benchmark | SenseNova-Loop-9B | SenseNova-Loop-9B-Preview | Qwen3.8-27B |
|---|---|---|---|
| AutomationBench | 36,67 | 14,33 | 36,67 |
| Terminal-Bench 2.1 | 59,55 | 40,45 | no disponible |
| GAIA | 69,90 | 37,86 | no disponible |
| AIDABench | 65,31 | no disponible | 65,01 |
| NL2Repo | 41,36 | no disponible | 44,60 |
| BIRD | 72,34 | 71,38 | no disponible |

Fidelidad de esta build MLX 4 bits respecto al codigo PyTorch de SenseNova en bf16 (16 prompts, todas las posiciones, medido en MacBook Pro M5 Max de 128 GB):

| Metrica | 4 bits (esta build) | 6 bits | 8 bits | bf16 |
|---|---|---|---|---|
| Mismo token top que el codigo original | 84,4% | 96,7% | 98,6% | 99,1% |
| KL en el ultimo token | 0,1038 | 0,0056 | 0,0015 | 0,0005 |
| Texto greedy identico (16 prompts) | 2/16 | 4/16 | 11/16 | 12/16 |
| Prompts de imagen: mismo token top | 95,4% | 98,0% | 96,7% | referencia |

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 6,5 GB de descarga; el autor recomienda que la build ocupe como maximo el 60% de la memoria del equipo, por lo que encaja en Macs de 16 GB.
- GPU recomendadas: Apple Silicon (M-series). Probado en MacBook Pro M5 Max de 128 GB. No esta pensado para GPUs NVIDIA.
- Cabe en consumer GPU: si, en Macs de 16 GB o superiores; las builds de 6 bits (8,7 GB) y 8 bits (10,9 GB) requieren 16 y 24 GB respectivamente, y bf16 (19,3 GB) requiere 48 GB o mas.
- Opciones de despliegue: `mlx-lm` 0.32 o superior con Python 3.11+; `mlx_lm.server` para servir como API; la entrada de imagen y la decodificacion MTP requieren el runtime incluido en el repositorio.
- Latencia y throughput: no se han publicado cifras absolutas de tokens por segundo en la informacion disponible; la cabeza MTP ofrece aproximadamente 1,7x de aceleracion en decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-MLX-4bit (esta build) | ~8,96 B | 512K (YaRN) | Apache 2.0 | MLX safetensors | Solo Apple Silicon; 84,4% de coincidencia con bf16 |
| SenseNova-Loop-9B (original) | ~8,96 B | 512K (YaRN) | Apache 2.0 | safetensors bf16 | Referencia de maxima fidelidad; requiere ~19 GB |
| SenseNova-Loop-9B-MLX-6bit | ~8,96 B | 512K (YaRN) | Apache 2.0 | MLX safetensors | 96,7% de coincidencia; recomendada en 16 GB |
| Qwen3.8-27B | 27 B (aprox.) | no disponible | no disponible | no disponible | Baseline en AIDABench (65,01) y NL2Repo (44,60); mayor tamano |

## Limitaciones y advertencias

- Esta build esta marcada como reemplazada por una version posterior (LayerFit-MLX-4bit) del mismo autor; para nuevas instalaciones se recomienda revisar esa build.
- La fidelidad respecto al modelo original es baja a 4 bits: solo el 84,4% de coincidencia en token top y 2 de 16 textos greedy identicos, con KL de 0,1038. Para tareas sensibles a la precision conviene usar la build de 6 u 8 bits.
- Solo funciona en Apple Silicon mediante MLX; no es desplegable en GPUs NVIDIA ni en entornos CUDA estandar.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; auditar antes en entornos de produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; los benchmarks agénticos (GAIA 69,90) no implican correccion garantizada en dominios abiertos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue amplia.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el codigo de SenseNova deben respetar sus propios terminos.
- La build no esta afiliada a SenseTime / SenseNova; el soporte y la validacion son responsabilidad de NetProjects.
- El contexto de 512K depende del ajuste YaRN; el rendimiento real en ventanas muy largas puede degradarse y no se han publicado evaluaciones especificas de aguja en pajar para esta build.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-4bit
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Build 6 bits: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-6bit
- Build 8 bits: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-8bit
- Build bf16: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-bf16
- Build posterior LayerFit 4 bits: https://huggingface.co/netprojects/SenseNova-Loop-9B-LayerFit-MLX-4bit
- NetProjects: https://netprojects.com
- Repositorio de builds para Mac: https://huggingface.co/netprojects
