# sahil281203/priyu-emotion-e5-small

## Resumen

priyu-emotion-e5-small es un clasificador multi-etiqueta de emociones e intenciones para mensajes de chat, desarrollado por el usuario sahil281203 como componente de su agente conversacional open source priyu-ai. El modelo parte de intfloat/multilingual-e5-small (118 millones de parametros) y se distribuye en formato ONNX con cuantizacion dinamica int8, lo que reduce el peso a aproximadamente 118 MB mas 17 MB de tokenizer. Su proposito es detectar ocho senales independientes (peticion de humano, enfado, frustracion, urgencia, escalado, confusion, sarcasmo y satisfaccion) en mensajes en ingles, hindi en devanagari e hinglish.

La relevancia del modelo reside en su enfoque de despliegue local y baja latencia: segun la model card, procesa un mensaje en torno a 3 ms en CPU de portatil (serie M de Apple con onnxruntime), sin llamadas a API ni listas de palabras clave. Esto lo hace apto para integrarse en agentes de atencion al cliente que necesitan reaccionar al estado emocional del usuario en tiempo real y con coste marginal nulo.

La version v3 se entreno con 16.529 mensajes reales de soporte, 5.763 ejemplos de GoEmotions y 3.691 muestras sinteticas, con eliminacion previa de mensajes de entrenamiento con similitud coseno superior a 0,92 respecto a los conjuntos de test (3.444 eliminados). La licencia es MIT y el repo ocupa 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de intfloat/multilingual-e5-small) |
| Parametros totales | 118 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica (ONNX) |
| Idiomas soportados | en, hi, multilingual (incluye hinglish) |
| Licencia | MIT |
| Formato de pesos | ONNX (118 MB modelo + 17 MB tokenizer) |

## Arquitectura y entrenamiento

El modelo se construye sobre el encoder multilingue intfloat/multilingual-e5-small, de 118 millones de parametros, adaptado como clasificador multi-etiqueta con ocho salidas independientes en el rango 0-1 y un umbral ajustado por senal. La inferencia se realiza en ONNX Runtime con cuantizacion dinamica int8, lo que permite ejecucion en CPU sin GPU dedicada.

El entrenamiento de la version v3 combina 16.529 mensajes reales de soporte al cliente (procedentes de un chat de reservas de viajes, en WhatsApp y correo), 5.763 ejemplos del dataset GoEmotions y 3.691 muestras sinteticas. Antes del entrenamiento se eliminaron 3.444 mensajes de entrenamiento con similitud coseno superior a 0,92 con mensajes de test para evitar filtraciones. Los umbrales por senal se ajustaron sobre un split de validacion, nunca sobre los conjuntos de test. La model card no detalla si se empleo RLHF, DPO ni el numero exacto de tokens de entrenamiento.

## Capacidades

- Clasificacion multi-etiqueta de ocho senales emocionales e intencionales: `human_request`, `anger`, `frustration`, `urgency`, `escalation`, `confusion`, `sarcasm` y `satisfaction`.
- Deteccion simultanea de varias senales en un mismo mensaje (por ejemplo, escalado, urgencia y frustracion en una misma frase).
- Tratamiento de mensajes ordinarios sin senal, con una tasa de falsos positivos declarada del 3 % en el conjunto real de 500 mensajes.
- Soporte de ingles, hindi en devanagari e hinglish (hindi romanizado mezclado con ingles).
- Inferencia local de baja latencia (mediana de 2,4 ms por mensaje en el conjunto de test escrito a mano).
- Integracion en pipelines de agente conversacional para modular el comportamiento segun el estado emocional del usuario.
- No dispone de generacion de texto, razonamiento, codigo, vision ni tool calling: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento a atencion humana en soporte: cuando la senal `human_request` supera el umbral (precision y recall del 95 % en el test escrito a mano), el sistema puede ofrecer o iniciar el traspaso a un agente humano, evitando que el usuario tenga que repetir la peticion.
- Priorizacion de tickets urgentes: la senal `urgency` (precision 1,00 en el test) permite marcar conversaciones con presion temporal, como un viaje inminente, para que un operador las atienda antes.
- Deteccion de riesgo de escalado: la senal `escalation` (F1 0,87) identifica peticiones de reembolso, cancelaciones, quejas o amenazas legales, lo que permite activar protocolos de retencion o derivacion a un equipo especializado.
- Ajuste dinamico del tono del chatbot: las senales `frustration` y `anger` alimentan una puntuacion de frustracion agregada que modifica la verbosidad, el tono y la frecuencia de preguntas del agente, tal como hace priyu-ai con sus cinco modos de comportamiento.
- Deteccion de confusion para reformulacion: la senal `confusion` (F1 0,80) permite que el asistente detecte que la respuesta anterior no se entendio y ofrezca una explicacion alternativa o mas simple.
- Analitica de calidad de conversaciones: procesar en lote los mensajes historicos para medir la proporcion de interacciones con frustracion, sarcasmo o satisfaccion y evaluar cambios en el flujo de soporte.
- Moderacion de tono en comunidades: identificar mensajes hostiles (`anger`) o sarcasticos (`sarcasm`) para revisión humana o respuestas automaticas de desescalada.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre el conjunto de 500 mensajes reales de soporte (467 sin senal):

