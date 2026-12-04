# Prakani-Harness/prakani-router-1.0

## Resumen

Prakani Router 1.0 es un enrutador de LLM (LLM router) desarrollado por Prakani-Harness (organizacion artelligence.ai, autor Vijay Mariapan). No es un modelo generativo al uso: su funcion es decidir, para cada consulta entrante, cual de los cuatro modelos de un pool fijo debe responder, optimizando el equilibrio entre precision y coste. Se distribuye como un adaptador LoRA (PEFT) sobre el modelo base vllm-sr/d3-mini, junto con un conjunto de regresiones ridge entrenadas sobre embeddings de google/embeddinggemma-2.

El modelo resuelve un problema de infraestructura: en produccion con varios LLM disponibles a distintos precios, enviar todas las consultas al modelo mas caro es ineficiente, y enviarlas todas al mas barato degrada la calidad. Prakani Router 1.0 estima la probabilidad de acierto de cada modelo del pool y aplica una penalizacion lineal por coste (factor 45) para seleccionar el candidato con mejor relacion calidad-precio. El pool incluye deepseek/deepseek-v4-flash, google/gemma-4-31b-it, deepseek/deepseek-v4.1-flash y google/gemini-3.8-flash.

El repositorio es pequeno (0,1 GB) y la licencia es Apache 2.0. La relevancia actual reside en el interes creciente por el enrutamiento economico de consultas en sistemas multi-modelo y por su evaluacion publica en RouterArena, un benchmark especifico de enrutadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r 16, alpha 32) sobre el backbone de texto de vllm-sr/d3-mini, con readout de 255 vias entrenado; mas regresiones ridge sobre embeddings de google/embeddinggemma-2 |
| Parametros totales | no disponible (el adaptador LoRA y las ridges ocupan 0,1 GB en el repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter.safetensors, ridges.safetensors) y router.json |

## Arquitectura y entrenamiento

El enrutador combina dos senales. La primera es un fine-tune LoRA del modelo vllm-sr/d3-mini que formula una pregunta binaria por cada modelo del pool ("Will the language model X answer this query correctly?"), obteniendo una probabilidad de acierto por candidato. La segunda son regresiones ridge entrenadas sobre embeddings de google/embeddinggemma-2, que aportan tanto una estimacion de score como de coste por modelo. La prediccion final de P(correct) es la media de ambas senales, y la decision se toma maximizando P(correct) menos 45 veces el coste predicho.

Existe ademas una regla previa: las consultas con opciones alfabeticas se envian primero a typesafe/jev-1.14 via OpenRouter Decisions API, y si su probabilidad maxima es igual o superior a 0,85, esa eleccion prevalece sobre el enrutador. Los pesos del adaptador incluyen todas las proyecciones del backbone de texto y un readout de 255 vias.

El entrenamiento uso 5.587 items de benchmarks publicos (opcion multiple, matematicas, lectura, respuesta corta, traduccion y un conjunto dificil de Omni-MATH, MathArena, TheoremQA, SuperGPQA, BBEH y puzzles de Lichess), cada uno respondido por todos los modelos del pool y calificado. Se eliminaron items que coincidian exacta o casi exactamente con prompts de RouterArena, y no se uso dato alguno de RouterArena para entrenar, ajustar ni seleccionar; todas las decisiones se tomaron sobre una particion de validacion propia.

## Capacidades

- Enrutamiento de consultas entre cuatro LLM de un pool fijo, con estimacion de probabilidad de acierto por modelo.
- Optimizacion conjunta de precision y coste mediante la regla P(correct) - 45 x coste predicho.
- Deteccion de consultas con opciones alfabeticas y derivacion a un clasificador externo (typesafe/jev-1.14) con umbral de confianza 0,85.
- Estimacion de coste por consulta y modelo a partir de embeddings.
- Prediccion por lotes mediante la clase ArmScorer del repositorio oficial.
- No genera texto: no es un modelo de chat, codigo ni razonamiento; su salida es la seleccion de un modelo del pool.
- Capacidades multilingues: no disponible (no se documentan).

## Casos de uso

