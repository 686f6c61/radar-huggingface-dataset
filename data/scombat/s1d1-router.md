# scombat/s1d1-router

## Resumen

s1d1-router es un modelo encoder de clasificación de texto disenado para actuar como enrutador de peticiones en sistemas que combinan varios modelos de lenguaje. Lo desarrolla el usuario independiente scombat y se publica bajo licencia Apache-2.0. Su funcion es analizar el primer mensaje del usuario y devolver tres salidas simultaneas: una puntuacion de complejidad entre 0.01 y 1.00, una etiqueta de tarea entre 19 clases posibles y un indicador binario de si la respuesta requiere herramientas externas. Con esas tres senales, un sistema puede decidir si envia la peticion a un modelo pequeno y local o a uno grande y costoso.

El modelo se construye sobre jhu-clsp/mmBERT-base, un encoder multilingue con arquitectura ModernBERT de 22 capas y dimension oculta de 768. El resultado es un modelo de 307 millones de parametros totales (110 millones fuera de la matriz de embeddings), con una pasada unica de inferencia sobre la primera intervencion del usuario. La idea subyacente es separar el enrutamiento rapido y barato (lo que el autor denomina "System 1") de la generacion costosa que realizan los modelos grandes.

Su relevancia actual radica en que propone una alternativa ligera a los enrutadores basados en LLM, que consumen tokens y latencia en cada decision. Al tratarse de un encoder de una sola pasada, el coste por peticion es minimo, y su naturaleza multilingue (138 idiomas en los datos de entrenamiento) lo hace aplicable en despliegues internacionales. El repositorio incluye variantes en cuatro tamanos y tres formatos (PyTorch, MLX y ONNX), lo que facilita su integracion tanto en servidores como en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), 22 capas, hidden 768 |
| Parametros totales | 307.546.389 (110 M fuera de la matriz de embeddings) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | entrenado con hasta 1.024 tokens; el modelo base acepta 8.192 |
| Tipos de cuantizacion | fp16 (PyTorch), 8-bit MLX (Apple Silicon), int8 ONNX (CPU) |
| Idiomas soportados | multilingue, 138 idiomas en los datos de entrenamiento (ingles 61,1 %); cobertura heredada de mmBERT |
| Licencia | Apache-2.0 (modelo base MIT) |
| Formato de pesos | safetensors (PyTorch), MLX, ONNX |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base y anade una cabeza estandar `ModernBertForSequenceClassification` con 21 salidas: una para la regresion de complejidad, diecinueve para la clasificacion de tarea y una para la decision binaria de necesidades de herramientas. La agregacion de la secuencia se realiza mediante mean pooling. La inferencia se ejecuta en una sola pasada sobre el primer mensaje del usuario, sin atender a turnos posteriores de la conversacion.

El entrenamiento se realizo sobre 98.033 prompts etiquetados por un juez LLM, con tres epocas y un coste aproximado de 3,0 horas en un Apple M4 Max usando PyTorch sobre MPS, sin intervencion de la nube. La puntuacion de complejidad se aprende por regresion sobre una escala con anclas en 0,01 (trivial), 0,25 (baja), 0,50 (media) y 0,75 (alta); la quinta ancla del juez (1,00, "expert") resulto demasiado rara para aprenderla, segun reconoce el autor. No se documentan en la informacion disponible detalles sobre el uso de RLHF o DPO, ni la composicion exacta del corpus mas alla del numero de prompts y la distribucion linguistica.

## Capacidades

- Clasificacion de complejidad de peticiones en una escala continua de 0,01 a 1,00.
- Clasificacion de tarea en 19 clases: information_seeking, reasoning, planning, editing, summarization, extraction, classification, translation, coding_debugging, math, data_analysis, writing, role_playing, advice_seeking, brainstorming, completion, action_execution, chat y other.
- Deteccion binaria de necesidad de herramientas externas (datos frescos, ficheros del usuario, sistemas propios o acciones de codigo).
- Soporte multilingue con cobertura de 138 idiomas en entrenamiento.
- Inferencia en una sola pasada sobre el primer mensaje del usuario, con coste computacional bajo.
- Disponible en variantes PyTorch fp16, MLX 8-bit para Apple Silicon y ONNX int8 para CPU, lo que permite ejecucion en navegador.
- No genera texto ni razona: es exclusivamente un clasificador de enrutamiento.

## Casos de uso

