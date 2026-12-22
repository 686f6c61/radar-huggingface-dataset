# Soothsayer-CK/whisper-large-v3

## Resumen

Repositorio de redistribucion de Whisper large-v3, el modelo de reconocimiento automatico del habla (ASR) de OpenAI, publicado por el usuario Soothsayer-CK para su uso en el proyecto Soothsayer Saga. No se trata de un modelo nuevo ni de un fine-tuning: es una copia empaquetada en dos formatos de inferencia (GGML para whisper.cpp y ONNX cuantizado en int8) del checkpoint original `openai/whisper-large-v3`.

Whisper large-v3 es un transformer encoder-decoder de tipo seq2seq entrenado para transcribir y traducir audio, con soporte declarado para alrededor de 100 idiomas. El interes de esta copia concreta es que ofrece artefactos listos para ejecucion en CPU, incluida una variante ONNX pensada para procesadores sin AVX2, con el preprocesado de audio (16 kHz) integrado en el propio grafo.

El repositorio ocupa 5,0 GB y contiene el binario GGML de 3,10 GB y los ficheros ONNX int8 (encoder y decoder con sus ficheros de datos asociados), ademas de `tokens.txt` y un `SHA256SUMS` con checksums. La licencia declarada es MIT, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq) de Whisper |
| Parametros totales | 1.550 millones (large-v3, segun el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (caracteristica de Whisper) |
| Tipos de cuantizacion | GGML (fichero `ggml-large-v3.bin`); ONNX int8 con pesos redondeados a 7 bits por canal y algunas capas en float16 |
| Idiomas soportados | Alrededor de 100 idiomas (segun la model card del autor); lista detallada no disponible |
| Licencia | MIT |
| Formato de pesos | GGML (`.bin`) y ONNX (`.onnx` + `.onnx.data`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3 de OpenAI: un encoder que procesa espectrogramas log-Mel de 30 segundos y un decoder autorregresivo que genera tokens de texto, con tokens especiales para idioma, tarea (transcripcion o traduccion) y marcas de tiempo. El modelo base tiene 1.550 millones de parametros.

Esta copia no aporta entrenamiento adicional ni modificaciones de pesos respecto al original. El fichero GGML es, segun el autor, el de whisper.cpp sin cambios. La unica transformacion tecnica es la exportacion a ONNX para CPU sin AVX2: los pesos se redondearon a 7 bits por canal (con algunas capas mantenidas en float16) y se integro la preparacion de audio en el grafo, de modo que la entrada es audio a 16 kHz. No se dispone de datos sobre el dataset de entrenamiento original, el numero de tokens ni si hubo etapas de RLHF o DPO.

## Capacidades

- Transcripcion de audio a texto en alrededor de 100 idiomas.
- Traduccion de audio a texto en ingles (tarea de traduccion de Whisper).
- Generacion de marcas de tiempo a nivel de segmento.
- Deteccion automatica de idioma.
- Ejecucion en CPU mediante whisper.cpp (GGML) y ONNX Runtime (ONNX int8), esta ultima orientada a CPUs sin AVX2.
- Entrada de audio a 16 kHz en la variante ONNX, con el preprocesado incluido en el modelo.
- No dispone de tool calling, modo agente, vision, audio de salida ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y llamadas: el modelo convierte grabaciones en texto con marcas de tiempo, util para generar actas y buscadores sobre el contenido hablado. La ventana de 30 segundos por segmento permite procesar audios largos por trozos.
- Subtitulado de video: la salida con timestamps y el soporte de decenas de idiomas lo hacen adecuado para generar subtitulos en pipelines de postproduccion.
- Traduccion de contenido hablado a ingles: la tarea de traduccion integrada permite obtener texto en ingles directamente desde audio en otro idioma, sin pasar por un sistema de traduccion separado.
- Despliegue en servidores sin GPU ni AVX2: la variante ONNX int8 con preprocesado integrado esta pensada para CPUs antiguas, lo que permite transcripcion en entornos de bajo coste o hardware embebido.
- Integracion en aplicaciones de escritorio: el fichero GGML de whisper.cpp se ejecuta localmente sin dependencias de red, util para dictado y notas de voz en aplicaciones offline.
- Analisis de grabaciones de atencion al cliente: transcripcion masiva por lotes en CPU para extraer texto y alimentar busquedas o clasificadores posteriores.
- Accesibilidad: generacion de transcripciones para contenido audiovisual en entornos educativos o institucionales con requisitos de accesibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta copia no incluye metricas de WER ni comparativas; cualquier dato de rendimiento corresponderia al modelo base `openai/whisper-large-v3`, no documentado en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1.550 millones de parametros, la inferencia en GPU requiere del orden de 3 a 6 GB segun la precision, aunque esta copia esta orientada a CPU.
- GPU recomendadas: no disponible; el repositorio no documenta requisitos de GPU.
- Ejecucion en consumer GPU: no documentada en esta ficha; el formato GGML es compatible con whisper.cpp, que puede ejecutarse en CPU y en GPU segun el backend compilado.
- Opciones de despliegue: whisper.cpp con `ggml-large-v3.bin`; ONNX Runtime con los ficheros `encoder.int8.onnx` y `decoder.int8.onnx` (variante para CPU sin AVX2). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| Soothsayer-CK/whisper-large-v3 (esta copia) | 1.550 M | 30 s por segmento | MIT | GGML y ONNX int8 en este repo |
| openai/whisper-large-v3 | 1.550 M | 30 s por segmento | MIT | Pesos originales en formato PyTorch/safetensors |
| openai/whisper-medium | 769 M | 30 s por segmento | MIT | Pesos originales en Hugging Face |
| openai/whisper-small | 244 M | 30 s por segmento | MIT | Pesos originales en Hugging Face |

La diferencia frente al modelo original es el formato y la cuantizacion: esta copia anade artefactos GGML y ONNX int8 listos para CPU, mientras que `openai/whisper-large-v3` se distribuye en el formato nativo de PyTorch. Los modelos medium y small son alternativas de menor tamano y menor coste computacional, con menor precision esperada. No hay datos de benchmarks en la informacion disponible para comparar rendimiento numerico.

## Limitaciones y advertencias

- Es una redistribucion no oficial: el autor indica que no es trabajo de Soothsayer Saga y que OpenAI no respalda esta copia. Para produccion conviene verificar los checksums de `SHA256SUMS` o usar el repositorio original.
- La cuantizacion ONNX a 7 bits por canal y la variante int8 pueden degradar la precision de transcripcion respecto al modelo en punto flotante; no se han publicado mediciones de esa perdida.
- El modelo base Whisper es conocido por alucinar texto en silencios, ruido o audios muy cortos; no hay en esta informacion datos especificos sobre ese comportamiento en esta copia.
- La lista de idiomas no esta detallada en el repositorio; solo se indica "alrededor de 100 idiomas".
- La ventana de 30 segundos por segmento limita el contexto de audio por paso; audios largos requieren segmentacion externa.
- No hay informacion sobre sesgos del modelo en esta ficha; los sesgos del modelo base no estan documentados aqui.
- La licencia MIT permite uso comercial, pero al tratarse de una copia de terceros conviene conservar el texto de `LICENSE` y la atribucion a OpenAI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validacion por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Soothsayer-CK/whisper-large-v3
- Modelo base original: https://huggingface.co/openai/whisper-large-v3
