# TigreGotico/opus-mt-mwl-pt

## Resumen

`opus-mt-mwl-pt` es un modelo de traduccion automatica neuronal especializado en la direccion mirandes (`mwl`) a portugues europeo (`pt`), desarrollado por TigreGotico. Se trata de un fine-tuning de `Helsinki-NLP/opus-mt-itc-itc`, un modelo Marian de 64 millones de parametros, adaptado especificamente al par linguistico mirandes-portugues mediante entrenamiento supervisado sobre pares paralelos construidos a partir de textos nativos en mirandes.

El mirandes es una lengua asturleonesa hablada en la region de Miranda do Douro (Portugal), con un numero reducido de hablantes y recursos digitales escasos. Este modelo aborda el problema de la traduccion automatica de bajo recurso combinando datos nativos con retro-traduccion generada por un modelo de lenguaje de gran escala (`claude-haiku-5-5`), lo que permite ampliar el corpus de entrenamiento mas alla de los escasos textos paralelos disponibles.

El modelo es relevante por su enfoque metodologico: demuestra como se puede construir un sistema de traduccion funcional para una lengua minoritaria utilizando tecnicas de aumento de datos y filtrado riguroso contra solapamiento con los conjuntos de test. Con 62,9 millones de parametros y un tamano de repositorio de 0,3 GB, es un modelo ligero y desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | 62.887.107 (~64M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | mirandes (`mwl`), portugues (`pt`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder disenado especificamente para traduccion automatica neuronal. Parte del checkpoint `Helsinki-NLP/opus-mt-itc-itc`, un modelo multilingue de la familia OPUS-MT entrenado para lenguas italorromances, y se ha fine-tuneado para el par mirandes-portugues.

El entrenamiento utilizo dos fuentes principales de pares paralelos, todas alojadas en el dataset `TigreGotico/mwl-text`: 56.589 pares de retro-traduccion (oraciones nativas en mirandes procedentes de blogs, textos de Sendim, Wikisource y relatos, traducidas al portugues mediante `claude-haiku-5-5`) y 5.006 pares de traducciones literarias de Wikisource alineadas con sus originales portugueses. Se aplico un filtro de solapamiento con los conjuntos de test que elimino 828 pares de la primera fuente y 535 de la segunda, incluyendo las 500 filas de muestra de test. Un 2% aleatorio de los pares nativos se reservo como conjunto de desarrollo para early stopping. No se utilizo texto de Wikipedia en mirandes, ya que un hablante nativo lo describe como traduccion automatica de baja calidad.

Los hiperparametros de entrenamiento fueron: learning rate 5e-5, batch efectivo de 32, precision fp16, hasta 10 epocas con early stopping sobre la perdida de desarrollo (paciencia 2) y beam search de 5 en inferencia. La ortografia del mirandes sigue la Convencion Ortografica de 1999.

## Capacidades

- Traduccion de texto de mirandes a portugues europeo en una unica direccion (la direccion inversa esta disponible en `TigreGotico/opus-mt-pt-mwl`).
- Traduccion de oraciones individuales o en lote mediante la API de `transformers` (`MarianMTModel` y `MarianTokenizer`).
- Requiere el token de prefijo `>>por<<` antepuesto al texto fuente para indicar la lengua destino.
- Procesamiento de texto en ortografia estandar del mirandes (Convencion Ortografica de 1999).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (es un modelo exclusivamente de traduccion).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Digitalizacion de patrimonio cultural mirandes: traduccion automatica de textos literarios, relatos y documentos historicos escritos en mirandes a portugues para facilitar su consulta por investigadores y publico general. El modelo se entreno parcialmente con textos de Wikisource y relatos nativos, lo que lo hace adecuado para este dominio.
- Subtitulado y localizacion de contenido audiovisual en mirandes: conversion de guiones o subtitulos en mirandes a portugues para difusion en medios de comunicacion portugueses, aprovechando la capacidad de procesar oraciones individuales con beam search de 5.
- Apoyo a la ensenanza del mirandes: generacion de traducciones de referencia para estudiantes y profesores, especialmente util en el contexto de los cursos de Sendim cuyos glosarios forman parte de los conjuntos de evaluacion.
- Traduccion de contenidos administrativos y divulgativos: conversion de folletos, avisos o articulos redactados en mirandes a portugues para su publicacion en entornos oficiales o educativos.
- Investigacion linguistica comparada: generacion de traducciones alineadas para estudios de linguistica asturleonesa, aprovechando que el modelo se entreno con pares alineados a nivel de oracion.
- Integracion en pipelines de procesamiento documental: uso como componente de un sistema mayor que detecte idioma, traduzca y publique contenido multilingue, gracias a su ligereza (0,3 GB) y a la disponibilidad de la API estandar de `transformers`.
- Prototipado de aplicaciones de traduccion para lenguas minoritarias: base para experimentos de investigacion sobre traduccion de bajo recurso, dado que el codigo de entrenamiento y los datos estan documentados y disponibles.

## Benchmarks y rendimiento

Los resultados de evaluacion se midieron con chrF e intervalos de confianza bootstrap del 95% (sacrebleu, 1.000 muestras):

| Conjunto de test | Pares | Fuente | chrF |
|---|---:|---|---:|
| Oraciones de Sendim | 86 | Traducciones de un autor nativo | 78,2 [74,4; 82,4] |
| Vocabulario de Sendim | 254 | Glosario del mismo curso | 58,1 [52,1; 63,8] |
| Tatoeba | 35 | Humano | 66,7 [57,5; 83,2] |

El repositorio incluye `scores.json` con chrF, BLEU y exact match, asi como el directorio `hyps/` con las salidas del modelo. La puntuacion de la muestra de Wikisource (93,4) no se considera una prueba justa porque otras lineas de las mismas obras estan presentes en los datos de entrenamiento. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (62,9 millones de parametros, aproximadamente 126 MB de pesos en fp16 mas overhead de activaciones y tokenizador).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien funciona en CPU con latencia aceptable para traduccion de oraciones individuales.
- Cabe en cualquier GPU consumer, incluidas GPUs integradas y sistemas con poca memoria.
- Opciones de despliegue: `transformers` (MarianMTModel), y en principio cualquier runtime que soporte arquitectura Marian; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `TigreGotico/opus-mt-mwl-pt` | ~64M | no disponible | Apache-2.0 | Hugging Face | Direccion mwl a pt |
| `TigreGotico/opus-mt-pt-mwl` | ~64M | no disponible | Apache-2.0 | Hugging Face | Direccion inversa pt a mwl, mismos datos de entrenamiento |
| `Helsinki-NLP/opus-mt-itc-itc` | ~64M | no disponible | Apache-2.0 | Hugging Face | Modelo base multilingue italorromance, sin especializacion en mirandes |
| Otros modelos OPUS-MT para lenguas ibericas | ~64M | no disponible | Apache-2.0 | Hugging Face | No cubren el par mirandes-portugues |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los conjuntos de test son pequenos (86, 254 y 35 pares), por lo que diferencias inferiores a unos 5 puntos de chrF quedan dentro de los intervalos de confianza.
- El mirandes tiene variantes regionales (Central, Raiano, Sendinese); el texto de entrenamiento esta mayoritariamente en la norma de la Convencion, por lo que entradas con ortografia regional marcada pueden producir peores resultados.
- El lado portugues de la mayoria de los pares de entrenamiento es generado por maquina (`claude-haiku-5-5`), no por traductores humanos, lo que puede introducir sesgos o artefactos en las traducciones.
- No se utilizo texto de Wikipedia en mirandes por considerarse traduccion automatica de baja calidad.
- La licencia es Apache-2.0, pero los datos de entrenamiento tienen licencias mixtas (ver la model card de `mwl-text`), lo que puede afectar al uso comercial de los datos subyacentes.
- Riesgo de alucinacion en traduccion: como todo modelo neuronal de traduccion, puede generar traducciones fluidas pero incorrectas en segmentos con vocabulario poco representado o estructuras gramaticales atipicas.
- El modelo solo traduce en una direccion (mwl a pt); para la direccion inversa debe usarse `TigreGotico/opus-mt-pt-mwl`.
- No se documentan sesgos especificos conocidos en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TigreGotico/opus-mt-mwl-pt
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-itc-itc
- Modelo en direccion inversa: https://huggingface.co/TigreGotico/opus-mt-pt-mwl
- Dataset de entrenamiento: https://huggingface.co/datasets/TigreGotico/mwl-text
