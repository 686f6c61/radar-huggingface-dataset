# whisperian/cohere-transcribe-2.0-nano-onnx

## Resumen

Cohere Transcribe 2.0 Nano (ONNX) es la conversion al formato ONNX del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0-nano, desarrollado originalmente por Cohere Labs y convertido por el usuario whisperian. El objetivo de esta version es ofrecer inferencia mas rapida y con menor consumo de memoria que el modelo original, manteniendo la precision en la transcripcion. El modelo esta pensado para ejecutarse en CPU mediante ONNX Runtime, sin necesidad de GPU.

Se trata de un modelo de speech-to-text de tipo encoder-decoder con 4 capas en el decodificador y representaciones ocultas de 768 dimensiones, capaz de transcribir audio mono a 16 kHz en 14 idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino). Incluye deteccion automatica de idioma, modo verbatim y modo clean (eliminacion de disfluencias), y soporte opcional de marcas de tiempo por palabra.

Su relevancia actual radica en que empaqueta un modelo ASR multilingue en un paquete ONNX de tan solo 284 MB (490 MB descomprimido) para texto, o 340 MB (546 MB descomprimido) con marcas de tiempo, lo que facilita el despliegue en entornos sin GPU y en produccion de bajo coste. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (4 capas en el decodificador, hidden size 768) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en fragmentos; ventana de entrada de T frames a 16 kHz) |
| Tipos de cuantizacion | Pesos MatMul en 4 bits (encoder y cache initializer); decodificador INT8; requiere operador `com.microsoft::MatMulNBits` de ONNX Runtime |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos `encoder/model.onnx`, `cache_init/model.onnx`, `decoder/model.onnx`, opcional `encoder/model_with_timestamps.onnx` y `alignment/model.onnx`) |

## Arquitectura y entrenamiento

El modelo es un encoder-decoder de tipo transformer orientado a reconocimiento automatico del habla. El encoder recibe caracteristicas de entrada de forma `[1, T, 128]` (T frames) y produce un estado oculto de forma `[1, S, 768]`, donde S es la longitud de salida del encoder. El decodificador opera con 4 capas (numeradas 0 a 3), atencion cruzada con 8 cabezas (caches de forma `[1, 8, S, 128]`) y atencion propia con 4 cabezas (caches de forma `[1, 4, P, 128]`). La salida de logits tiene dimension `[1, L, 16384]`, lo que indica un vocabulario de 16384 tokens.

La conversion a ONNX aplica cuantizacion de pesos MatMul en 4 bits al encoder y al inicializador de cache, e INT8 al decodificador (este ultimo proveniente de la exportacion de Masterx). El proceso de inferencia requiere ejecutar el encoder y el inicializador de cache una vez por fragmento de audio, alimentar el prompt definido en `config.json` (seccion `onnx_bundle.prompts`) en una sola llamada al decodificador y seleccionar el token de mayor puntuacion en cada paso hasta `eos_token_id` o `max_length`, reutilizando el cache de atencion cruzada y arrastrando el cache de atencion propia actualizado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card original del modelo base no se incluye en los datos disponibles.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas, con deteccion automatica de idioma mediante `--language auto`.
- Modo verbatim (transcribe el habla tal como se pronuncia) y modo clean (elimina disfluencias del habla).
- Generacion opcional de marcas de tiempo por palabra (inicio y fin en segundos) mediante los grafos `model_with_timestamps.onnx` y `alignment/model.onnx`.
- Procesamiento de grabaciones largas mediante division automatica en fragmentos manejables.
- Ejecucion en CPU con ONNX Runtime, sin requerir GPU.
- Integracion con otros runtimes siempre que soporten el operador `com.microsoft::MatMulNBits`.
- No se menciona soporte de tool calling, function calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones y videoconferencias: el modelo divide grabaciones largas en fragmentos y transcribe en 14 idiomas, lo que permite generar actas automaticas en entornos corporativos multilingues sin depender de GPU.
- Subtitulado de video con marcas de tiempo: usando `--timestamps`, se obtienen tiempos de inicio y fin por palabra (el 90% dentro de 20 ms del Montreal Forced Aligner en pruebas con LibriSpeech), adecuado para generar subtitulos sincronizados.
- Atencion al cliente por voz: la deteccion automatica de idioma y el modo clean permiten transcribir llamadas eliminando muletillas, facilitando el analisis posterior de conversaciones.
- Archivado y busqueda de audio: la transcripcion en CPU con un paquete de 284 MB permite indexar grandes volumenes de grabaciones en servidores sin acelerador hardware.
- Investigacion linguistica y corpus: el soporte de 14 idiomas y el modo verbatim permiten generar transcripciones fieles para estudios foneticos y de variacion linguistica.
- Despliegue en dispositivos de borde: el tamano reducido (490 MB descomprimido en modo texto) y la ejecucion en CPU con ONNX Runtime lo hacen viable en equipos modestos o entornos embebidos.
- Accesibilidad: generacion de transcripciones en tiempo casi real para personas con discapacidad auditiva en aplicaciones de escritorio o web que ejecuten ONNX Runtime.

