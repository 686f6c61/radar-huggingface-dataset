# Younicorn/opus-mt-en-hi-CT2

## Resumen

opus-mt-en-hi-CT2 es una conversion a CTranslate2 del modelo de traduccion automatica Helsinki-NLP/opus-mt-en-hi, publicada por el usuario Younicorn. El modelo original pertenece a la familia OPUS-MT de la Universidad de Helsinki y traduce texto de ingles a hindi. La conversion permite desplegar el modelo con la libreria CTranslate2, optimizada para inferencia en produccion, y ofrece dos carpetas con precisiones distintas (float16 e int8_float16).

La publicacion es relevante porque facilita el despliegue eficiente del traductor en entornos con recursos limitados: la variante int8 ocupa 83 MB y alcanza 192,1 frases por segundo en una RTX 4070 Ti, mientras que la variante float16 ocupa 158 MB y alcanza 180,8 frases por segundo, con una calidad de traduccion casi identica (34,39 y 34,51 chrF en fleurs-en-hi, respectivamente). Se trata de un modelo pequeno orientado a traduccion neuronal, no de un modelo generativo de proposito general.

El modelo hereda la licencia Apache 2.0 del modelo base y solo cubre el par de idiomas ingles-hindi. No se han publicado datos sobre el numero exacto de parametros ni la longitud de contexto en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia OPUS-MT), convertido a CTranslate2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (Intel CPUs) |
| Idiomas soportados | en, hi |
| Licencia | apache-2.0 |
| Formato de pesos | CTranslate2 (carpetas float16/ e int8_float16/) |

## Arquitectura y entrenamiento

El modelo subyacente es Helsinki-NLP/opus-mt-en-hi, un traductor neuronal de arquitectura transformer encoder-decoder de la familia OPUS-MT, entrenado por el grupo de investigacion de la Universidad de Helsinki. La publicacion de Younicorn no aporta detalles adicionales sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos no estan disponibles en la informacion proporcionada.

La innovacion de esta publicacion es la conversion a CTranslate2, que reempaqueta los pesos en dos carpetas con precisiones distintas. La carpeta float16/ contiene 158 MB y puede cargarse con cualquiera de los tipos de computo float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 o int16 (este ultimo para CPUs Intel). La carpeta int8_float16/ contiene 83 MB, aproximadamente la mitad de descarga, y carga con los tipos int8. La precision de computo se elige en el momento de la carga, no en el archivo almacenado.

## Capacidades

- Traduccion automatica de ingles a hindi, unica tarea para la que esta disenado (pipeline_tag: translation).
- Inferencia en GPU CUDA y en CPU, gracias a los formatos de CTranslate2.
- Ejecucion con dos niveles de precision (float16 e int8_float16) con calidad de traduccion practicamente equivalente.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento ni capacidades de agente.
- No tiene capacidades de vision, audio ni generacion general de texto fuera de la traduccion.
- Cobertura limitada al par de idiomas ingles-hindi.

## Casos de uso

- Traduccion de documentacion tecnica de ingles a hindi: el modelo puede procesar lotes de frases a alta velocidad (hasta 192,1 frases/s en GPU), lo que permite traducir manuales y guias de forma masiva.
- Localizacion de interfaces y cadenas de producto: la variante int8 con 83 MB se integra en servidores de bajo coste o incluso en entornos de CPU, adecuada para traduccion de cadenas cortas en tiempo real.
- Traduccion en linea de atencion al usuario: el modelo puede desplegarse detras de un servicio de mensajeria para traducir consultas y respuestas en ingles-hindi con latencia baja.
- Procesamiento por lotes de corpus: la conversion a CTranslate2 permite paralelizar la traduccion de grandes volumenes de datos (por ejemplo, datasets de investigacion) en GPU.
- Componente de una tuberia de traduccion multilingue: el modelo se puede encadenar con otros traductores OPUS-MT para construir un sistema de pivotaje entre idiomas.
- Despliegue en dispositivos o entornos con recursos minimos: la precision int8 y el consumo de memoria de 409 MB en GPU (473 MB en float16) lo hacen viable en tarjetas de gama media o en CPU.
- Traduccion de titulares y descripciones de catalogo de comercio electronico: el rendimiento de 180-192 frases/s permite traducir miles de campos por segundo en produccion.

