# Saystroke/granite-speech-4.1-2b-nar-gguf

## Resumen

Granite Speech 4.1 2B NAR es un modelo de reconocimiento automático de habla (ASR) de 2,3 mil millones de parámetros, publicado originalmente por IBM en el repositorio `ibm-granite/granite-speech-4.1-2b-nar`. Esta ficha corresponde a la redistribución en formato GGUF (cuantización Q8_0) realizada por el usuario Saystroke para el runtime `transcribe.cpp`, orientada a transcripción local de audio grabado en cinco idiomas: inglés, francés, alemán, español y portugués.

El modelo resuelve la transcripción de voz a texto en local, sin depender de servicios en la nube, con un tamaño en disco de 2,50 GB para el archivo Q8_0. La variante "NAR" (non-autoregressive) apunta a un modo de decodificación de transcripción tras finalizar la grabación, tal como describe la model card del redistribuidor. Es relevante porque permite integrar ASR multilingüe en aplicaciones de escritorio y flujos offline con huella de memoria moderada.

El repositorio no aporta datos detallados sobre la arquitectura interna, el dataset de entrenamiento ni resultados de benchmarks propios más allá de una medición de WER heredada de la conversión upstream. La información disponible se limita a los metadatos del Hub, la model card del redistribuidor y la referencia al modelo base de IBM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el identificador "NAR" sugiere decodificacion no autorregresiva; no se detalla en la informacion proporcionada) |
| Parametros totales | 2.254.656.316 (aproximadamente 2,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (formato GGUF) |
| Idiomas soportados | en, fr, de, es, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. La unica referencia tecnica explicita es el sufijo "NAR" del nombre del modelo base (`ibm-granite/granite-speech-4.1-2b-nar`), que en la model card del redistribuidor se asocia a "transcription after recording", es decir, transcripcion una vez finalizada la grabacion. No se confirma en la informacion proporcionada si se trata de un transformador puro, un modelo hibrido ni que innovaciones de decodificacion incorpora.

El artefacto distribuido en este repositorio es una conversion a GGUF Q8_0 realizada por Handy y redistribuida sin cambios por Saystroke. El archivo pesa 2,50 GB en disco y su SHA-256 es `4762df797b9efa1ce0d73d2f5128517c86fdfdba2e9d00cd5cca97e624760b21`. No se documenta en la informacion disponible ningun ajuste fino adicional por parte del redistribuidor.

## Capacidades

- Reconocimiento automatico de habla (speech-to-text) sobre audio grabado, con transcripcion tras detener la grabacion.
- Soporte multilingue en cinco codigos de idioma: ingles (en), frances (fr), aleman (de), espanol (es) y portugues (pt).
- Inferencia local mediante el runtime `transcribe.cpp`, sin necesidad de conexion a servicios externos.
- Integracion en la aplicacion Saystroke: seleccion del modelo desde el menu de modelos, descarga y uso directo sobre la grabacion.
- No se documentan en la informacion disponible capacidades de vision, generacion de texto general, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el modelo procesa audio grabado y devuelve el texto en el idioma hablado, con la ventaja de que todo el procesamiento ocurre en el equipo del usuario sin enviar audio a terceros.
- Subtitulado y actas en espanol para equipos hispanohablantes: al incluir `es` entre los codigos de idioma soportados, permite generar transcripciones de entrevistas, clases o llamadas sin depender de APIs externas.
- Dictado por voz en aplicaciones de escritorio: la integracion con Saystroke permite grabar, detener y obtener la transcripcion en un flujo de escritorio, util para notas rapidas y redaccion asistida.
- Documentacion clinica o legal con requisitos de privacidad: al ejecutarse localmente via `transcribe.cpp`, el audio no sale del dispositivo, lo que encaja en entornos con restricciones de tratamiento de datos.
- Transcripcion multilingue en soporte al cliente: con cinco idiomas (en, fr, de, es, pt), puede transcribir llamadas o mensajes de voz de clientes europeos para su posterior analisis.
- Accesibilidad en contenidos audiovisuales: generacion de transcripciones de videos o podcasts en varios idiomas para publicar texto alternativo o subtitulos base antes de revision humana.
- Prototipado de pipelines ASR en equipos con GPU de consumo: el formato GGUF Q8_0 de 2,50 GB permite desplegar el modelo en portatiles y estaciones de trabajo sin infraestructura dedicada.

## Benchmarks y rendimiento

La model card del redistribuidor incluye una unica medicion de calidad, atribuida a la conversion upstream de Handy:

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 1,29% |

La propia model card advierte de que Saystroke no ha reproducido independientemente estas puntuaciones y recomienda comparar resultados en el mismo idioma y conjunto de prueba. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros idiomas distintos del ingles.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q8_0 ocupa 2,50 GB en disco; hay que anadir memoria para el motor `transcribe.cpp` y los buffers de audio, por lo que conviene reservar varios cientos de MB adicionales (la model card indica explicitamente que "allow additional memory for the engine and audio buffers").
- GPU recomendadas: no disponible en la informacion proporcionada. No se especifican modelos de GPU concretos.
- Cabe en GPU de consumo: si, por tamano (2,50 GB de pesos en Q8_0) deberia caber en tarjetas con 4 GB o mas de VRAM, aunque la informacion disponible no lo confirma ni detalla el consumo exacto.
- Opciones de despliegue: runtime `transcribe.cpp` (formato GGUF) y la aplicacion Saystroke; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Speech 4.1 2B NAR (esta ficha, GGUF Q8_0) | 2,3B | no disponible | WER 1,29% en LibriSpeech test-clean (segun upstream) | Apache 2.0 | GGUF redistribuido por Saystroke; base en `ibm-granite/granite-speech-4.1-2b-nar` |
| ibm-granite/granite-speech-4.1-2b-nar (original) | 2,3B | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | Modelo base en Hugging Face |
| Alternativas de ASR de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion en transcripcion: no se cuantifica en la informacion disponible; las mediciones de WER solo cubren ingles (LibriSpeech test-clean) y no se han verificado por el redistribuidor.
- Limitaciones de idioma: solo se garantizan cinco codigos (en, fr, de, es, pt); el espanol y el portugues no tienen WER publicado en la informacion disponible.
- Restricciones de licencia: el modelo se distribuye bajo Apache 2.0, licencia independiente de la aplicacion Saystroke (MIT). Debe respetarse la licencia del modelo base y conservarse el archivo NOTICE.
- Verificacion: el archivo GGUF es una redistribucion sin cambios de la conversion de Handy; el SHA-256 debe comprobarse tras la descarga.
- Requisitos de memoria: el tamano en disco (2,50 GB) no incluye la memoria del motor ni los buffers de audio.
- Cobertura de la informacion: no hay documentacion sobre arquitectura interna, contexto, latencia ni throughput, lo que limita la planificacion de despliegues en produccion.
- Aviso: las puntuaciones de WER proceden de mediciones upstream y el redistribuidor indica que no las ha reproducido de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/granite-speech-4.1-2b-nar-gguf
- Descarga directa del GGUF Q8_0: https://huggingface.co/Saystroke/granite-speech-4.1-2b-nar-gguf/resolve/main/granite-speech-4.1-2b-nar-Q8_0.gguf?download=true
- Licencia del repositorio: https://huggingface.co/Saystroke/granite-speech-4.1-2b-nar-gguf/blob/main/LICENSE
- Credits / NOTICE: https://huggingface.co/Saystroke/granite-speech-4.1-2b-nar-gguf/blob/main/NOTICE
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-4.1-2b-nar
- Catalogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Conversion upstream de Handy: https://huggingface.co/handy-computer/granite-speech-4.1-2b-nar-gguf/blob/ca53e8273416eb7e888f19bcebbcb9b6ab3edc17/README.md
