# Xylolabs/clef-2-GSQ-RCO-GGUF

## Resumen

Clef-2-GSQ-RCO-GGUF es una cuantizacion GGUF de precision mixta no uniforme del modelo multimodal Cloudflare/clef-2, publicada por Xylolabs. Clef-2 no es un modelo generativo al uso: es un modelo de decision multimodal que recibe un estado (texto, JSON, imagenes o video) junto con un esquema de preguntas tipadas y devuelve, en un unico forward pass, probabilidades sobre las opciones permitidas de cada pregunta. No genera texto libre ni requiere analizar la salida con expresiones regulares o parsers.

El modelo base emplea como backbone Qwen/Qwen4-35B-A3B en BF16, una arquitectura MoE de unos 35.896 millones de parametros totales con encoder de vision incluido, y le anade una cabeza de esquema conjunta (joint schema head) que puntua todas las preguntas de forma simultanea. Esta version GGUF repackagea los pesos para llama.cpp con cuantizacion GSQ-RCO (asignacion por tensor de precision mixta), conserva la cabeza MTP para decodificacion especulativa, incluye tablas de n-gramas cuantizadas compartidas y un proyector de vision en Q8_0.

Su relevancia practica radica en que permite ejecutar un modelo de decision multimodal de 35B con requisitos de memoria muy reducidos (pesos del backbone de entre 13,4 y 16,6 GB en las variantes publicadas) y con cuantizaciones por debajo de 4,5 bits por peso, manteniendo una fidelidad alta frente a BF16 (KL media entre 0,155 y 0,277 y top-1 en la tarea de decision entre el 91,36 % y el 95,06 %). La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con backbone Qwen/Qwen4-35B-A3B (incluye encoder de vision) + joint schema head (cabeza transformers que puntua todas las preguntas conjuntamente) |
| Parametros totales | 35.896.231.808 (backbone) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO IQ2_S, IQ3_XXS, IQ3_S, Q2_K_XL (todos por debajo de 4,5 bpw); proyector de vision en Q8_0; n-gramas en Q8_0 o IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF para llama.cpp (repo de 94,1 GB); tambien `joint_head.safetensors` (0,22 GB) y `joint_schema_model.py` en la raiz del repo |
| Tarea (pipeline) | image-text-to-text |
| Biblioteca | gguf |
| Requiere llama.cpp | Si (`ggml-org/llama.cpp`, probado con `59b7165`) |

## Arquitectura y entrenamiento

Clef-2 parte de Qwen/Qwen4-35B-A3B en BF16, un modelo MoE que incluye encoder de vision, y le acopla una segunda cabeza: un transformer que lee los estados ocultos finales del backbone y produce un logit por cada opcion permitida, puntuando de forma conjunta todas las preguntas del esquema. La salida es un vector de logits; aplicando softmax por pregunta se obtienen las probabilidades. El modelo tambien suministra una cabeza MTP (multi-token prediction) destinada a decodificacion especulativa, desactivada por defecto y habilitable en `llama-server` mediante `--spec-type draft-mtp --spec-draft-n-max 3`.

Esta publicacion de Xylolabs no es un modelo entrenado desde cero, sino una cuantizacion no uniforme de precision mixta con el metodo GSQ-RCO, que asigna precision por tensor a partir de un reparto registrado en `tensor-allocation/`. Se conservan la cabeza MTP, el proyector de vision en Q8_0 y las tablas de n-gramas cuantizadas compartidas, cargadas con el flag `--ple`. No se dispone de informacion sobre el corpus de entrenamiento, el volumen de tokens, la composicion de datos, ni sobre procesos de RLHF o DPO del modelo base, por lo que no se detallan.

## Capacidades

