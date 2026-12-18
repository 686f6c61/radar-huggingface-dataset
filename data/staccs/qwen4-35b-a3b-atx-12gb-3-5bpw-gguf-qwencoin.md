# staccs/Qwen4-35B-A3B-ATX-12GB-3.5bpw-GGUF-Qwencoin

## Resumen

`staccs/Qwen4-35B-A3B-ATX-12GB-3.5bpw-GGUF-Qwencoin` es una cuantizacion GGUF de 3,5 bits por peso del modelo `Qwen/Qwen4-35B-A3B`, un transformer de mezcla de expertos (MoE) con 35.896.231.808 parametros totales y 3B activos segun la nomenclatura del modelo base. El repositorio lo publica el usuario `staccs`, con licencia Apache 2.0, y esta disenado para ejecutar el modelo en tarjetas graficas de 12 GB de VRAM manteniendo una ventana de contexto de 262.144 tokens (256K) mediante el runtime llamAmpere y una tabla de embeddings N-gram externa.

La relevancia practica de este paquete es que demuestra una via para servir un MoE de 35,9B en hardware de consumo: los expertos enrutados (120 tensores, cuantizados a 3 bits con ponderacion hessiana) permanecen en RAM del sistema con cache automatica en VRAM, mientras los pesos sensibles (atencion, expertos compartidos y cabeza de salida) se guardan a 6,5 y 5 bits. El repositorio se presenta explicitamente como "open bake", es decir, un artefacto de trabajo no validado: el autor advierte de que no hay manifiesto de circuitos ni pruebas de que determinadas afirmaciones de versiones anteriores esten en los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 120 tensores de expertos enrutados y expertos compartidos; cabeza MTP integrada |
| Parametros totales | 35.896.231.808 (~35,9B) |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | 262.144 tokens (256K) en el diseno de 12 GB; configurable a la baja (p. ej. 131.072) |
| Tipos de cuantizacion | ATX-3.5bpw (3,5 bits por peso de media); layout mixto: AI6.5NL a 6,5 bits y AmpInt+ a 5 bits en atencion, expertos compartidos y cabeza de salida; AmpInt+ a 3 bits en los 120 tensores de expertos enrutados; Q8_0 en embeddings y hyper-connections; BF16 en normas y gates |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico fichero de 15.506.420.096 bytes / 14,44 GiB), mas tabla N-gram externa en GGUF y `mmproj` BF16 opcional para imagen y video |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos: 35,9B de parametros totales de los que solo 3B se activan por token, con 120 tensores de expertos enrutados y un conjunto de expertos compartidos. Esta cuantizacion conserva la atencion, los expertos compartidos y la cabeza de salida en precision relativamente alta (6,5 y 5 bits) y degrada unicamente los expertos enrutados a 3 bits con ponderacion hessiana, estrategia habitual para minimizar el error de cuantizacion en capas de baja sensibilidad. Los embeddings de tokens y las hyper-connections se almacenan en Q8_0 y las normas y gates en BF16.

Una particularidad estructural del modelo es que la tabla de embeddings N-gram por capa (20B de parametros) se distribuye como fichero externo, descargable una sola vez en 8, 5 o 4 bits y compartible entre niveles de cuantizacion. El runtime llamAmpere puede transmitirla bajo demanda desde SSD NVMe sin ocupar VRAM. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO; el repositorio es una cuantizacion de un modelo ya entrenado, no un entrenamiento nuevo. Tampoco hay datos de decodificacion especulativa mas alla de la mencion a una cabeza MTP integrada en el fichero.

## Capacidades

