# palli23/whisper-tiny-samromur-100h

## Resumen

whisper-tiny-samromur-100h es un modelo de reconocimiento automatico del habla (ASR) obtenido mediante fine-tuning de Whisper-Tiny sobre un subconjunto anidado de 100 horas del corpus islandes Samrómur. Lo desarrolla Páll Rúnarsson en el HUMI Laboratory (Language and Voice Laboratory) de la Universidad de Reikiavik, y forma parte del conjunto de checkpoints de escalado del estudio "Scaling Smaller ASR Models Against Multilingual ASR Giants for Low-Resource Languages: A Comprehensive Evaluation for Icelandic", en revision para ICASSP 2027.

El modelo aborda un problema clasico de las lenguas de bajos recursos: los sistemas ASR multilingues de gran tamano no rinden bien en idiomas con pocos datos, mientras que modelos pequenos especializados pueden igualarlos o superarlos con un coste computacional mucho menor. Con solo 37,7 millones de parametros y un repositorio de 0,3 GB, es un caso de estudio de eficiencia extrema para ASR en islandes.

Su relevancia actual es doble: por un lado, sirve como punto de referencia empirico en la curva de escalado de datos (100 h frente a las 500 h del pool completo); por otro, es un modelo practico para transcripcion de islandes en entornos con recursos limitados, CPU o GPUs de gama baja. La licencia CC-BY-SA-4.0 permite uso comercial con atribucion y compartir igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder, variante Tiny) |
| Parametros totales | 37.760.640 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 30 segundos de audio por ventana (ventana nativa de Whisper; no disponible en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de Whisper via herramientas externas) |
| Idiomas soportados | islandes (is) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper-Tiny: un transformer encoder-decoder con 4 capas en cada bloque, atencion multi-cabeza y representaciones de audio en espectrograma log-Mel de 80 canales, disenado originalmente por OpenAI para ASR multilingue supervisado. El modelo base se ha afinado sobre un subconjunto anidado de 100 horas del pool de escalado principal Miljón/samromur-500h, es decir, las 100 horas estan contenidas dentro de las 500 horas, lo que permite comparaciones controladas de escalado.

No se detalla en la model card el numero de pasos de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de aumento de datos, especificacion de decodificacion o ajuste con RLHF (no aplicable en ASR). La innovacion metodologica del trabajo es el propio diseno experimental: medir el rendimiento de modelos ASR pequenos frente a gigantes multilingues en una lengua de bajos recursos, con checkpoints intermedios de escalado. Los resultados de WER y CER se remiten al articulo, no reproducidos aqui.

## Capacidades

- Transcripcion de voz a texto en islandes sobre ventanas de audio de hasta 30 segundos.
- Reconocimiento de habla continua con segmentacion automatica en fragmentos de 30 s.
- Deteccion de idioma limitada al islandes (el modelo esta especializado, no es multilingue).
- No soporta tool calling ni function calling (es un modelo ASR puro).
- No dispone de modo de razonamiento multi-paso ni capacidades de agente.
- No procesa vision ni audio mas alla de la transcripcion.
- Capacidad multilingue: no disponible; solo islandes.
- No se documentan capacidades de traduccion, diarizacion ni marcas de tiempo a nivel de palabra en la model card.

## Casos de uso

