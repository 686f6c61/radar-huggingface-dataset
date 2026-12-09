# palli23/whisper-tiny-samromur-50h

## Resumen

whisper-tiny-samromur-50h es un ajuste fino del modelo Whisper-Tiny de OpenAI (39 millones de parametros) sobre un subconjunto anidado de 50 horas del corpus islandes Samrómur. Lo desarrolla Páll Rúnarsson en el Laboratorio HUMI (Language and Voice Laboratory) de la Universidad de Reikiavik, y forma parte de un conjunto de checkpoints de escalado creado para el articulo "Scaling Smaller ASR Models Against Multilingual ASR Giants for Low-Resource Languages: A Comprehensive Evaluation for Icelandic", actualmente en revision para ICASSP 2027.

El modelo aborda el reconocimiento automatico del habla (ASR) para islandes, un idioma de bajos recursos donde los grandes modelos multilingues suelen quedar por debajo de lo deseable. La propuesta del trabajo es demostrar que modelos pequenos especializados, entrenados con cantidades limitadas de datos, pueden competir con alternativas multilingues mucho mas grandes en un idioma concreto.

Con 37,7 millones de parametros y un repositorio de apenas 0,3 GB, es un modelo pensado para experimentacion academica y despliegue ligero. Su relevancia actual radica en servir como evidencia empirica del escalado de ASR en lenguas minoritarias y como modelo de referencia para comparaciones controladas por tamano de dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR) |
| Parametros totales | 37.760.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | islandes (is) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Whisper-Tiny de OpenAI, un transformer encoder-decoder disenado para transcripcion de audio, con 39 millones de parametros en su version original. El ajuste fino se realizo sobre un subconjunto anidado de 50 horas extraido del pool de escalado principal Miljón/samrómur-500h, lo que lo convierte en un checkpoint intermedio dentro de una curva de escalado disenada para medir el efecto del volumen de datos en el rendimiento de ASR.

No se detalla en la informacion disponible el numero exacto de pasos de entrenamiento, la composicion interna del subconjunto, ni si se aplicaron tecnicas de aumento de datos o regularizacion. Tampoco se especifica si hubo ajuste con RLHF u otras tecnicas de alineacion, algo por otro lado poco habitual en modelos ASR. La innovacion principal del trabajo es metodologica: comparar sistematicamente modelos pequenos especializados frente a modelos multilingues grandes en un idioma de bajos recursos, manteniendo condiciones controladas de datos.

## Capacidades

- Transcripcion de voz a texto en islandes.
- Reconocimiento de habla sobre ventanas de audio de hasta 30 segundos, segun el diseno estandar de Whisper.
- Generacion de transcripciones con marcas temporales a nivel de segmento (comportamiento heredado de Whisper, sujeto a verificacion).
- Capacidad multilingue limitada al islandes por el ajuste fino; el resto de idiomas del Whisper original probablemente degradados.
- No dispone de tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni uso como agente.
- No soporta vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones y entrevistas en islandes: el modelo puede procesar audio dividido en segmentos de 30 segundos y generar transcripciones en un idioma con pocos recursos, adecuado para entornos academicos o de investigacion linguistica.
- Subtitulado automatico de contenido audiovisual islandes: su tamano reducido permite ejecutarlo en local para generar subtitulos preliminares que luego se revisan manualmente.
- Investigacion en ASR de bajos recursos: sirve como checkpoint de referencia en estudios de escalado de datos, permitiendo reproducir comparaciones controladas por horas de entrenamiento.
- Prototipado rapido de aplicaciones de voz en islandes: al pesar solo 0,3 GB, se puede integrar en prototipos sin infraestructura GPU dedicada.
- Archivado y busqueda de material oral: transcripcion de archivos de audio historicos o corpora orales para hacerlos consultables por texto.
- Evaluacion comparativa de modelos ASR: util como baseline pequeno frente a modelos multilingues grandes en benchmarks de islandes.
- Educacion y demos: despliegue en entornos docentes para ilustrar el funcionamiento de Whisper y el ajuste fino en idiomas minoritarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo en revision para los resultados de WER y CER, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (37,7 M de parametros); menos de 500 MB en cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien funciona en CPU para cargas moderadas.
- Cabe en cualquier GPU consumer, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, e incluso en Raspberry Pi para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (Pipeline de ASR), faster-whisper, whisper.cpp, Hugging Face Inference Endpoints. No se ha verificado compatibilidad con vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en tiempo real o superior en GPU consumer, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny-samromur-50h | 37,7 M | ventanas de 30 s | islandes | CC-BY-SA-4.0 | Hugging Face |
| Whisper-Tiny (OpenAI) | 39 M | ventanas de 30 s | multilingue (99 idiomas) | MIT | Hugging Face, OpenAI |
| Whisper-Small (OpenAI) | 244 M | ventanas de 30 s | multilingue | MIT | Hugging Face, OpenAI |
| Modelos Samrómur de mayor tamano | no disponible | no disponible | islandes | no disponible | no disponible |

La comparacion directa con otros checkpoints del mismo conjunto de escalado (por ejemplo, versiones con 5 h, 10 h o 500 h) requeriria los datos del articulo, no disponibles aqui. Frente a Whisper-Tiny original, este modelo sacrifica cobertura multilingue a cambio de especializacion en islandes.

## Limitaciones y advertencias

- Entrenado exclusivamente con 50 horas de audio islandes; el rendimiento fuera de ese dominio o de ese idioma sera pobre.
- Riesgo de alucinacion en transcripciones: los modelos Whisper tienden a generar texto plausible cuando el audio es ruidoso o ininteligible, y este comportamiento persiste tras el ajuste fino.
- Sesgos derivados del corpus Samrómur: posible infrarepresentacion de acentos, edades o registros no presentes en el conjunto de entrenamiento.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo en productos propietarios.
- Modelo de investigacion en revision; no se han publicado metricas de WER/CER ni evaluaciones independientes.
- No recomendado para produccion sin una evaluacion previa en el dominio concreto de despliegue.
- Ventana de audio limitada a 30 segundos por inferencia, lo que exige segmentacion previa para audios largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palli23/whisper-tiny-samromur-50h
- Glóð (financiador): https://glod.ai
- Articulo de referencia: "Scaling Smaller ASR Models Against Multilingual ASR Giants for Low-Resource Languages: A Comprehensive Evaluation for Icelandic" (en revision para ICASSP 2027; sin enlace publico disponible)
- Whisper original de OpenAI: https://github.com/openai/whisper
- Corpus Samrómur: no disponible en la informacion proporcionada
