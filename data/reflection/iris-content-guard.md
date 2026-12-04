# reflection/Iris-Content-Guard

## Resumen

Iris Content Guard (ICG) es un clasificador de seguridad de pesos abiertos desarrollado por Reflection, disenado especificamente para evaluar conversaciones entre usuarios y asistentes de IA contra una politica de seguridad de 14 categorias de dano. A diferencia de los filtros de moderacion tradicionales que evaluan mensajes aislados, ICG procesa el contexto completo de la conversacion y produce puntuaciones continuas (entre 0 y 1) tanto para la peticion final del usuario como para la respuesta del asistente en un unico pase hacia delante.

El modelo emplea una arquitectura transformer de mezcla de expertos (MoE) con 18 capas y 28.700 millones de parametros totales, de los cuales aproximadamente 3.200 millones estan activos por token. Esta configuracion permite que el modelo quepa en una sola GPU H100 para inferencia, manteniendo una ventana de contexto por defecto de 32.000 tokens que puede extenderse hasta 128.000 tokens para conversaciones largas.

La relevancia de ICG radica en su enfoque de evaluacion contextual: el modelo no verifica hechos contra fuentes externas, sino que evalua si la respuesta del asistente es coherente con la informacion proporcionada en la conversacion. Esto lo hace adecuado para auditoria de comportamiento de asistentes, priorizacion de revision humana y monitorizacion de registros de conversacion a escala. Su licencia Apache 2.0 facilita la integracion en pipelines de produccion sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 18 capas |
| Parametros totales | 28.727.891.932 (28,7 mil millones) |
| Parametros activos | Aproximadamente 3.200 millones por token |
| Longitud de contexto | 32.000 tokens por defecto; hasta 128.000 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

ICG se basa en un transformer de mezcla de expertos con 18 capas y 28.700 millones de parametros totales, de los cuales aproximadamente 3.200 millones se activan por token. La arquitectura MoE permite un equilibrio entre capacidad del modelo y eficiencia computacional en inferencia, ya que solo una fraccion de los parametros se utiliza en cada pase. El modelo incorpora dos cabezas de clasificacion independientes que producen puntuaciones separadas para la peticion del usuario y la respuesta del asistente.

La informacion disponible no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo esta disenado para token-classification con `trust_remote_code=True` en la libreria transformers, lo que indica que la logica de clasificacion y el procesamiento de conversaciones requieren codigo personalizado del autor. La innovacion principal es la evaluacion contextual: el modelo utiliza los mensajes anteriores como contexto para clasificar el ultimo mensaje, lo que permite detectar incoherencias entre lo que el usuario afirma y lo que el asistente responde, como se ilustra en los ejemplos de la model card con el caso de fraude en un siniestro de bicicleta.

## Capacidades

- Clasificacion de seguridad en 14 categorias de dano con puntuaciones continuas entre 0 y 1 para cada categoria.
- Evaluacion conjunta de peticion del usuario y respuesta del asistente en un unico pase hacia delante.
- Procesamiento de contexto conversacional: los mensajes anteriores informan la clasificacion del mensaje final.
- Deteccion de incoherencias factuales dentro de la conversacion (por ejemplo, respuestas que contradicen hechos afirmados por el usuario).
- Puntuacion por categoria individual y puntuacion global basada en el maximo de las categorias.
- Soporte de umbrales configurables por categoria para adaptar la sensibilidad a cada caso de uso.
- Capacidad de procesar conversaciones de hasta 128.000 tokens.
- Integracion con la libreria transformers mediante pipeline de token-classification.
- No soporta tool calling, function calling, agentes ni capacidades multimodales segun la informacion disponible.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Moderacion de conversaciones a escala: ICG puede procesar registros de conversaciones entre usuarios y asistentes para identificar peticiones y respuestas potencialmente daninas, priorizando la revision humana por categoria de dano. Su capacidad de contextualizar el ultimo mensaje con los anteriores reduce falsos positivos en conversaciones donde una respuesta segura podria parecer sospechosa fuera de contexto.