- Modelo de decision multimodal: acepta texto, JSON, imagenes y video como estado de entrada y un esquema de preguntas tipadas (por ejemplo, preguntas `choice` con criterios, o `noul` para una comprobacion booleana).
- Devuelve probabilidades sobre las opciones permitidas en un unico forward pass, sin generacion de texto libre ni parsers de salida.
- Puntuacion conjunta de todas las preguntas del esquema mediante la joint schema head, lo que permite coherencia entre preguntas relacionadas.
- Entrada de vision e imagen a traves del proyector `mmproj-clef-2-Q8_0.gguf` y del procesador Qwen4 (imagenes y video).
- Decodificacion especulativa con la cabeza MTP opcional para acelerar la inferencia.
- Tablas de n-gramas cuantizadas compartidas para acceso por busqueda de n-gramas (`--ple`).
- Interfaz equivalente a Clef: API Python (`joint_schema_model.py`, `load_release_model`, `systemone`) y JE Jev/SystemOne.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de tool calling ni de agentes en el sentido convencional; la interaccion con agentes se limita a dar instrucciones a un agente de codigo para ejecutar el modelo.

## Casos de uso

- Enrutamiento estructurado y clasificacion multicategoria sobre estados JSON: el modelo recibe el estado y un esquema de preguntas tipo `choice` y devuelve probabilidades por opcion en un unico paso, evitando parsers sobre texto libre.
- Triaje de facturas y documentos financieros: con el ejemplo de la model card (factura con proveedor, total, moneda y estado), se pueden formular preguntas de estado (pagada, vencida, borrador) y de umbral economico en una sola inferencia.
- Validacion de formularios y extraccion de hechos: dado un JSON o texto, formular preguntas booleanas (`noul`) sobre condiciones de negocio y obtener probabilidades calibradas para automatizacion con umbral.
- Analisis de imagenes con decisiones concretas: recibir una imagen de producto o documento y preguntar, por ejemplo, si cumple una politica de contenido o si contiene informacion sensible.
- Inspeccion de video para verificacion: usar el procesador de video y el proyector de vision para decidir sobre eventos o etiquetas de un clip.
- Sistemas de decision en produccion con memoria limitada: desplegar la variante IQ2_S (13,386 GB de backbone) o Q2_K_XL (14,462 GB) en entornos con poca VRAM, manteniendo top-1 de decision por encima del 91 %.
- Evaluacion automatica de conjuntos de datos: transformar anotaciones existentes en esquemas de preguntas y obtener probabilidades de forma determinista y reproducible.
- Inferencia acelerada con MTP: en despliegues `llama-server`, activar `--spec-type draft-mtp --spec-draft-n-max 3` para reducir la latencia en prompts cortos.

## Benchmarks y rendimiento

La model card publica resultados medidos en NVIDIA H200 con llama.cpp (`59b7165`, `-ngl 99`) y `ngram/clef-2-ngram-Q8_0.gguf`, frente a BF16, en WikiText-2, chat, texto de retencion y un banco de decision de 81 preguntas.

| Cuantizacion | Tamano backbone | KL media | Decision KL | Decision top-1 |
|---|---:|---:|---:|---:|
| Xylolabs GSQ-RCO IQ3_S | 16,613 GB | 0,154643 | 0,027059 | 91,36 % |
| Xylolabs GSQ-RCO IQ3_XXS | 15,537 GB | 0,186956 | 0,010442 | 95,06 % |
| Xylolabs GSQ-RCO Q2_K_XL | 14,462 GB | 0,228851 | 0,010457 | 93,83 % |
| Xylolabs GSQ-RCO IQ2_S | 13,386 GB | 0,277169 | 0,017429 | 91,36 % |

Los tamanos indicados corresponden solo al backbone GGUF y deben combinarse con las tablas de n-gramas: `ngram/clef-2-ngram-Q8_0.gguf` (21,76 GB) o `ngram/clef-2-ngram-IQ4_NL.gguf` (11,52 GB). No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

