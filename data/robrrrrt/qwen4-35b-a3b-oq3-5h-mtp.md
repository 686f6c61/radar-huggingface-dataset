# robrrrrt/Qwen4-35B-A3B-oQ3.5h-mtp

## Resumen

Qwen4-35B-A3B-oQ3.5h-mtp es un checkpoint cuantizado del modelo Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal de Qwen con 35.000 millones de parametros totales y 3.000 millones activos por token. Lo publica el usuario robrrrrt en Hugging Face y no es un modelo original: es una cuantizacion de terceros realizada con oQ, la herramienta de cuantizacion de precision mixta del proyecto oMLX, en formato oQh trellis v2.

El checkpoint emplea una cuantizacion de 3 bits con una media efectiva de 4,178 bits por peso excluyendo la tabla de embeddings N-gram, o 4,474 bits por peso para el checkpoint completo. Incluye la torre de vision y una cabeza MTP (multi-token prediction) actualizada que acelera la generacion. Su interes practico es que permite ejecutar un MoE multimodal de 35.000 millones de parametros en equipos Apple Silicon de 48 GB o mas, con ventanas de contexto de hasta 1.024K tokens y velocidades de decodificacion de 170-190 tokens/s en un M5 Max.

Es relevante ahora porque demuestra que la cuantizacion trellis de baja precision puede preservar calidad util en modelos MoE grandes, aunque el autor advierte explicitamente de que es una version beta sin benchmarks de calidad publicados y que requiere oMLX 0.8.6rc2 o superior, Trust Remote Code y el paquete xgrammar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) multimodal, base Qwen4-35B-A3B; cuantizacion oQh trellis v2 |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | Hasta 1.024K tokens (limite del modelo); KV cache ~2,5 GiB por 128K tokens en fp16 |
| Tipos de cuantizacion | 3-bit con precision mixta oQ; media efectiva 4,178 bits/peso sin tabla N-gram, 4,474 bits/peso completo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato oQh v2, libreria mlx) |
| Tamano del repo | 31,8 GB (12,8 GB corresponden a la tabla N-gram) |
| Pipeline | image-text-to-text |
| Libreria | mlx |
| Modelo base | Qwen/Qwen4-35B-A3B (revision c93e56b88723044caa5fb44d752795e41f7a0cc8) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE multimodal de Qwen con 35B parametros totales y 3B activos, mas una torre de vision y una cabeza MTP. La cuantizacion se realizo con oMLX oQh v2: la mayoria de los pesos se almacenan como codigos trellis en lugar de niveles uniformemente espaciados, lo que conserva mas calidad por bit que una cuantizacion escalar equivalente. El planificador oQ elige la precision de cada tensor, de modo que el tamano del fichero queda similar al de oQe en el mismo nivel, a costa de una decodificacion unos pocos por ciento mas lenta. Los expertos enrutados se guardan como codigos trellis oQh v2 (tq_words, signos de rotacion y escalas por fila y experto).

El proceso de cuantizacion se ejecuto en Linux con CUDA sobre una NVIDIA H200 (140 GiB), usando MLX 0.32.5.dev20261126+a8557f39 y un conversor CUDA independiente del proyecto oMLX (rama feat/standalone-cuda-oqh de robrrrrt/omlx, 22 commits sobre upstream 8460f8d2). La calibracion uso 128 muestras de 512 tokens. Las matrices float32 se calcularon con MLX_ENABLE_TF32=0, por lo que no es byte-identico a una conversion hecha en Mac con TF32. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con un modelo MoE de 35B parametros totales y 3B activos.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, torre de vision incluida).
- Generacion de codigo: en pruebas informales del autor resolvio 8 de 10 tareas pequenas de programacion y 3 de 4 ejecuciones de un parser de duraciones ISO-8601.
- Decodificacion especulativa mediante cabeza MTP incluida (actualizacion del 7 de diciembre de 2026), con una tasa de aceptacion de tokens redactados del 77-93%.
- Contexto largo de hasta 1.024K tokens, con KV cache de ~2,5 GiB por 128K tokens en fp16.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Asistente de codigo local en Apple Silicon: con 170-190 tokens/s de decodificacion en un M5 Max de 48 GB, el modelo puede usarse para autocompletado, generacion de funciones y correccion de codigo en un flujo de desarrollo offline sin GPU dedicada.
- Analisis de documentos e imagenes: al ser un modelo image-text-to-text con torre de vision, permite extraer texto de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Procesamiento de repositorios y documentacion extensa: su ventana de hasta 1.024K tokens permite cargar ficheros grandes o varios documentos en una sola peticion, util para revision de codigo o resumen de especificaciones largas.
- Generacion acelerada con MTP: la cabeza MTP con 77-93% de aceptacion de tokens redactados reduce la latencia en tareas de generacion larga, adecuada para chat interactivo o redaccion asistida.
- Experimentacion con cuantizacion de baja precision: investigadores interesados en evaluar la calidad de codigos trellis oQh v2 frente a oQe y oQh v1 pueden usar este checkpoint como caso de estudio reproducible.
- Despliegue en equipos con memoria limitada: con 48 GB de RAM unificada el modelo cabe con hasta 719K tokens de contexto si la tabla N-gram se ubica en SSD, lo que permite servir varias sesiones concurrentes en un solo Mac.
- Prototipado de agentes multimodales: combinando vision, contexto largo y generacion de codigo, sirve para prototipos de agentes que inspeccionan interfaces graficas y escriben scripts de automatizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hay benchmarks de calidad y que las pruebas realizadas son de carga y generacion, no de calidad. Los unicos datos disponibles son informales:

