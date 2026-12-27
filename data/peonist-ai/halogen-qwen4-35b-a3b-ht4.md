# peonist-ai/halogen-qwen4-35b-a3b-ht4

## Resumen

halogen-qwen4-35b-a3b-ht4 es una cuantizacion en 4 bits de Qwen/Qwen4-35B-A3B realizada por peonist-ai para su motor de inferencia halogen, especifico para APUs AMD Strix Halo (gfx1151, Ryzen AI Max+ 395). El modelo base es un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, del que este repositorio distribuye los pesos en el formato propietario `.hgn` junto con una tabla de lookup de n-gramas, cabezas de borrador para decodificacion especulativa y una torre de vision opcional.

La relevancia de esta ficha es doble: por un lado ofrece una via de ejecucion local de un MoE de 35B en hardware de consumo AMD sin depender de CUDA; por otro, documenta las metricas reales de un stack alternativo (halogen 0.22.0+, contenedor `ghcr.io/peonist-ai/halogen-flash-server:0.25.0`) con 161 tokens/s en decodificacion mono-stream greedy y 436 tokens/s totales con 64 streams concurrentes sobre una unica maquina de 128 GB.

Es imprescindible tener presente que los pesos no cargan en transformers, vLLM ni llama.cpp: solo funcionan con halogen, lo que limita drasticamente su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B), pesos en formato HT trellis-coded de 4 bits |
| Parametros totales | 35B (segun identificador del modelo base) |
| Parametros activos | 3B (segun identificador del modelo base) |
| Longitud de contexto | 262.144 tokens (por defecto del servidor; pool KV configurable, p. ej. 393.216 posiciones) |
| Tipos de cuantizacion | 4 bits (HT, este repo) y 5 bits (repo hermano ht5, aprox. 5 GB mayor); borrador de bloque en 4/8 bits mixto |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con LICENSE-DFlash2 adicional para el borrador de bloque) |
| Formato de pesos | `.hgn` (formato propio de halogen); no compatible con GGUF ni safetensors |

Desglose de artefactos del repositorio (41,0 GB en total, mayoritariamente la tabla de n-gramas):

| Fichero | Tamano |
|---|---|
| `qwen4-35b-a3b-ht4.hgn` | 18,4 GB (checkpoint) |
| `qwen4-35b-a3b-ht4-ngram.hgn` | 20,5 GB (tabla de n-gramas) |
| `qwen4-35b-a3b-drafter-v2.hgn` | 510 MB (cabeza de borrador) |
| `qwen4-35b-a3b-drafter-v1.hgn` | 56 MB (cabeza anterior) |
| `qwen4-35b-a3b-vision.hgn` | 893 MB (torre de vision opcional) |
| `qwen4-35b-a3b-dflash2-ht5-mixed.hgn` | 305 MB (borrador de bloque, 4/8 bits) |
| `qwen4-35b-a3b-dflash2-mixed.hgn` | 305 MB (borrador de bloque anterior) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B sigue el patron habitual de Qwen para MoE de razonamiento: tronco transformer con capas de atencion y capas de expertos enrutados, con 35B de parametros totales y 3B activos por token. La cuantizacion de peonist-ai almacena el tronco y los expertos enrutados como pesos trellis-coded de 4 bits (formato HT). No es un esquema post-training de cuantizacion generico, sino un formato empaquetado para el motor halogen, con una tabla de n-gramas que el modelo consulta en la capa 1 y que se lee desde disco mediante cache de ficheros, nunca residente en memoria.

Sobre el checkpoint se anaden componentes de decodificacion especulativa: una cabeza de borrador entrenada (v2, 510 MB) y un borrador de bloque DFlash2 de 305 MB en 4/8 bits que peonist-ai ha entrenado adicionalmente sobre el borrador de bloque anterior (activable con `HALOGEN_DRAFTER=block`). La model card indica que la tabla de n-gramas funciona como prompt lookup bajo muestreo manteniendo la distribucion de salida exacta. No se dispone de datos sobre volumen de tokens de entrenamiento del modelo base, composicion del dataset ni fases de RLHF/DPO.

## Capacidades

