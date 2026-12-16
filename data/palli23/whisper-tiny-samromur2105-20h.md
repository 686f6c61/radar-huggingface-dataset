# palli23/whisper-tiny-samromur2105-20h

## Resumen

`palli23/whisper-tiny-samromur2105-20h` es un modelo de reconocimiento automatico del habla (ASR) basado en Whisper-Tiny (39 millones de parametros) y ajustado por Páll Rúnarsson (Universidad de Reikiavik, laboratorio HUMI) sobre un subconjunto anidado de 20 horas del corpus islandes Samrómur 21.05. El modelo forma parte de un conjunto de checkpoints de escalado creado para el articulo "Scaling Smaller ASR Models Against Multilingual ASR Giants for Low-Resource Languages: A Comprehensive Evaluation for Icelandic", actualmente en revision para ICASSP 2027.

Su relevancia radica en que evalua hasta que punto un modelo ASR pequeno y especializado en un idioma de bajos recursos (islandes) puede competir con modelos multilingues de gran tamano. La ficha publica no incluye la arquitectura detallada ni resultados de WER/CER; el autor remite al articulo para la metodologia y las metricas. El checkpoint se publica bajo licencia CC-BY-SA-4.0 y solo declara soporte para islandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper-Tiny (transformer encoder-decoder para ASR); detalles internos no disponibles |
| Parametros totales | 39 millones (segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Islandes (codigo `is`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | No disponible (no se especifica en la informacion proporcionada) |

## Arquitectura y entrenamiento

El modelo parte de Whisper-Tiny, la variante mas pequena de la familia Whisper de OpenAI, con 39 millones de parametros y arquitectura transformer encoder-decoder disenada originalmente para transcripcion de voz multilingue. El ajuste fino se realizo sobre un subconjunto anidado de 20 horas del pool de escalado samromur-21.05, un corpus islandes entrenado de forma independiente.

No se dispone de informacion sobre el numero total de tokens de audio, la composicion exacta del dataset, el regimen de entrenamiento (tasas de aprendizaje, epocas, aumento de datos) ni si se aplicaron tecnicas como decodificacion especulativa o ajuste con datos sinteticos. La model card indica que la metodologia completa y los resultados de WER/CER se publicaran en el articulo asociado, en revision para ICASSP 2027.

## Capacidades

- Reconocimiento automatico del habla en islandes (`is`).
- Transcripcion de audio a texto con un modelo de 39 millones de parametros, adecuado para entornos con recursos computacionales limitados.
- Punto de referencia (checkpoint) de escalado para estudiar el efecto del tamano del conjunto de entrenamiento en ASR de bajos recursos.
- No se declaran capacidades de traduccion, diarizacion, identificacion de idioma, tool calling ni agentes.
- No se declara modo de razonamiento ni capacidades multimodales mas alla del audio de entrada.

## Casos de uso

- Transcripcion de audio en islandes en dispositivos con poca memoria: al tratarse de un modelo de 39 millones de parametros, puede ejecutarse en CPU o en GPU de gama baja para transcribir grabaciones cortas sin infraestructura dedicada.
- Investigacion en ASR de bajos recursos: sirve como checkpoint intermedio en curvas de escalado para comparar el rendimiento frente a modelos multilingues grandes con la misma cantidad de datos islandeses.
- Prototipado de asistentes de voz en islandes: permite validar pipelines de audio a texto antes de invertir en modelos mayores, gracias a su baja huella de memoria.
- Transcripcion de notas de voz o entrevistas en islandes en entornos academicos o de archivo, donde la licencia CC-BY-SA-4.0 es compatible con publicacion de datos derivados bajo la misma licencia.
- Evaluacion comparativa de tecnicas de ajuste fino: al ser un checkpoint de una serie de escalado, se usa para reproducir experimentos de ablacion sobre tamano de dataset y modelo.
- Integracion en aplicaciones de accesibilidad para hablantes de islandes: transcripcion en tiempo casi real de audio de corta duracion en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo en revision para los valores de WER y CER.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 39 millones de parametros, la inferencia en precision completa o media ocupa del orden de cientos de megabytes, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible; por tamano, el modelo es apto para GPU de consumo, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 39 millones de parametros, pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: no disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny-samromur2105-20h | 39 M | No disponible | Islandes | CC-BY-SA-4.0 | Hugging Face |
| Whisper-Tiny (original) | 39 M | No disponible | Multilingue | MIT (segun informacion publica de OpenAI) | Hugging Face / OpenAI |
| Whisper-Small (original) | 244 M | No disponible | Multilingue | MIT (segun informacion publica de OpenAI) | Hugging Face / OpenAI |

La comparativa se limita a la familia Whisper porque no se dispone de datos de rendimiento del checkpoint para contrastarlo con otros modelos ASR islandeses. No se dispone de resultados de WER/CER para ninguno de los modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con 20 horas de audio islandes; el rendimiento fuera de ese dominio y de ese idioma no esta documentado.
- No se han publicado metricas de WER/CER en la informacion disponible, por lo que no es posible evaluar su calidad frente a alternativas.
- Riesgo de alucinacion en transcripciones de audio ruidoso o con habla no islandesa, comun en modelos Whisper de tamano reducido; no se cuantifica en la informacion disponible.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero exige atribucion y compartir obras derivadas bajo la misma licencia, lo que puede condicionar su integracion en productos propietarios.
- La model card no detalla sesgos, composicion demografica del corpus ni condiciones de grabacion.
- El modelo esta asociado a un articulo en revision; la metodologia y los resultados pueden cambiar antes de la publicacion final.

## Enlaces

- Hugging Face: https://huggingface.co/palli23/whisper-tiny-samromur2105-20h
- Financiacion mencionada: https://glod.ai
- Articulo asociado: en revision para ICASSP 2027 (sin enlace disponible)
