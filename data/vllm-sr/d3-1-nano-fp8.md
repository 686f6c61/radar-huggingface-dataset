# vllm-sr/d3.1-nano-FP8

## Resumen

d3.1-nano-FP8 es la version cuantizada en FP8 de d3.1-nano, un modelo de decision multimodal de 2,21 mil millones de parametros (incluido un codificador visual de 0,33 B) desarrollado por vllm-sr dentro de la familia Decision 3.0. No es un modelo generativo al uso: recibe una entrada (texto o JSON, opcionalmente con imagenes y videos) y una bateria de preguntas de tipo eleccion, si/no o puntuacion, y devuelve en una sola llamada una probabilidad para cada respuesta. La cuantizacion FP8 W8A8 reduce el peso en disco de 4,43 GB a 3,36 GB y la memoria en GPU de 4,57 GB a 3,50 GB, manteniendo practicamente intacto el rendimiento del modelo original.

Su relevancia actual radica en que ofrece inferencia de bajo coste para tareas de enrutamiento, clasificacion zero-shot y decision estructurada sobre entradas multimodales, con una arquitectura hibrida que combina atencion lineal (Gated DeltaNet) y un codificador visual, pensada para entornos de produccion como el runtime de vLLM Semantic Router. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas Gated DeltaNet (atencion lineal) y codificador visual; modelo de decision system-one |
| Parametros totales | 2.213.241.664 (2,21 B), incluidos 0,33 B del codificador visual |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 W8A8 (compressed-tensors `float-quantized`, FP8_DYNAMIC): pesos E4M3 con una escala BF16 por canal de salida y activaciones cuantizadas a FP8 por token en tiempo de ejecucion |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

d3.1-nano-FP8 es la cuantizacion de d3.1-nano en la revision `2235850e` (los pesos de su ejecucion Decision Index). La cuantizacion afecta a 114 proyecciones del decodificador; las proyecciones de entrada de Gated DeltaNet, la torre de vision, los embeddings y la readout se mantienen tal como se publicaron. No se emplearon datos de calibracion: las escalas de peso se derivan de los propios pesos y las de activacion se calculan por peticion.

El modelo base combina capas de atencion lineal Gated DeltaNet con un codificador visual y una readout de decision que produce probabilidades por opcion. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion no esta disponible. Como innovacion destacable, el modelo responde varias preguntas (Choice, Yes/No, Score) sobre la misma entrada en una sola llamada, cada una con su propia pasada forward y su probabilidad por opcion. Existe soporte opcional para kernels GPU rapidos de atencion lineal mediante `flash-linear-attention`.

## Capacidades

- Clasificacion zero-shot y decision estructurada: preguntas de tipo eleccion (Choice), si/no (Yes/No, tipo `noul` en la API) y puntuacion (Score), devolviendo probabilidad para cada opcion.
- Multiples preguntas en una sola llamada sobre la misma entrada, cada una con su pasada forward independiente.
- Entrada de texto o JSON.
- Entrada multimodal: varias imagenes por peticion (PNG, JPEG, WebP) como rutas, URLs, imagenes PIL o data URLs base64; todas las preguntas de la peticion ven todas las imagenes.
- Entrada de video: varios videos por peticion (MP4, WebM, MOV, MKV) como rutas, URLs, data URLs base64 o arrays de fotogramas, leidos a 2 fotogramas por segundo.
- No es un modelo generativo de texto libre: no se documenta generacion de texto, codigo, matematicas ni tool calling.
- No se documenta soporte de agentes, modo thinking ni audio.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket (y adjuntos si los hay) y responde con una pregunta Choice entre equipos (returns, billing, technical) y una pregunta Score de urgencia, todo en una llamada. Es adecuado porque devuelve probabilidades calibradas por opcion en lugar de texto libre.
- Clasificacion zero-shot de documentos con imagenes: por ejemplo, verificar si un recibo adjunto lista un producto concreto mediante una pregunta Yes/No, aprovechando que la torre de vision procesa varias imagenes por peticion.
- Moderacion y filtrado de contenido en pipelines de ingestion: preguntas Yes/No sobre texto o JSON para decidir si una entrada cumple una politica, con umbral sobre la probabilidad devuelta.
- Analisis de video de vigilancia o revision de contenido: lectura a 2 fps de varios videos por peticion para responder preguntas de presencia o categoria, con el rendimiento medido en Perception Test (65,21 %).
- Enrutamiento semantico en infraestructura LLM: integrado en el runtime de vLLM Semantic Router, decide a que modelo o ruta enviar cada peticion; la cuantizacion FP8 reduce la latencia a 35,3 ms medianos por peticion con 64 preguntas en una H200.
- Encuestas y scoring automatizado: preguntas Score con criterios ordenados (por ejemplo, Routine/Soon/Today) para priorizar colas de trabajo o evaluar calidad de forma consistente.
- Extraccion de decisiones en formularios JSON: dado un JSON de pedido o incidencia, responder varias preguntas Choice y Yes/No en una sola llamada para poblar campos de decision aguas abajo.

