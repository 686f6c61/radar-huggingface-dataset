# swdq/NemoChonk-Nano-95B-A7B-Preview-abliterated-Spark3

## Resumen

NemoChonk-Nano-95B-A7B-Preview-abliterated-Spark3 es un checkpoint cuantizado de forma mixta del modelo NemoChonk Nano 95B A7B Preview, un transformer de tipo mixture-of-experts (MoE) con 95.000 millones de parametros totales y 7.000 millones activos por token, derivado a su vez de una version "abliterated" (con el comportamiento de rechazo modificado) publicada por el usuario mrfakename. El checkpoint lo publica el usuario swdq y esta empaquetado especificamente para ejecutarse en un cluster de tres nodos NVIDIA DGX Spark mediante el motor C++/CUDA `nemochonk-spark`.

El valor principal de esta publicacion no es el modelo en si, sino el formato de pesos: combina INT4 afin (bloques de 32 elementos con escala y offset en FP16), MXFP4 para los expertos enrutados, FP8 E4M3 para proyecciones de atencion y BF16 para prefill, embeddings y el codificador de vision. El paquete ocupa 65,70 GiB repartidos en tres ficheros de rango mas un fichero de vision, lo que permite cargar el modelo sin reconvertir pesos en tiempo de arranque.

Es relevante ahora porque muestra una tendencia practica en el ecosistema open source: checkpoints pre-cuantizados y particionados para hardware concreto, en lugar de pesos genericos que el usuario debe convertir. La contrapartida es que la licencia y el formato propietario imponen restricciones importantes de uso y portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con codificador de vision y MTP |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (7B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 afin (bloques de 32, escala y offset FP16), MXFP4, FP8 E4M3, BF16 |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia "other") |
| Formato de pesos | safetensors en formato empaquetado propio (3 ficheros de rango + `vision.safetensors`), 65,70 GiB en disco |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de 95B parametros totales con 7B activos, lo que reduce el coste de inferencia por token respecto a un denso del mismo tamano. La model card del checkpoint indica la existencia de un modulo MTP (multi-token prediction), expertos compartidos en el modelo principal y expertos enrutados, ademas de un codificador de vision que se carga en el rango 0 cuando hay entrada de imagen. La atencion y las proyecciones de entrada y salida de los expertos se conservan en FP8 E4M3, mientras que las proyecciones de decodificacion, el FFN estandar, los expertos compartidos y la capa de salida a vocabulario usan copias INT4 afin.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se documenta ninguna innovacion de inferencia mas alla del propio esquema de cuantizacion mixta. Si se menciona que el checkpoint incluye una copia `output.draft` en MXFP4 para decodificacion especulativa, y que la segunda matriz de los tensores MXFP4 esta reordenada por unidades. Esta publicacion concreta es solo una conversion: el autor declara explicitamente que no se realizo entrenamiento adicional ni evaluacion de seguridad durante la cuantizacion.

## Capacidades

- Generacion de texto autoregresiva con arquitectura MoE de activacion dispersa (7B activos sobre 95B totales).
- Razonamiento y generacion de codigo: capacidades esperables de un modelo de esta familia, aunque no documentadas en la informacion disponible.
- Vision: soporte de entrada de imagenes mediante el codificador incluido en `vision.safetensors` (3,11 GiB, cargado en el rango 0).
- Decodificacion especulativa: la capa de salida incluye `output.draft` en MXFP4 para filtrar candidatos.
- Prediccion multi-token (MTP): los expertos del modulo MTP estan presentes y cuantizados en MXFP4.
- Comportamiento de rechazo modificado: el modelo base es una variante "abliterated", es decir, con las respuestas de rechazo suprimidas.
- Tool calling, uso de agentes, modo de razonamiento explicito y soporte multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia de alta capacidad en un cluster DGX Spark de tres nodos: el checkpoint esta disenado para cargarse con `--world 3 --trunk mixed` en el motor `nemochonk-spark`, sin reconversion de pesos en el arranque. Es el caso de uso para el que se publico.
- Servicio de chat interno con requisitos de soberania de datos: al ejecutarse en hardware local, permite desplegar un modelo de 95B sin exponer trafico a APIs externas, siempre que se cumplan los terminos de la licencia.
- Analisis de documentos con imagenes: el codificador de vision permite pasar capturas, diagramas o paginas escaneadas junto con texto, con el coste de cargar 3,11 GiB adicionales en el rango 0.
- Generacion de codigo asistida en un entorno aislado: un MoE de 7B activos ofrece una relacion calidad/coste favorable para autocompletado y generacion de funciones, aunque las capacidades de codigo no estan verificadas en la informacion disponible.
- Evaluacion de tecnicas de cuantizacion mixta: el checkpoint sirve como caso de estudio de convivencia de INT4, MXFP4, FP8 y BF16 en un mismo modelo, util para investigar el impacto de cada formato por tipo de matriz.
- Investigacion sobre comportamiento de rechazo: al derivar de una variante abliterated, puede usarse en estudios de seguridad comparando respuestas frente al modelo original de Mistral, con las advertencias eticas correspondientes.
- Prototipado de decodificacion especulativa: la inclusion de `output.draft` permite experimentar con aceleracion de generacion en el motor propietario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Tampoco se documentan mediciones de latencia, throughput ni perplejidad tras la cuantizacion. La model card advierte de que el orden de cuantizacion y acumulacion puede alterar las salidas respecto al modelo original.

