# vllm-sr/d3.1-nano-INT4

## Resumen

d3.1-nano-INT4 es la version cuantizada a int4 de d3.1-nano, un modelo de decision multimodal de 2,21B parametros (0,33B de ellos correspondientes al codificador de vision) desarrollado por el proyecto vllm-sr en el marco de Decision 3.0. No es un modelo generativo al uso: recibe un estado de entrada (texto o JSON, opcionalmente acompanado de imagenes y videos) junto con un conjunto de preguntas y devuelve, en una sola llamada, una probabilidad para cada respuesta posible en formato de eleccion multiple, si/no o puntuacion en escala. Este enfoque de "system-one" encaja en arquitecturas de enrutado semantico como vLLM Semantic Router, donde se necesita decidir rapidamente que modelo, herramienta o flujo debe atender una peticion.

La relevancia de esta variante concreta esta en el ahorro de memoria: los pesos pasan de 4,43 GB en el modelo base a 2,48 GB en disco, lo que facilita su despliegue en GPU con menos VRAM sin sacrificar apenas calidad (62,40 frente a 62,96 en el Jev Decision Index publico). La cuantizacion es W4A16 de solo pesos, generada con compresion `pack-quantized` de compressed-tensors a partir de suavizado AWQ y redondeo GPTQ, manteniendo las activaciones en BF16.

El modelo conserva las capacidades multimodales del original (lectura de multiples imagenes y videos a 2 fps), aunque no mejora latencia: de hecho es mas lento que el modelo base (49,0 ms frente a 38,9 ms de mediana en una peticion de texto con tres preguntas sobre una AMD Instinct MI300X) porque las capas int4 descomprimen sus pesos a BF16 en cada operacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder con capas de atencion lineal Gated DeltaNet y codificador de vision; arquitectura del modelo base d3.1-nano (tag `qwen3_5`) |
| Parametros totales | 2,21B (incluye 0,33B del codificador de vision) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 weight-only W4A16 (compressed-tensors `pack-quantized`): pesos int4 asimetricos con zero points en grupos de 32 y escalas BF16; activaciones en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (avisos de terceros en NOTICE) |
| Formato de pesos | safetensors (repositorio de 2,5 GB; 2,48 GB de pesos en disco) |

## Arquitectura y entrenamiento

d3.1-nano-INT4 hereda la arquitectura de d3.1-nano, un modelo de decision multimodal con un decoder que combina capas de atencion lineal Gated DeltaNet y un codificador de vision de 0,33B parametros. Sobre el modelo base (revision `2235850e`, correspondiente a la ejecucion del Decision Index) se aplica una cuantizacion de solo pesos en 150 proyecciones: pesos int4 asimetricos con zero points cada 32 elementos y escalas BF16, obtenidos mediante suavizado AWQ (escalas sensibles a activaciones plegadas en las normas previas y en `up_proj`) seguido de redondeo GPTQ. El codificador de vision, los embeddings, la cabeza de lectura y las proyecciones `in_proj_a` / `in_proj_b` de Gated DeltaNet permanecen como en el modelo original salvo donde se plegaron las escalas.

La calibracion se realizo con 512 prompts de texto del primer shard de entrenamiento de `tasksource-jev-typed-decisions`, sin peticiones de imagen ni video. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo no requiere unidades matriciales especiales para ejecutarse; las mediciones publicadas se hicieron sobre una AMD Instinct MI300X.

## Capacidades

- Clasificacion de decision en tres modalidades: eleccion entre opciones (`choice`), si/no (`noul`) y puntuacion en escala (`score`), devolviendo una probabilidad por cada opcion.
- Multiples preguntas en una sola llamada: las preguntas choice, si/no y score sobre el mismo input se responden conjuntamente, cada una con su propio forward pass sobre la entrada.
- Entrada de texto o JSON, opcionalmente acompanada de varias imagenes por peticion (PNG, JPEG o WebP, como rutas, URLs, objetos PIL o data URLs base64).
- Entrada de video: varios videos por peticion (MP4, WebM, MOV o MKV, como rutas, URLs, data URLs base64 o arrays de frames), leidos a 2 fotogramas por segundo.
- Todas las preguntas de una peticion ven todas las imagenes y videos adjuntos.
- Modelo de decision "system-one": no genera texto libre, sino distribuciones de probabilidad sobre respuestas candidatas.
- Soporte de tool calling y de agentes multi-paso: no disponible como capacidades nativas del modelo; su papel en pipelines de agentes es el de modulo de decision/enrutado.

## Casos de uso

- Enrutado semantico de peticiones: el modelo recibe el texto de la consulta y una pregunta de tipo choice con criterios por equipo o por modelo candidato (por ejemplo, `returns`, `billing`, `technical`) y devuelve la probabilidad de cada ruta, lo que permite construir un router de inferencia o de atencion al cliente sobre vLLM Semantic Router.
- Triaje de tickets de soporte: con una unica llamada se combinan preguntas de ruta, comprobaciones si/no (por ejemplo, "tiene recibo?") y una puntuacion de urgencia, lo que reduce el numero de invocaciones frente a encadenar clasificadores independientes.
- Verificacion documental con imagenes: el modelo lee recibos, facturas o albaranes adjuntos (varias imagenes por peticion) y responde preguntas si/no o de eleccion sobre su contenido, siendo adecuado para flujos de validacion de reclamaciones o devoluciones.
- Analisis de video para control de calidad: al leer videos a 2 fps admite preguntas de decision sobre clips (presencia de defectos, cumplimiento de protocolo, clasificacion de escenas), con resultados de 64,67% en Perception Test frente a 65,18% del modelo base.
- Filtrado previo en pipelines RAG: dado un fragmento y una pregunta, decidir si el contexto es relevante (si/no) o puntuar su utilidad antes de invocar un modelo generativo de mayor coste.
- Moderacion y cumplimiento: clasificar contenido textual o audiovisual en categorias de politica mediante preguntas choice con probabilidades calibradas, aprovechando que el modelo cabe en 2,48 GB de VRAM.
- Clasificacion zero-shot sin etiquetado previo: el pipeline declarado es `zero-shot-classification`, por lo que puede usarse para categorizar textos o imagenes con criterios definidos en tiempo de inferencia, sin reentrenamiento.