| Metrica | v1 (solo sintetico) | v2 (+9k reales) | v3 (esta version) |
|---|---|---|---|
| Exact match | 57 % | 94 % | 95 % |
| Mensajes ordinarios sin falsa senal | 59 % | 98 % | 97 % |
| Macro-F1 (senales presentes) | 0,25 | 0,51 | 0,62 |
| Recall de `human_request` | 25 % | 50 % | 100 % |

Resultados sobre el conjunto de test escrito a mano (143 mensajes: 101 en ingles, 27 en hinglish, 15 en hindi):

| Metrica | v1 | v2 | v3 |
|---|---|---|---|
| Macro-F1 sobre 8 senales | 0,79 | 0,82 | 0,79 |
| Exact match | 74 % | 78 % | 76 % |
| Precision / recall de `human_request` | 78 % / 95 % | 100 % / 89 % | 95 % / 95 % |
| Mensajes ordinarios sin falsa senal | 83 % | 93 % | 93 % |
| Latencia mediana | 2,6 ms | 2,2 ms | 2,4 ms |

Desglose por senal en v3 (test escrito a mano):

| Senal | Precision | Recall | F1 | Mensajes de test |
|---|---|---|---|---|
| human_request | 0,95 | 0,95 | 0,95 | 19 |
| anger | 0,88 | 0,50 | 0,64 | 14 |
| frustration | 0,68 | 0,75 | 0,71 | 20 |
| urgency | 1,00 | 0,62 | 0,77 | 16 |
| escalation | 0,91 | 0,83 | 0,87 | 12 |
| confusion | 0,83 | 0,77 | 0,80 | 13 |
| sarcasm | 0,86 | 0,67 | 0,75 | 9 |
| satisfaction | 0,83 | 0,91 | 0,87 | 11 |

La model card menciona ademas una comprobacion en hindi sobre el conjunto BRIGHTER (4.776 mensajes), pero el texto proporcionado queda truncado y no incluye los resultados de esa evaluacion.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo ONNX int8 de 118 MB puede ejecutarse en CPU.
- GPU recomendadas: no aplica; el diseno apunta a inferencia en CPU (Apple M-series con onnxruntime segun la model card).
- Cabe en cualquier equipo de consumo: el peso del modelo es de aproximadamente 118 MB mas 17 MB de tokenizer.
- Opciones de despliegue: ONNX Runtime; al estar en formato ONNX, puede servirse mediante runtimes compatibles, aunque la model card solo cita onnxruntime.
- Latencia: mediana de 2,4 ms por mensaje en el test escrito a mano; en torno a 3 ms por mensaje en CPU de portatil Apple M-series. Throughput no declarado.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se apoya en intfloat/multilingual-e5-small (118 millones de parametros, encoder multilingue) y se complementa en priyu-ai con Horizon-Labs/multilingual-sentiment-small, que cubre la polaridad (negativo/neutro/positivo) mientras este modelo cubre el tipo de emocion o intencion.

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| priyu-emotion-e5-small | 118 M (base) | no disponible | Clasificacion multi-etiqueta de emocion/intencion | MIT | ONNX int8 |
| intfloat/multilingual-e5-small | 118 M | no disponible | Embeddings multilingues | MIT (segun modelo base) | safetensors |
| Horizon-Labs/multilingual-sentiment-small | no disponible | no disponible | Clasificacion de sentimiento | no disponible | no disponible |

## Limitaciones y advertencias

- El conjunto real de evaluacion solo contiene 33 mensajes con alguna senal (entre 2 y 12 por senal), por lo que las metricas por senal y el macro-F1 sobre ese conjunto son ruidosos; la propia model card lo advierte.
- Las etiquetas del conjunto real de 500 mensajes fueron generadas por un LLM con las mismas definiciones que los datos de entrenamiento y no han sido verificadas por una persona.
- El recall de `anger` es bajo (0,50) y el de `urgency` tambien es limitado (0,62), lo que implica falsos negativos en esos casos.
- La model card no detalla sesgos conocidos ni el comportamiento fuera de los dominios de soporte al cliente y conversacion general.
- El modelo es un clasificador, no un generador: no puede responder al usuario ni razonar; debe integrarse en un pipeline mayor.
- La cobertura linguistica se limita a ingles, hindi y hinglish; no hay datos sobre rendimiento en otras lenguas.
- La licencia MIT permite uso comercial, pero el autor no documenta garantias ni soporte; el modelo se publica como componente de un proyecto personal con 65 descargas y 1 like en el momento de la consulta.
- La fecha de creacion del repo (2026-11-30) y la de actualizacion (2026-12-01) figuran en los metadatos de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sahil281203/priyu-emotion-e5-small
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Proyecto priyu-ai: https://github.com/sahil28123/priyu-ai
- Modelo de sentimiento complementario: https://huggingface.co/Horizon-Labs/multilingual-sentiment-small
- Conjunto BRIGHTER (mencionado en la model card): no disponible el enlace en la informacion proporcionada.