- Generacion de texto conversacional en modo chat, con API compatible con OpenAI en `llama-server`.
- Modo de razonamiento ("thinking mode") con parametros de muestreo recomendados: `temperature=1.0`, `top_p=0.95`, `top_k=20`.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`), siempre que se cargue el `mmproj-Qwen4-35B-A3B-BF16.gguf` opcional; el autor menciona tambien video.
- Razonamiento multi-paso y capacidad de agente: el modelo base esta etiquetado como MoE con cabeza MTP, aunque el repositorio no detalla soporte explicito de tool calling.
- Contexto largo de hasta 262.144 tokens, con cache KV cuantizada a 4 bits en formato SJ-KVaRN.
- Capacidades multilingues: no disponibles en la informacion del repositorio.
- Ejecucion en llama.cpp con backend HIP, Vulkan y Metal; soporte de TensorFold (ROCm, MLX, MPS) en desarrollo mediante PRs abiertos.

## Casos de uso

- Analisis de documentos extensos: con 256K tokens de contexto y cache KV de ~1,3 GiB, el modelo puede ingerir contratos, informes o bases de codigo completas en una sola pasada sin troceado, algo inviable en modelos densos de tamano comparable en 12 GB.
- Asistente de codigo local en estacion de trabajo: el MoE activa solo 3B por token, de modo que la generacion es mas rapida que un denso de 35B y cabe en una GPU de consumo con los expertos en RAM; adecuado para autocompletado y refactorizacion en entornos sin conexion.
- Atencion al cliente multi-turno: la ventana de 256K permite mantener historiales largos y documentacion de producto en contexto, con la API OpenAI-compatible de `llama-server` como punto de integracion.
- Analisis de imagenes y video en local: cargando el `mmproj` BF16 se habilitan tareas de descripcion, extraccion de informacion y preguntas sobre imagenes, utiles en inspeccion visual o catalogacion sin enviar datos a la nube.
- Razonamiento con modo thinking para tareas de matematicas y planificacion: el muestreo recomendado (top_k 20, top_p 0,95) esta pensado para cadenas de razonamiento largas, aplicables a resolucion de problemas y generacion de planes.
- Despliegue en portatiles o mini-PC con 12 GB de VRAM (por ejemplo, Strix Halo de 128 GB): el diseno de cache de expertos en RAM y tabla N-gram en SSD permite servir el modelo en equipos sin GPU de datacenter.
- Evaluacion de cuantizaciones: el paquete incluye tres variantes de tabla N-gram (8, 5 y 4 bits) con impactos medidos en KLD (hasta +0,0008), lo que lo convierte en un banco de pruebas para estudiar el compromiso entre calidad y huella de disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo aporta metricas de calidad de la cuantizacion de la tabla N-gram frente a BF16:

| Tabla N-gram | Tamano | Impacto de calidad vs tabla BF16 |
|---|---:|---|
| `qwen4_ple_q8_0.gguf` (8 bits, por defecto) | 21,76 GB (20,27 GiB) | Coincide con BF16 hasta 2 cifras significativas (dentro de 0,0003 KLD) |
| `qwen4_ple_q5_1.gguf` (5 bits) | 15,36 GB (14,31 GiB) | Dentro de ~1 % (0,0002 KLD) |
| `qwen4_ple_iq4_nl.gguf` (4 bits) | 11,52 GB (10,73 GiB) | +0,0004 a +0,0008 KLD |

## Requisitos de hardware

- VRAM para inferencia: el diseno apunta a un limite de 11.264 MiB con pantalla conectada (~1 GB reservado al escritorio). Dentro de ese limite: pesos no-expertos ~1,9 GiB, cache KV 4-bit SJ-KVaRN para 256K ~1,3 GiB y buffers de computo, dejando ~6,7 GB para la cache de expertos en VRAM.
- GPU recomendadas: tarjetas de 12 GB (RTX 3060 12 GB, RTX 4070, RTX 5070) son el objetivo declarado; el autor indica compatibilidad con 24 GB, 36 GB y Strix Halo de 128 GB. Backends: HIP (AMD), Vulkan y Metal (Apple).
- RAM del sistema: al menos el tamano del fichero (15,51 GB) libres por encima del sistema operativo, ya que los expertos enrutados se alojan en RAM con `--cpu-moe --moe-cache auto`.
- Almacenamiento: SSD NVMe recomendado, porque la tabla N-gram (20,27 GiB en 8 bits, 10,73 GiB en 4 bits) se transmite bajo demanda desde disco.
- Opciones de despliegue: llama.cpp >= b12971 (PR #33626, soporte nativo de qwen4) para builds estandar; los builds ATX requieren llamAmpere v0.8.1+ (no son llama.cpp stock). TensorFold para ROCm, MLX y MPS esta en PRs abiertos y aun no ha generado tokens desde ningun checkpoint.
- Latencia y throughput: no disponibles; el repositorio no publica mediciones de tokens por segundo.
- Ajuste automatico: `--fit on` (por defecto) reduce `-c` si el escritorio consume VRAM extra; en tarjeta headless hay ~500 MB mas de margen para la cache de expertos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| `staccs/Qwen4-35B-A3B-ATX-12GB-3.5bpw-GGUF-Qwencoin` | 35,9B totales / 3B activos | 256K | GGUF ATX-3.5bpw, 14,44 GiB | Apache 2.0 | Requiere tabla N-gram externa y llamAmpere; estado "open bake" no validado |
| `Qwen/Qwen4-35B-A3B` (base) | 35,9B totales / 3B activos | no disponible | safetensors (BF16) | Apache 2.0 | Modelo de referencia; no cabe en 12 GB sin cuantizar |
| Builds estandar de llama.cpp para qwen4 | 35,9B / 3B | depende de la cuantizacion | GGUF estandar | Apache 2.0 | No incluyen el layout ATX ni la cache de expertos de llamAmpere |
| TensorFold (ROCm, MLX, MPS) | 35,9B / 3B | no disponible | pendiente de PRs | no disponible | Sin tokens generados todavia segun el autor |

No se dispone de comparativas de rendimiento con otros MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Estado experimental: el propio autor califica el repositorio como "open bake" y advierte de que el circuito no esta probado en los pesos de este commit; no hay manifiesto `qwencoin-circuits.json` y el fichero `model-qwencoin-circuits.safetensors` que se incluye no esta cubierto por ningun manifiesto.
- El repositorio no es "Qwencoin" ni "Leanify" segun el autor, pese al nombre del paquete; conviene no asumir funcionalidades implicitas en el nombre.
- Dependencia de runtime no estandar: los builds ATX no son llama.cpp stock; se necesita llamAmpere v0.8.1+ y llama.cpp >= b12971 para el soporte nativo de qwen4.
- Descarga obligatoria adicional: sin la tabla N-gram externa (`qwen4_ple_*.gguf`) el modelo no funciona correctamente; el fichero principal por si solo no basta.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en el repositorio; al ser una cuantizacion agresiva a 3 bits en los expertos enrutados, es esperable cierta degradacion respecto al modelo base, aunque no se cuantifica.
- Idiomas soportados no documentados en el repositorio.
- Licencia Apache 2.0 en el paquete de cuantizacion; el uso comercial esta permitido por la licencia, pero el estado no validado del artefacto desaconseja produccion sin evaluacion propia.
- Las mediciones de calidad de la tabla N-gram (KLD) son del autor y no estan acompanadas de benchmarks de tareas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-ATX-12GB-3.5bpw-GGUF-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla N-gram y `mmproj` (companions): https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Repositorio TensorFold (PRs abiertos): https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Radio y web del autor: https://fullstacc.fun
- Los resultados de busqueda web sobre "staccs" corresponden a un juego de cartas homonimo (BoardGameGeek, STICCY, Amazon) y no guardan relacion con este modelo.