## Benchmarks y rendimiento

| Benchmark | d3.1-nano-INT4 | d3.1-nano (base) |
|---|---|---|
| Jev Decision Index 0.3, suite publica | 62,40 | 62,96 |
| Jev Decision Index, vision board 0.3 | 59,46 | 60,07 |
| Perception Test (validacion, 19.140 preguntas) | 64,67% | 65,18% |
| Coincidencia con la respuesta top del modelo base (283.159 preguntas) | 98,01% | - |
| Coincidencia con la respuesta top del modelo base en vision (12.210 preguntas) | 93,98% | - |
| Coincidencia con la respuesta top del modelo base en Perception Test | 94,78% | - |
| Latencia mediana, peticion de texto con 3 preguntas (MI300X) | 49,0 ms | 38,9 ms |
| Memoria de GPU tras carga (MI300X) | 2,48 GB | 4,43 GB |

En la suite publica del Decision Index se respondieron las 140.178 peticiones publicas, ninguna sin soporte, y todas las areas quedan a menos de 1,0 punto del modelo base. Las mediciones de latencia y memoria se realizaron en una unica AMD Instinct MI300X.

## Requisitos de hardware

- Memoria de GPU: 2,48 GB tras la carga segun la medicion del autor en una AMD Instinct MI300X; el repositorio ocupa 2,5 GB en disco.
- GPU recomendadas por el autor: AMD Instinct MI300X para las cifras publicadas; no se especifican requisitos de unidades matriciales especiales, por lo que en principio puede ejecutarse en GPU consumer con al menos ~3 GB de VRAM libre, aunque no hay mediciones publicadas en esas tarjetas.
- Cabe en GPU consumer: si, por tamano de pesos (2,48 GB); no se han publicado latencias en RTX 4090, RTX 3090 u otras tarjetas consumer.
- Opciones de despliegue: el modelo se distribuye para `transformers==5.17.0` con `compressed-tensors>=0.17`, `torch`, `torchvision`, `triton`, `pillow`, `opencv-python-headless`, `safetensors` y `accelerate`, y con kernels opcionales de `flash-linear-attention` para las capas de atencion lineal; la carga se hace mediante `d3q.load.load_d3`. No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 49,0 ms de mediana para una peticion de texto con tres preguntas en MI300X (38,9 ms en el modelo base); no se ha publicado throughput.
- Nota de rendimiento: la cuantizacion ahorra memoria, no tiempo; el autor recomienda d3.1-nano-FP8 cuando la prioridad es la velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d3.1-nano-INT4 | 2,21B (0,33B vision) | No disponible | Jev Decision Index 62,40; Perception Test 64,67% | Apache-2.0 | Hugging Face, 153 descargas |
| d3.1-nano | 2,21B (0,33B vision) | No disponible | Jev Decision Index 62,96; Perception Test 65,18% | Apache-2.0 | Hugging Face |
| d3.1-nano-FP8 | No disponible | No disponible | No disponible | Apache-2.0 (presumible, no confirmado) | Hugging Face; 3,36 GB en disco |
| Modelos comparables de clasificacion zero-shot | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados de otros modelos de decision multimodal comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo probabilidades sobre opciones, si/no o escalas; no sirve para tareas de generacion, resumen o dialogo abierto.
- La cuantizacion se calibro unicamente con 512 prompts de texto, sin peticiones de imagen ni video; el rendimiento en dominios visuales fuera de esa distribucion no esta medido.
- Perdida de calidad respecto al modelo base: 0,56 puntos en el Jev Decision Index, 0,61 en el vision board y 0,51 en Perception Test.
- Latencia superior al modelo base (49,0 ms frente a 38,9 ms) porque las capas int4 descomprimen pesos a BF16 en cada operacion; en cargas sensibles a latencia conviene usar la variante FP8.
- El recuento de parametros indicado por Hugging Face no esta verificado; no debe usarse para inferir el tamano de los pesos ni la VRAM.
- No hay informacion publicada sobre sesgos, idiomas soportados ni riesgo de alucinacion en la documentacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse los avisos de terceros recogidos en el archivo NOTICE.
- Requiere versiones concretas de dependencias (`transformers==5.17.0`, `compressed-tensors>=0.17`) y codigo personalizado (`custom_code`), lo que limita la portabilidad a otros runtimes.
- Las mediciones publicadas provienen de una unica GPU (AMD Instinct MI300X); el comportamiento en hardware NVIDIA u otras configuraciones no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vllm-sr/d3.1-nano-INT4
- Modelo base: https://huggingface.co/vllm-sr/d3.1-nano
- Variante FP8: https://huggingface.co/vllm-sr/d3.1-nano-FP8
- Dataset de calibracion: https://huggingface.co/datasets/tasksource/tasksource-jev-typed-decisions
- Proyecto vLLM Semantic Router: https://vllm-sr.ai/