| Prueba | Resultado |
|---|---|
| Parser ISO-8601 (4 ejecuciones, temperatura 1.0) | 3 de 4 pasaron sus propios tests |
| 10 tareas pequenas de codigo | 8 de 10 superadas (fallaron CSV splitting y word frequency) |
| Comparacion con oQ3e (Mac, 3-bit) | 2 de 4 y 8 de 10 |
| Comparacion con oQ3h v1 (Mac, 3-bit) | 1 de 4 y 8 de 10 |
| Aceptacion de tokens MTP | 77-93% |
| Decodificacion en M5 Max 48 GB | 170-190 tokens/s |

## Requisitos de hardware

- VRAM/RAM: el checkpoint ocupa 31,8 GB en disco, con 12,8 GB correspondientes a la tabla N-gram. En Apple Silicon, el tamano cargado medido es de 30,10 GB.
- Memoria en Apple Silicon (limite de contexto con guardia de memoria equilibrada, total entre peticiones concurrentes): 24 GB no cabe; 36 GB admite 154K tokens con tabla en SSD; 48 GB admite 79K con tabla en RAM o 719K con tabla en SSD; 64 GB admite 644K en RAM o 1.024K completo en SSD; 96 GB y 128 GB admiten el contexto completo de 1.024K.
- GPU recomendadas: el checkpoint se probo en un Apple M5 Max de 48 GB. La cuantizacion se genero en una NVIDIA H200 de 140 GiB, pero el formato oQh v2 solo se carga con oMLX; mlx-lm y mlx-vlm estandar no pueden leerlo.
- Cabe en GPU de consumo: no hay datos de ejecucion en GPU NVIDIA o AMD con este formato; el autor solo documento carga y generacion en Apple Silicon.
- Opciones de despliegue: oMLX 0.8.6rc2 o superior (obligatorio para oQh v2), con Trust Remote Code activado y el paquete xgrammar. No es compatible con llama.cpp, Ollama, vLLM ni TGI en su formato actual.
- Latencia y throughput: 170-190 tokens/s en M5 Max de 48 GB con batch 1 y guardia de memoria agresiva; decodificacion unos pocos por ciento mas lenta que oQe por el uso de codigos trellis.
- Ahorro opcional: desactivar la cabeza MTP ahorra unos 0,7 GB (medido en la build oQ2h) a costa de velocidad, sin cambiar la calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3.5h-mtp (este) | 35B totales / 3B activos | 1.024K | oQh trellis v2 (mlx) | Apache 2.0 | Hugging Face, requiere oMLX 0.8.6rc2+ |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.024K | bfloat16 | Apache 2.0 | Hugging Face |
| Build oQ3e del mismo modelo | 35B / 3B | 1.024K | MLX estandar | Apache 2.0 | Requiere oMLX, compatible con mas motores MLX |
| Build oQ3h v1 del mismo modelo | 35B / 3B | 1.024K | oQh v1 | Apache 2.0 | Requiere oMLX |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Version beta: el conversor CUDA independiente usado para generar el checkpoint no forma parte de una release de oMLX y no tiene benchmarks de calidad publicados.
- Compatibilidad restringida: solo lo carga oMLX 0.8.6rc2 o superior; las versiones anteriores de oMLX, mlx-lm y mlx-vlm estandar no pueden leer el formato oQh v2.
- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan codigo Python incluido en el repositorio, lo que implica un riesgo de seguridad si no se revisa el contenido.
- Dependencia de xgrammar: es necesario tener instalado el paquete xgrammar (incluido en la app oMLX) para el funcionamiento correcto.
- Muestreo recomendado: usar la configuracion de generation_config.json; la decodificacion greedy (temperatura 0) produjo un parser con un bug (leia un grupo de regex no definido).
- Riesgo de alucinacion: no hay evaluaciones de calidad publicadas; las pruebas del autor son informales y con muestras pequenas (4 ejecuciones por build), por lo que son indicativas y no concluyentes.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- La tabla N-gram de 12,8 GB condiciona fuertemente el encaje en memoria; en equipos de 36 GB solo cabe con la tabla en SSD y contexto reducido.
- La cuantizacion a 3 bits puede degradar tareas que requieren precision numerica o razonamiento complejo; el propio autor reporta fallos en tareas de division de CSV y frecuencia de palabras.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y las dependencias de ejecucion (oMLX, xgrammar) deben verificarse por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/robrrrrt/Qwen4-35B-A3B-oQ3.5h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyecto oMLX: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
- Commit del conversor CUDA: https://github.com/robrrrrt/omlx/commit/f7239fd05f872db3fd2fdc74cbbb104330be7fb0
- Contenedor CUDA helper: jundot/omlx-cuda-helper (sha256:512b97ed88b56b5e58881e329330e1184e3ec863059622b61d181bdbb4637599)
- Fichero de build: oq_build.json (incluido en el repositorio)
