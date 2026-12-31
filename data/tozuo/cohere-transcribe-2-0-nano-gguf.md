# tozuo/cohere-transcribe-2.0-nano-gguf

## Resumen

`tozuo/cohere-transcribe-2.0-nano-gguf` es una cuantizacion en formato GGUF del modelo de reconocimiento automatico del habla `CohereLabs/cohere-transcribe-2.0-nano`, desarrollado originalmente por Cohere Labs. Se trata de un reempaquetado para el runtime `transcribe.cpp`, publicado por el usuario tozuo y orientado a la inferencia local de transcripcion de audio en entornos con recursos limitados.

El nodo de Hugging Face ocupa 0,5 GB en disco y declara 456.018.823 parametros totales, lo que lo situa en la categoria de modelos nano. La licencia es Apache-2.0, lo que permite uso comercial e integracion en producto sin restricciones de copyleft.

Su relevancia practica reside en que ofrece una ruta de despliegue alternativa (GGUF sobre `transcribe.cpp`) frente a la inferencia estandar del modelo base, util para transcripcion en local, sin GPU o con GPU de consumo. La model card del nodo indica que el archivo `cohere-transcribe-2.0-nano-Q8_0.gguf` es una copia sin cambios del publicado por `handy-computer`, en la revision `e964315c3683c5c767418452ccce0819f455ac11`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de transcripcion de voz; arquitectura interna del modelo base no documentada en la informacion disponible) |
| Parametros totales | 456.018.823 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `cohere-transcribe-2.0-nano-Q8_0.gguf`) |

Otros datos del repositorio: tamano del repo 0,5 GB, libreria `transcribe.cpp`, pipeline `automatic-speech-recognition`, SHA-256 del archivo Q8_0 `2afb16bce03e75f2c25aefc3dbc0eaba8734a98a6ddb3bba50147d6b6fcbcd89`.

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `CohereLabs/cohere-transcribe-2.0-nano`, ni sus datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO). La unica informacion estructural verificable es que se trata de un modelo de reconocimiento automatico del habla con 456.018.823 parametros totales, y que el nodo publicado por tozuo es una conversion a GGUF en cuantizacion Q8_0 preparada para el runtime `transcribe.cpp`, a partir de una conversion realizada por `handy-computer`.

La innovacion relevante a nivel de distribucion es el empaquetado GGUF para `transcribe.cpp`: permite ejecutar el modelo con un runtime ligero orientado a transcripcion, sin depender de los frameworks de inferencia generalistas. No se dispone de detalles sobre innovaciones tecnicas del entrenamiento o de la decodificacion en la informacion proporcionada.

## Capacidades

- Transcripcion automatica del habla (ASR): generacion de texto a partir de audio, segun el pipeline declarado `automatic-speech-recognition`.
- Inferencia local mediante `transcribe.cpp` sobre pesos GGUF Q8_0.
- Uso en aplicaciones de audio a texto sin dependencia de una API remota.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponibles; el modelo esta orientado a ASR, no a generacion de texto general.
- Capacidades de vision, audio adicional o modo thinking: no disponibles.

## Casos de uso

- Transcripcion de reuniones en local: procesar grabaciones de audio con el runtime `transcribe.cpp` y pesos GGUF Q8_0 sin enviar el audio a servicios externos, lo que reduce exposición de datos sensibles.
- Subtitulado de video offline: integrar el modelo en una pipeline de postproduccion que genera pistas de subtitulos a partir de la pista de audio, aprovechando el formato GGUF para despliegue en estaciones de trabajo sin GPU dedicada.
- Prototipado rapido de funciones de voz a texto: evaluar la calidad del modelo base de Cohere Labs en un entorno reproducible y ligero (0,5 GB de pesos) antes de comprometerse con una infraestructura de inferencia mayor.
- Notas de voz en aplicaciones de productividad: transcribir grabaciones cortas en dispositivos con recursos modestos, dado el reducido tamano del archivo cuantizado.
- Pipeline de archivado de audio: procesar lotes de ficheros de audio de forma secuencial en CPU con `transcribe.cpp`, evitando costes de API por minuto transcrito.
- Evaluacion comparativa de cuantizaciones: usar esta Q8_0 como punto de referencia frente a cuantizaciones mas agresivas del mismo modelo base para medir la perdida de calidad en transcripcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: con 456.018.823 parametros en Q8_0, el archivo de pesos ronda los 0,5 GB, por lo que la inferencia cabe holgadamente en memoria de sistemas consumer; el consumo adicional de buffers de inferencia no esta documentado.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo es apto para CPU y para GPU de gama baja o media.
- Cabe en GPU de consumo: si, en principio cualquier GPU consumer con al menos ~1 GB de VRAM libre, aunque no hay datos oficiales de requisitos.
- Opciones de despliegue: `transcribe.cpp` (runtime declarado en la model card). Otras opciones compatibles con GGUF (llama.cpp, Ollama) no estan confirmadas para este modelo en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| tozuo/cohere-transcribe-2.0-nano-gguf | 456.018.823 | no disponible | GGUF (Q8_0) | Apache-2.0 | Copia del GGUF de handy-computer |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible en la informacion | no disponible | no disponible | Apache-2.0 | Modelo base original |
| handy-computer/cohere-transcribe-2.0-nano-gguf | no disponible | no disponible | GGUF | Apache-2.0 | Conversion origen, revision `e964315c3683c5c767418452ccce0819f455ac11` |

No se dispone de datos de rendimiento comparado con otros modelos ASR en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como todo modelo ASR, puede generar texto incorrecto en audio con ruido o voces solapadas, pero no hay datos especificos.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados en la informacion disponible; no asumir cobertura multilingue sin verificar el modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia.
- Caveats de produccion: este nodo es una copia sin cambios de otro repositorio (handy-computer), con 0 descargas y 0 likes en el momento de la consulta; no es el repositorio canonico. La cuantizacion Q8_0 puede introducir diferencias de precision frente a los pesos originales, no evaluadas en la informacion disponible. El runtime `transcribe.cpp` es menos comun que alternativas como llama.cpp, por lo que conviene verificar su mantenimiento y soporte antes de adoptarlo en produccion.

## Enlaces

- Hugging Face (este nodo): https://huggingface.co/tozuo/cohere-transcribe-2.0-nano-gguf
- Repositorio origen de la conversion GGUF: https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
