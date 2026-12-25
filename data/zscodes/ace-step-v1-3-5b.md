# ZSCodes/ACE-Step-v1-3.5B

## Resumen

ACE-Step es un modelo fundacional de generacion de musica desarrollado conjuntamente por ACE Studio y StepFun, publicado en el repositorio ZSCodes/ACE-Step-v1-3.5B bajo licencia Apache 2.0. Combina generacion por difusion con el Deep Compression AutoEncoder (DCAE) de Sana y un transformer lineal ligero, con el objetivo de resolver los cuellos de botella de los enfoques basados en LLM: velocidad de generacion, coherencia musical y controlabilidad.

Con 3.500 millones de parametros, el modelo genera canciones completas a partir de descripciones en lenguaje natural y permite controlar la duracion. Segun el autor, es unas 15 veces mas rapido que las lineas base basadas en LLM, produciendo 4 minutos de musica en 20 segundos sobre una A100. Su relevancia actual radica en que ofrece una alternativa abierta y de bajo coste para prototipado en produccion musical, remezcla y transferencia de estilo, cubriendo 17 idiomas en las indicaciones textuales.

La ficha corresponde a un repositorio secundario (ZSCodes) del modelo, con 0 descargas y 0 likes en el momento de la consulta, y un tamano de repositorio de 8,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generacion por difusion con autoencoder DCAE (Sana) y transformer lineal de acondicionamiento |
| Parametros totales | 3.500 millones (3.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8/INT4) |
| Idiomas soportados | en, zh, de, fr, es, it, pt, pl, tr, ru, cs, nl, ar, ja, hu, ko, hi (17 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

ACE-Step es un modelo de difusion para generacion de audio musical que integra tres piezas: un autoencoder de compresion profunda (Deep Compression AutoEncoder, DCAE) tomado de la familia Sana, que reduce la dimension de la representacion de audio; un transformer lineal ligero que actua como acondicionamiento de la difusion; y un proceso de generacion iterativo por pasos de difusion sobre el espacio latente comprimido. El pipeline declarado en Hugging Face es `text-to-audio` y la libreria de integracion es `diffusers`.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; estos datos son no disponibles. La innovacion tecnica destacada por el autor es la combinacion de difusion con DCAE y un transformer lineal, que reduce el coste computacional por paso de difusion y permite generar canciones de varios minutos en decenas de segundos. El modelo admite control de duracion y descripciones en lenguaje natural, asi como operaciones de remezcla, transferencia de estilo y edicion de letras.

## Capacidades

- Generacion de musica completa a partir de descripciones en lenguaje natural (text2music).
- Generacion de audio condicionada por texto (`text-to-audio`) en una unica pasada.
- Control de duracion de la pieza generada.
- Remezcla de musica y transferencia de estilo.
- Edicion de letras de canciones.
- Base para aplicaciones derivadas: clonacion de voz, generacion especializada por genero (rap, jazz) y herramientas de produccion musical.
- Cobertura multilingue de indicaciones en 17 idiomas (en, zh, de, fr, es, it, pt, pl, tr, ru, cs, nl, ar, ja, hu, ko, hi).
- No se documentan capacidades de tool calling, uso de agentes, razonamiento multi-paso ni vision.

## Casos de uso

- Generacion musical para prototipado rapido: describir en texto un estilo, genero e instrumentacion y obtener una pieza completa en menos de un minuto en GPU de gama alta, gracias a un factor de tiempo real de 27,27x en A100 a 27 pasos.
- Bandas sonoras para videojuegos y video: generar pistas de duracion fija (30 s, 1 min, 4 min) ajustando la duracion como parametro, con coste de inferencia bajo frente a modelos basados en LLM.
- Remezcla y transferencia de estilo en herramientas DAW: aplicar la condicion textual sobre un audio existente para explorar variantes de genero sin reentrenar.
- Edicion de letras y composicion asistida: iterar sobre el texto de la cancion y regenerar la pista vocal, util para maquetas y preproduccion.
- Generacion multilingue para mercados internacionales: emitir indicaciones en castellano, aleman, japones, arabe o hindi y obtener piezas coherentes con la descripcion.
- Base para modelos especializados: afinar el modelo fundacional en generos concretos (rap, jazz) o en pipelines de clonacion de voz para asistentes creativos.
- Produccion musical de bajo presupuesto: cabiendo en GPUs de consumo como RTX 4090 (34,48x RTF a 27 pasos), permite generar bancos de ideas musicales en estaciones de trabajo locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad musical (FAD, CLAP score, MMLU, HumanEval u otras metricas) en la informacion disponible. El autor publica unicamente medidas de rendimiento de hardware en forma de RTF (Real-Time Factor), donde valores mas altos indican generacion mas rapida:

| Dispositivo | 27 pasos | 60 pasos |
|---|---|---|
| NVIDIA A100 | 27,27x | 12,27x |
| RTX 4090 | 34,48x | 15,63x |
| RTX 3090 | 12,76x | 6,48x |
| M2 Max | 2,27x | 1,03x |

## Requisitos de hardware

- El repositorio pesa 8,3 GB, lo que corresponde a pesos en safetensors de 3.5B parametros sin cuantizacion (en torno a 16 bits por parametro o mezcla de precisiones; el detalle no se documenta).
- Cabe en GPUs de consumo: el autor reporta 34,48x RTF a 27 pasos en RTX 4090 y 12,76x en RTX 3090.
- En Apple Silicon: 2,27x RTF en M2 Max a 27 pasos y 1,03x a 60 pasos.
- GPUs de centro de datos: A100 con 27,27x RTF a 27 pasos y 12,27x a 60 pasos.
- VRAM estimada: no disponible (el autor no publica cifras de memoria por cuantizacion).
- Opciones de despliegue: libreria `diffusers` como ruta documentada; también se ofrece un Demo Space en Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son modelos de audio, no de texto).
- Throughput: 20 segundos para 4 minutos de musica en A100 a 27 pasos, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step v1 3.5B (este) | 3.500 M | no disponible | 27,27x RTF en A100; 34,48x en RTX 4090 | Apache 2.0 | diffusers, Demo Space |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se incluyen datos de modelos comparables (como MusicGen, Stable Audio u otros generadores musicales) porque la informacion proporcionada no contiene especificaciones fiables de esos sistemas, por lo que se marca como no disponible.

