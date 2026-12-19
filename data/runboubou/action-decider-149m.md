# runboubou/action-decider-149m

## Resumen

BouBou Action Decider 149M es un modelo encoder de clasificación de texto desarrollado por runboubou, afinado a partir de tasksource/tasksource-decider-nano (que a su vez deriva del reranker Ettin de 150M). Su tarea es estimar si el ultimo turno del usuario en una conversacion solicita ejecutar una de las funciones que ofrece una aplicacion, devolviendo una puntuacion de enrutamiento hacia accion frente a respuesta hablada.

El modelo tiene 149.015.041 parametros en FP32 y se distribuye en formato safetensors con licencia Apache 2.0. Su funcion es la de un componente opcional de enrutamiento dentro de un pipeline de tool calling: no ejecuta acciones ni genera argumentos, solo decide si conviene activar una herramienta. La entrada combina las ultimas palabras, turnos recientes, un estado compacto de la aplicacion y los nombres y descripciones de las funciones ofrecidas.

Es relevante porque propone un enfoque ligero y local (encoder de ~150M) para el paso de decision en sistemas de agentes, evitando recurrir a un LLM generativo completo para decidir si hay que llamar a una herramienta. El autor insiste en que una puntuacion positiva nunca es permiso para ejecutar una operacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT, segun tags del Hub) |
| Parametros totales | 149.015.041 (FP32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens de contexto y 64 tokens por opcion antes del separador (segun script de referencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder basado en ModernBERT, afinado sobre tasksource/tasksource-decider-nano, que a su vez parte del reranker Ettin de 150M. El tokenizador y los ficheros de configuracion del modelo padre se mantienen sin cambios; el autor indica que la configuracion original (`decider_config.json`) describe el entrenamiento del padre y que debe usarse `boubou.json` para este checkpoint.

El afinado se realizo con 6.156 ejemplos sinteticos en ingles distribuidos en 24 aplicaciones ficticias. Se descartaron 16 ofertas vacias, se entreno con 5.130 turnos y se selecciono la epoca 1 por perdida sobre 1.010 turnos de cuatro aplicaciones separadas. El entrenamiento uso semilla 1, tamano de lote 8, AdamW y autocast BF16. El digest archivado del checkpoint es `0316e1504c416857f6a9035da56e2c283d7a34c488b0313c74d905be80c5e936`; el autor advierte que reentrenar puede cambiar los pesos y que cada nuevo checkpoint debe recalibrarse.

La inferencia se define en el codigo de referencia: se construye un prompt con atencion enmascarada, pooling por opcion y softmax sobre las opciones ofrecidas. El indice cero corresponde a una respuesta hablada, y la puntuacion de accion es uno menos la probabilidad de esa opcion.

## Capacidades

- Clasificacion binaria/multiclase de enrutamiento: decide si el turno del usuario pide una accion y, en caso afirmativo, que funcion elegir entre las ofrecidas.
- Deteccion de intencion de tool calling a partir de nombres y descripciones de funciones.
- Integracion con estado compacto de la aplicacion y turnos recientes de la conversacion.
- Salida calibrada mediante softmax sobre opciones (voz frente a cada funcion).
- Procesamiento local y ligero, sin necesidad de codigo personalizado en el Hub.
- Capacidad multilingue: no disponible; el modelo esta entrenado y evaluado en ingles.

## Casos de uso

- Enrutamiento previo a tool calling en asistentes conversacionales: el modelo puntua cada turno para decidir si se debe invocar una funcion antes de pasar al generador de argumentos, reduciendo llamadas innecesarias a herramientas.
- Filtrado de peticiones no servibles: al incluir en las opciones las funciones disponibles, el modelo puede descartar solicitudes que la aplicacion no puede atender y derivarlas a una respuesta hablada.
- Deteccion de trampas y peticiones ambiguas en produccion: el autor reporta mediciones especificas sobre trampas (16/85 enrutadas a accion), lo que permite usar el modelo como primera barrera antes de la validacion de argumentos.
- Sistemas de agentes multi-turno: al incorporar turnos recientes y estado compacto, sirve para decidir acciones en conversaciones con contexto acotado a 256 tokens.
- Prototipado local de asistentes con herramientas: al ser un encoder de ~150M, puede ejecutarse en entornos con recursos limitados para experimentar con politicas de enrutamiento antes de desplegar un LLM mayor.
- Evaluacion y calibracion de pipelines de agentes: el script de referencia permite puntuar conjuntos de desarrollo y evaluacion congelados, util para comparar umbrales y politicas de enrutamiento.
- Moderacion de acciones en aplicaciones de dominio cerrado: combinado con validacion de permisos y estado, ayuda a separar peticiones claras de comentarios casuales o peticiones no disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si reporta mediciones de enrutamiento sobre un conjunto sintetico de 500 casos:

| Metrica | Resultado |
|---|---|
| Umbral de decision | 0,13 (calibrado sobre 420 casos de desarrollo) |
| Peticiones claras no detectadas | 15/220 |
| Rutas positivas con funcion incorrecta | 8/205 |
| Negativos enrutados a accion | 33/247 |
| Comentarios casuales enrutados a accion | 1/120 |
| Trampas enrutadas a accion | 16/85 |
| Peticiones no servibles enrutadas a accion | 16/42 |

El autor aclara que estas son mediciones de enrutamiento, antes de la generacion de argumentos o ejecucion, y que no demuestran una mejora neta en ninguna aplicacion desplegada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 149M parametros en FP32 el peso ocupa aproximadamente 0,6 GB, y en cuantizaciones de 8 o 4 bits seria menor, aunque no se publican cifras.
- GPU recomendadas: no disponible; el script de referencia requiere CUDA.
- Compatibilidad con GPU de consumo: no disponible de forma explicita, pero el tamano del modelo (0,6 GB en FP32) es compatible con GPUs de consumo.
- Opciones de despliegue: inferencia local mediante el script de referencia del repositorio (requiere CUDA); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo deriva de tasksource/tasksource-decider-nano, afinado a su vez sobre cross-encoder/ettin-reranker-150m-v1; no se publican comparativas de metricas frente a estos ni frente a otros clasificadores de enrutamiento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| runboubou/action-decider-149m | 149.015.041 | 256 tokens de contexto y 64 por opcion | Apache 2.0 | Hugging Face |
| tasksource/tasksource-decider-nano | No disponible | No disponible | No disponible | Hugging Face |
| cross-encoder/ettin-reranker-150m-v1 | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- La puntuacion depende de las opciones ofrecidas; cambiar el conjunto de funciones puede alterar el comportamiento.
- Puede malinterpretar retractaciones, citas, errores de reconocimiento, detalles ausentes, herramientas no disponibles y objetivos cambiados.
- Las etiquetas de entrenamiento tratan las acciones no disponibles y las ya en curso como respuesta hablada.
- El umbral de 0,13 se calibro sobre 420 casos de desarrollo y puede no transferirse a otros dominios.
- Los resultados no establecen fiabilidad en otros idiomas ni dominios; el modelo esta entrenado en ingles.
- El autor advierte explicitamente de que nunca debe usarse esta puntuacion sola para decisiones criticas de seguridad.
- Una puntuacion positiva no es permiso para ejecutar una operacion: la aplicacion debe validar objetivo, argumentos, permisos, estado y confirmacion.
- El entrenamiento se realizo con datos sinteticos en 24 aplicaciones ficticias, lo que limita la generalizacion a trafico real.
- Las mediciones reportadas son de enrutamiento, no de ejecucion, y no demuestran mejora neta en produccion.
- Reentrenar puede cambiar los pesos; cada nuevo checkpoint debe recalibrarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/runboubou/action-decider-149m
- Modelo base: https://huggingface.co/tasksource/tasksource-decider-nano
- Modelo base del padre (Ettin reranker): https://huggingface.co/cross-encoder/ettin-reranker-150m-v1
- Codigo de referencia y datos sinteticos: https://github.com/runboubou/boubou/pull/313
- Encoder de referencia: https://github.com/runboubou/boubou/blob/c946c50a7bbf7f6cb7f34d258e1945907432aa3c/eval/actions/encoder.py
- Criterios de evaluacion: https://github.com/runboubou/boubou/issues/305
- Licencia Apache 2.0: https://huggingface.co/runboubou/action-decider-149m/blob/main/LICENSE
