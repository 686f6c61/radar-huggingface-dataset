# Sentovara/Sentinel-3Bv2-GGUF

## Resumen

Sentinel-3Bv2-GGUF es la distribucion en formato GGUF del modelo Sentinel-3Bv2, un modelo de 3.075 millones de parametros (aproximadamente 3B) especializado en function calling y uso de herramientas. Lo desarrolla Sentovara Ltd., con Jonathan Harriss al frente del proyecto, y deriva del modelo base SmolLM3-3B de Hugging Face. Esta publicacion concreta contiene unicamente los pesos cuantizados para su uso con Ollama, LM Studio, llama.cpp y otras herramientas compatibles con GGUF.

El modelo resuelve un problema concreto: disponer de un modelo pequeno (3B) que emita llamadas a herramientas de forma fiable en entornos con recursos limitados, sin necesidad de GPUs de datacenter. La model card reporta cinco pruebas funcionales superadas tanto en Q4_K_M como en Q8_0 sobre Ollama 0.40.22 en Windows con una RTX 4060: llamada unica devuelta en el campo estructurado `tool_calls`, dos llamadas en una misma respuesta, rechazo cuando ninguna herramienta encaja, ida y vuelta completa (llamada, resultado de herramienta y respuesta final) y chat plano sin herramientas.

Es relevante ahora porque demuestra que un modelo de 3B puede manejar tool calling estructurado en hardware de consumo, con un peso de 1,9 GB en Q4_K_M. La model card advierte explicitamente de que las puntuaciones BFCL de la pagina principal se midieron sobre los pesos originales en formato Hugging Face, no sobre estos ficheros GGUF, y de que no se han medido benchmarks para las cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (deriva de SmolLM3-3B; detalles en la pagina del modelo base) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con `Modelfile` y plantilla de chat para Ollama) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de Sentinel-3Bv2. El modelo deriva de SmolLM3-3B de Hugging Face, y la model card remite a la pagina principal del modelo para los detalles de entrenamiento, puntuaciones y limitaciones. No se especifican en esta publicacion el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

Lo que si se documenta es el proceso de cuantizacion: los ficheros se generaron con llama.cpp en el commit `467be7e230bcba3ba9464fd6b3e594b3c6ed1beb`. El Q8_0 se obtuvo con `convert_hf_to_gguf.py --outtype q8_0` directamente desde los pesos publicados, y el Q4_K_M con una conversion intermedia a f16 seguida de `llama-quantize ... Q4_K_M`. El SHA-256 de los pesos fuente (`model.safetensors`) es `b0374e4c22822c7f6443418b5e9467934520960f83c3c9d05d64ccc2bd178cca`.

Un detalle tecnico relevante es el modo de inferencia: los ajustes de Ollama incluidos en el repositorio ejecutan el modelo en su modo sin razonamiento (no-thinking), que es el modo en el que se midieron todas las puntuaciones de la pagina principal. La plantilla de chat almacenada dentro del GGUF devuelve las llamadas como texto `<tool_call>...</tool_call>`; solo con el `Modelfile` y los parametros del repositorio las llamadas se devuelven en el campo estructurado `tool_calls`.

## Capacidades

- Function calling y tool use: emite llamadas a herramientas, incluidas multiples llamadas en una misma respuesta.
- Rechazo controlado: declina responder con una herramienta cuando ninguna encaja en la peticion.
- Flujos de ida y vuelta: gestiona la secuencia llamada, resultado de herramienta y respuesta final.
- Conversacion plana sin herramientas: mantiene chat multi-turno sin tool calling.
- Integracion con Ollama: devuelve las llamadas en el campo estructurado `tool_calls` cuando se usan los ajustes del repositorio.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Razonamiento extendido: no disponible en esta configuracion; los ajustes ejecutan el modelo en modo sin razonamiento.

## Casos de uso

