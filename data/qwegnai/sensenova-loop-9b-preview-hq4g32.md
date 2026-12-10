# qwegnai/SenseNova-Loop-9B-Preview-hq4g32

## Resumen

SenseNova-Loop-9B-Preview es un modelo de lenguaje de 9.660 millones de parametros desarrollado por SenseNova (upstream) y empaquetado por el usuario qwegnai para su motor de inferencia propietario Qwegn. Se trata de un transformer con bucles de capas (looped transformer): 32 capas fisicas que se ejecutan como 56 capas efectivas, ya que las capas 4 a 27 se procesan dos veces. Combina 24 capas Gated-DeltaNet (atención lineal de tipo SSM) con 8 capas de atención completa, e incorpora una cabeza MTP (multi-token prediction) y una torre de visión.

La relevancia de este empaquetado concreto reside en su formato de cuantizacion HQ4_G32 (6,68 bits por parametro efectivos) y en la inclusión de Latent Sparse Attention (LSA), una técnica de atención dispersa que, segun el autor del pack, eleva la recuperacion en pruebas de aguja en contexto largo de 1/3 aciertos a 3/3 a 262K tokens, con una aceleracion de prefill de hasta 2,83 veces. El pack ocupa 7,51 GiB y esta pensado exclusivamente para Apple Silicon con Metal 4.

