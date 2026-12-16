# vllm-sr/d3.1-nano-INT4

## Resumen

d3.1-nano-INT4 es la version cuantizada a int4 de d3.1-nano, un modelo de decision multimodal de 2,21B parametros (incluidos 0,33B del codificador de vision) desarrollado por vllm-sr dentro de la familia Decision 3.0. No es un generador de texto al uso: recibe un estado de entrada (texto o JSON, opcionalmente acompanado de imagenes y videos) junto con un conjunto de preguntas tipadas (eleccion entre opciones, si/no o puntuacion en una escala) y devuelve, en una sola llamada, una probabilidad para cada respuesta posible.

La relevancia de esta variante esta en el ahorro de memoria: pasa de 4,43 GB de pesos en el modelo base a 2,48 GB, manteniendo practicamente el mismo rendimiento en el Jev Decision Index publico (62,40 frente a 62,96) y coincidiendo con la respuesta principal del modelo base en el 98,01% de sus 283.159 preguntas. La cuantizacion es W4A16 weight-only con compresion en grupos de 32 y escalas BF16, de modo que las activaciones permanecen en BF16.

El modelo esta pensado para arquitecturas de "system one": clasificacion rapida y determinista de decisiones sobre entradas multimodales, con soporte de multiples imagenes y videos por peticion, bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con capas de atencion lineal Gated DeltaNet y torre de vision; decodificador cuantizado a int4 |
| Parametros totales | 2,21B (incluye 0,33B del codificador de vision) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 weight-only W4A16 (compressed-tensors `pack-quantized`): pesos int4 asimetricos con zero points en grupos de 32 y escalas BF16; AWQ smoothing seguido de redondeo GPTQ; activaciones en BF16; 150 proyecciones cuantizadas |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), con codigo personalizado (`custom_code`) |

Datos adicionales: modelo base vllm-sr/d3.1-nano en revision `2235850e`; datos de calibracion de 512 prompts de texto del primer shard de train de tasksource-jev-typed-decisions (sin peticiones de imagen ni video); tamano del repo 2,5 GB; pesos en disco 2,48 GB (frente a 4,43 GB del base y 3,36 GB de la variante FP8).

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de d3.1-nano: un transformer multimodal con capas de atencion lineal del tipo Gated DeltaNet (las proyecciones `in_proj_a` e `in_proj_b` de estas capas no se cuantizan) y una torre de vision de 0,33B parametros que se mantiene sin cambios respecto al modelo base. El proceso de cuantizacion parte de AWQ smoothing, con escalas conscientes de activacion plegadas en las normas previas y en `up_proj`, seguido de redondeo GPTQ sobre 150 proyecciones del decodificador. El resultado son pesos int4 asimetricos con zero points en grupos de 32 y escalas en BF16, mientras que las activaciones se mantienen en BF16.

La calibracion se realizo exclusivamente con 512 prompts de texto, sin datos de imagen ni video, lo que conviene tener en cuenta al evaluar el comportamiento en tareas visuales. El modelo no genera texto libre: cada pregunta se responde mediante su propia pasada hacia delante sobre la entrada, produciendo una distribucion de probabilidad sobre las opciones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificacion zero-shot con tres tipos de pregunta: eleccion entre opciones (choice), si/no (noul) y puntuacion en escala (score).
- Respuesta conjunta de multiples preguntas sobre la misma entrada en una sola llamada, con una probabilidad por cada opcion.
- Entrada de texto o JSON, con soporte opcional de imagenes y videos.
- Vision multimodal: multiples imagenes por peticion en formato PNG, JPEG o WebP, pasadas como rutas locales, URLs, imagenes PIL o data URLs base64; todas las preguntas de la peticion ven todas las imagenes.
- Video multimodal: multiples videos por peticion en MP4, WebM, MOV o MKV, como rutas, URLs, data URLs base64 o arrays de fotogramas, leidos a 2 fotogramas por segundo.
- Modelo de decision "system one": no es un modelo conversacional ni genera texto libre.
- No dispone de tool calling, modo de razonamiento explicito ni capacidades de audio segun la informacion disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: con una pregunta de tipo choice sobre el estado del ticket, el modelo asigna cada solicitud a un equipo (devoluciones, facturacion, tecnico) en una sola llamada, combinando varias preguntas de enrutado, comprobacion y urgencia sobre el mismo texto.
- Triaje de solicitudes con evidencia visual: el cliente adjunta una foto del producto danado o del recibo; el modelo responde simultaneamente si hay recibo, que equipo debe atender el caso y con que urgencia, usando multiples imagenes por peticion.
- Moderacion y filtrado de contenido: preguntas de tipo si/no sobre textos o imagenes permiten construir clasificadores binarios sin entrenamiento adicional, con una probabilidad calibrada por decision.
- Analisis de video para control de calidad: lectura de videos a 2 fps para responder preguntas de si/no o de eleccion sobre eventos concretos (por ejemplo, si aparece un defecto en la linea de produccion), con multiples videos por peticion.
- Puntuacion automatica de calidad o riesgo: preguntas de tipo score con criterios ordenados (rutina, pronto, hoy) permiten priorizar colas de trabajo o evaluar la gravedad de incidencias.
- Extraccion de decisiones estructuradas en pipelines de datos: al aceptar JSON como estado de entrada, el modelo puede integrarse en un pipeline que envia registros y recibe probabilidades por campo, util para anotacion asistida o enriquecimiento de datasets.
- Despliegue en entornos con VRAM limitada: con 2,48 GB de pesos, es adecuado para servir clasificacion multimodal en GPUs de gama media o en instancias donde el modelo base de 4,43 GB no cabe junto a otros servicios.

