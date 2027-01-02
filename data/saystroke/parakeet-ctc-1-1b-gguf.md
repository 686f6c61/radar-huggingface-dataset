# Saystroke/parakeet-ctc-1.1b-gguf

## Resumen
Saystroke/parakeet-ctc-1.1b-gguf es una conversión a formato GGUF (cuantización Q8_0) del modelo de reconocimiento automático del habla nvidia/parakeet-ctc-1.1b, redistribuida sin cambios por el autor Saystroke para su uso en la aplicación de transcripción local transcribe.cpp. Se trata de un modelo CTC (Connectionist Temporal Classification) de 1.1B parámetros orientado a la transcripción de audio en inglés con marcas de tiempo, empaquetado en un único archivo de 1.26 GB que permite inferencia local en el equipo del usuario.

El modelo resuelve la transcripción de voz a texto sin depender de servicios en la nube: el usuario graba audio y, al detener la grabación, obtiene la transcripción generada localmente. Es relevante para desarrolladores y usuarios que necesitan privacidad, funcionamiento sin conexión y un despliegue sencillo mediante un runtime ligero (transcribe.cpp) en lugar de un stack de GPU completo.

La ficha se basa únicamente en la información disponible en el Hub y en la model card; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (Connectionist Temporal Classification) para ASR, derivada de nvidia/parakeet-ctc-1.1b; detalles internos (transformer/SSM) no disponibles |
| Parametros totales | 1.062.626.305 (aproximadamente 1.1B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica publicada en el repo) |
| Idiomas soportados | ingles (codigo: en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF |

Datos adicionales del repo: tamano del repo 1.3 GB, archivo `parakeet-ctc-1.1b-Q8_0.gguf` de 1.26 GB, SHA-256 `4f66c66bdef2c6901384a218a01d8a614698010e880bbdfe44f3bcf0b11ae0f2`. Runtime indicado: transcribe.cpp. Caracteristica destacada: timestamps.

## Arquitectura y entrenamiento
El modelo subyacente es nvidia/parakeet-ctc-1.1b, un modelo de reconocimiento automatico del habla basado en CTC con 1.1B parametros. La version publicada por Saystroke es una cuantizacion Q8_0 en GGUF obtenida a partir de la conversion GGUF de Handy (`handy-computer/parakeet-ctc-1.1b-gguf`), redistribuida sin modificaciones. Al ser una conversión de pesos, no se ha realizado ningun reentrenamiento ni ajuste adicional en este repositorio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas por parte del autor de esta cuantizacion. La model card indica que la cuantizacion proviene de Handy y que Saystroke no ha reproducido de forma independiente las metricas de calidad.

## Capacidades
- Transcripcion automatica de voz a texto en ingles (pipeline: automatic-speech-recognition).
- Generacion de marcas de tiempo (timestamps) junto con la transcripcion.
- Funcionamiento local: la inferencia se ejecuta en el ordenador del usuario mediante transcribe.cpp, sin envio de audio a servicios externos.
- Integracion en la aplicacion Saystroke: descarga del modelo desde el catalogo y transcripcion al detener la grabacion.
- No se documentan capacidades de traduccion, diarizacion de hablantes, vision, audio generation ni tool calling; no disponibles.

## Casos de uso
- Transcripcion de reuniones y notas de voz en local: el usuario graba una reunion o una nota de voz y obtiene el texto transcrito con marcas de tiempo, sin salida de datos a la nube, gracias al empaquetado GGUF y al runtime transcribe.cpp.
- Aplicaciones de privacidad y cumplimiento (RGPD): al ejecutarse la inferencia en el equipo del usuario, se evita el envio de audio a terceros, lo que resulta adecuado para entornos con requisitos de confidencialidad.
- Subtitulado y alineacion temporal: las marcas de tiempo permiten generar subtitulos con referencia temporal a partir de grabaciones en ingles.
- Prototipado rapido de funcionalidades de voz en escritorio: un unico archivo GGUF de 1.26 GB con transcribe.cpp simplifica la integracion en aplicaciones de escritorio.
- Transcripcion de contenido multimedia offline (podcasts, entrevistas, clases): util en equipos sin conexion estable o en entornos aislados.
- Automatizacion de flujos documentales: convertir grabaciones de voz en texto para indexacion, busqueda o resumen posterior con otros modelos, manteniendo el audio en local.
- Evaluacion comparativa de cuantizaciones: al disponer de WER de referencia (LibriSpeech test-clean 1.85%), sirve como punto de partida para medir el impacto de la cuantizacion Q8_0 frente al modelo original.

## Benchmarks y rendimiento

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 1.85% |

Datos aportados por la model card, procedentes de las mediciones upstream de Handy (`handy-computer/parakeet-ctc-1.1b-gguf`) para esta cuantizacion. Saystroke no ha reproducido estos resultados de forma independiente. No se han publicado otros resultados de benchmarks (por ejemplo, LibriSpeech test-other, Common Voice) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo Q8_0 ocupa 1.26 GB en disco; se debe reservar memoria adicional para el motor transcribe.cpp y los buffers de audio. El modelo puede ejecutarse en CPU o GPU segun lo soporte el runtime; no disponible la estimacion exacta de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Uso en GPU de consumo: probable en tarjetas con 2 GB o mas de VRAM (dado el tamano de 1.26 GB), pero no confirmado por el autor; ejecucion en CPU es la opcion mas portable indicada.
- Opciones de despliegue: transcribe.cpp (runtime indicado). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/parakeet-ctc-1.1b-gguf | 1.1B | no disponible | WER 1.85% en LibriSpeech test-clean (cuantizacion Q8_0) | CC-BY-4.0 | GGUF, transcribe.cpp |
| nvidia/parakeet-ctc-1.1b | 1.1B | no disponible | no disponible en esta ficha | no disponible | modelo original en el Hub de NVIDIA |
| handy-computer/parakeet-ctc-1.1b-gguf | 1.1B | no disponible | WER 1.85% en LibriSpeech test-clean (fuente de las mediciones) | no disponible | GGUF |

No se dispone de datos suficientes para comparar con otras alternativas (por ejemplo, Whisper u otros modelos ASR) en parametros, contexto y rendimiento; no disponible.

## Limitaciones y advertencias
- Solo soporta ingles (codigo de idioma en); no esta validado para castellano ni otros idiomas.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; debe conservarse la atribucion correspondiente y revisar el archivo LICENSE del repositorio.
- La cuantizacion Q8_0 puede degradar ligeramente la calidad respecto al modelo original; las metricas publicadas (WER 1.85%) no han sido reproducidas de forma independiente por Saystroke.
- El modelo se distribuye "tal cual" desde la conversion de Handy; no hay garantias de mantenimiento ni soporte por parte del autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni evidencia de uso en produccion.
- Al ser un modelo CTC de transcripcion, no realiza tareas generativas complejas (resumen, traduccion, razonamiento) ni tool calling.
- No disponible informacion sobre sesgos, limitaciones de longitud de audio o rendimiento en audio ruidoso.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Saystroke/parakeet-ctc-1.1b-gguf
- Descarga del GGUF: https://huggingface.co/Saystroke/parakeet-ctc-1.1b-gguf/resolve/main/parakeet-ctc-1.1b-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/parakeet-ctc-1.1b-gguf/blob/main/LICENSE
- Creditos: https://huggingface.co/Saystroke/parakeet-ctc-1.1b-gguf/blob/main/NOTICE
- Catalogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Modelo original: https://huggingface.co/nvidia/parakeet-ctc-1.1b
- Conversion GGUF de Handy: https://huggingface.co/handy-computer/parakeet-ctc-1.1b-gguf/blob/a9607fbeb480b4a66a3e8bd77efc490e8410cdd4/README.md