El modelo base declara una ventana de contexto nativa de 262.144 tokens, extensible en inferencia hasta cerca de 1M mediante YaRN y LSA. La licencia es Apache 2.0. Es importante subrayar que este repositorio no contiene pesos en safetensors, GGUF ni MLX, sino un contenedor propio QWP1 que solo carga en el motor Qwegn (v0.20.5 o superior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles de capas (32 fisicas, 56 efectivas), 24 Gated-DeltaNet + 8 full-attention, 2-stream Sinkhorn mHC, cabeza MTP, torre de vision |
| Parametros totales | 9,66 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos; extension en inferencia hasta ~1M con YaRN + LSA |
| Tipos de cuantizacion | HQ4_G32 (grupos de 32 pesos con rotacion Walsh-Hadamard, codigos de 4 bits, escala y sesgo FP16); 84,7% de parametros en HQ4_G32, 15,3% en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario QWP1 (solo Qwegn); no es safetensors, GGUF ni MLX |
| Tamano del pack | 7,51 GiB (repositorio: 8,1 GB) |
| Bits por parametro | 6,68 |
| Modelo base | SenseNova/SenseNova-Loop-9B-Preview @ 90dab7a3bf91922f5775be8deb6a290c128cfb90 |
| Motor de inferencia | Qwegn v0.20.5+ (Swift + Metal 4, Apple Silicon) |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de atención en una estructura con bucles. De las 32 capas fisicas, 24 son Gated-DeltaNet, un mecanismo de atención lineal con estado recurrente que reduce el coste computacional en secuencias largas, y 8 son capas de atención completa que aportan capacidad de recuperacion precisa. Las capas 4 a 27 se ejecutan dos veces, de modo que el modelo efectivo tiene 56 capas. Se añade una cabeza MTP (multi-token prediction) que habilita decodificacion especulativa, y un esquema de normalizacion denominado 2-stream Sinkhorn mHC. El modelo incluye ademas una torre de vision, por lo que acepta entradas multimodales imagen-texto.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; la model card del pack no los detalla. La innovacion tecnica destacable de este empaquetado es Latent Sparse Attention (LSA): cada consulta de atención completa se restringe a los tokens sumidero (sink tokens), los k bloques de 4 tokens mas similares (k = 2.048 tokens) y una ventana local de 512 tokens. El sidecar `model.qlsa` contiene una descomposicion SVD offline de la porcion libre de RoPE de las cabezas `wq`/`wk` cuantizadas (dimensiones 64 a 255), con indice de dimension 64 y agrupamiento en superbloques de 512 tokens repartidos en 64 buckets de Ward. Para prompts de menos de 2.564 tokens se ejecuta atención densa bit-exacta, sin aproximacion.

La cuantizacion HQ4_G32 aplica una rotacion ortonormal de Walsh-Hadamard a cada grupo de 32 pesos antes de codificarlos en 4 bits con escala y sesgo FP16 (20 bytes por grupo de 32 pesos, 5 bits por peso). La rotacion reparte los valores atipicos y reduce el error de cuantizacion sin necesidad de datos de calibracion; el transformada se fusiona en los kernels GEMV/GEMM. La embedding de tokens y la torre de vision se mantienen en BF16 por su bajo coste de ancho de banda.

## Capacidades

- Generacion de texto conversacional y continuacion de texto (pipeline `text-generation`).
- Razonamiento multi-paso y modo de pensamiento, con la posibilidad de desactivarlo (la evaluacion de codigo se realizo con razonamiento desactivado).
- Generacion de codigo: la model card reporta 46/100 en una evaluacion combinada de 50 tareas HumanEval y 50 de MBPP.
- Procesamiento de imagenes mediante torre de vision integrada (entrada multimodal).
- Contexto largo: recuperacion verificada en pruebas de aguja hasta 1M tokens con LSA y YaRN.
- Decodificacion especulativa mediante cabeza MTP (Variational MTP-3 y DFlash 2 como drafter).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios y documentacion extensa: con 262.144 tokens nativos y extension a ~1M, el modelo puede ingerir bases de codigo completas o manuales tecnicos y responder preguntas sobre ellos; LSA mantiene la recuperacion de fragmentos relevantes a lo largo de toda la ventana.
- Asistentes de codigo en local sobre Mac: el pack de 7,51 GiB cabe en memoria unificada de equipos Apple Silicon, lo que permite ejecutar generacion y revision de codigo sin conexion ni envio de datos a terceros.
- Procesamiento de documentos con imagenes: la torre de vision permite extraer y razonar sobre diagramas, capturas o paginas escaneadas junto al texto asociado.
- Resumen y extraccion de contratos o informes largos: la ventana de contexto evita trocear documentos de cientos de paginas, y la atención dispersa reduce el coste de prefill en cada consulta.
- Prototipado de agentes multi-paso con decodificacion especulativa: la cabeza MTP acelera la generacion (hasta 93,9 tok/s en M5 Max segun el autor), lo que abarata bucles de razonamiento encadenado.
- Evaluacion e investigacion de arquitecturas con bucles: util para estudiar el comportamiento de looped transformers y atención lineal hibrida en tareas de recuperacion de contexto largo, con metricas reproducibles mediante `llmprobe`.
- Despliegue en estaciones de trabajo Apple para equipos pequenos: al no requerir GPU dedicada, permite dar servicio de generacion de texto a un equipo con un unico Mac de memoria unificada alta.

## Benchmarks y rendimiento

Resultados publicados por el autor del pack en Apple M5 Max (128 GB de memoria unificada, GPU de 40 nucleos, 585 GB/s), macOS 26, `llmprobe v0.6.16`, `--kv-mode q4 --temperature 0`:

| Metrica | Resultado |
|---|---|
| Prefill (prompt de 64K) | 1.749 tok/s |
| TTFT en frio | 64 ms |
| TTFT con cache de prompt caliente | 7 ms |
| Decodificacion estandar (serial) | 48,9 tok/s |
| Decodificacion especulativa (Variational MTP-3) | 93,9 tok/s (102,4 en texto predecible) |
| Prefill / decodificacion a 1M tokens (LSA) | 1.476 / 46,5 tok/s |
| Recuperacion de aguja 64K a 1M | 3/3 en todas las longitudes |
| Evaluacion de codigo (50 HumanEval + 50 MBPP) | 46/100 |

Escalado de contexto con LSA (formato LSA `auto` / denso `off`):

| Escalon | Prefill tok/s | TTFT | Decode tok/s | Aguja | Aceleracion LSA (prefill / decode) |
|---|---|---|---|---|---|
| 64K | 1.749 / 1.207 | 36,6 s / 53,1 s | 75,2 / 65,0 | 3/3 vs 0/3 | 1,45x / 1,16x |
| 262K | 1.606 / 568 | 152,8 s / 432,5 s | 70,4 / 38,6 | 3/3 vs 1/3 | 2,83x / 1,82x |
| 1M | 1.476 / no ejecutado | 702,9 s / no ejecutado | 46,5 / no ejecutado | 3/3 | no aplica |

Advertencias del propio autor: las longitudes reales tokenizadas no coinciden exactamente con las etiquetas (64.060, 120.673, 245.423, 544.656 y ~1.037.119 tokens); no todos los modelos se midieron en todos los escalones; el resultado 3/3 corresponde a un unico ejercicio de recuperacion de tres agujas y no garantiza precision general; la extension por encima de 262.144 tokens es de inferencia, no de entrenamiento; la decodificacion especulativa puede alterar la salida respecto a la decodificacion greedy exacta. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Plataforma obligatoria: Apple Silicon con Metal 4 y el motor Qwegn v0.20.5 o superior. El pack QWP1 no carga en vLLM, llama.cpp, Ollama, TGI ni MLX.
- Memoria: el pack ocupa 7,51 GiB; el autor lo ejecuta en un M5 Max con 128 GB de memoria unificada. Para contexto de 262K a 1M con cache KV en q4 se necesita margen adicional de memoria unificada; no se especifica el consumo total exacto.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este formato de pesos.
- Macs consumer: el tamano del pack sugiere que puede caber en equipos con 16 GB o mas de memoria unificada, pero no hay datos publicados de rendimiento en esos equipos; las cifras del autor corresponden a M5 Max.
- Throughput de referencia (M5 Max): 1.749 tok/s de prefill y 48,9 tok/s de decodificacion serial; 93,9 tok/s con decodificacion especulativa.
- Latencia: TTFT de 64 ms en frio y 7 ms con cache caliente en el hardware de referencia; a 262K tokens el TTFT con LSA es de 152,8 s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. A nivel estructural, las alternativas mas cercanas serian otros modelos de ~9-10B con contexto largo; sin embargo, este pack solo es ejecutable en Qwegn sobre Apple Silicon, lo que limita la comparabilidad con despliegues en GPU.

| Modelo | Parametros | Contexto | Licencia | Formato / motor |
|---|---|---|---|---|
| SenseNova-Loop-9B-Preview HQ4_G32 (este pack) | 9,66 B | 262K nativo, ~1M extendido | Apache 2.0 | QWP1, solo Qwegn |
| SenseNova-Loop-9B-Preview (upstream) | 9,66 B | 262K nativo | Apache 2.0 | no disponible en esta informacion |
| Alternativas de ~9-10B con contexto largo | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia total del motor Qwegn: los pesos en formato QWP1 no son portables a otros runtimes; migrar a vLLM, llama.cpp o MLX requiere reconvertir desde el modelo base upstream.
- La cuantizacion de 4 bits introduce perdida de calidad respecto al modelo original; no se publican metricas de degradacion frente al base en BF16.
- La decodificacion especulativa (Variational MTP-3) puede producir salidas distintas a la decodificacion greedy exacta, lo que afecta a la reproducibilidad.
- La recuperacion 3/3 en pruebas de aguja es un unico ejercicio de tres agujas y no garantiza fidelidad en tareas generales de contexto largo, tal como advierte el autor.
- La extension a ~1M tokens es solo de inferencia (YaRN + LSA), no de entrenamiento; la calidad mas alla de 262.144 tokens no esta validada de forma general.
- LSA es una aproximacion: restringe la atención a sumideros, bloques similares y ventana local, y puede degradar tareas que requieran atención densa global. Los prompts de menos de 2.564 tokens usan atención densa bit-exacta.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre evaluaciones de sesgo, toxicidad o tasas de alucinacion.
- Idiomas soportados no declarados; no se puede asumir un rendimiento uniforme fuera del ingles.
- Soporte de tool calling y function calling no documentado; no debe asumirse en produccion sin validacion.
- Las cifras de rendimiento corresponden a un unico hardware (M5 Max) y el propio autor advierte que varian con la carga y la temperatura.
- El repositorio tiene muy pocas descargas (39) y ningun like en el momento de la consulta; es un empaquetado de terceros, no oficial de SenseNova.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/qwegnai/SenseNova-Loop-9B-Preview-hq4g32
- Modelo base upstream: https://huggingface.co/SenseNova/SenseNova-Loop-9B-Preview
- Motor de inferencia Qwegn: https://github.com/qwegnai/qwegn