- Generacion de texto con dos modos de chat: con razonamiento (etiquetas think) y sin razonamiento, con niveles de `reasoning_effort` heredados de la plantilla del modelo base.
- Uso de herramientas: soporte de llamadas a herramientas (tool calling) funcional en el servidor halogen.
- Capacidad de imagen (vision) cuando se despliega `qwen4-35b-a3b-vision.hgn` junto al checkpoint y se activa `HALOGEN_VISION_TOWER=1`; sin el flag no se carga nada relacionado con imagenes.
- Decodificacion especulativa con cabeza de borrador entrenada hasta 8 streams simultaneos, y borrador de bloque DFlash2 como alternativa.
- Concurrencia de 17 a 64 streams decodificados en una sola pasada por defecto.
- Contexto de 262.144 tokens por defecto, ampliable a traves de la configuracion del pool KV.
- Servidor con API compatible con OpenAI en el puerto 8731, con id de modelo `halogen-qwen4-35b-a3b`.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue de un MoE de 35B en una sola maquina de consumo AMD: Strix Halo (Ryzen AI Max+ 395) con 128 GB permite servir este checkpoint con alrededor de 17 GiB de pesos fijados y 25 GiB reservados para el pool KV, un perfil inviable en GPUs de 24 GB con pesos de 16 bits.
- Asistentes de codigo en estacion de trabajo local: el modelo base Qwen4-35B-A3B incorpora razonamiento y tool calling, y las metricas de la model card se tomaron con prompts de codigo y conversaciones de agentes de 3.840 tokens, lo que indica un regimen de uso representativo para autocompletado y edicion asistida.
- Servicio de chat multiusuario con contexto largo: la concurrencia por defecto (hasta 64 streams, 436 tokens/s totales en greedy) y los 262.144 tokens de contexto permiten atender varias sesiones con historiales extensos sin partir el despliegue en varias instancias.
- Pipelines de agentes con herramientas: soporte nativo de tool calls y niveles de esfuerzo de razonamiento; el borrador de bloque DFlash2 reduce el coste de generacion en respuestas con alta redundancia de n-gramas (salida estructurada, JSON, plantillas).
- Analisis de imagenes y documentos escaneados: con la torre de vision activada (893 MB), el modelo puede recibir entradas de imagen dentro de las limitaciones documentadas por halogen.
- Prototipado e investigacion local de MoE: al combinarse con un backend kernel-level propio (ROCm, gfx1151) y medirse sin front-end HTTP, es un entorno util para experimentar con decodificacion especulativa y distribucion de expertos en hardware de consumo.
- Servicio en red interna con Docker/Podman: el contenedor expone una API compatible con OpenAI, lo que permite sustituir llamadas a APIs en la nube por un endpoint local en portatiles o mini-PCs con Strix Halo.

## Benchmarks y rendimiento

La model card no publica benchmarks academicos (MMLU, HumanEval, GSM8K) del modelo cuantizado. Si publica metricas de inferencia sobre una maquina Ryzen AI Max+ 395 (128 GB) con la imagen 0.22.0, cabeza de borrador activada, configuracion `HALOGEN_KV_SLOTS=64` y `HALOGEN_KV_POOL_POSITIONS=393216`, medidas sobre el socket del motor (sin front-end HTTP), con prompts de 3.840 tokens distintos por stream:

| Escenario | tok/s greedy | tok/s muestreo |
|---|---|---|
| Decodificacion, 1 stream | 161 | 134 |
| Decodificacion, 8 streams (total) | 238 | 219 |
| Decodificacion, 64 streams (total) | 436 | 408 |
| Prefill a 32k tokens | 3.300 | no disponible |

## Requisitos de hardware