## Limitaciones y advertencias

- Sensibilidad alta a la semilla aleatoria y a la duracion de entrada, con resultados variables entre ejecuciones ("gacha-style").
- El rendimiento depende del idioma: los 10 idiomas principales funcionan mejor que el resto.
- Generaciones de mas de 5 minutos pueden perder coherencia estructural.
- Los instrumentos poco frecuentes pueden renderizarse de forma imperfecta.
- Debilidades por estilo: bajo rendimiento en ciertos generos, como el rap en chino (zh_rap), con adherencia limitada al estilo y techo de musicalidad.
- Artefactos de continuidad: transiciones poco naturales en operaciones de repintado y extension.
- Calidad vocal gruesa, con sintesis de voz sin matices finos.
- Granularidad de control insuficiente: falta un control mas fino de parametros musicales.
- Riesgo de contenido dañado: el autor prohibe explicitamente usos para generar contenido ilegal o perjudicial.
- Uso comercial permitido por la licencia Apache 2.0, pero el autor advierte de no generar contenido con derechos de autor sin permiso y de no presentar musica generada por IA como humana.
- El repositorio ZSCodes tiene 0 descargas y 0 likes, por lo que conviene verificar la correspondencia con el repositorio oficial de ACE-Step antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/ZSCodes/ACE-Step-v1-3.5B
- Pagina del proyecto: https://ace-step.github.io/
- Demo Space: https://huggingface.co/spaces/ACE-Step/ACE-Step
- Repositorio GitHub: https://github.com/ACE-Step/ACE-Step
- Imagen de la arquitectura: https://github.com/ACE-Step/ACE-Step/raw/main/assets/ACE-Step_framework.png