En cuanto a velocidad, la model card indica que en un H200 la variante IQ3_S respondio dos prompts cortos 1,4 y 1,5 veces mas rapido con la cabeza MTP activada que sin ella.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone ocupa entre 13,386 GB (IQ2_S) y 16,613 GB (IQ3_S); a ello hay que sumar las tablas de n-gramas, entre 11,52 GB (IQ4_NL) y 21,76 GB (Q8_0), el proyector de vision en Q8_0 y el cache de atencion. Para cargar todo en GPU hare falta previsiblemente mas de 30-40 GB, aunque el modelo base expone `offload_ngram_to_cpu=True` para dejar los n-gramas en CPU.
- GPU recomendadas: NVIDIA H200 (entorno de medicion de los benchmarks); cualquier GPU con al menos ~16 GB de VRAM para el backbone en IQ2_S/IQ3_XXS y suficiente memoria para el resto de componentes si se descargan a CPU.
- Cabe en GPU de consumo: no se documentan pruebas en RTX 4090 ni en GPUs de 8-12 GB; el backbone por si solo ocupa entre 13,4 y 16,6 GB, por lo que una RTX 4090 de 24 GB podria albergarlo, pero los n-gramas de 21,76 GB no caben y necesitarian offload.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli` para imagen con `--mmproj mmproj-clef-2-Q8_0.gguf`) y la API Python de `joint_schema_model.py` en el repository base de Cloudflare/clef-2.
- Latencia y throughput: solo se dispone de la mejora relativa con MTP (1,4x y 1,5x en H200, dos prompts cortos); no se publican tasas absolutas de tokens por segundo ni latencias por peticion.
- Tamano total del repositorio: 94,1 GB, por lo que la descarga debe hacerse selectivamente mediante `hf download` con los ficheros concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Xylolabs clef-2-GSQ-RCO-GGUF | 35,896M totales (MoE) | no disponible | Decision multimodal (texto, JSON, imagen, video) | Apache-2.0 | Repo HF, 8.354 descargas | Cuantizacion GGUF con GSQ-RCO, MTP y n-gramas; top-1 de decision hasta 95,06 % |
| Cloudflare/clef-2 (BF16) | 35,896M totales (MoE) | no disponible | Decision multimodal | Apache-2.0 | Repo HF | Modelo base sin cuantizar; requiere GPU de mayor capacidad |
| Cloudflare/clef | no disponible | no disponible | Decision multimodal | no disponible | Repo HF | Predecesor; comparte interfaz Python y Jev/SystemOne |
| Qwen/Qwen4-35B-A3B | 35B totales (MoE) | no disponible | Generacion de texto y vision | no disponible en la informacion disponible | Repo HF | Backbone de Clef-2 en BF16; modelo generativo, no de decision |

No se dispone de datos comparativos de rendimiento con modelos de decision comparables, ya que la categoria y los benchmarks publicados son propios de la tarea de decision del autor.

## Limitaciones y advertencias

- El modelo no genera texto libre: solo devuelve probabilidades sobre opciones permitidas definidas en un esquema. Cualquier expectativa de comportamiento de chat generativo no se cumple.
- Las cifras de fidelidad (KL media y top-1) se han medido con un banco de decision de 81 preguntas y en un H200; no se garantizan en otros conjuntos ni con prompts mas largos.
- No hay informacion sobre sesgos del modelo base ni sobre distribucion de idiomas, por lo que su comportamiento multilingue no puede evaluarse a partir de esta ficha.
- Riesgo de alucinacion inherente al backbone Qwen4: las probabilidades no equivalen a veracidad; conviene aplicar umbrales de confianza.
- La cuantizacion por debajo de 4,5 bits introduce perdida de fidelidad acumulada (KL media de hasta 0,277 en IQ2_S); las variantes mas agresivas estan pensadas para entornos con poca memoria y no para maxima precision.
- El modelo necesita ficheros auxiliares para funcionar (n-gramas, proyector de vision, joint head); no es un GGUF autocontenido.
- Requisitos de memoria superiores a lo que sugiere el tamanho del backbone si se cargan los n-gramas en Q8_0.
- Licencia Apache-2.0 heredada del modelo base; es necesario verificar el cumplimiento de las condiciones de uso de Qwen4 si aplica al backbone.
- Las capacidades de agentes se limitan a instrucciones para que un agente de codigo lance el modelo; no hay documentacion de tool calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/clef-2-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Predecesor: https://huggingface.co/Cloudflare/clef
- Backbone: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/clef-2-gsq-rco-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs (assets y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks en el repo: BENCHMARKS.md y accuracy-by-size.csv
- Grafana de precision (imagenes en el repo): accuracy-mean-kl-dark.png y accuracy-top1-dark.png
