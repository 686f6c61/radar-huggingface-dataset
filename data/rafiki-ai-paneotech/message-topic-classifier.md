# rafiki-ai-paneotech/message-topic-classifier

## Resumen

El clasificador de temas de mensajes de Rafiki AI (PANEOTECH) es un modelo de clasificación de secuencias derivado de `jhu-clsp/mmBERT-small` (MIT) y ajustado fino para asignar a cada mensaje de un cliente o empleado una de once categorías temáticas: precio y disponibilidad, pedido, seguimiento de estado, pagos, queja, emergencia, consulta de información, informe de campo, respuesta corta, charla trivial y otros. Está diseñado para negocios, clínicas, grupos de ahorro, servicios públicos y equipos de campo en mercados africanos, donde los mensajes llegan en kiswahili, inglés, francés y sheng, con ortografía de WhatsApp y alternancia de idiomas.

Con unos 140,6 millones de parámetros y una ventana de 128 tokens, el modelo está orientado a bajo coste de cómputo: según el autor, procesa un mensaje en binario en una CPU con una mediana de 0,10 s (p95 0,20 s, 4 hilos). Su relevancia práctica radica en sustituir reglas de palabras clave en la clasificación previa de mensajes para lectura y conteo agregado, aunque el propio autor advierte que no es un detector de emergencias y que el kiswahili es su idioma más débil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (mmBERT-small de jhu-clsp; encoder transformer) |
| Parametros totales | 140.645.771 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens máximos durante el ajuste; embeddings de entrada preentrenados de 256k tokens conservados |
| Tipos de cuantizacion | no disponible en la información proporcionada (pesos en float32, safetensors) |
| Idiomas soportados | sw (kiswahili), en, fr; datos también en sheng |
| Licencia | MIT (también MIT el modelo base) |
| Formato de pesos | safetensors (563 MB, float32) |

## Arquitectura y entrenamiento

El modelo es un **encoder ModernBERT** (`jhu-clsp/mmBERT-small`, revisión `abc32620`) convertido en clasificador de secuencias con 11 etiquetas de salida. La longitud máxima de secuencia utilizada en el ajuste es de 128 tokens. El ajuste se realizó sobre **2.447 mensajes sintéticos** (inglés 829, francés 702, kiswahili 748, sheng 168) generados con un script con semilla (`seed 20261223`) a partir de fragmentos escritos específicamente para esta publicación. No se utilizaron datos reales de clientes.

La **validación del autor** procede de las mismas plantillas que los datos de entrenamiento (98,8 % de acierto), por lo que las puntuaciones de confianza están saturadas y no distinguen respuestas seguras de dudosas. El umbral mínimo declarado en `threshold.json` (`min_confidence`) es **0,3**. La evaluación real se realizó sobre dos conjuntos que el modelo no vio: *held-out* (228 mensajes balanceados, con ortografía de WhatsApp y alternancia de idiomas; 81 en inglés, 60 en kiswahili, 55 en francés, 32 en sheng) y *acceptance* (339 mensajes de escenarios de producto sin charla trivial ni fuera de tema; 118 inglés, 138 kiswahili, 83 francés, sin sheng), redactados con asistencia de IA por equipos distintos, pero etiquetados por el mismo equipo que entrenó el modelo y sin revisión de hablantes nativos.

## Capacidades

- **Clasificación de mensajes** en 11 temas predefinidos para mensajes de clientes y personal (`price_availability`, `order_request`, `status_tracking`, `payment_billing`, `complaint_problem`, `urgent_safety`, `info_question`, `report_update`, `answer_detail`, `smalltalk`, `other`).
- Manejo de **ortografía de WhatsApp** y **alternancia de idiomas** entre inglés, francés y kiswahili en un mismo mensaje.
- **Sheng** representado de forma limitada (7 % de los datos de entrenamiento, 168 mensajes).
- Soporte multilingüe limitado a tres idiomas de etiquetado oficiales (sw, en, fr) más sheng en datos.
- **No** dispone de tool calling, acciones de agente, razonamiento de varios pasos, visión, audio ni modo de pensamiento.
- Salida de una única etiqueta por mensaje: no admite varias etiquetas simultáneas.
- No incluye una clase de "hablar con una persona": las solicitudes de derivación humana deben cubrirse con otro clasificador.

## Casos de uso

- **Panel de temas para pymes**: agrupar los mensajes recibidos en WhatsApp Business por categoría para que el dueño vea qué consultas predominan (precio, estado del pedido, pagos) sin leer charla trivial ni saludos uno a uno.
- **Enrutado previo en atención al cliente**: clasificar antes de asignar a un equipo o flujo (por ejemplo, llevar todo lo etiquetado como `payment_billing` a facturación), usando una etiqueta de baja confianza como señal de revisión manual junto a un umbral de 0,3.
- **Analítica de consultas en agencias de servicios públicos**: contar consultas por tema en mensajes en inglés, francés y kiswahili de una oficina comarcal o de una empresa de suministros.
- **Procesamiento de informes de campo**: identificar mensajes de agentes con `report_update` (recuentos, entregas realizadas) para separarlos de mensajes de clientes.
- **Clasificación en lote en CPU**: gracias al tamaño de 140 M parámetros y 0,10 s de mediana por mensaje en CPU con 4 hilos, puede ejecutarse en servidores compartidos sin GPU para procesar volúmenes moderados.
- **Detección de consultas de información**: aislar preguntas de procedimiento o requisitos (`info_question`) para construir una base de preguntas frecuentes.
- **No recomendado como modulador de alertas de seguridad**: el rendimiento en `urgent_safety` es insuficiente para uso en producción (ver limitaciones).

