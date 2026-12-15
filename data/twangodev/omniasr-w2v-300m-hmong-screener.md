# twangodev/omniASR-W2V-300M-hmong-screener

## Resumen

`omniASR-W2V-300M-hmong-screener` es un modelo de extraccion de caracteristicas de audio derivado por fine-tuning de `facebook/omniASR-W2V-300M`, un modelo base de reconocimiento automatico del habla multilingue de Meta (familia OmniASR, paper arXiv:2601.09050). El autor, twangodev, lo ha especializado en la evaluacion de pronunciacion de 200 palabras en hmong (codigo ISO `hmn`) grabadas por 28 hablantes distintos, distribuidas en cuatro listas.

Su proposito no es transcribir audio, sino puntuar la similitud entre una grabacion y una palabra objetivo: el modelo devuelve una puntuacion de similitud coseno y marca la respuesta para revision cuando cae por debajo de un umbral especifico de la palabra solicitada. Es relevante como ejemplo de reutilizacion de un encoder de voz grande (315,8 millones de parametros) para una tarea de evaluacion fonetica de bajo recurso, con un pipeline de `feature-extraction` y codigo personalizado (`trust_remote_code=True`).

El modelo ocupa 1,3 GB en el Hub, esta etiquetado solo para hmong y no declara licencia en los metadatos, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio tipo wav2vec 2.0 (W2V) de la familia OmniASR, con cabeza de puntuacion de similitud coseno para evaluacion de pronunciacion |
| Parametros totales | 315.804.316 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (audio mono a 16 kHz; duracion maxima no especificada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Hmong (`hmn`) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | facebook/omniASR-W2V-300M |
| Tarea (pipeline) | feature-extraction / pronunciation-assessment |
| Tamano del repositorio | 1,3 GB |
| Libreria | transformers (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un encoder de voz wav2vec 2.0 de 300 millones de parametros procedente de OmniASR, la familia de modelos de reconocimiento del habla multilingue de Meta Research. Sobre ese encoder, el autor ha realizado un fine-tuning supervisado con datos de 28 hablantes y 200 palabras hmong organizadas en cuatro listas, orientado a una tarea de evaluacion de pronunciacion en lugar de transcripcion.

El mecanismo de inferencia expuesto en la model card es una funcion `score(audio, rate, word="...")` que compara la representacion de la grabacion con la de la palabra esperada mediante similitud coseno; si la puntuacion queda por debajo del umbral calibrado para esa palabra, la respuesta se marca para revision. El autor advierte explicitamente de que la puntuacion no es una probabilidad. No se documentan en la informacion disponible el numero de tokens de audio usados en el entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Evaluacion de pronunciacion de palabras hmong: puntua grabaciones frente a una palabra objetivo concreta de un vocabulario de 200 palabras.
- Deteccion de respuestas fuera de umbral: marca automaticamente las grabaciones cuya similitud coseno cae por debajo del corte definido para la palabra solicitada.
- Extraccion de caracteristicas de audio: el pipeline declarado es `feature-extraction`, por lo que puede usarse para obtener representaciones de voz.
- Entrada de audio mono a 16 kHz mediante `soundfile` y la API de `transformers`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; la tarea es exclusivamente de evaluacion de audio.

## Casos de uso

- Evaluacion automatica de pronunciacion en aprendizaje de hmong: el modelo compara la grabacion del estudiante con la palabra objetivo y devuelve una puntuacion de similitud coseno; las respuestas por debajo del umbral se derivan a revision humana.
- Herramientas de practica de vocabulario: integrado en una aplicacion de idiomas, permite al usuario grabar una de las 200 palabras del vocabulario y recibir una senal de aceptacion o de revision en tiempo real.
- Cribado de calidad de grabaciones en corpus de bajo recurso: antes de incorporar audio hmong a un dataset de entrenamiento, el modelo filtra las muestras cuya pronunciacion no coincide con la etiqueta esperada.
- Investigacion linguistica sobre hmong: las representaciones del encoder y las puntuaciones de similitud permiten analizar variacion de pronunciacion entre los 28 hablantes del conjunto de entrenamiento.
- Validacion en pipelines de recogida de datos: en campanas de grabacion con muchos participantes, el modelo actua como primer filtro automatico y reduce el coste de revision manual.
- Prototipado de sistemas de evaluacion fonetica para otras lenguas de bajo recurso: el mismo esquema (encoder OmniASR + cabeza de similitud coseno + umbral por palabra) es replicable con otros idiomas, aunque este checkpoint concreto solo cubre hmong.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,3 GB en precision completa (fp32, coherente con el tamano del repo de 1,3 GB para 315,8 M de parametros); en fp16/bf16 se situaria en torno a 0,7 GB, aunque no se documentan variantes oficiales.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente por tamano; no se especifican GPU concretas en la model card.
- Cabe en GPU de consumo: si, por el tamano del modelo (315,8 M de parametros) es apto para GPUs de consumo como RTX 3060 o superiores; no hay datos oficiales de latencia.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y lectura de audio con `soundfile`; no se documentan soporte para vLLM, llama.cpp, Ollama ni TGI (el formato es safetensors con codigo personalizado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| twangodev/omniASR-W2V-300M-hmong-screener | 315,8 M | Audio mono 16 kHz (duracion no especificada) | Hmong (`hmn`) | No disponible | Hugging Face |
| facebook/omniASR-W2V-300M | 300 M (aprox., segun nombre) | Audio (familia OmniASR) | Multilingue (familia OmniASR) | No disponible en la informacion proporcionada | Hugging Face |
| Otros evaluadores de pronunciacion (p. ej. GOP basados en wav2vec 2.0) | Variable | Audio | Depende del checkpoint | Variable | No disponible |

La comparativa se limita al modelo base del que deriva; no se dispone de datos de rendimiento ni de otros evaluadores de pronunciacion de hmong en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura lexica muy reducida: solo 200 palabras hmong en cuatro listas; fuera de ese vocabulario el modelo no esta disenado para puntuar.
- La puntuacion devuelta es una similitud coseno, no una probabilidad; no debe interpretarse como confianza calibrada.
- Entrenado con solo 28 hablantes, lo que limita la generalizacion a otras voces, edades, generos o acentos no representados.
- Requiere audio mono a 16 kHz; otras frecuencias de muestreo o canales multiples pueden degradar el resultado.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar el codigo antes de desplegarlo en produccion.
- Riesgo de falsos negativos y falsos positivos en el cribado por umbral: las respuestas marcadas para revision no son necesariamente incorrectas.
- Sin datos publicados de benchmarks ni de latencia; el rendimiento real en produccion no esta caracterizado.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/twangodev/omniASR-W2V-300M-hmong-screener
- Modelo base: https://huggingface.co/facebook/omniASR-W2V-300M
- Paper (arXiv): https://arxiv.org/abs/2601.09050
- Repositorio GitHub de OmniASR: https://github.com/facebookresearch/omnilingual-asr
