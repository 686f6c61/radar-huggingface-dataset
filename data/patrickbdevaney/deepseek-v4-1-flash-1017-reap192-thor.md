# patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-Thor

## Resumen

DeepSeek-V4.1-Flash-1017-REAP192-Thor es una derivacion podada y recuantizada del modelo multimodal DeepSeek-V4.1-Flash-1017, publicada por el usuario patrickbdevaney. El proceso aplica REAP (podado de expertos enrutados) para reducir 384 expertos por capa a 192 (con 6 activos y 1 compartido) y recuantiza esos expertos a K-quant de 2,828 bits por peso en formato ggml con redondeo por retroalimentacion de errores GPTQ. El resultado es un build de 106,9 GiB que cabe en la memoria unificada de una unica NVIDIA Jetson AGX Thor de 128 GB, algo imposible con el modelo base sin poda.

El modelo conserva intactas las partes criticas del original: los 40 decodificadores (hidden 5120, Engram en capas 1 y 14, hyper-connections de 4 flujos), las 3 capas DSpark/MTP de decodificacion especulativa (128 expertos MXFP4 cada una) y el ViT de 32 capas con su aligner en BF16. La atencion, el indexer, el compresor y el experto compartido mantienen los tensores FP8 E4M3 del checkpoint base, con un overlay NVFP4 opcional de 3,42 GiB. El modelo se sirve con un servidor CUDA dedicado y el autor midio 25,3 tok/s en decodificacion plana y 25,1-40,2 tok/s con especulacion DSpark.