## Benchmarks y rendimiento

| Benchmark | d3.1-nano-INT4 | d3.1-nano (base) |
|---|---|---|
| Jev Decision Index 0.3 (suite publica) | 62,40 | 62,96 |
| Jev Decision Index vision board 0.3 | 59,46 | 60,07 |
| Perception Test (validacion, 19.140 preguntas) | 64,67% | 65,18% |
| Coincidencia con la respuesta principal del base (283.159 preguntas) | 98,01% | — |
| Coincidencia en vision board (12.210 preguntas) | 93,98% | — |
| Coincidencia en Perception Test | 94,78% | — |

Todas las cifras se midieron con el kit oficial en una AMD Instinct MI300X. En el Jev Decision Index publico se respondieron las 140.178 peticiones publicas, ninguna sin soporte, y todas las areas quedan a menos de 1,0 punto del modelo base.

Latencia medida en una AMD Instinct MI300X para una peticion de texto con tres preguntas: 49,0 ms de mediana en INT4 frente a 38,9 ms en el modelo base. La cuantizacion ahorra memoria, no tiempo: las capas int4 desempaquetan los pesos a BF16 en cada producto. Para velocidad se recomienda la variante d3.1-nano-FP8.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,48 GB de pesos en GPU tras la carga (frente a 4,43 GB del modelo base y 3,36 GB de la variante FP8), medido en una AMD Instinct MI300X.
- No requiere unidades matriciales especiales.
- GPU recomendadas: el modelo se midio en AMD Instinct MI300X; por su huella de memoria es compatible con GPUs consumer de gama media y alta, aunque no se publican mediciones especificas en RTX 4090 u otras.
- Cabe en GPU consumer: si, dado el tamano de pesos de 2,48 GB, aunque no hay datos publicados de rendimiento en esas tarjetas.
- Opciones de despliegue: la model card documenta carga mediante `d3q.load.load_d3` con transformers 5.17.0, compressed-tensors >= 0.17, torch, torchvision, triton, pillow, opencv-python-headless, safetensors y accelerate; `flash-linear-attention` es opcional para kernels rapidos de atencion lineal. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 49,0 ms de mediana para una peticion de texto con tres preguntas en MI300X. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Pesos en disco | Jev Decision Index 0.3 | Licencia |
|---|---|---|---|---|
| d3.1-nano-INT4 | 2,21B | 2,48 GB | 62,40 | Apache-2.0 |
| d3.1-nano-FP8 | 2,21B | 3,36 GB | No disponible | Apache-2.0 |
| d3.1-nano | 2,21B | 4,43 GB | 62,96 | Apache-2.0 |

No se dispone de datos de modelos comparables de otras familias en la informacion proporcionada. La comparativa natural es con las otras dos variantes de la misma familia: INT4 reduce la memoria un 44% respecto al base a cambio de una perdida de 0,56 puntos en el indice publico y de un aumento de latencia de 38,9 ms a 49,0 ms; FP8 se situa en un punto intermedio de memoria y esta orientada a velocidad.

## Limitaciones y advertencias

- La cuantizacion se calibro solo con 512 prompts de texto, sin imagenes ni videos; el rendimiento en dominios visuales puede degradarse respecto al modelo base (vision board 59,46 frente a 60,07; Perception Test 64,67% frente a 65,18%).
- La cuantizacion ahorra memoria pero no tiempo: la latencia mediana empeora de 38,9 ms a 49,0 ms en MI300X. Para despliegues sensibles a latencia se recomienda la variante FP8.
- Es un modelo de decision, no un generador: no produce texto libre ni mantiene conversaciones; las respuestas son probabilidades sobre opciones predefinidas.
- No hay informacion publicada sobre sesgos, idiomas soportados ni longitud de contexto; la evaluacion multilingue no esta documentada.
- Riesgo de alucinacion no aplicable en el sentido habitual (no genera texto), pero las probabilidades de decision pueden estar mal calibradas en dominios fuera de la distribucion de calibracion.
- Restricciones de licencia: Apache-2.0 permite uso comercial; deben respetarse los avisos de terceros incluidos en el fichero NOTICE.
- El modelo requiere codigo personalizado (`custom_code`) y versiones concretas de dependencias (transformers 5.17.0, compressed-tensors >= 0.17), lo que puede complicar su integracion en stacks estandar.
- No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; la carga se realiza mediante el cargador propio `d3q.load.load_d3`.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de comunidad ni de pruebas independientes.

## Enlaces

- Hugging Face: https://huggingface.co/vllm-sr/d3.1-nano-INT4
- Modelo base: https://huggingface.co/vllm-sr/d3.1-nano
- Variante FP8: https://huggingface.co/vllm-sr/d3.1-nano-FP8
- Dataset de calibracion: https://huggingface.co/datasets/tasksource/tasksource-jev-typed-decisions
- Aviso de terceros: https://huggingface.co/vllm-sr/d3.1-nano-INT4/blob/main/NOTICE
