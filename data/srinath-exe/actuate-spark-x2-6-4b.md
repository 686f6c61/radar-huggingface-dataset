# srinath-exe/Actuate-Spark-X2.6-4B

## Resumen

Actuate-Spark-X2.6-4B es un ajuste fino (fine-tune) del modelo XHToken/Spark-X2.6-4B, desarrollado por el usuario srinath-exe, orientado especificamente a la funcion de "cerebro" de agentes de voz telefonicos. El modelo recibe la transcripcion de lo que dice un cliente que llama, decide que herramienta de negocio invocar (buscar un cliente, comprobar disponibilidad, reservar, cancelar, transferir) y responde con una o dos frases cortas que puedan leerse en voz alta. Se distribuye bajo licencia Apache 2.0 y esta entrenado exclusivamente en ingles.

El modelo parte de una arquitectura transformer de aproximadamente 4.112 millones de parametros (4,1B) y se ha afinado mediante LoRA sobre el modelo base Spark-X2.6-4B, usando el dataset nvidia/When2Call como fuente de entrenamiento para el comportamiento de invocacion de herramientas. La version publicada es la v6 (diciembre de 2026), que mejora a la v4 anterior en precision de llamadas a herramientas, reduccion de alucinaciones y latencia.

Su relevancia actual reside en el nicho concreto que cubre: no es un modelo generalista, sino un componente especializado para pipelines de atencion telefonica automatizada donde la latencia (401 ms en p50 hasta completar una accion en una GPU L40S), la brevedad de las respuestas y la fiabilidad del tool calling son criticos. La model card reporta mejoras medibles sobre el modelo base en F1 de tool-call (31,6 a 42,9) y en reduccion de alucinaciones (6,4% a 2,7%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune LoRA del modelo base XHToken/Spark-X2.6-4B) |
| Parametros totales | 4.112.079.360 (4,1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el autor menciona uso en bf16 (7,7 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de XHToken/Spark-X2.6-4B mediante LoRA, con los adaptadores v4 aun disponibles en el directorio `adapters/` y los pesos fusionados de la v4 accesibles en la etiqueta git `v4`. El entrenamiento utiliza el dataset nvidia/When2Call, orientado a decidir cuando invocar una herramienta, combinado con datos de conversaciones telefonicas reales. La model card indica que el conjunto de test "fresh" (236 turnos de llamadas retenidas posteriores al 1 de diciembre de 2026, de 38 negocios distintos, ampliado a 405 elementos puntuados con copias ruidosas por reconocimiento de voz) no se uso ni para entrenar ni para seleccionar la version, lo que da cierta garantia de que las metricas no estan contaminadas.

Una innovacion destacable es el enfoque de evaluacion: cada turno se reproduce con los resultados reales de las herramientas, el modelo puede ejecutar varias rondas de tool-calling antes de hablar, y se puntua tanto el texto escrito como la version escuchada a traves de reconocimiento de voz real. El prompt de sistema incluye hechos del negocio, politicas, fecha actual y una linea de calendario, y las herramientas se pasan como JSON Schema al estilo OpenAI. El autor recomienda "thinking off" y temperatura 0 para el uso previsto.

## Capacidades

- Invocacion de herramientas (tool calling / function calling) con esquemas JSON Schema al estilo OpenAI.
- Razonamiento de multiples pasos: puede encadenar varias rondas de llamadas a herramientas antes de emitir una respuesta hablada.
- Generacion de respuestas breves y "speakable" (legibles en voz alta), de una o dos frases, sin listas ni markdown.
- Extraccion de nombres, horas, precios e identificadores a partir de los resultados de las herramientas.
- Interpretacion de entradas ruidosas procedentes de reconocimiento de voz (ASR), con confirmacion de datos dudosos.
- Gestion de conversaciones multi-turno en el contexto de atencion telefonica (buscar cliente, comprobar disponibilidad, reservar, cancelar, transferir).
- Capacidad multilingue limitada: solo ingles segun la model card.
- Modo de pensamiento desactivable (etiquetas think gestionadas por la plantilla de chat, con opcion enable_think).

## Casos de uso

- Recepcion telefonica automatizada en clinicas y consultorios: el modelo gestiona la llamada, identifica al paciente con `find_patient`, consulta huecos con `check_availability` y confirma la cita en una o dos frases, respetando las politicas de horario y precios del negocio.
- Reservas en restaurantes y servicios locales: integrado como cerebro detras de un front-end de voz, decide que herramienta invocar para comprobar mesas y confirmar la reserva, con latencia de 401 ms p50 hasta completar la accion.
- Atencion al cliente en telefonia de soporte: consulta el estado de un pedido o una incidencia mediante herramientas del backend y responde de forma breve y natural, con capacidad de transferir a un agente humano cuando la peticion queda fuera de alcance.
- Cancelaciones y modificaciones con confirmacion: el modelo esta entrenado para confirmar antes de acciones irreversibles (cancelar, cobrar), lo que lo hace adecuado para flujos donde se exige una confirmacion explicita del cliente.
- Enrutamiento y triaje de llamadas: dado un conjunto de herramientas de negocio, decide la primera accion correcta (47,5% de acierto en primera llamada en el test reportado) y escala a transferencia cuando corresponde.
- Agentes de voz para reservas de hotel o transporte: extrae fechas, horas e identificadores de los resultados de las herramientas y los verbaliza de forma natural, con interpretacion tolerante a errores de ASR.
- Prototipado de asistentes telefonicos en entornos de desarrollo: al caber en una GPU de 24 GB en bf16 (7,7 GB), permite iterar localmente sobre prompts de sistema y esquemas de herramientas antes de desplegar.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el test "fresh" de diciembre de 2026 (405 elementos puntuados, misma GPU L40S y mismo motor de servicio para base y ajustado):

| Metrica | Base Spark-X2.6-4B | Actuate v4 | Actuate v6 (este repo) |
|---|---|---|---|
| Judged correct | 60,7 | no disponible | 64,2 |
| Hallucination (↓) | 6,4 | no disponible | 2,7 |
| Tool-call F1 | 31,6 | 42,7 | 42,9 |
| First call exact | 27,1 | 45,3 | 47,5 |
| Right action | 72,6 | 75,6 | 74,3 |
| Missed calls (↓) | 39,2 | 21,5 | 31,5 |
| Invalid calls (↓) | 18,2 | 15,7 | 19,4 |
| Speakable reply | 83,7 | 90,4 | 93,6 |
| Words per reply (↓) | 37,9 | 29,7 | 29,6 |
| Time to complete action (L40S, p50) | 551 ms | no disponible | 401 ms |

Comparativa v6 frente a v4 en el mismo test (135 elementos juzgados): judged correct 58,5% a 63,7%, hallucination 1,5% a 0,7%, tool-call F1 38,3 a 44,8, invalid calls 15,3% a 24,8% y missed calls 28,8% a 39,0%. Con ruido de reconocimiento de voz real, el F1 de tool-call pasa de 30,6 a 39,3; en negocios nunca vistos en entrenamiento, de 35,6 a 44,3.

## Requisitos de hardware

- VRAM estimada: 7,7 GB en bf16 segun el autor; cabe en una GPU de 24 GB (por ejemplo, RTX 4090, L4, L40S) sin cuantizacion adicional.
- GPU recomendadas: L40S (usada en los benchmarks), A100, H100 para produccion con mayor concurrencia; RTX 4090 o similares de 24 GB para desarrollo y despliegues pequenos.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB en bf16; en tarjetas de 16 GB o menos seria necesario cuantizar, aunque no se documentan tipos de cuantizacion en la informacion disponible.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `device_map="auto"` (metodo documentado); el autor menciona un "serving engine" no especificado en los benchmarks; no se confirma soporte explicito de vLLM, llama.cpp, Ollama o TGI.
- Latencia: 401 ms p50 hasta completar una accion en L40S (frente a 551 ms del modelo base). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Actuate-Spark-X2.6-4B | 4,1B | no disponible | Tool calling para agentes de voz telefonicos | Apache 2.0 | Hugging Face (718 descargas) |
| XHToken/Spark-X2.6-4B (base) | 4,1B (aprox.) | no disponible | Modelo base generalista de generacion de texto | no disponible | Hugging Face |
| Actuate v4 (version anterior) | 4,1B (aprox.) | no disponible | Tool calling para agentes de voz | Apache 2.0 | Hugging Face (adapters y tag git v4) |

No se dispone en la informacion proporcionada de datos sobre otros modelos comparables de la misma categoria (tool calling para agentes de voz de ~4B), por lo que la comparativa se limita al modelo base y a la version anterior del propio ajuste.

## Limitaciones y advertencias

- Un 19,4% de las llamadas a herramientas fallan el esquema (frente al 18,2% del base); el autor recomienda validar los argumentos antes de ejecutarlos y pedir al modelo un reintento con el mensaje del motor.
- El porcentaje de llamadas perdidas (missed calls) es del 31,5%, superior al 21,5% de la v4 anterior, lo que indica una regresion en esa metrica concreta.
- Riesgo de alucinacion del 2,7% en el test reportado; aunque es bajo, sigue siendo no nulo y en produccion conviene verificar datos criticos (precios, identificadores, horas) contra el backend.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- El modelo esta especializado en el rol de "cerebro" de agente de voz: no es adecuado como modelo generalista de generacion de texto, codigo o matematicas.
- Requiere `trust_remote_code=True` y codigo personalizado, lo que implica revisar el codigo remoto antes de desplegarlo en produccion.
- El autor recomienda "thinking off" y temperatura 0; desviarse de esa configuracion puede degradar la calidad del tool calling.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni soporte del autor.
- No se documenta la longitud de contexto, lo que dificulta planificar conversaciones telefonicas largas o historiales extensos.
- Las metricas provienen de un unico conjunto de test del propio autor; no hay validacion independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/srinath-exe/Actuate-Spark-X2.6-4B
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/When2Call
- Imagen comparativa base vs Actuate v6: https://huggingface.co/srinath-exe/Actuate-Spark-X2.6-4B/resolve/main/assets/spark_v6.png
