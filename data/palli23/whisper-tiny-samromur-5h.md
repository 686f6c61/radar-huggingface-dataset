# palli23/whisper-tiny-samromur-5h

## Resumen

whisper-tiny-samromur-5h es un ajuste fino del modelo Whisper Tiny (39 millones de parametros) sobre un subconjunto anidado de 5 horas del corpus islandes Miljón/samromur-500h. Lo desarrolla Páll Rúnarsson en el HUMI Laboratory (Language and Voice Laboratory) de la Universidad de Reikiavik, y forma parte del conjunto de checkpoints de escalado del articulo "Scaling Smaller ASR Models Against Multilingual ASR Giants for Low-Resource Languages: A Comprehensive Evaluation for Icelandic", en revision para ICASSP 2027.

El modelo aborda el reconocimiento automatico del habla (ASR) en islandes, un idioma de bajos recursos, y su proposito dentro del paper es servir como punto de la curva de escalado: mide como evoluciona el rendimiento de un modelo pequeno cuando se aumenta progresivamente el volumen de datos de entrenamiento. Con solo 37,7 millones de parametros y un repositorio de 0,2 GB, es un checkpoint ligero pensado para experimentacion e investigacion mas que para despliegue comercial de altas prestaciones.

Su relevancia actual radica en la comparacion sistematica entre modelos ASR pequenos entrenados con datos limitados y los grandes modelos multilingues (Whisper Large, MMS, etc.) en un idioma de bajos recursos. La licencia CC BY-SA 4.0 permite reutilizacion con atribucion y compartir igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia Whisper, variante Tiny) |
| Parametros totales | 37.760.640 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | islandes (is) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un ajuste fino del checkpoint Whisper Tiny original de OpenAI, una arquitectura transformer encoder-decoder con atencion multitesta y mecanismo de decodificacion autoregresiva con tokens de tarea e idioma. El modelo base tiene aproximadamente 39 millones de parametros, de los cuales 37,76 millones aparecen en los pesos publicados.

El ajuste se realizo sobre un subconjunto anidado de 5 horas extraido del corpus Miljón/samromur-500h, el conjunto de referencia para ASR en islandes. La model card no detalla hiperparametros de entrenamiento (tasa de aprendizaje, epocas, esquema de aumento de datos ni si hubo decodificacion especulativa o destilacion). El checkpoint forma parte de una serie de escalado en la que cada version usa un volumen creciente de datos del mismo pool, lo que permite aislar el efecto del tamano del corpus sobre el WER y el CER. Los resultados cuantitativos se remiten al articulo, aun no publicado.

## Capacidades

- Reconocimiento automatico del habla en islandes: transcripcion de audio a texto con marcas de tiempo a nivel de segmento propias de Whisper.
- Deteccion de idioma limitada al islandes como idioma de entrenamiento; el modelo no esta ajustado para otros idiomas.
- Manejo de audio de entrada de hasta 30 segundos por ventana, con la logica de troceado y solapamiento habitual de Whisper para audios mas largos.
- No soporta tool calling ni function calling: es un modelo puramente acustico-textual sin interfaz de herramientas.
- No dispone de modo de razonamiento explicito ni de capacidades de vision o audio generativo.
- Capacidad multilingue: no disponible; el entrenamiento se restringe al islandes.

## Casos de uso

- Transcripcion de archivos de audio en islandes para investigacion linguistica: util para generar transcripciones rapidas de corpus pequenos donde el coste computacional es prioritario frente a la precision maxima.
- Punto de referencia en estudios de escalado de datos: sirve como baseline de 5 horas para comparar curvas de WER frente a checkpoints con mas datos del mismo pool.
- Prototipado de pipelines ASR en entornos con recursos limitados: al ocupar 0,2 GB, puede ejecutarse en CPU o GPU de gama baja para validar flujos antes de pasar a modelos mayores.
- Subtitulado automatico de material audiovisual islandes de dominio controlado: adecuado para contenido con vocabulario predecible (noticias, entrevistas) donde el error se puede corregir a posteriori.
- Evaluacion comparativa frente a Whisper Large y MMS en islandes: permite medir la brecha entre modelos pequenos especializados y gigantes multilingues en un mismo conjunto de test.
- Educacion y docencia: ejemplo practico de ajuste fino de Whisper para un idioma de bajos recursos, con pesos publicos y licencia permisiva para materiales didacticos.
- Investigacion en ASR de bajos recursos: base para experimentos de aumento de datos, adaptacion de dominio o destilacion desde modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo en revision para ICASSP 2027 para los valores de WER y CER.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32; aproximadamente 0,2-0,5 GB en fp16, segun el framework y el tamano de lote.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el modelo cabe en tarjetas integradas y en GPUs de gama de entrada (GTX 1050, RTX 3050, etc.).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU para audios cortos.
- Opciones de despliegue: transformers (pipeline de automatic-speech-recognition), faster-whisper (si se convierte a CTranslate2), whisper.cpp u Ollama mediante conversion a GGML/GGUF. No hay conversiones oficiales publicadas en el repositorio.
- Latencia y throughput estimados: no disponibles; al ser un modelo Tiny, se espera una latencia muy baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny-samromur-5h | 37,7 M | no disponible | Islandes | CC BY-SA 4.0 | Hugging Face |
| Whisper Tiny (OpenAI) | ~39 M | 30 s por ventana | Multilingue (99 idiomas) | MIT | Hugging Face, OpenAI |
| Whisper Small (OpenAI) | ~244 M | 30 s por ventana | Multilingue | MIT | Hugging Face, OpenAI |
| MMS (Meta) | ~1 000 M | no disponible | 1100+ idiomas, incluido islandes | CC BY-NC 4.0 | Hugging Face |

La comparacion de rendimiento en islandes no esta disponible en la informacion proporcionada; el articulo asociado es la referencia para esas cifras.

## Limitaciones y advertencias

- Entrenado exclusivamente con 5 horas de audio en islandes: la cobertura de vocabulario, acentos y dominios es muy reducida, con riesgo alto de errores en habla espontanea o ruidosa.
- Riesgo de alucinacion textual: como todos los modelos Whisper, puede generar texto plausible que no corresponde al audio, especialmente en silencios o segmentos de baja energia.
- Sesgos desconocidos: la model card no documenta la composicion demografica del corpus samromur, por lo que no se puede evaluar el sesgo por edad, genero o dialecto.
- Restricciones de licencia: CC BY-SA 4.0 exige atribucion y compartir las obras derivadas bajo la misma licencia; conviene revisar la compatibilidad con productos comerciales cerrados.
- Uso previsto de investigacion: es un checkpoint de un estudio de escalado, no un modelo de produccion; no hay garantias de robustez ni de mantenimiento.
- Sin soporte de otros idiomas: no debe usarse como modelo multilingue pese a provenir de la familia Whisper.
- No hay datos publicados de WER/CER en la informacion disponible, por lo que no se puede cuantificar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palli23/whisper-tiny-samromur-5h
- Corpus Miljón/samromur-500h: https://huggingface.co/datasets/romur/samromur-500h (referencia del autor; verificar disponibilidad)
- Whisper Tiny original: https://huggingface.co/openai/whisper-tiny
- Glóð (financiador): https://glod.ai
- Articulo asociado (ICASSP 2027, en revision): no disponible enlace publico en la informacion proporcionada.
