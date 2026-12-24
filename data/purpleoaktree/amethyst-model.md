# purpleoaktree/amethyst-model

## Resumen

Amethyst es un asistente de IA conversacional orientado a chat y programación, desarrollado por OakTree AI Studios como una versión local del asistente PURPLE. Se distribuye a través del repositorio `purpleoaktree/amethyst-model` en Hugging Face bajo pipeline de generación de texto y el tag de código. El modelo se presenta como un *fine-tune* de un modelo abierto de terceros, no como un desarrollo desde cero de OakTree AI Studios.

El proyecto se encuentra en fase de prueba y no hay pesos descargables en el momento de redactar esta ficha: la model card indica explícitamente que la primera versión, "Amethyst Full Power I", está en pruebas. Está previsto un catálogo escalonado por hardware: Full Power I para equipos con 16 GB de memoria, Lap II para portátiles con 8 GB, Pocket III para teléfonos y equipos pequeños, y Low IV para equipos antiguos.

Su relevancia actual es limitada desde el punto de vista técnico, ya que no hay artefactos publicados, especificaciones de arquitectura ni resultados de evaluación. La ficha documenta el estado real del proyecto, con los campos no disponibles marcados como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el autor planifica variantes por memoria (16 GB, 8 GB, movil y baja capacidad) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no hay archivos publicados) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base. La model card indica unicamente que Amethyst es una version ajustada (*fine-tuned*) de un modelo abierto desarrollado por otra empresa, sin identificar el modelo origen, el numero de parametros ni la familia arquitectonica.

Tampoco hay datos sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO u otras) ni innovaciones tecnicas. El autor indica que la licencia Apache 2.0 y un aviso de cambios se publicaran junto con los archivos del modelo, lo que sugiere que la documentacion de modificaciones respecto al modelo base aun no existe de forma publica.

## Capacidades

- Generacion de texto en ingles orientada a conversacion (chat).
- Generacion y asistencia de codigo, segun el tag `code` del repositorio y la descripcion del autor.
- No se documenta soporte de *tool calling* ni de *function calling*.
- No se documenta soporte para agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles declarado.
- No hay constancia de modo de razonamiento, vision, audio ni otras capacidades especiales.
- El autor advierte que el modelo no puede navegar por la web, por lo que sus respuestas pueden estar desactualizadas.

## Casos de uso

- Chat local de desarrollo: el autor describe el modelo como un asistente PURPLE ejecutable en el propio ordenador con 16 GB de memoria, pensado para conversaciones tecnicas sin dependencia de un servicio en la nube. Es el caso de uso principal declarado, aunque no es ejecutable hoy porque no hay pesos disponibles.
- Asistencia de codigo en portatil: la variante Lap II esta disenada para equipos con 8 GB de memoria, lo que la orienta a autocompletado y explicacion de fragmentos de codigo en un entorno de desarrollo personal.
- Uso en movil o equipos de baja gama: las variantes Pocket III y Low IV apuntan a despliegue en telefono y en equipos antiguos, escenarios donde el modelo deberia operar con cuantizacion agresiva.
- Entornos con requisitos de privacidad: al ejecutarse en local, es adecuado en principio para equipos sin conexion a servicios externos.
- Prototipado de asistentes conversacionales: la licencia Apache 2.0 permite integrar el modelo en productos propios siempre que se cumplan las obligaciones de atribucion y se publique el aviso de cambios anunciado por el autor.
- Evaluacion de modelos *fine-tuned* sobre base abierta: puede servir como referencia para comparar el efecto de un ajuste sobre un modelo base de terceros, una vez se publiquen los pesos y el modelo origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor clasifica las variantes por memoria del equipo (16 GB para Full Power I, 8 GB para Lap II), pero no desglosa VRAM, cuantizacion ni tamano de pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no documentadas. Los nombres de variante ("Lap", "Pocket", "Low") sugieren despliegue en equipos modestos, pero no se especifica el runtime.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: no se han publicado datos de parametros, contexto, benchmarks ni modelo base, y no hay pesos descargables que permitan una comparacion fundamentada con alternativas de la misma categoria.

| Aspecto | Amethyst | Alternativas |
|---|---|---|
| Parametros | no disponible | no disponible |
| Contexto | no disponible | no disponible |
| Rendimiento | no disponible | no disponible |
| Licencia | Apache 2.0 | no disponible |
| Disponibilidad | anunciado, sin descarga | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos descargables: la model card afirma explicitamente que todavia no se puede descargar nada.
- Es un *fine-tune* de un modelo abierto de otra empresa, no un modelo propio de OakTree AI Studios; las capacidades reales dependen del modelo base, que no se identifica.
- Solo ingles declarado: no hay soporte multilingue documentado y el uso en castellano no esta verificado.
- El autor advierte de posibles errores y recomienda verificar respuestas importantes y probar el codigo antes de usarlo en produccion.
- Sin acceso a la web, las respuestas pueden estar desactualizadas.
- Faltan datos de arquitectura, contexto, cuantizacion y benchmarks, por lo que no es posible evaluar su idoneidad para produccion.
- Licencia Apache 2.0: permite uso comercial, pero obliga a incluir la licencia, atribuir y documentar los cambios. El autor anuncia que el texto de la licencia y el aviso de cambios se publicaran con los archivos del modelo, algo que aun no se ha hecho.
- El repositorio registra 0 descargas y 0 "likes", sin historial publico de validacion por parte de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/purpleoaktree/amethyst-model
- No se han encontrado en la busqueda web otros enlaces relevantes (paper, blog, repositorio de codigo o demo).