## Benchmarks y rendimiento

| Benchmark | d3.1-nano-FP8 | d3.1-nano | Notas |
|---|---|---|---|
| Jev Decision Index 0.3 (suite publica) | 62,88 | 62,96 | 140.178 peticiones publicas respondidas, ninguna no soportada; coincidencia de respuesta top en el 99,02 % de 283.159 preguntas; todas las areas a menos de 0,4 puntos |
| Jev Decision Index vision board 0.3 | 59,96 | 60,07 | Coincidencia de respuesta top en el 96,82 % de 12.210 preguntas |
| Perception Test (validacion) | 65,21 % | 65,18 % | 19.140 preguntas; coincidencia de respuesta top en el 97,64 % |
| Latencia (64 preguntas, 1x H200) | 35,3 ms medianos por peticion | 60,3 ms medianos por peticion | 0,59x la latencia de d3.1-nano en el runtime de vLLM Semantic Router con el forward reproducido como grafo |
| Memoria en GPU tras carga | 3,50 GB | 4,57 GB | Mismo runtime y misma GPU |

La ganancia de velocidad procede de los kernels fusionados que el runtime ejecuta para paquetes cuantizados; con kernels exactos unicamente, FP8 iguala el tiempo de d3.1-nano a este tamano.

## Requisitos de hardware

- Unidades de matriz FP8 obligatorias: AMD Instinct MI300 / MI350 o NVIDIA con compute capability 8.9 o superior. Medido en una NVIDIA H200 y una AMD Instinct MI300X.
- Memoria en GPU tras carga: 3,50 GB en el runtime de vLLM Semantic Router (frente a 4,57 GB de d3.1-nano).
- Pesos en disco: 3,36 GB (frente a 4,43 GB de d3.1-nano).
- Cabe en GPU de consumo con soporte FP8 nativo (compute capability 8.9, por ejemplo RTX 4090/L40S), aunque la model card solo reporta mediciones en H200 y MI300X.
- Despliegue: runtime de vLLM Semantic Router con kernels fusionados; tambien carga via `transformers==5.17.0` y `compressed-tensors>=0.17` con el cargador `d3q.load.load_d3` incluido en el repositorio. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia: 35,3 ms medianos por peticion con 64 preguntas en una H200. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d3.1-nano-FP8 | 2,21 B | No disponible | Jev Decision Index 62,88; Perception Test 65,21 %; 35,3 ms/peticion (H200) | Apache-2.0 | Hugging Face |
| d3.1-nano | 2,21 B | No disponible | Jev Decision Index 62,96; Perception Test 65,18 %; 60,3 ms/peticion (H200) | Apache-2.0 | Hugging Face |
| Otros modelos de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada es frente a su modelo base d3.1-nano, del que hereda arquitectura y rendimiento con menor huella de memoria y menor latencia en el runtime con kernels fusionados.

## Limitaciones y advertencias

- Requiere hardware con unidades de matriz FP8 (compute capability 8.9+ o AMD MI300/MI350); no funciona en GPUs anteriores sin ese soporte.
- No es un modelo generativo: solo responde preguntas de eleccion, si/no o puntuacion; no se documenta generacion de texto libre, codigo ni tool calling.
- La ganancia de latencia depende de los kernels fusionados del runtime de vLLM Semantic Router; con kernels exactos, FP8 no es mas rapido que d3.1-nano a este tamano.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto; esa informacion no esta disponible en la model card.
- Riesgo de alucinacion no evaluado en la informacion disponible; al devolver probabilidades por opcion, conviene fijar umbrales de confianza en produccion.
- Licencia Apache-2.0 permite uso comercial, pero existen avisos de terceros en el fichero NOTICE que deben revisarse.
- El modelo tiene 4 descargas y 0 likes en el Hub en el momento de la consulta; su adopcion y soporte comunitario son muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vllm-sr/d3.1-nano-FP8
- Modelo base: https://huggingface.co/vllm-sr/d3.1-nano
- Avisos de terceros: https://huggingface.co/vllm-sr/d3.1-nano-FP8/blob/main/NOTICE