Su relevancia es doble: demuestra que es viable ejecutar un MoE de gran tamano en hardware de borde gracias al podado agresivo de expertos mas cuantizacion de ~2,8 bpw, pero tambien es un caso de estudio de gobernanza tecnica, ya que el build **no supera su puerta de release preregistrada** (concordancia top-1 de 0,7756 frente a un suelo de 0,78) y se publico bajo dos enmiendas del propietario aplicadas despues de conocer el resultado. La licencia MIT se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (DeepSeek-V4.1-Flash): 40 capas decodificadoras, hidden 5120, Engram en capas 1 y 14, hyper-connections de 4 flujos, 3 capas DSpark/MTP para decodificacion especulativa |
| Parametros totales | no disponible (repo de 118,4 GB; build de 106,9 GiB en disco; expertos enrutados 89,5 GiB) |
| Parametros activos | 6 expertos enrutados activos de 192 por capa mas 1 experto compartido (total de expertos activos no especificado) |
| Longitud de contexto | 1.048.576 en la configuracion base; techo por defecto del servidor 32.768 (`SEQMAX`); calidad no evaluada mas alla de 8K tokens |
| Tipos de cuantizacion | Expertos enrutados: ggml K-quant (Q3_K y Q2_K) con redondeo GPTQ, 2,828 bpw promedio; ruta densa: FP8 E4M3 con escalas E8M0, BF16 (router, embedding, head) y F32 (norms, hyper-connections); overlay NVFP4 opcional para atencion y experto compartido |
| Idiomas soportados | en (segun etiqueta del repo) |
| Licencia | MIT, heredada del modelo base |
| Formato de pesos | safetensors con layout propietario `thor-v1` (globals.safetensors, layer-00 a layer-39, mtp-0/1/2, vision.safetensors, overlay_nvfp4) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1017` (commit `1bae0e1088993b9b82de08f59de5be5a34e42170`) y no se ha reentrenado: el autor aplica podado REAP sobre los expertos enrutados, manteniendo 192 de los 384 originales por capa segun un keep-set predefinido (`reap_keepset.json`, sha256 `1ace9b33134a2ca74174952593682e94edbf3c3348b4ac505ff59597a05d49ec`) derivado del build REAP192-MXFP4. Las capas protegidas (0, 1, 2, 8, 14, 20, 37, 38 y 39) usan Q3_K en ambos grupos de proyeccion, y `w2` tambien usa Q3_K en las capas 28, 29 y 36; el resto emplea Q2_K. El redondeo K-quant se hace con retroalimentacion de errores estilo GPTQ para minimizar la deriva acumulada.

Se mantienen sin cambios los componentes que determinan la capacidad de razonamiento, vision y especulacion: el ViT de 32 capas y su aligner en BF16, las tres capas DSpark/MTP con 128 expertos MXFP4 cada una, y la ruta densa con atencion, indexer, compresor y experto compartido en FP8 E4M3. Las tablas Engram permanecen en NVMe y se leen por token, lo que permite que los 106,9 GiB de pesos entren en la memoria unificada del Jetson AGX Thor. El "heal" tras el podado fue evaluado y rechazado: todas las ganancias por capa en `thor.json` son 1.0.

No se dispone de informacion sobre el corpus de entrenamiento del modelo base (numero de tokens, composicion, fases de RLHF/DPO), ya que el autor solo publica el proceso de podado y cuantizacion.

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline `image-text-to-text`), con ViT de 32 capas para entrada de imagen.
- Razonamiento de multiples pasos mediante las capas DSpark/MTP de decodificacion especulativa, que el autor reporta operativas en el servidor CUDA dedicado.
- Llamada a herramientas: la model card cita evaluacion especifica de "tool-call decision-token kl32" sobre 2.122 llamadas retenidas, lo que confirma soporte de function calling en el modelo base.
- Ejecucion de tareas de codigo en modo libre (free-running tasks), con metricas de truncamiento reportadas en generacion long-form de codigo.
- Capacidades multilingues: el test multilingue se excluyo de la prueba preregistrada contra un keep-set aleatorio, y el repo solo etiqueta ingles; no disponible evidencia de calidad multilingue.
- Contexto largo: configuracion base de 1.048.576 tokens, aunque el servidor lo limita por defecto a 32.768 y la calidad solo se evaluo hasta 8K.
- Servido mediante un servidor CUDA puro (`deepseek-v4.1-flash-cuda-server`) escrito especificamente para este layout.

## Casos de uso

- Inferencia multimodal en borde con Jetson AGX Thor: el build de 106,9 GiB cabe en los 128 GB de memoria unificada del modulo gracias a la ruta de pesos podada y a las tablas Engram en NVMe, lo que permite desplegar un MoE de 40 capas en un dispositivo embebido.
- Analisis de documentos con contexto largo en dispositivo local: el techo por defecto de 32.768 tokens cubre informes extensos y conversaciones multi-turno; la calidad solo esta verificada hasta 8K tokens, por lo que conviene limitar el uso a ese rango en produccion.
- Automatizacion de agentes con function calling: el modelo conserva el soporte de tool calling del base (evaluado sobre 2.122 llamadas), lo que permite integrarlo en flujos de agente con decision de llamada a herramienta.
- Generacion de codigo asistida en local: util como copiloto on-device cuando no se puede enviar codigo a la nube; hay que tener en cuenta el truncamiento de 0,116 en tareas de generacion long-form de codigo reportado por el autor.
- Prototipado de pipelines de vision-lenguaje: el ViT en BF16 y el aligner se mantienen sin cambios, asi que tareas de descripcion de imagenes y VQA funcionan sin recuantizar el codificador visual.
- Investigacion sobre podado y cuantizacion de MoE: el repo incluye manifiesto por tensor (`thor.json`), keep-set y evaluaciones S10 reproducibles, lo que lo convierte en material de estudio para comparar politicas de podado de expertos.
- Evaluacion comparativa en hardware de borde: util para medir la relacion entre reduccion de expertos, bits por peso y deriva de calidad frente al modelo sin podar.

## Benchmarks y rendimiento

| Metrica | REAP192-Thor (este build) | Referencia U312-Thor | Condiciones |
|---|---|---|---|
| Concordancia top-1 | 0,7756 | no disponible | suelo preregistrado 0,78 (incumplido) |
| L1 kl32 | 0,764 | 0,490 | 69 filas retenidas |
| kl32 de tokens de decision de tool-call | 0,1469 | 0,0649 | 2.122 llamadas retenidas |
| Tasa de exito en tareas libres (pooled) | 0,407 | 0,460 | 1.922 items; McNemar p 8,4e-08 para U312 |
| Guard | 0,744 | 0,816 | no especificado |
| Truncamiento en generacion de codigo | 0,116 | 0,163 | menor es mejor |
| KernelBench L1 | 0,32 | 0,18 | mayor es mejor |
| Decodificacion plana | 25,3 tok/s | no disponible | medido el 2026-10-30 en Jetson AGX Thor |
| Decodificacion con DSpark | 25,1-40,2 tok/s | no disponible | rango medido en Jetson AGX Thor |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor senala ademas que las puertas de correccion capa por capa del servidor CUDA fallaron como estaban registradas: el 89,1 % de las discrepancias eran empates cercanos frente a una regla del 90 %, y el propietario la eximio.

## Requisitos de hardware

- VRAM/memoria recomendada: 106,9 GiB para el build principal mas 3,42 GiB si se activa el overlay NVFP4 denso; el modelo esta disenado para una unica Jetson AGX Thor de 128 GB de memoria unificada.
- Almacenamiento: repo de 118,4 GB; las tablas Engram residen en NVMe y se leen por token, por lo que se necesita una unidad NVMe decente para no estrangular la generacion.
- GPU recomendadas: NVIDIA Jetson AGX Thor para el layout `thor-v1`; no hay receta probada para otros entornos, pero el repo incluye recetas investigadas (no testeadas) para DGX Spark, RTX 50/40/30, configuraciones multi-GPU, H100/H200/B200, Apple Silicon, AMD Strix Halo/Radeon/Instinct, Intel Arc y CPU.
- Cabe en GPU consumer: no hay ruta confirmada. Los 106,9 GiB exceden la VRAM de cualquier GPU consumer individual, por lo que requeriria multi-GPU o uso de memoria compartida, no testado.
- Opciones de despliegue: servidor CUDA propietario `deepseek-v4.1-flash-cuda-server`; el formato `thor-v1` no lo lee ningun otro runtime. No hay build GGUF del modelo base podado disponible en esta informacion.
- Latencia y throughput: 25,3 tok/s en decodificacion plana y 25,1-40,2 tok/s con especulacion DSpark, medidos en Jetson AGX Thor el 2026-10-30.
- Techo de contexto del servidor: `SEQMAX` por defecto 32.768 tokens; ampliable hasta la configuracion base de 1.048.576 en teoria, pero sin evaluacion de calidad mas alla de 8K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| REAP192-Thor (este build) | 6 expertos activos de 192 por capa (384 originales), MoE 40 capas | 1.048.576 base, 32.768 por defecto en servidor | MIT | Hugging Face (0 descargas, 0 likes) | No supera su puerta de release preregistrada |
| DeepSeek-V4.1-Flash-1017 (base) | 384 expertos enrutados por capa | 1.048.576 | no disponible en esta informacion | Hugging Face `deepseek-ai` | Referencia sin podar; no cabe en 128 GB |
| REAP192-MXFP4 | mismos 192 expertos, cuantizacion MXFP4 | no disponible | no disponible | Hugging Face `patrickbdevaney` | Origen del keep-set reutilizado aqui |
| U312-Thor | podado distinto (U312) | no disponible | MIT segun repo hermano | Hugging Face `patrickbdevaney` | Mejor en todas las metricas de cercania al no podado, salvo truncamiento de codigo y KernelBench L1; solo corre en servidor Thor CUDA |

## Limitaciones y advertencias

- El build **falla su puerta de release preregistrada**: concordancia top-1 de 0,7756 frente a un suelo de 0,78, y no supera a un keep-set aleatorio en kl32.
- Se publico bajo dos enmiendas del propietario aplicadas el 2026-10-24, despues de conocer los resultados: se excluyo el test multilingue de la prueba contra aleatorio y se eximio el suelo de top-1 de 0,78.
- La puerta de correccion capa por capa del servidor CUDA tambien fallo como estaba registrada (89,1 % de discrepancias en empates cercanos frente a una regla del 90 %) y fue eximida por el propietario.
- El multilingue no esta verificado: el repo solo etiqueta ingles y la evaluacion multilingue se excluyo de la prueba de podado.
- La calidad del contexto solo se evaluo hasta 8K tokens, muy por debajo del techo configurado de 32.768 y de los 1.048.576 de la configuracion base: usar ventanas mayores es experimental.
- El layout `thor-v1` es propietario y solo lo lee el servidor CUDA del autor, lo que implica dependencia de un runtime personal y sin comunidad (0 descargas, 0 likes en el repositorio).
- Las capacidades de despliegue en otras plataformas (DGX Spark, H100/H200/B200, Apple Silicon, AMD, Intel, multi-GPU) estan investigadas pero **no testadas**.
- El modelo conserva la tendencia del base a alucinar; la poda agresiva a 192 expertos puede amplificar errores en dominios poco representados en el keep-set.
- Riesgo de truncamiento en generacion long-form de codigo (0,116 de truncamiento) y caida en KernelBench L1 (0,32 frente a 0,18 regional del U312, aunque aqui mayor es mejor para REAP192).
- No se dispone de informacion sobre sesgos del modelo base ni sobre su corpus de entrenamiento, por lo que no se pueden caracterizar sesgos conocidos.
- La licencia MIT se hereda del modelo base; verificar que el uso comercial cumpla tambien las condiciones del propietario original de DeepSeek-V4.1-Flash-1017.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-Thor
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Build de origen del keep-set (REAP192-MXFP4): https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-MXFP4
- Build recomendado U312-Thor: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-Thor
- Servidor CUDA dedicado: https://github.com/patrickbdevaney/deepseek-v4.1-flash-cuda-server
- Repositorio de builds y documentacion: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor
- Informe S10: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/blob/main/docs/S10_WRITEUP.md
- Especificacion del formato `thor-v1`: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/blob/main/cuda/FORMAT_PROPOSAL.md
- Recetas de portado: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/tree/main/PORTING
- Puntuaciones de evaluacion U312: https://huggingface.co/datasets/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-eval-scores