## Benchmarks y rendimiento

La model card proporciona resultados de precision comparando la version ONNX con el modelo original sobre 300 grabaciones en los 14 idiomas. No se han publicado resultados de benchmarks estandar (WER, MMLU, etc.) en la informacion disponible.

| Idioma | Grabaciones probadas | Con errores de significado | Con errores menores |
|---|---:|---:|---:|
| Vietnamita | 23 | 1 | 1 |
| Chino | 21 | 1 | 0 |
| Griego | 19 | 0 | 2 |
| Coreano | 21 | 1 | 1 |
| Polaco | 22 | 1 | 2 |
| Arabe | 21 | 1 | 0 |
| Italiano | 19 | 0 | 1 |
| Neerlandes | 21 | 0 | 1 |
| Aleman | 18 | 2 | 0 |
| Frances | 22 | 1 | 1 |
| Japones | 24 | 1 | 0 |
| Portugues | 23 | 0 | 0 |
| Ingles | 23 | 0 | 0 |
| Espanol | 23 | 0 | 1 |

En total, 9 grabaciones presentaron errores nuevos que cambiaban el significado (generalmente en una sola palabra) y 10 tuvieron errores menores de ortografia o gramatica. En 15 grabaciones de LibriSpeech en ingles, el modelo transcribio correctamente y en orden 372 de las 386 palabras de referencia. La version sin marcas de tiempo transcribio un 17% mas rapido y uso un 7,4% menos de memoria pico en pruebas iniciales.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para ejecutarse en CPU con ONNX Runtime.
- Memoria RAM estimada: no disponible de forma explicita, pero el paquete descomprimido ocupa 490 MB (texto) o 546 MB (con marcas de tiempo), por lo que se recomienda al menos 2-4 GB de RAM libre para la inferencia.
- GPU recomendadas: no requeridas; no se documenta soporte GPU en la informacion disponible.
- Cabe en GPU consumer: no aplica (ejecucion en CPU).
- Opciones de despliegue: ONNX Runtime (CPU); scripts `unpack.py`, `transcribe.py` y `word_timestamps.py` incluidos en el repositorio. Requiere Python 3.11 o superior.
- Latencia y throughput: no se proporcionan cifras absolutas; solo se indica una mejora del 17% en velocidad y 7,4% menos memoria pico al omitir marcas de tiempo.

## Comparativa con modelos similares

No se dispone de datos de rendimiento (WER u otras metricas) del modelo base ni de alternativas en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (ONNX) | no disponible | no disponible | 14 | Apache 2.0 | ONNX |
| CohereLabs/cohere-transcribe-2.0-nano (original) | no disponible | no disponible | 14 | no disponible | no disponible |
| Masterx/cohere-transcribe-2.0-nano-ONNX | no disponible | no disponible | 14 | no disponible | ONNX (INT8) |

No se han identificado en la informacion disponible otros modelos ASR comparables con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La comparacion de precision se basa en solo 300 grabaciones (aproximadamente 20 por idioma), una muestra reducida que limita la robustez estadistica de las conclusiones.
- Se detectaron 9 casos de errores que cambian el significado y 10 con errores menores sobre 300 grabaciones; en produccion esto puede traducirse en transcripciones incorrectas que requieran revision humana.
- El modelo requiere audio mono a 16 kHz; no se documenta soporte para otras frecuencias de muestreo ni para audio multicanal.
- La cuantizacion a 4 bits e INT8 puede introducir degradaciones adicionales no cuantificadas en dominios distintos al de las pruebas (grabaciones limpias).
- Requiere ONNX Runtime con soporte del operador `com.microsoft::MatMulNBits`; otros runtimes pueden no ser compatibles sin adaptacion.
- No se dispone de informacion sobre sesgos linguisticos, de acento o de dominio del modelo original.
- No se documenta el comportamiento en audio con ruido, solapamiento de hablantes o musica de fondo.
- La licencia Apache 2.0 permite uso comercial, pero se debe consultar `NOTICE.md` para la atribucion y los detalles de conversion.
- El modelo base es de Cohere Labs; la version ONNX es una conversion de terceros (whisperian) y no esta mantenida oficialmente por Cohere.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/whisperian/cohere-transcribe-2.0-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Exportacion ONNX de referencia (Masterx): https://huggingface.co/Masterx/cohere-transcribe-2.0-nano-ONNX
- Timestamps de referencia (Montreal Forced Aligner sobre LibriSpeech): https://github.com/MontrealCorpusTools/aligned-librispeech
