# Saystroke/cohere-transcribe-03-2026-gguf

## Resumen

Cohere Transcribe 03-2026 en formato GGUF es una cuantizacion Q8_0 del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-03-2026, publicada por el usuario Saystroke para su uso con el runtime transcribe.cpp dentro de la aplicacion Saystroke. El modelo base lo desarrolla Cohere Labs y resuelve la transcripcion de audio a texto en 14 idiomas, con 2.049.026.832 parametros (aproximadamente 2,0B) y un peso en disco de 2,41 GB en Q8_0.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de transcripcion de 2B parametros en local mediante un runtime C++ especializado, sin depender de servicios en la nube. El repo ocupa 2,4 GB y se distribuye bajo licencia Apache 2.0, la misma del modelo base. El pipeline declarado en el Hub es automatic-speech-recognition.

Se trata de una redistribucion de la conversion GGUF de handy-computer, sin modificaciones respecto al archivo original, y esta orientada a la transcripcion posterior a la grabacion (transcription after recording) en la aplicacion Saystroke.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de speech-to-text; la model card no detalla la arquitectura interna) |
| Parametros totales | 2.049.026.832 (aproximadamente 2,0B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado: cohere-transcribe-03-2026-Q8_0.gguf) |
| Idiomas soportados | 14: en, fr, de, es, it, pt, nl, pl, el, ar, ja, zh, vi, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Lo unico documentado es que el modelo base es CohereLabs/cohere-transcribe-03-2026, con 2,0B parametros, y que esta publicacion es una conversion a GGUF en cuantizacion Q8_0 realizada por handy-computer y redistribuida sin cambios por Saystroke.

El runtime de inferencia asociado es transcribe.cpp, un motor en C++ para modelos de transcripcion en formato GGUF. La model card indica que la inferencia se ejecuta en local en el ordenador del usuario y que el modelo esta pensado para transcribir despues de finalizar la grabacion, no en streaming en tiempo real.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) sobre audio grabado.
- Cobertura de 14 codigos de idioma: ingles, frances, aleman, espanol, italiano, portugues, neerlandes, polaco, griego, arabe, japones, chino, vietnamita y coreano.
- Transcripcion posterior a la grabacion dentro de la aplicacion Saystroke (flujo: grabar, detener y obtener la transcripcion).
- Inferencia local mediante el runtime transcribe.cpp, sin envio de audio a servicios externos.
- No se documentan capacidades de traduccion, diarizacion de hablantes, marcas de tiempo, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el modelo procesa el audio una vez finalizada la grabacion y devuelve el texto sin salir del equipo, lo que resulta adecuado para contenido confidencial que no debe enviarse a APIs externas.
- Subtitulado de grabaciones en varios idiomas: al cubrir 14 idiomas, un mismo despliegue sirve para material en espanol, ingles, frances, aleman, japones o arabe sin cambiar de modelo.
- Dictado en aplicaciones de escritorio: la integracion con Saystroke y transcribe.cpp permite ofrecer dictado offline con un archivo de 2,41 GB en disco y requisitos de memoria moderados.
- Archivado y busqueda de audio: transcribir grandes volumenes de grabaciones para indexarlas y hacerlas consultables por texto, aprovechando que la inferencia local evita costes por minuto de API.
- Accesibilidad: generacion de transcripciones de clases, charlas o videos para personas con discapacidad auditiva, ejecutable en equipos sin GPU dedicada.
- Prototipado de pipelines ASR en C++: transcribe.cpp y el GGUF Q8_0 permiten integrar reconocimiento de voz en aplicaciones nativas sin dependencias de Python.
- Investigacion comparativa de cuantizaciones: el archivo Q8_0 permite medir el impacto de la cuantizacion frente al modelo base en el mismo conjunto de evaluacion.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son mediciones del upstream (handy-computer) para esta cuantizacion, que Saystroke declara no haber reproducido de forma independiente:

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 1,27% |

No se han publicado en la informacion disponible resultados de benchmarks multilingues, de otros conjuntos de evaluacion ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo Q8_0 ocupa 2,41 GB en disco, por lo que se necesita al menos esa cantidad de memoria mas el espacio adicional para el motor transcribe.cpp y los buffers de audio, segun advierte la model card.
- GPU recomendadas: no disponible (la model card no especifica GPU).
- Ejecucion en GPU consumer: previsiblemente viable en tarjetas con 4 GB o mas de VRAM por el tamano del archivo Q8_0, aunque el autor no publica requisitos confirmados; no disponible como dato verificado.
- Opciones de despliegue: transcribe.cpp mediante la aplicacion Saystroke; no se documentan otras integraciones (vLLM, llama.cpp, Ollama, TGI) para este archivo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/cohere-transcribe-03-2026-gguf | 2,0B | no disponible | WER 1,27% en LibriSpeech test-clean (medicion upstream) | Apache 2.0 | GGUF Q8_0 en Hugging Face |
| CohereLabs/cohere-transcribe-03-2026 | 2,0B | no disponible | no disponible | Apache 2.0 | Modelo base en Hugging Face |
| handy-computer/cohere-transcribe-03-2026-gguf | 2,0B | no disponible | WER 1,27% en LibriSpeech test-clean | Apache 2.0 | GGUF en Hugging Face (origen de esta conversion) |

No se dispone de datos en la informacion proporcionada sobre otros modelos ASR comparables (por ejemplo, Whisper u otros) para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion en transcripcion: no se han publicado analisis de errores ni de comportamiento con audio ruidoso, musica o silencios; el unico dato es el WER en LibriSpeech test-clean, un conjunto de lectura en ingles.
- La evaluacion publicada cubre unicamente ingles (LibriSpeech test-clean); el rendimiento en los otros 13 idiomas no esta documentado.
- Los resultados de WER proceden de mediciones del upstream y no han sido reproducidos de forma independiente por Saystroke.
- El modelo esta orientado a transcripcion posterior a la grabacion; no se documenta soporte de streaming en tiempo real.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo tiene su propia licencia separada de la aplicacion Saystroke, que es MIT.
- La model card advierte de que el tamano de descarga es el tamano en disco y que hay que reservar memoria adicional para el motor y los buffers de audio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad sobre esta redistribucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/cohere-transcribe-03-2026-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/cohere-transcribe-03-2026-gguf/resolve/main/cohere-transcribe-03-2026-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/cohere-transcribe-03-2026-gguf/blob/main/LICENSE
- Creditos: https://huggingface.co/Saystroke/cohere-transcribe-03-2026-gguf/blob/main/NOTICE
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Conversion GGUF de origen (handy-computer): https://huggingface.co/handy-computer/cohere-transcribe-03-2026-gguf/blob/dfa4adebb64f3076b7b6b90b721275cc069cb421/README.md
- Perfil del autor: https://huggingface.co/Saystroke
- Catalogo de modelos de voz: https://huggingface.co/Saystroke/speech-models
