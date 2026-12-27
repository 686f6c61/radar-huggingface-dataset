# Younicorn/opus-mt-en-zh-CT2

## Resumen

opus-mt-en-zh-CT2 es una conversion a CTranslate2 del modelo de traduccion automatica Helsinki-NLP/opus-mt-en-zh, publicada por el usuario Younicorn. El modelo resuelve la tarea de traduccion de ingles a chino (en-zh) mediante una arquitectura transformer de tipo encoder-decoder propia de la familia OPUS-MT de Helsinki-NLP.

La relevancia de esta version radica en que redistribuye dos carpetas de pesos ya convertidas y cuantizadas para CTranslate2: una en float16 y otra en int8_float16, lo que permite elegir el tipo de computo en el momento de la carga. El repositorio ocupa 0,2 GB y esta orientado a despliegue en produccion con CTranslate2 sobre GPU CUDA o CPU, con una calidad medida de 30,41 chrF en el conjunto fleurs-en-zh para la variante float16.

No se dispone de datos sobre el numero de parametros del modelo base, la longitud de contexto ni la composicion del entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia OPUS-MT de Helsinki-NLP) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (en la carpeta float16); int8_float16, int8_bfloat16, int8_float32, int8 (en la carpeta int8_float16) |
| Idiomas soportados | en (ingles), zh (chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (modelos almacenados en carpetas float16/ e int8_float16/) |
| Libreria | ctranslate2 |
| Tamano del repositorio | 0,2 GB |
| Modelo base | Helsinki-NLP/opus-mt-en-zh |
| Pipeline | translation |

## Arquitectura y entrenamiento

El modelo es una conversion, no un entrenamiento nuevo, de Helsinki-NLP/opus-mt-en-zh, un modelo de traduccion automatica de la familia OPUS-MT basado en una arquitectura transformer encoder-decoder. La conversion a CTranslate2 produce dos carpetas de pesos almacenados con precisiones distintas: float16 (160 MB) e int8_float16 (83 MB). La carpeta float16 puede cargarse con cualquiera de los tipos de computo float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 (este ultimo para CPUs Intel); la carpeta int8_float16 se carga con los tipos int8 y reduce a la mitad la descarga.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia conversion y cuantizacion a CTranslate2.

## Capacidades

- Traduccion de texto de ingles a chino (en-zh) mediante el pipeline de translation.
- Ejecucion en CTranslate2 con seleccion del tipo de computo en el momento de la carga (float16, bfloat16, int8, etc.).
- Inferencia en GPU CUDA y en CPU.
- Capacidad de cuantizacion int8 para reducir el tamano de descarga a 83 MB con una perdida de calidad de 0,69 puntos de chrF respecto a float16 (29,72 frente a 30,41 en fleurs-en-zh).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion de documentacion tecnica de ingles a chino: el modelo traduce lotes de frases con CTranslate2 a 276,5 frases/s en GPU (float16), adecuado para localizar manuales y guias de referencia.
- Localizacion de interfaces y cadenas de aplicaciones: la carpeta int8_float16 de 83 MB permite incorporar el modelo en contenedores ligeros con una perdida de calidad de menos de 1 punto de chrF.
- Traduccion por lotes en pipelines de datos: los modelos OPUS-MT estan disenados para procesar grandes volumenes de frases en paralelo; la velocidad medida de 276,5 frases/s en una RTX 4070 Ti permite traducir corpus de forma masiva.
- Atencion al cliente con respuestas en chino: se puede usar como capa de traduccion entre un sistema en ingles y usuarios chinos, aunque no se documenta soporte de conversaciones multi-turno con contexto largo.
- Subtitulado y transcripcion: traduccion frase a frase de subtitulos generados en ingles hacia chino, con ejecucion en CPU o GPU segun disponibilidad.
- Servicio de traduccion en produccion con CTranslate2: integracion en un servidor de inferencia que elija el tipo de computo segun el hardware disponible (int8 en CPU, float16 en GPU).
- Evaluacion comparativa de cuantizacion: el repositorio incluye dos precisiones con metricas chrF medidas en fleurs-en-zh, util para decidir el equilibrio entre velocidad, memoria y calidad.

## Benchmarks y rendimiento

Los datos disponibles provienen de mediciones del propio autor en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA, con carga ligera. La metrica de calidad es chrF en el conjunto fleurs-en-zh.

| Carpeta | Tamano | Ejecucion | Calidad (fleurs-en-zh, chrF) | Velocidad | Memoria |
|---|---|---|---|---|---|
| float16/ | 160 MB | CUDA, CPU | 30,41 | 276,5 frases/s (GPU) | 409 MB |
| int8_float16/ | 83 MB | CUDA, CPU | 29,72 | 192,5 frases/s (GPU) | 377 MB |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 409 MB de memoria de proceso con carga ligera para float16 y 377 MB para int8_float16 en la RTX 4070 Ti; un lote mayor incrementa el consumo.
- GPU recomendadas: el autor midio en una NVIDIA RTX 4070 Ti (12 GB); por el bajo consumo de memoria, cualquier GPU CUDA con al menos 1 GB de VRAM libre deberia ser suficiente, aunque no se documentan pruebas en otras GPU.
- Cabe en GPU de consumo: si, segun las mediciones en RTX 4070 Ti; no se documentan pruebas en GPU de gama inferior.
- Opciones de despliegue: CTranslate2 con CUDA o CPU; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 276,5 frases/s en GPU con float16 y 192,5 frases/s en GPU con int8_float16, medidos en la RTX 4070 Ti con carga ligera. No se documenta latencia ni throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-en-zh-CT2 | no disponible | no disponible | 30,41 chrF (float16), 29,72 chrF (int8_float16) en fleurs-en-zh | Apache 2.0 | Hugging Face, formato CTranslate2 |
| Helsinki-NLP/opus-mt-en-zh | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face, modelo base original |
| Otros modelos en-zh | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente al modelo base Helsinki-NLP/opus-mt-en-zh, del que esta version es una conversion cuantizada. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre la direccion en-zh; no traduce de chino a ingles ni otros pares de idiomas.
- La cuantizacion int8_float16 reduce la calidad en 0,69 puntos de chrF respecto a float16 (29,72 frente a 30,41), segun la medicion del autor en fleurs-en-zh.
- La velocidad de int8_float16 en GPU es inferior a la de float16 (192,5 frente a 276,5 frases/s) en las mediciones del autor, a pesar de ocupar menos memoria.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de contexto en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Helsinki-NLP/opus-mt-en-zh no tiene licencia documentada en la informacion disponible; conviene verificar sus terminos antes de uso en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 26 de diciembre de 2026; se trata de una publicacion reciente sin validacion comunitaria.
- No se documentan pruebas de latencia ni throughput en CPU.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-zh-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-zh
