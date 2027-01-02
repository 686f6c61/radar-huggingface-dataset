# Saystroke/canary-1b-flash-gguf

## Resumen

Canary 1B Flash GGUF es una redistribución en formato GGUF del modelo de reconocimiento automático del habla nvidia/canary-1b-flash, publicada por Saystroke. Se trata de una cuantización Q8_0 orientada a ejecutar transcripción de voz en local mediante el runtime transcribe.cpp, con soporte para inglés, alemán, español y francés.

El modelo original tiene 890 millones de parámetros y resuelve dos tareas principales: transcripción de audio a texto y traducción entre los cuatro idiomas soportados. Su relevancia radica en que permite desplegar un sistema ASR multilingüe de calidad competitiva (WER de 1,62 % en LibriSpeech test-clean) en equipos de consumo, sin depender de servicios en la nube.

La ficha se centra en la versión GGUF redistribuida por Saystroke, que mantiene sin cambios el modelo convertido por handy-computer a partir de nvidia/canary-1b-flash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo ASR original de NVIDIA; la model card no detalla la arquitectura interna) |
| Parametros totales | 890.042.496 (aproximadamente 890 M) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado: canary-1b-flash-Q8_0.gguf) |
| Idiomas soportados | Ingles (en), aleman (de), espanol (es), frances (fr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base nvidia/canary-1b-flash ni sus datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card de la redistribucion solo indica que se trata de una conversion a GGUF del modelo original de NVIDIA, realizada por handy-computer y redistribuida sin cambios por Saystroke.

El paquete incluye el archivo canary-1b-flash-Q8_0.gguf con un tamano de descarga de 1,05 GB (el repositorio completo ocupa 1,0 GB segun los metadatos del Hub). El modelo esta pensado para ejecutarse con el runtime transcribe.cpp, que gestiona la inferencia local. La model card advierte que el tamano de descarga es el espacio en disco y que debe reservarse memoria adicional para el motor y los buffers de audio.

## Capacidades

- Transcripcion automatica del habla (speech-to-text) en ingles, aleman, espanol y frances.
- Traduccion entre los cuatro idiomas soportados (la model card lista "translation" como caracteristica).
- Ejecucion de inferencia en local mediante transcribe.cpp, sin conexion a servicios externos.
- Integracion en la aplicacion Saystroke: el usuario descarga el modelo desde el menu Models y obtiene la transcripcion al detener la grabacion.
- No se documentan capacidades de tool calling, agentes, vision ni otros modos especiales en la informacion proporcionada.

## Casos de uso

- Transcripcion de reuniones en local: el modelo convierte grabaciones de reuniones en ingles, aleman, espanol o frances a texto sin enviar audio a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado de contenido audiovisual multilingue: con soporte para cuatro idiomas y capacidad de traduccion, puede generar subtitulos y traducirlos entre los idiomas cubiertos.
- Dictado por voz en aplicaciones de escritorio: integrado en Saystroke, permite transcribir notas dictadas directamente en el equipo del usuario con un unico archivo GGUF de 1,05 GB.
- Atencion al cliente con transcripcion de llamadas: el modelo puede transcribir conversaciones telefonicas en los cuatro idiomas para su posterior analisis o archivo, ejecutandose en hardware modesto.
- Investigacion en procesamiento del habla: al ser una cuantizacion Q8_0 de un modelo de 890 M de parametros con metricas publicadas en FLEURS y LibriSpeech, sirve como punto de partida reproducible para experimentos de ASR.
- Accesibilidad: transcripcion de audio a texto para personas con discapacidad auditiva en contenidos en ingles, aleman, espanol o frances, con despliegue local en equipos de consumo.
- Traduccion de audio grabado: aprovechando la funcion de traduccion documentada, puede transcribir y traducir grabaciones entre los cuatro idiomas soportados.

## Benchmarks y rendimiento

Los datos proceden de las mediciones upstream citadas en la model card (conversion de handy-computer). Saystroke indica que no ha reproducido estas puntuaciones de forma independiente.

| Evaluacion | Word error rate (menor es mejor) |
|---|---:|
| FLEURS · de | 6,13 % |
| FLEURS · en | 4,75 % |
| FLEURS · es | 6,73 % |
| FLEURS · fr | 7,22 % |
| LibriSpeech test-clean | 1,62 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 1,05 GB en disco; la model card indica que hay que reservar memoria adicional para el motor y los buffers de audio, pero no da una cifra concreta de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: si, por el tamano del archivo (1,05 GB en Q8_0), cabe en practicamente cualquier GPU de consumo moderna; no se especifican modelos concretos.
- Opciones de despliegue: transcribe.cpp (runtime indicado por el autor) y la aplicacion Saystroke; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Saystroke/canary-1b-flash-gguf | 890 M | No disponible | en, de, es, fr | CC-BY-4.0 | GGUF (Q8_0) | WER 1,62 % LibriSpeech test-clean; 4,75-7,22 % FLEURS |
| nvidia/canary-1b-flash | 890 M | No disponible | en, de, es, fr | No disponible en la informacion proporcionada | No disponible | Modelo base del anterior |
| handy-computer/canary-1b-flash-gguf | 890 M | No disponible | en, de, es, fr | No disponible en la informacion proporcionada | GGUF | Origen de las mediciones citadas |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en el material proporcionado.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; como todo modelo ASR, puede producir transcripciones erroneas, especialmente con audio ruidoso o acentos no representados.
- Limitaciones de idioma: solo se soportan ingles, aleman, espanol y frances.
- Limitaciones de contexto: la longitud de contexto no esta disponible.
- Restricciones de licencia: el modelo se distribuye bajo CC-BY-4.0, que permite uso comercial con atribucion; la model card aclara que el modelo tiene su propia licencia, separada de la licencia MIT de la aplicacion Saystroke.
- Verificacion: Saystroke no ha reproducido de forma independiente las puntuaciones de WER citadas; provienen de mediciones upstream.
- Unico formato publicado: solo existe la cuantizacion Q8_0; no hay variantes mas pequenas (Q4, Q5) en la informacion disponible.
- Popularidad: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario.
- Entorno de ejecucion: la model card menciona explicitamente transcribe.cpp como runtime; no se garantiza compatibilidad con otros motores GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/canary-1b-flash-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/canary-1b-flash-gguf/resolve/main/canary-1b-flash-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/canary-1b-flash-gguf/blob/main/LICENSE
- Creditos: https://huggingface.co/Saystroke/canary-1b-flash-gguf/blob/main/NOTICE
- Modelo original: https://huggingface.co/nvidia/canary-1b-flash
- Conversion upstream (handy-computer): https://huggingface.co/handy-computer/canary-1b-flash-gguf/blob/bd27c7ef67ca6347ae2f729a130658466beecc85/README.md
- Perfil de Saystroke: https://huggingface.co/Saystroke
- Catalogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
