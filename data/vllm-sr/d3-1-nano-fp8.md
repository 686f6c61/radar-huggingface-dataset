# vllm-sr/d3.1-nano-FP8

## Resumen

d3.1-nano-FP8 es la version cuantizada a FP8 de d3.1-nano, un modelo de decision multimodal de 2,21 mil millones de parametros desarrollado por vllm-sr dentro de la familia Decision 3.0. No es un modelo generativo al uso: recibe una entrada (texto o JSON, opcionalmente acompanada de imagenes o videos) junto con un conjunto de preguntas y devuelve una probabilidad para cada respuesta posible, cubriendo tres tipos de decision: eleccion entre opciones, si/no y puntuacion en una escala.

La relevancia de esta variante esta en la eficiencia: mantiene el comportamiento del modelo base (indice Jev Decision Index 0.3 de 62,88 frente a 62,96 del original) mientras reduce el peso en disco de 4,43 GB a 3,36 GB y la memoria en GPU de 4,57 GB a 3,50 GB, con una latencia de 35,3 ms por peticion frente a 60,3 ms en un NVIDIA H200. Esta pensado para su uso como clasificador y enrutador dentro de runtimes de inferencia como vLLM Semantic Router.

La cuantizacion es FP8 W8A8 mediante compressed-tensors, con pesos E4M3 y una escala BF16 por canal de salida, y activaciones cuantizadas por token en tiempo de ejecucion. Requiere unidades matriciales FP8 (AMD Instinct MI300/MI350 o NVIDIA con compute capability 8.9 o superior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con capas de atencion lineal Gated DeltaNet y torre de vision; codigo personalizado (`custom_code`) |
| Parametros totales | 2.213.241.664 (2,21B), incluidos 0,33B del codificador de vision |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 W8A8 (compressed-tensors `float-quantized`, FP8_DYNAMIC): pesos E4M3 con escala BF16 por canal de salida y activaciones FP8 por token; 114 proyecciones cuantizadas |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (avisos de terceros en NOTICE) |
| Formato de pesos | safetensors (repo de 3,4 GB; 3,36 GB de pesos en disco) |

## Arquitectura y entrenamiento

El modelo parte de vllm-sr/d3.1-nano en la revision `2235850e` (los pesos de su ejecucion Decision Index). La arquitectura combina un decodificador con proyecciones cuantizadas a FP8 y capas de atencion lineal Gated DeltaNet, ademas de una torre de vision heredada sin cambios del modelo base. En la cuantizacion se convierten 114 proyecciones del decodificador; quedan sin cuantizar las proyecciones de entrada de Gated DeltaNet, la torre de vision, los embeddings y la etapa de readout.

No se empleo datos de calibracion: las escalas de los pesos se derivan de los propios pesos y las de las activaciones se calculan en cada peticion. El modelo no genera texto libre; para cada pregunta ejecuta un forward pass sobre la entrada y produce una distribucion de probabilidad sobre las opciones, lo que permite responder varias preguntas (Choice, Yes/No y Score) en una sola llamada. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificacion zero-shot con tres tipos de decision: eleccion entre varias opciones (Choice), si/no (Yes/No, denominado `noul` en la API) y puntuacion en escala (Score).
- Respuesta a multiples preguntas sobre la misma entrada en una sola llamada, cada una con su propio forward pass y una probabilidad por opcion.
- Entrada de texto o JSON.
- Entrada multimodal: varias imagenes por peticion (PNG, JPEG, WebP) como rutas, URLs, imagenes PIL o data URLs base64; todas las preguntas de la peticion ven todas las imagenes.
- Entrada de video: varios videos por peticion (MP4, WebM, MOV, MKV) como rutas, URLs, data URLs base64 o arrays de fotogramas, leidos a 2 fotogramas por segundo.
- Modelo de "system-one": decision rapida en un unico paso, sin razonamiento multi-turno ni generacion de texto.
- No dispone de tool calling, soporte de agentes ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de peticiones en atencion al cliente: con preguntas de tipo Choice se asigna cada ticket a un equipo (devoluciones, facturacion, tecnico) devolviendo una probabilidad por destino, lo que permite aplicar umbrales de confianza y escalar los casos ambiguos.
- Clasificacion de documentos con evidencia visual: al aceptar varias imagenes por peticion, puede verificar si un recibo o una factura contiene un producto concreto y combinar esa respuesta con preguntas de texto en la misma llamada.
- Moderacion y filtrado de contenido: preguntas Yes/No sobre texto e imagenes permiten construir un filtro binario con probabilidad asociada, util para decidir si un contenido pasa a revision humana.
- Analisis de video para control de calidad: con lectura a 2 fps y preguntas de tipo Score o Yes/No, puede evaluar grabaciones de procesos industriales o de vigilancia y priorizar los segmentos que requieren atencion.
- Enrutador semantico en infraestructura de inferencia: es el caso de uso declarado por el autor, integrado en el runtime de vLLM Semantic Router, donde decide a que modelo o ruta enviar cada peticion con latencia de decenas de milisegundos.
- Triaje de urgencia en soporte: una pregunta de tipo Score con criterios ordenados (rutina, pronto, hoy) asigna prioridad a cada solicitud, combinable con preguntas de enrutamiento en la misma llamada.
- Extraccion de senales estructuradas para pipelines de datos: sobre entradas JSON, responde preguntas de si/no y eleccion para etiquetar registros a gran escala sin generar texto.

## Benchmarks y rendimiento

| Benchmark | d3.1-nano-FP8 | d3.1-nano | Notas |
|---|---|---|---|
| Jev Decision Index 0.3 (suite publica) | 62,88 | 62,96 | 140.178 peticiones publicas respondidas, ninguna sin soporte; misma respuesta top en el 99,02% de 283.159 preguntas; todas las areas a menos de 0,4 puntos |
| Jev Decision Index vision board 0.3 | 59,96 | 60,07 | Misma respuesta top en el 96,82% de 12.210 preguntas |
| Perception Test (validacion) | 65,21% | 65,18% | 19.140 preguntas, medida en la misma maquina (MI300X); misma respuesta top en el 97,64% |
| Latencia por peticion (64 preguntas, H200, vLLM Semantic Router) | 35,3 ms (mediana) | 60,3 ms (mediana) | 0,59x la latencia del modelo base, con el forward reproducido como grafo |
| Memoria en GPU tras carga | 3,50 GB | 4,57 GB | Mismo runtime y misma GPU |

La mejora de velocidad procede de los kernels fusionados que el runtime ejecuta para paquetes cuantizados; con kernels exactos unicamente, el modelo FP8 iguala el tiempo del modelo base a este tamano.

## Requisitos de hardware

- VRAM estimada: 3,50 GB de memoria en GPU tras la carga en el runtime de vLLM Semantic Router; pesos en disco de 3,36 GB.
- Unidades matriciales FP8 obligatorias: AMD Instinct MI300 / MI350 o NVIDIA con compute capability 8.9 o superior (Ada Lovelace, Hopper, Blackwell). Las mediciones publicadas se hicieron en un NVIDIA H200 y un AMD Instinct MI300X.
- No cabe en GPUs consumer sin soporte FP8 nativo; en tarjetas Ampere o anteriores la cuantizacion FP8 no es ejecutable de forma nativa.
- Opciones de despliegue: runtime de vLLM Semantic Router (donde se midieron latencia y memoria), carga directa con `transformers==5.17.0` y `compressed-tensors>=0.17` mediante el modulo `d3q.load.load_d3` incluido en el repo; `flash-linear-attention` es opcional para kernels GPU rapidos de las capas de atencion lineal.
- Latencia: 35,3 ms por peticion (mediana) con 64 preguntas en un H200.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d3.1-nano-FP8 | 2,21B (0,33B vision) | No disponible | Jev Decision Index 0.3: 62,88; Perception Test: 65,21% | Apache-2.0 | Hugging Face (vllm-sr/d3.1-nano-FP8) |
| d3.1-nano | 2,21B (0,33B vision) | No disponible | Jev Decision Index 0.3: 62,96; Perception Test: 65,18% | Apache-2.0 | Hugging Face (vllm-sr/d3.1-nano) |
| Modelos clasificadores zero-shot de proposito general | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos publicados es frente al modelo base d3.1-nano, del que esta variante es una cuantizacion: pierde 0,08 puntos en el indice publico y 0,11 en el tablero de vision, a cambio de un 24% menos de peso en disco, un 23% menos de memoria en GPU y una latencia un 41% menor en el runtime medido. No se dispone de datos de benchmarks frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones multi-turno; solo responde preguntas con probabilidades.
- Requiere hardware con unidades matriciales FP8; en GPUs sin compute capability 8.9 o superior no puede ejecutarse de forma nativa.
- La ganancia de velocidad depende de los kernels fusionados del runtime de vLLM Semantic Router; con kernels exactos, el rendimiento iguala al del modelo base.
- Los pesos de la torre de vision, los embeddings, las proyecciones de entrada de Gated DeltaNet y el readout no estan cuantizados, por lo que el ahorro de memoria es parcial.
- La cuantizacion introduce una perdida pequena pero medible de fidelidad: 0,98% de preguntas con respuesta top distinta en el indice publico y 3,18% en el tablero de vision.
- No hay informacion disponible sobre sesgos, idiomas soportados, riesgo de alucinacion en las respuestas de clasificacion ni longitud de contexto.
- El modelo se distribuye con codigo personalizado (`custom_code`) y requiere versiones concretas de dependencias (`transformers==5.17.0`, `compressed-tensors>=0.17`), lo que puede complicar la integracion en entornos fijados a otras versiones.
- La licencia Apache-2.0 permite uso comercial, pero incluye avisos de terceros en el fichero NOTICE que deben conservarse.
- El numero de descargas (76) y de likes (0) indica una adopcion muy limitada, por lo que el soporte de la comunidad y la validacion independiente son escasos.

## Enlaces

- Hugging Face: https://huggingface.co/vllm-sr/d3.1-nano-FP8
- Modelo base: https://huggingface.co/vllm-sr/d3.1-nano
- Repositorio de codigo y pesos: https://huggingface.co/vllm-sr/d3.1-nano-FP8/tree/main (incluye `d3q/load.py`, `NOTICE` y `assets/`)
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