- Enrutamiento en produccion multi-modelo: el enrutador decide por consulta si conviene un modelo economico (deepseek-v4-flash) o uno mas capaz (gemini-3.8-flash), reduciendo el coste medio sin renunciar a la precision en consultas dificiles.
- Control de presupuesto en APIs de terceros: con una estimacion de coste por consulta, permite fijar el factor de penalizacion (45 en la configuracion publicada) para ajustar el punto de equilibrio calidad-coste segun el presupuesto.
- Atencion al cliente automatizada: las consultas simples se derivan a modelos baratos y las complejas a modelos de mayor capacidad, manteniendo la calidad percibida con menor gasto por conversacion.
- Pipelines de evaluacion y benchmarking: el componente ArmScorer puede usarse para medir la probabilidad de acierto de cada modelo del pool sobre un conjunto de consultas propio antes de fijar una politica de enrutamiento.
- Sistemas de preguntas con opciones: la regla de derivacion a typesafe/jev-1.14 con umbral 0,85 resulta adecuada para examenes, encuestas o tests de opcion multiple donde la confianza del clasificador es alta.
- Investigacion sobre enrutamiento economico: su evaluacion publica en RouterArena y su separacion entre senal LoRA y senal ridge facilitan reproducir y comparar estrategias de enrutamiento.
- Reduccion de latencia en cargas mixtas: al enviar consultas sencillas a modelos mas ligeros, se alivia la carga sobre los modelos grandes del pool.

## Benchmarks y rendimiento

| Benchmark | Precision | Coste por 1K consultas | Score | Robustez |
|---|---|---|---|---|
| RouterArena full (8.400 consultas) | 81,28% | 0,737 USD (llamadas al enrutador incluidas) | 77,37 | 76,19 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio pesa 0,1 GB (adaptador LoRA y ridges), por lo que el almacenamiento no es un factor limitante.
- La inferencia requiere cargar el modelo base vllm-sr/d3-mini junto con el adaptador; la VRAM depende del tamano de dicho backbone, que no se documenta en la informacion disponible.
- Tambien se requiere el modelo de embeddings google/embeddinggemma-2 para las regresiones ridge.
- GPU recomendadas: no disponible (depende del backbone d3-mini).
- Encaje en GPU de consumo: no disponible por la misma razon.
- Opciones de despliegue: el codigo oficial (github.com/Prakani/prakani-router, clase ArmScorer) carga el modelo base y el adaptador; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el coste publicado (0,737 USD por 1.000 consultas) incluye las llamadas al propio enrutador.

## Comparativa con modelos similares

| Modelo | Tipo | Pool | Precision publicada | Coste | Licencia |
|---|---|---|---|---|---|
| Prakani Router 1.0 | Enrutador LoRA + ridge | 4 modelos | 81,28% en RouterArena full | 0,737 USD/1K | Apache 2.0 |
| typesafe/jev-1.14 | Clasificador de opciones (OpenRouter Decisions API) | no aplica | no disponible | no disponible | no disponible |
| vllm-sr/d3-mini | Modelo base del adaptador | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros enrutadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El enrutador solo puede elegir entre los cuatro modelos del pool; no incorpora modelos nuevos sin reentrenamiento.
- La politica de decision esta calibrada con un factor de coste fijo (45) y umbral de confianza (0,85); cambiarlos altera el equilibrio calidad-coste.
- El modelo no genera respuestas: depende de la disponibilidad y latencia de los modelos del pool y de la API externa typesafe/jev-1.14.
- La evaluacion se limita a RouterArena full; no hay datos publicados de otros benchmarks ni de rendimiento en dominios fuera de los usados en entrenamiento.
- El entrenamiento uso 5.587 items de benchmarks publicos, lo que puede introducir sesgo hacia los tipos de tarea representados (opcion multiple, matematicas, lectura, traduccion).
- Riesgo de alucinacion en las estimaciones de probabilidad de acierto, especialmente en consultas fuera de la distribucion de entrenamiento.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el uso de los modelos del pool y de la API externa queda sujeto a sus propias licencias y condiciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Prakani-Harness/prakani-router-1.0
- Modelo base: https://huggingface.co/vllm-sr/d3-mini
- Modelo de embeddings: https://huggingface.co/google/embeddinggemma-2
- Codigo oficial: https://github.com/Prakani/prakani-router
- Benchmark RouterArena: https://github.com/RouteWorks/RouterArena
