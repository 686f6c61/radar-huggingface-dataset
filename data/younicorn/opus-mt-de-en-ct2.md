# Younicorn/opus-mt-de-en-CT2

## Resumen

opus-mt-de-en-CT2 es una conversion a CTranslate2 del modelo de traduccion automatica Helsinki-NLP/opus-mt-de-en, publicada por el usuario Younicorn el 26 de diciembre de 2026. El modelo original pertenece a la familia OPUS-MT de Helsinki-NLP, basada en la arquitectura transformer encoder-decoder de Marian NMT, y traduce texto de aleman a ingles. La conversion no altera los pesos: reempaqueta el modelo en dos carpetas con formatos de precision distintos para su uso con el runtime CTranslate2.

La relevancia de esta publicacion es practica: el repositorio ocupa 0,2 GB e incluye una carpeta en float16 (152 MB) y otra en int8_float16 (79 MB), lo que permite desplegar traduccion de aleman a ingles en GPU de consumo o en CPU con un consumo de memoria de proceso medido de entre 377 MB y 473 MB. El autor reporta 231,6 frases por segundo en float16 y 188,1 en int8_float16 sobre una RTX 4070 Ti.

No hay datos sobre el numero de parametros, la longitud de contexto ni la composicion del corpus de entrenamiento en la informacion disponible; se trata de una conversion de un modelo ya existente, no de un entrenamiento nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, heredada de Helsinki-NLP/opus-mt-de-en) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8 (todos cargables desde la carpeta float16); int8_float16, int8_bfloat16, int8_float32, int8 (desde la carpeta int8_float16); int16 para CPU Intel |
| Idiomas soportados | aleman (de) y ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas float16/ e int8_float16/, con pesos serializados en el formato propio de CTranslate2) |

## Arquitectura y entrenamiento

El modelo subyacente es Helsinki-NLP/opus-mt-de-en, un sistema de traduccion neuronal de la familia OPUS-MT desarrollada por el grupo Language Technology de la Universidad de Helsinki. La arquitectura es un transformer encoder-decoder de tipo Marian NMT, orientada a traduccion secuencia a secuencia. Esta publicacion concreta es una conversion a CTranslate2: el autor no reentrena ni modifica los pesos, sino que los convierte a los formatos optimizados del runtime y los distribuye en dos carpetas con precisiones distintas.

La particularidad tecnica de la conversion es que la carpeta float16/ admite la seleccion del tipo de computo en el momento de la carga: el mismo conjunto de pesos puede ejecutarse como float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 o int16 (este ultimo para CPUs Intel). La carpeta int8_float16/ ocupa la mitad en disco y solo admite los tipos int8. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si hubo etapas de RLHF o DPO.

## Capacidades

- Traduccion automatica aleman a ingles en modo texto.
- Ejecucion en GPU CUDA y en CPU, segun el tipo de computo seleccionado al cargar.
- Seleccion de precision en tiempo de carga desde la carpeta float16, lo que permite ajustar velocidad y memoria sin redescargar el modelo.
- Ejecucion por lotes; el autor advierte que el consumo de memoria crece con el tamano del lote.
- Uso de int16 en CPUs Intel para la carpeta float16.
- No dispone de tool calling, modo de razonamiento, vision, audio ni capacidades de agente.

## Casos de uso

- Traduccion de documentacion tecnica en aleman a ingles: el modelo procesa lotes de frases a mas de 200 frases por segundo en la RTX 4070 Ti medida, adecuado para convertir manuales o guias de producto.
- Localizacion de catalogos de comercio electronico: la precision int8_float16 permite servir la traduccion de descripciones de producto en una GPU pequena con menos de 400 MB de memoria de proceso.
- Subtitulado y transcripcion: traducir segmentos cortos de subtitulos alemanes generados por ASR, con un coste de computo bajo por segmento.
- Preprocesado de corpus para investigacion: traducir grandes colecciones de textos alemanes a ingles antes de aplicar tecnicas de analisis o mineria de datos.
- Traduccion en entornos sin GPU: la carpeta int8_float16 ejecutada en CPU permite integrar la traduccion en servidores sin acelerador dedicado.
- Atencion al cliente en soporte bilingue: traduccion en tiempo real de mensajes de clientes en aleman hacia un sistema interno en ingles, con la opcion de cambiar entre precision float16 e int8 segun carga.
- Pipelines de traduccion con CTranslate2: integrar el modelo en servicios que ya usan el runtime CTranslate2, aprovechando la seleccion dinamica del tipo de computo.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA, con calidad evaluada en fleurs-de-en (chrF) y memoria de proceso en carga ligera:

| Carpeta | Tamano | chrF (fleurs-de-en) | Velocidad | Memoria |
|---|---|---|---|---|
| float16/ | 152 MB | 67.78 | 231.6 frases/s (GPU) | 473 MB |
| int8_float16/ | 79 MB | 67.99 | 188.1 frases/s (GPU) | 377 MB |

No se han publicado resultados de benchmarks en la informacion disponible para el modelo base ni comparaciones con otros sistemas de traduccion.

## Requisitos de hardware

- VRAM estimada: el autor reporta 377 MB de memoria de proceso para int8_float16 y 473 MB para float16 en carga ligera; un lote mayor incrementa el consumo.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; el autor midio sobre una RTX 4070 Ti (12 GB).
- Cabe en GPU de consumo: si, con margen amplio, en tarjetas de gama media y baja con soporte CUDA.
- Opciones de despliegue: CTranslate2 con CUDA o CPU; con los tipos int8 tambien es posible la ejecucion sobre CPU.
- Tomas de precision disponibles: float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 (Intel CPU), segun la carpeta cargada.
- Latencia y throughput: 231,6 frases/s en float16 e 188,1 frases/s en int8_float16 sobre la RTX 4070 Ti, segun el autor.

## Comparativa con modelos similares

| Modelo | Formato | Idiomas | Licencia | Tamano | Observaciones |
|---|---|---|---|---|---|
| Younicorn/opus-mt-de-en-CT2 | CTranslate2 (float16, int8_float16) | de, en | Apache 2.0 | 0,2 GB de repo | Conversion con seleccion de tipo de computo en carga |
| Helsinki-NLP/opus-mt-de-en | Pesos originales (transformers) | de, en | Apache 2.0 | no disponible | Modelo base del que se deriva esta conversion |
| Otros modelos de traduccion de/ en | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos entre alternativas.

## Limitaciones y advertencias

- Solo cubre el par de idiomas aleman-ingles; no es un modelo multilingue general.
- No hay datos sobre la longitud de contexto soportada en la informacion disponible; conviene documentar el limite del modelo base antes de usarlo en produccion.
- Riesgo de alucinacion y errores en dominios especializados (terminologia tecnica o juridica) no evaluado en la informacion disponible.
- La evaluacion de calidad se limita a chrF en fleurs-de-en; no se reportan metricas como BLEU ni evaluaciones por dominio.
- El consumo de memoria crece con el tamano del lote; el dato de 377-473 MB corresponde a carga ligera.
- La carpeta int8_float16 solo admite tipos int8, por lo que no puede ejecutarse en float16.
- Licencia Apache 2.0 heredada del modelo base; permite uso comercial, pero conviene revisar los terminos de los datos de entrenamiento originales de OPUS-MT.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/opus-mt-de-en-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-de-en