## Benchmarks y rendimiento

Resultados medidos por el autor el 23 de diciembre de 2026 sobre dos conjuntos no vistos, comparados con una línea base de palabras clave:

| Conjunto | Mensajes por idioma | Precisión palabras clave | Precisión del modelo | Macro-F1 (palabras clave / modelo) | Modelo por idioma |
|---|---|---|---|---|---|
| Held-out (228) | en 81, sw 60, fr 55, Sheng 32 | 39 % | **78 %** | 0,37 / **0,77** | en 82 %, fr 87 %, Sheng 75 %, sw 65 % |
| Acceptance (339) | en 118, sw 138, fr 83 (sin Sheng) | 40 % | **54 %** | 0,49 / **0,50** | en 61 %, fr 54 %, sw 47 % |

Rendimiento por tema en held-out (precisión / exhaustividad): `report_update` 0,89 / 0,85; `answer_detail` 0,83 / 0,83; `status_tracking` 0,93 / 0,70; `urgent_safety` 0,93 / 0,68; `smalltalk` 0,93 / 0,72; `payment_billing` 0,82 / 0,75; `order_request` 0,74 / 0,95; `price_availability` 0,70 / 0,91; `info_question` 0,64 / 0,84; `complaint_problem` 0,67 / 0,63; `other` 0,69 / 0,56.

En el conjunto acceptance, el modelo supera a las palabras clave en precisión (54 % frente a 40 %) pero no en macro-F1 (0,50 frente a 0,49): las respuestas cortas dentro de un flujo se confunden con informes o pedidos (`answer_detail` exhaustividad 0,25), los informes de personal con pedidos, y las emergencias narradas como historia se pasan por alto (`urgent_safety` exhaustividad 0,27).

## Requisitos de hardware

- **VRAM estimada**: 563 MB de pesos en float32 en safetensors; con cuantización a fp16 o int8 el consumo bajaría por debajo de 300 MB, aunque no se publican pesos cuantizados oficiales en esta versión.
- **GPU**: innecesaria. El autor reporta 0,10 s de mediana por mensaje (p95 0,20 s) en CPU con 4 hilos en un servidor compartido.
- **GPU de consumo**: cualquier GPU de consumo (por ejemplo, RTX 3060 o superior) sobra para este modelo; también funciona en CPU sin GPU.
- **Opciones de despliegue**: compatible con Hugging Face `transformers` (pipeline `text-classification`), `text-embeddings-inference` y *endpoints* compatibles en el Hub; no se indica soporte explícito en la información para vLLM, llama.cpp u Ollama, y no hay pesos GGUF publicados.
- **Latencia y throughput**: solo se conoce la latencia en CPU indicada (0,10 s mediana, 0,20 s p95); no hay throughput medido en GPU.

## Comparativa con modelos similares

No se han publicado datos de otros clasificadores comparables en la información disponible. Como referencia mínima:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `rafiki-ai-paneotech/message-topic-classifier` | ~140 M | 128 tokens | MIT | Hub HF (este modelo) |
| `jhu-clsp/mmBERT-small` (base) | ~140 M | no disponible (embedding 256k) | MIT | Hub HF |
| Clasificador de derivación humana del mismo autor (`handover-intent-classifier`) | no disponible | no disponible | no disponible | Hub HF |
| Línea base de palabras clave (autor) | n/a | n/a | n/a | script del repositorio |

## Limitaciones y advertencias

- **No es un detector de emergencias**: detecta 13 de 19 emergencias en held-out y 6 de 22 en acceptance; en kiswahili solo 1 de 5 en held-out (un niño con convulsiones, un transformador humeante, un motociclista con hemorragia y un puente inundado se clasificaron como queja o consulta de precio). Nunca debe usarse para decidir que un mensaje no requiere atención humana.
- **El kiswahili es el idioma más débil** (65 % en held-out y 47 % en acceptance), pese a ser el 31 % de los datos de entrenamiento.
- **La confianza no es informativa**: `confident` fue verdadero en el 100 % de ambos conjuntos y las puntuaciones son cercanas a 1,0 incluso cuando la etiqueta es incorrecta. No debe usarse la puntuación para filtrar hasta calibrarla con datos fuera de las plantillas.
- **Sheng está infrarrepresentado**: 7 % de los datos de entrenamiento (168 mensajes) y 32 mensajes de held-out, ninguno en acceptance.
- **Origen de los datos**: entrenamiento y held-out redactados con asistencia de IA por el mismo equipo, sin revisión de hablantes nativos de kiswahili o sheng; las etiquetas de acceptance provienen de una única lectura y algunos mensajes podrían pertenecer a dos temas. Debe medirse sobre los mensajes reales propios antes de confiar en los números.
- **Un mensaje por vez**: un "sí" o un nombre aislado carece de sentido sin la conversación previa; el modelo no admite contexto conversacional.
- **Sin categoría de derivación a persona**: las solicitudes de hablar con un humano necesitan un control independiente.
- **Licencia MIT**: permite uso comercial siempre que se conserven los avisos de licencia del modelo ajustado y del base (`NOTICE`).

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/rafiki-ai-paneotech/message-topic-classifier)
- [Modelo base jhu-clsp/mmBERT-small](https://huggingface.co/jhu-clsp/mmBERT-small)
- [Clasificador de derivación humana del autor](https://huggingface.co/rafiki-ai-paneotech/handover-intent-classifier)
- [Paper de referencia arXiv:2509.06888](https://arxiv.org/abs/2509.06888)