## Requisitos de hardware

- VRAM/VRAM equivalente: los pesos ocupan 65,70 GiB en disco (21,98 GiB rango 0, 20,27 GiB rango 1, 20,34 GiB rango 2, 3,11 GiB vision). A esto hay que sumar KV cache, contexto y areas de trabajo, cuyo tamano no se especifica.
- GPU recomendadas: tres nodos NVIDIA DGX Spark, un rango por nodo. El checkpoint esta empaquetado exclusivamente para esa configuracion.
- GPU de consumo: no cabe en una GPU consumer individual. La unica configuracion soportada es el cluster de tres DGX Spark.
- Opciones de despliegue: motor `nemochonk-spark` (C++/CUDA) con `./cluster.sh sync` y `./cluster.sh start`, y los flags `--world 3 --trunk mixed`. No es compatible con Transformers, vLLM, llama.cpp, Ollama ni TGI, ya que usa un formato de empaquetado propio.
- Verificacion: `python3 tools/pack_checkpoint.py --verify`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| swdq/NemoChonk-Nano-95B-A7B-Preview-abliterated-Spark3 | 95B totales / 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight | Solo motor `nemochonk-spark`, 3x DGX Spark |
| mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated | 95B totales / 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight | Pesos sin empaquetar; cargable con loaders estandar |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight | Modelo original de Mistral, sin modificacion de rechazo |

Los tres comparten arquitectura y numero de parametros; las diferencias estan en el comportamiento de rechazo (variantes abliterated) y en el formato de distribucion (empaquetado para DGX Spark frente a pesos convencionales). No se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- La variante "abliterated" modifica el comportamiento de rechazo del modelo original: puede producir contenido que el modelo base rechazaria. No se ha realizado evaluacion de seguridad sobre esta conversion.
- La cuantizacion mixta (INT4, MXFP4, FP8) puede degradar la calidad respecto al modelo en BF16; el autor advierte de que el orden de cuantizacion y acumulacion altera las salidas.
- El formato de pesos es propio y no es compatible con Transformers ni con motores de inferencia estandar, lo que bloquea su uso fuera de `nemochonk-spark`.
- Requiere exactamente tres nodos DGX Spark; no hay soporte documentado para otras configuraciones de hardware.
- La licencia Mistral 5 Ecosystem Open-Weight impone condiciones que deben revisarse antes de cualquier uso comercial; el texto completo esta en el fichero LICENSE.md del repositorio.
- No hay informacion sobre idiomas soportados, longitud de contexto ni sesgos conocidos.
- El repositorio tiene 30 descargas y 0 likes, y la fecha de creacion indicada es 2026-12-19; se trata de una publicacion de terceros sin validacion de la comunidad.
- El campo `inference: false` en los metadatos indica que no esta pensado para la Inference API de Hugging Face.
- Los tensores se almacenan como `U8`, por lo que el tamano en bytes no refleja la precision real de cada matriz.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/swdq/NemoChonk-Nano-95B-A7B-Preview-abliterated-Spark3
- Modelo base (abliterated): https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/swdq/NemoChonk-Nano-95B-A7B-Preview-abliterated-Spark3/blob/main/LICENSE.md