- Enrutamiento de peticiones en produccion: el modelo clasifica cada mensaje entrante y una politica externa decide si se envia a un modelo pequeno local o a uno grande en la nube, reduciendo coste por token en peticiones triviales o de baja complejidad.
- Integracion con LiteLLM Auto Router: el autor proporciona s1d1-tantive para servir el modelo como clasificador del enrutador automatico de LiteLLM, de modo que la seleccion de modelo se base en complejidad, tarea y necesidad de herramientas.
- Filtrado previo de peticiones que requieren herramientas: el indicador `needs_tools` permite derivar directamente a un agente con acceso a funciones, busqueda web o ficheros, evitando que un modelo sin herramientas intente responder con informacion desactualizada.
- Clasificacion de tareas para analitica: las 19 etiquetas permiten segmentar el trafico de un asistente (codigo, matematicas, traduccion, resumen, etc.) y ajustar la capacidad o el modelo asignado a cada segmento.
- Despliegue en el navegador: la variante ONNX int8 compacta (175 MB) se ejecuta localmente en el navegador, lo que permite clasificar peticiones sin enviar datos a un servidor, util en entornos con requisitos de privacidad.
- Ejecucion en hardware de consumo: las variantes MLX 8-bit (desde 62 MB en el tier tiny) permiten enrutar peticiones en un Mac con Apple Silicon sin GPU dedicada, adecuado para prototipos y despliegues de borde.
- Estimacion de coste antes de la llamada: la puntuacion de complejidad continua permite presupuestar el coste esperado de una peticion antes de invocar al modelo generativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que cada repositorio de variante incluye sus medidas de validacion, su acuerdo con el modelo completo y su latencia, pero no se proporcionan cifras concretas en la informacion facilitada.

## Requisitos de hardware

- VRAM estimada: el modelo completo en fp16 ocupa aproximadamente 649 MB; la variante compacta 308 MB; la small 146 MB; la tiny 85 MB. En MLX 8-bit, desde 362 MB (full) hasta 62 MB (tiny). En ONNX int8, desde 345 MB (full) hasta 61 MB (tiny).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre puede ejecutar la variante completa en fp16; las variantes ONNX int8 estan pensadas para CPU.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU. Las variantes MLX estan optimizadas para Apple Silicon.
- Opciones de despliegue: transformers (PyTorch), MLX, ONNX Runtime, text-embeddings-inference (segun los tags del repositorio), y servicio como clasificador de LiteLLM mediante s1d1-tantive.
- Latencia y throughput: no se proporcionan cifras concretas en la informacion disponible; el autor indica que cada tarjeta de variante incluye su latencia medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| s1d1-router | 307 M | 1.024 (entrenamiento) | Enrutamiento (complejidad, tarea, herramientas) | Apache-2.0 | Hugging Face, ONNX, MLX |
| Enrutadores basados en LLM (p. ej. RouteLLM) | Variable (depende del LLM base) | Variable | Enrutamiento por preferencia | Variable | Variable |
| Clasificadores BERT multilingues genericos | 100-300 M | 512 tipico | Clasificacion de texto generica | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo analiza el primer mensaje del usuario: no considera el historial de la conversacion ni turnos posteriores, lo que puede infraestimar la complejidad en dialogos multi-turno.
- La escala de complejidad no cubre el ancla "expert" (1,00) porque resulto demasiado rara en los datos de entrenamiento; la puntuacion maxima practica se situa en torno a 0,75.
- El modelo se entreno con etiquetas generadas por un juez LLM, por lo que hereda los sesgos y errores de ese juez.
- No genera texto ni razona: es un clasificador, y su utilidad depende de la politica de enrutamiento que se construya encima.
- La distribucion linguistica esta dominada por el ingles (61,1 %), lo que puede reducir la fiabilidad en otros idiomas.
- La API hospedada en s1d1.qoo.gy conserva, anonimiza y usa los datos enviados para reentrenar el modelo; conviene leer sus terminos antes de usarla.
- Los ficheros ONNX int8 anteriores al 25 de octubre de 2026 daban puntuaciones incorrectas en CPUs x86 sin VNNI; deben descargarse de nuevo las revisiones corregidas.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base mmBERT es MIT y se debe conservar el aviso correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scombat/s1d1-router
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Demo en navegador: https://huggingface.co/spaces/scombat/s1d1-router-demo
- API hospedada: https://s1d1.qoo.gy
- Repositorio s1d1-tantive: https://github.com/scombat/s1d1-tantive
- Variante MLX 8-bit full: https://huggingface.co/scombat/s1d1-router-6src-full-mlx-8bit
- Variante ONNX int8 full: https://huggingface.co/scombat/s1d1-router-6src-full-onnx-int8
- Variante compact: https://huggingface.co/scombat/s1d1-router-6src-compact
- Variante small: https://huggingface.co/scombat/s1d1-router-6src-small
- Variante tiny: https://huggingface.co/scombat/s1d1-router-6src-tiny