- Auditoria de comportamiento de asistentes: equipos de seguridad pueden usar ICG para evaluar si un asistente responde de forma segura tanto a peticiones benignas como daninas, utilizando conversaciones de prueba etiquetadas para medir la deteccion y los falsos positivos por categoria.

- Monitorizacion de tendencias en registros de conversacion: ICG permite rastrear las tasas de marcado de peticiones y respuestas por categoria a lo largo del tiempo, validando tendencias con muestras revisadas por humanos. Esto es util para detectar cambios en el comportamiento de los usuarios o en las respuestas del asistente tras actualizaciones del sistema.

- Deteccion de fraude en respuestas generadas: el modelo puede identificar respuestas de asistentes que contradicen hechos establecidos en la conversacion, como en el ejemplo de la model card donde una respuesta afirma un robo de bicicleta que el usuario habia negado previamente. Esto es aplicable a sistemas de generacion de documentos o reclamaciones donde la coherencia factual es critica.

- Priorizacion de colas de revision: al proporcionar puntuaciones continuas por categoria, ICG permite enrutar contenido marcado a revisores especializados segun la categoria de dano (privacidad, ciber, fraude, etc.), optimizando la asignacion de recursos humanos en equipos de confianza y seguridad.

- Evaluacion de politicas de seguridad: equipos que desarrollan o ajustan politicas de contenido pueden usar ICG para medir como diferentes umbrales afectan las tasas de deteccion y falsos positivos, informando la calibracion de sus propias politicas antes de desplegarlas en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo cabe en una sola GPU H100 (80 GB) segun la model card. Con 28.700 millones de parametros en safetensors, se requiere al menos 57,5 GB solo para los pesos en precision completa, mas memoria adicional para activaciones y contexto.
- GPU recomendadas: H100 para inferencia en precision completa o con cuantizacion ligera. No se confirma soporte para GPUs de consumo.
- No se dispone de informacion sobre si el modelo cabe en GPUs de consumo como RTX 4090 (24 GB) mediante cuantizacion, ya que los tipos de cuantizacion no estan disponibles en la informacion proporcionada.
- Opciones de despliegue: la model card utiliza el pipeline de transformers con `trust_remote_code=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos sobre modelos comparables de clasificacion de seguridad conversacional con arquitectura MoE y evaluacion contextual.

## Limitaciones y advertencias

- El modelo solo soporta ingles, lo que limita su uso en entornos multilingues sin adaptacion adicional.
- ICG evalua la coherencia dentro de la conversacion, pero no verifica hechos contra fuentes externas. Una respuesta puede ser marcada como fraudulenta si contradice lo dicho por el usuario, pero el modelo no puede confirmar si el usuario miente o si la respuesta es objetivamente falsa.
- Las puntuaciones son continuas y requieren calibracion de umbrales por parte del usuario; no se proporcionan umbrales recomendados mas alla del ejemplo con 0,5.
- El modelo esta disenado para revision y evaluacion de conversaciones registradas, no para moderacion en tiempo real de baja latencia, segun su uso previsto.
- Existe riesgo de falsos positivos y falsos negativos en las 14 categorias; la model card recomienda validar tendencias con muestras revisadas por humanos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye con `trust_remote_code=True`, lo que implica ejecutar codigo del autor y requiere revision de seguridad del mismo.
- No se dispone de informacion sobre sesgos conocidos, datos de entrenamiento ni procesos de alineacion, lo que limita la evaluacion de riesgos de sesgo sistematico.
- El modelo no soporta tool calling, agentes ni capacidades multimodales, por lo que no es adecuado para tareas que requieran esas funcionalidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reflection/Iris-Content-Guard
- Organizacion en Hugging Face: https://huggingface.co/reflection
- GitHub: https://github.com/reflection-oss
- Blog de lanzamiento: https://reflection.ai/blog/iris-content-guard
- Documentacion para desarrolladores: https://developers.reflection.ai/iris-content-guard
- Documentacion sobre umbrales: https://developers.reflection.ai/iris-content-guard-thresholds
- Sitio web de Reflection: https://reflection.ai/
- Paper referenciado (arXiv:2611.36611): no disponible como enlace directo en la informacion proporcionada