- Hardware objetivo: exclusivamente APUs AMD Strix Halo (gfx1151) con ROCm configurado; no se han documentado rutas CUDA, Metal ni CPU.
- Memoria: el repositorio ocupa 41,0 GB en disco. En ejecucion, el servidor fija unos 17 GiB de pesos y reserva unos 25 GiB para el pool KV y memoria de trabajo; la cache de ficheros de la tabla de n-gramas (hasta 20,5 GB) va aparte. La maquina de referencia tiene 128 GB.
- Contexto y slots: con los valores por defecto (4 slots, 262.144 tokens) el consumo es menor; para 64 sesiones hay que fijar `HALOGEN_KV_SLOTS=64` y `HALOGEN_KV_POOL_POSITIONS=393216`, lo que exige el perfil de memoria de la maquina de 128 GB.
- Despliegue: contenedor `ghcr.io/peonist-ai/halogen-flash-server:0.25.0` (o >=0.22.0) con `--device /dev/kfd --device /dev/dri`, `--ipc=host` y `--ulimit memlock=-1:-1`; en Docker, cambiar `--group-add keep-groups` por `--group-add video --group-add render`.
- Descarga: `hf download peonist-ai/halogen-qwen4-35b-a3b-ht4` o arranque con `HALOGEN_DOWNLOAD=peonist-ai/halogen-qwen4-35b-a3b-ht4`, que baja checkpoint, tabla, borrador y tokenizer.
- GPU de consumo compatible: solo APUs de la familia Strix Halo (gfx1151); GPUs NVIDIA o Radeon discretas no estan soportadas segun la informacion disponible.
- Otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles, el formato `.hgn` no carga en esas herramientas.
- Latencia y throughput: ver tabla de benchmarks; el prefill a 32k tokens alcanza 3.300 tokens/s en la configuracion indicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| halogen-qwen4-35b-a3b-ht4 (este) | 35B totales / 3B activos, 4 bits | 262.144 tokens | `.hgn` + halogen | Apache-2.0 | Optimizado para Strix Halo; no portatil |
| halogen-qwen4-35b-a3b-ht5 | 35B totales / 3B activos, 5 bits | 262.144 tokens (por defecto del motor) | `.hgn` + halogen | Apache-2.0 | Aprox. 5 GB mayor, mas cercano al modelo original, halogen >=0.24.0 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors (segun modelo base) | no disponible | Requiere memoria y hardware compatibles con el formato original |
| Qwen3.8-Flash-Next y Qwen3.8-27B | no disponible | no disponible | `.hgn` + halogen | no disponible | Servidos por la misma imagen 0.25.0 de halogen; mencionados en la model card sin detalle |

## Limitaciones y advertencias

- Portabilidad nula: los pesos `.hgn` no cargan en transformers, vLLM ni llama.cpp; el widget de Hugging Face esta desactivado a proposito porque nada en el Hub puede cargar estos ficheros.
- Dependencia de hardware concreta: el servidor requiere GPU AMD gfx1151 (Strix Halo) con ROCm configurado; no hay descripcion de soporte para otras arquitecturas.
- Consumo de memoria: el perfil de 64 slots y 262.144 tokens necesita 128 GB de maquina; en configuraciones mas reducidas habra que bajar slots o posiciones de pool KV.
- Vision desactivada por defecto: sin `HALOGEN_VISION_TOWER=1` y el fichero de torre, no hay capacidades de imagen.
- Sesgos y alucinacion: la model card no documenta caracterizacion de sesgos ni tasas de alucinacion; al tratarse de una cuantizacion de 4 bits, cabe esperar cierta degradacion frente al modelo base, no cuantificada en la informacion disponible.
- Idiomas soportados: no disponible; no hay lista verificada de lenguas cubiertas.
- Licencias: Apache-2.0 para el checkpoint, con LICENSE-DFlash2 adicional para el borrador de bloque; hay que respetar ambas si se usa la decodificacion especulativa de bloque.
- Fallback de borrador: la version de la cabeza de borrador depende de la version del servidor (v2 para halogen >=0.22.4, v1 entre 0.22.0 y 0.22.3), lo que exige mantener alineados modelo y motor.
- Numero de descargas 0 y repo creado en diciembre de 2026 (con 37 likes): es una publicacion reciente, sin ecosistema de terceros ni validaciones independientes documentadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Variante 5 bits: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht5
- Motor de inferencia halogen: https://github.com/peonist-ai/halogen-flash-server
- Documentacion de configuracion del host: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- Documentacion de imagenes (vision): https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/images.md
- Imagen de contenedor: `ghcr.io/peonist-ai/halogen-flash-server:0.25.0`
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
