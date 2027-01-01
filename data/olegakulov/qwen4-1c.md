# OlegAkulov/qwen4-1c

## Resumen
OlegAkulov/qwen4-1c es un proyecto de investigacion en fase temprana, alojado en Hugging Face, cuyo objetivo es desarrollar un modelo local capaz de trabajar sobre el lenguaje y la plataforma 1C:Enterprise. El modelo parte, segun la model card, de una variante de Qwen4 identificada como Qwen4-35B-A3B Unbound v1.1 NVFP4 en Basalt, y busca localizar objetos de configuracion, generar codigo en el lenguaje embebido de 1C y corregirlo a partir de los resultados de pruebas sin intervencion manual del desarrollador.

Es relevante para desarrolladores e investigadores porque aborda un nicho poco cubierto: la generacion y depuracion automatizada de codigo 1C en entornos locales, con enfasis en la evaluacion practica mediante modulos guardados, diagnostico de la plataforma y comportamiento en una base de pruebas aislada. No obstante, el autor indica explicitamente que las ponderaciones y el adaptador no estan publicados todavia, por lo que no existe un artefacto descargable para inferencia en el momento de redactar esta ficha.

El identificador sugiere una base de tipo MoE con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos, aunque dicha configuracion no esta confirmada de forma independiente en la informacion disponible. El contexto, la licencia y los formatos de cuantizacion no estan documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card indica como variante de partida Qwen4-35B-A3B Unbound v1.1 NVFP4 en Basalt) |
| Parametros totales | No disponible (el identificador sugiere ~35B, sin confirmar) |
| Parametros activos | No disponible (el identificador sugiere ~3B, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona la variante NVFP4 como modelo de comparacion) |
| Idiomas soportados | Ruso (ru) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el autor indica que las ponderaciones y el adaptador no estan publicados) |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura final del modelo. La model card describe un proyecto de investigacion cuyo punto de partida para la comparacion es Qwen4-35B-A3B Unbound v1.1 NVFP4 ejecutado en Basalt. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste como RLHF o DPO.

El plan experimental mencionado por el autor contempla evaluar el impacto de tres factores: la busqueda sobre metadatos de configuracion, la correccion de identificadores mixtos y el ajuste especifico del dominio. Para cada experimento se pretende fijar la version de la base del modelo, el formato de pesos y las herramientas disponibles. Se indica que los codigos cerrados y los datos empresariales permanecen en local. Las ponderaciones y el adaptador no estan publicados, por lo que no hay un artefacto entrenado verificable.

## Capacidades
- Generacion de codigo en el lenguaje embebido de 1C:Enterprise, segun el objetivo declarado del proyecto.
- Localizacion de objetos de configuracion en bases 1C mediante busqueda sobre metadatos.
- Correccion de codigo a partir de la diagnostica de la plataforma y de los resultados de pruebas en una base aislada.
- Tratamiento de identificadores mixtos, mencionado como una de las lineas de experimentacion.
- Enfoque orientado a ejecucion local y privacidad, sin depender de servicios externos.
- Capacidades de tool calling, razonamiento multi-paso, vision o audio: no disponibles o no documentadas en la informacion proporcionada.
- Capacidades multilingues: solo se declara ruso (ru) en los metadatos.

## Casos de uso
- Automatizacion de tareas de desarrollo 1C: el modelo se orientaria a generar modulos y procedimientos en el lenguaje 1C a partir de especificaciones, reduciendo el trabajo repetitivo en proyectos de configuracion. Es adecuado como objetivo del proyecto, aunque hoy no es desplegable por falta de pesos.
- Localizacion de objetos de configuracion: uso de busqueda sobre metadatos para identificar documentos, registros, catalogos o modulos relevantes antes de proponer cambios de codigo.
- Depuracion asistida por diagnostica de la plataforma: interpretar mensajes de error de 1C y proponer correcciones sobre el codigo generado, con verificacion posterior en una base de pruebas aislada.
- Integracion en un ciclo de pruebas automatizado: ejecutar pruebas en un entorno 1C aislado y realimentar al modelo con los resultados para iterar sobre la solucion propuesta.
- Evaluacion comparativa de estrategias de ajuste: servir como base para medir la contribucion de la busqueda de metadatos, la normalizacion de identificadores y el ajuste especifico del dominio.
- Documentacion tecnica de configuraciones: generacion de descripciones y comentarios de modulos 1C a partir del codigo y de la estructura de la base, siempre en entorno local para respetar datos empresariales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El propio autor advierte de que un analisis correcto del codigo no confirma por si mismo la resolucion de la tarea y que la evaluacion prevista se basara en modulos guardados, diagnostica de la plataforma y comportamiento en una base de pruebas aislada.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; al no haberse publicado pesos ni cuantizaciones, no puede calcularse.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; la model card menciona Basalt y un formato NVFP4 como variante de partida para comparacion, sin detallar el procedimiento de despliegue.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OlegAkulov/qwen4-1c | No disponible (~35B segun el identificador) | No disponible | No publicado | No disponible | Pesos y adaptador no publicados |
| Qwen4-35B-A3B Unbound v1.1 NVFP4 | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | Citado como base de comparacion en Basalt |
| Alternativas especializadas en generacion de codigo 1C | No disponible | No disponible | No disponible | No disponible | No identificadas en la informacion proporcionada |

No se dispone de datos de rendimiento ni de licencias de los modelos comparados, por lo que la comparativa queda limitada a la existencia documentada de la variante base citada por el autor.

## Limitaciones y advertencias
- Las ponderaciones y el adaptador no estan publicados: el modelo no puede descargarse ni ejecutarse en el momento de redactar esta ficha.
- El proyecto se declara en fase de investigacion y no se documenta un conjunto de evaluacion reproducible ni resultados cuantitativos.
- Los sesgos del modelo no estan documentados; al estar orientado a ruso y a 1C, el rendimiento en otros idiomas y dominios no esta verificado.
- Riesgo de alucinacion: no se han publicado metricas de fiabilidad en la generacion de codigo 1C ni en la localizacion de objetos de configuracion.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial.
- Las capacidades de tool calling, agentes y contexto largo no estan documentadas.
- El autor advierte de que el analisis correcto del codigo no equivale a resolver la tarea; las evaluaciones deben realizarse sobre la base de pruebas aislada.
- No hay datos sobre contexto maximo, formatos de cuantizacion ni requisitos de hardware para despliegue en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/OlegAkulov/qwen4-1c
- Repositorio con codigo y pruebas: https://github.com/OlegVAkulov/qwen4-1c