- Transcripcion de reuniones y entrevistas en islandes: el modelo procesa audio en ventanas de 30 s y permite generar actas o subtitulos para organismos publicos islandeses con un coste de inferencia minimo.
- Subtitulado automatico de contenido audiovisual islandes: por su tamano (0,3 GB) puede ejecutarse en servidores modestos o incluso en CPU para generar subtitulos en lotes nocturnos.
- Investigacion en ASR de bajos recursos: sirve como checkpoint de referencia en estudios de escalado de datos, comparando su WER con el de modelos multilingues grandes sobre el mismo corpus Samrómur.
- Prototipado rapido de interfaces de voz: integrable en asistentes o formularios por voz para islandes con latencia baja gracias a sus 37,7 M de parametros.
- Archivado y busqueda de patrimonio oral: transcripcion masiva de grabaciones del corpus Samrómur y de archivos sonoros islandeses para indexacion textual.
- Despliegue en el borde (edge): cuantizado, el modelo cabe en dispositivos con pocos recursos, lo que permite transcripcion local sin enviar audio a la nube, relevante por privacidad.
- Evaluacion comparativa de modelos ASR: utilizado como linea base pequena frente a Whisper large-v3 u otros gigantes multilingues en benchmarks de islandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite explicitamente al articulo (en revision para ICASSP 2027) para los resultados de WER y CER, que no se reproducen en esta ficha para no inventar cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,15 GB de pesos, con overhead de activaciones que mantiene el uso total por debajo de 1 GB.
- VRAM estimada en FP16: en torno a 0,08 GB de pesos; el modelo completo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 2060, RTX 4090, A100, H100); el modelo no aprovecha las GPU de gama alta por su tamano, por lo que el cuello de botella sera el preprocesado de audio.
- Cabe en GPU consumer: si, en practicamente todas, incluidas integradas modernas.
- Opciones de despliegue: transformers (pipeline de ASR), faster-whisper (CTranslate2), whisper.cpp, vLLM con soporte de audio, TGI si el backend lo permite; tambien ejecucion en CPU con llama.cpp/whisper.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera tiempo real o superior en CPU moderna, pero no hay medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny-samromur-100h | 37,7 M | 30 s | islandes | CC-BY-SA-4.0 | Hugging Face |
| Whisper-Tiny (OpenAI) | 39 M | 30 s | multilingue (99 idiomas) | MIT | Hugging Face, OpenAI |
| Whisper-Small (OpenAI) | 244 M | 30 s | multilingue | MIT | Hugging Face, OpenAI |
| whisper-tiny-samromur-500h (mismo autor, si existe) | 37,7 M | 30 s | islandes | CC-BY-SA-4.0 | no disponible en la informacion |

La comparacion relevante es frente a Whisper-Tiny original: mismo tamano, pero el modelo afinado esta especializado en islandes y, segun la hipotesis del articulo, deberia superar al multilingue en ese idioma a coste identico. Frente a Whisper-Small, el modelo especializado ofrece una huida de VRAM de aproximadamente 6x con rendimiento potencialmente competitivo en islandes, aunque no hay cifras publicadas que lo confirmen.

## Limitaciones y advertencias

- Especializado exclusivamente en islandes: el rendimiento en otros idiomas sera muy deficiente o nulo.
- Riesgo de alucinacion tipico de Whisper: en silencios o audio ruidoso puede generar texto inventado; se recomienda umbral de confianza y deteccion de voz.
- Ventana de 30 s: requiere segmentacion previa para audios largos; errores de segmentacion degradan la transcripcion.
- Entrenado sobre 100 h de Samrómur: puede presentar sesgos hacia el dominio y la variedad dialectal del corpus (lectura de frases, condiciones de estudio), con menor robustez en habla espontanea o ruido real.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion y obliga a compartir las obras derivadas bajo la misma licencia; revisar implicaciones si se integra en productos propietarios.
- Sin resultados de benchmarks publicados en la model card: no se puede validar el rendimiento sin consultar el articulo o ejecutar evaluaciones propias.
- Modelo de investigacion con 34 descargas y 0 likes: sin validacion comunitaria ni mantenimiento garantizado.
- No dispone de marcas de tiempo a nivel de palabra ni diarizacion de hablantes de forma nativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palli23/whisper-tiny-samromur-100h
- Glóð (financiador): https://glod.ai
- Corpus Samrómur (referencia del dataset): no disponible en la informacion proporcionada
- Articulo "Scaling Smaller ASR Models Against Multilingual ASR Giants for Low-Resource Languages: A Comprehensive Evaluation for Icelandic" (ICASSP 2027, en revision): no disponible enlace en la informacion proporcionada
- Whisper (OpenAI, modelo base): no disponible enlace en la informacion proporcionada