- Agentes de automatizacion en local: desplegar un agente que consulte APIs internas mediante tool calling en una estacion de trabajo con RTX 4060, usando Q4_K_M (1,9 GB) y Ollama como runtime.
- Asistentes de escritorio con acceso a herramientas: integrar el modelo en una aplicacion de escritorio que necesite invocar funciones del sistema (calendario, ficheros, busquedas) sin enviar datos a la nube, gracias a la licencia Apache 2.0 y al peso reducido.
- Enrutamiento de peticiones: usar el modelo como clasificador que decida que herramienta o servicio debe atender una consulta, aprovechando su capacidad de rechazar cuando ninguna encaja.
- Prototipado rapido de pipelines de agentes: validar disenos de tool calling con `ollama run hf.co/Sentovara/Sentinel-3Bv2-GGUF:Q4_K_M` antes de escalar a modelos mayores, con coste de hardware minimo.
- Automatizacion de tareas de soporte: gestionar conversaciones donde el modelo deba consultar un CRM o un sistema de tickets mediante llamadas estructuradas y devolver una respuesta final al usuario.
- Despliegue en entornos con restricciones de red: ejecutar el modelo completamente offline con llama.cpp o LM Studio en equipos sin GPU dedicada de gran tamano, al caber en 1,9 GB de cuantizacion.
- Educacion e investigacion: estudiar el comportamiento de tool calling en modelos de 3B con un runtime reproducible y ficheros con hash verificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para los ficheros GGUF en la informacion disponible. La model card indica explicitamente que las puntuaciones BFCL de la pagina principal se midieron sobre los pesos originales en formato Hugging Face, no sobre estas cuantizaciones.

Las unicas pruebas documentadas son funcionales, ejecutadas sobre Ollama 0.40.22 en Windows con una RTX 4060:

| Prueba | Q4_K_M | Q8_0 |
|---|---|---|
| Llamada unica devuelta en `tool_calls` | pasa | pasa |
| Dos llamadas en una misma respuesta | pasa | pasa |
| Rechazo cuando ninguna herramienta encaja | pasa | pasa |
| Ida y vuelta: llamada, resultado y respuesta final | pasa | pasa |
| Chat plano sin herramientas | pasa | pasa |

No se probo LM Studio. La extraccion de una linea (`ollama pull hf.co/Sentovara/Sentinel-3Bv2-GGUF:Q4_K_M`) tambien se verifico y supero las cinco comprobaciones.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB para Q4_K_M (fichero de 1,9 GB) y unos 3,5 GB para Q8_0 (fichero de 3,3 GB), mas el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM; la model card documenta pruebas en una RTX 4060.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna de gama media y en muchas integradas con memoria compartida suficiente.
- Opciones de despliegue: Ollama (soporte verificado), llama.cpp (herramienta con la que se generaron los ficheros), LM Studio (no probado por el autor). vLLM y TGI no estan documentados para esta publicacion GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento de modelos alternativos que permitan una comparacion rigurosa. Como referencia estructural, el modelo deriva de SmolLM3-3B (Hugging Face, Apache 2.0), pero no se dispone de sus metricas en esta publicacion para contrastarlas.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano no esta documentado.
- Sesgos: no documentados en la informacion disponible.
- Alucinacion: no se han publicado evaluaciones especificas de tasa de alucinacion.
- Benchmarks: no hay puntuaciones para los ficheros GGUF; las cifras BFCL de la pagina principal corresponden a los pesos originales y no son extrapolables directamente a las cuantizaciones.
- Modo de inferencia: los ajustes ejecutan el modelo sin razonamiento; activar el modo thinking cambiaria el comportamiento respecto al medido.
- Formato de salida: sin el `Modelfile` y los parametros del repositorio, las llamadas se devuelven como texto `<tool_call>...</tool_call>` en lugar de en el campo estructurado `tool_calls`.
- Herramientas no verificadas: LM Studio no fue probado por el autor.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base SmolLM3-3B, tambien Apache 2.0.
- Madurez: el repositorio registra cero descargas y cero likes en el momento de la consulta, y se creo el 14 de diciembre de 2026; se trata de una publicacion muy reciente y sin validacion externa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Sentovara/Sentinel-3Bv2-GGUF
- Modelo base (pesos originales): https://huggingface.co/Sentovara/Sentinel-3Bv2
- Modelo de origen: SmolLM3-3B de Hugging Face (referenciado en la model card; sin URL explicita en la informacion disponible)
- llama.cpp (herramienta de cuantizacion): https://github.com/ggml-org/llama.cpp (commit `467be7e230bcba3ba9464fd6b3e594b3c6ed1beb`)