## Benchmarks y rendimiento

Calidad medida en el conjunto fleurs-en-hi con metrica chrF, y rendimiento medido con CTranslate2 y CUDA en una NVIDIA RTX 4070 Ti (12 GB):

| Carpeta | Tamano | Tipos de computo | Calidad (chrF, fleurs-en-hi) | Velocidad (GPU) | Memoria |
|---|---|---|---|---|---|
| float16/ | 158 MB | CUDA, CPU (float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16) | 34,51 | 180,8 frases/s | 473 MB |
| int8_float16/ | 83 MB | CUDA, CPU (tipos int8) | 34,39 | 192,1 frases/s | 409 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 473 MB en float16 y 409 MB en int8_float16 con carga ligera (el consumo aumenta con el tamano de lote).
- GPU recomendadas: la medicion publicada se realizo en una NVIDIA RTX 4070 Ti (12 GB); cualquier GPU CUDA con al menos 1 GB de VRAM libre es suficiente. No se especifican modelos como A100 o H100 porque el modelo no los necesita.
- Cabe en cualquier GPU consumer actual, incluidas tarjetas de gama baja con poca VRAM, y tambien en CPU.
- Opciones de despliegue: CTranslate2 (libreria nativa de la conversion), con soporte de CUDA y CPU; el modelo puede usarse mediante Python con la libreria ctranslate2.
- Latencia y throughput estimados: 180,8 frases/s en float16 y 192,1 frases/s en int8_float16 en GPU RTX 4070 Ti; no se proporcionan datos de latencia individual ni de rendimiento en CPU.
- En CPU, la carpeta float16/ admite el tipo int16 para procesadores Intel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad/rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-en-hi-CT2 | no disponible | no disponible | 34,51 chrF (float16), 34,39 chrF (int8), 180,8-192,1 frases/s | apache-2.0 | Hugging Face, formato CTranslate2 |
| Helsinki-NLP/opus-mt-en-hi | no disponible | no disponible | modelo base de la conversion; sin chrF publicado en la informacion disponible | apache-2.0 | Hugging Face, formato original (transformers) |
| Otros modelos OPUS-MT en-hi | no disponible | no disponible | no disponible | apache-2.0 (segun familia OPUS-MT) | Hugging Face |

No se dispone de datos de benchmarks del modelo base Helsinki-NLP/opus-mt-en-hi ni de otros modelos comparables en la informacion proporcionada, por lo que no es posible una comparativa numerica mas detallada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al ser un traductor entrenado con datos de OPUS, puede heredar sesgos de los corpus paralelos empleados.
- Riesgo de alucinacion: no se evalúa en la model card; en traduccion automatica el riesgo se manifiesta como omisiones o inserciones, no como invencion de contenido.
- Limitaciones de contexto e idioma: solo traduce de ingles a hindi; no se indica longitud maxima de secuencia en la informacion disponible.
- Restricciones de licencia: Apache 2.0, que permite uso comercial con las obligaciones de atribucion y aviso de licencia correspondientes.
- La publicacion tiene 0 descargas y 0 likes y fue creada el 26-12-2026, por lo que no hay historial de uso ni validacion comunitaria.
- La model card no detalla los parametros totales ni el proceso de entrenamiento; cualquier evaluacion debe basarse en la medicion publicada de chrF (fleurs-en-hi) y en la licencia heredada del modelo base.
- Es una conversion de terceros (Younicorn), no una publicacion oficial de Helsinki-NLP; conviene validar la calidad en el dominio de uso antes de desplegarla en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-hi-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-hi
- Libreria CTranslate2: https://github.com/OpenNMT/CTranslate2
