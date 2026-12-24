# tejes49/buildkart-order-parser-tanglish

## Resumen

`tejes49/buildkart-order-parser-tanglish` es un ajuste fino de Qwen/Qwen2.5-1.5B-Instruct desarrollado por el usuario tejes49 para extraer pedidos de materiales de construcción en tanglish (tamil romanizado), tamil y english, y devolverlos como JSON estructurado. El modelo resuelve el problema de convertir mensajes informales de clientes, con mezcla de idiomas y abreviaturas, en campos tipados: intención, material, tamaño, grado, marca, cantidad, unidad y día de entrega. Con 1.543.714.304 parámetros, formato safetensors y licencia Apache 2.0, es relevante ahora porque los modelos de conversión de texto a JSON (information extraction) en lenguas codemezcladas de bajo recursos son escasos, y este se publica con benchmarks comparativos frente a una línea base de reglas y a su versión anterior.

El caso de uso declarado es un asistente de pedidos para una tienda de materiales de construcción, con vocabulario restringido a 18 materiales y 12 unidades. La versión 2 continúa el entrenamiento de la versión 1 con 4.000 mensajes sintéticos adicionales, sin datos reales de clientes, y reporta un exact match del 91,7 % en el conjunto escrito nuevo y del 89,7 % en el sintético. El modelo se publica con 0 descargas y 0 likes en el momento de la consulta, creado el 23 de diciembre de 2026 y actualizado el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, base Qwen/Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32K tokens, pero la model card no lo confirma) |
| Tipos de cuantizacion | no se publican repositorios GGUF ni AWQ; al ser safetensors de 1,5B, es cuantizable a 8 bits y 4 bits con herramientas estándar (no verificado en los materiales) |
| Idiomas soportados | ta (tamil), en (english); el ajuste cubre tanglish (tamil romanizado) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers); repo de 6,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct y conserva su arquitectura transformer decoder-only con 1.543.714.304 parámetros. No se documentan cambios estructurales respecto al modelo base; el ajuste es de instrucciones para una tarea concreta de extracción de información con esquema fijo. La inferencia se plantea mediante `transformers.pipeline("text-generation", ...)` con un mensaje de sistema que fija el esquema JSON (intención `order`/`price_query`/`other`, lista de `items` con material, tamaño, grado, marca, cantidad y unidad, y campo `delivery`), e instruye a devolver `null` para valores ausentes y a omitir los ítems cancelados.

El entrenamiento es completamente sintético: la versión 1 usó 4.000 mensajes generados a partir de listas de palabras; la versión 2 continuó con otros 4.000 mensajes nuevos. La model card indica que no se usaron datos de clientes. El conjunto de datos asociado es `tejes49/construction-orders-tanglish`. No se informa de número de tokens de entrenamiento, composición exacta del dataset, uso de RLHF o DPO ni hiperparámetros. La versión 1 se conserva bajo la etiqueta `v1`.

## Capacidades

- Extracción de información a JSON con esquema fijo: intención (`order`, `price_query`, `other`), ítems de material y entrega.
- Generación de texto conversacional heredada de Qwen2.5-1.5B-Instruct, orientada a la respuesta en JSON.
- Comprensión de tanglish (tamil romanizado), tamil y english en un mismo mensaje.
- Reconocimiento de 18 materiales: `m_sand`, `p_sand`, `river_sand`, `aggregate`, `cement`, `tmt_steel`, `binding_wire`, `red_brick`, `fly_ash_brick`, `aac_block`, `hollow_block`, `floor_tile`, `paint`, `wall_putty`, `electrical_wire`, `pvc_pipe`, `plywood`, `nails`.
- Reconocimiento de unidades: unit, load, tonne, cft, bag, kg, piece, bundle, box, litre, coil, sheet, conservadas tal como las dice el cliente.
- Clasificación de consultas de precio y preguntas de stock o entrega como `other` sin ítems.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Recepción de pedidos por chat de WhatsApp o SMS: el modelo convierte mensajes como `20mm jalli 2 unit, msand 1 load, cement 50 mootai naalaiku venum` en un JSON con ítems, cantidades y día de entrega, permitiendo que un sistema posterior valide stock y genere el albarán.
- Normalización de catálogo en tiendas de construcción: los materiales del cliente se mapean a las 18 categorías normalizadas (`m_sand`, `tmt_steel`, `aac_block`, etc.) antes de consultar precios en el ERP.
- Enrutado de intenciones en un bot comercial: la clasificación `order`/`price_query`/`other` dirige la conversación hacia el flujo de pedido, la consulta de tarifa o la derivación a un agente humano en caso de queja.
- Triage de consultas de stock y entrega: la model card indica que se etiquetan como `other` sin ítems, lo que permite sacarlas del flujo de pedidos y pasarlas a un módulo de logística.
- Extracción para analítica de demanda: los campos cantidad y unidad por material y fecha de entrega permiten construir series agregadas de pedidos por barrio o día sin revisión manual completa.
- Pipeline de entrenamiento y evaluación de IE multilingüe: al publicar una línea base de reglas y dos versiones del modelo con mediciones de exact match e Item F1, sirve como banco de pruebas para comparar aproximaciones de extracción en lenguas codemezcladas.
- Asistente de voz para obra: si se transcribe el audio a texto en tanglish, el modelo normaliza la petición a JSON para que la app confirme el pedido antes de enviarlo; la model card recomienda confirmar con el cliente antes de facturar o despachar.

## Benchmarks y rendimiento

Resultados publicados en la model card (exact match del mensaje completo; Item F1 a nivel de ítem):

| Modelo / test | Exact match % | Item F1 % | Mensajes |
|---|---|---|---|
| rules / synthetic | 24,3 | 52,0 | 300 |
| rules / old written | 75,0 | 85,7 | 40 |
| rules / new written | 63,3 | 81,4 | 60 |
| version 1 / synthetic | 72,3 | 91,8 | 300 |
| version 1 / old written | 90,0 | 97,1 | 40 |
| version 1 / new written | 63,3 | 86,6 | 60 |
| version 2 / synthetic | 89,7 | 94,6 | 300 |
| version 2 / old written | 87,5 | 94,9 | 40 |
| version 2 / new written | 91,7 | 96,6 | 60 |

Notas del autor: el test sintético usa palabras retenidas fuera del entrenamiento; los dos tests escritos son pequeños y fueron redactados por un asistente de IA, no por clientes reales, por lo que deben tomarse como orientación aproximada. La versión 2 se entrenó para corregir errores observados en el test escrito antiguo, de modo que el test escrito nuevo es la medida más justa. No se publican resultados de MMLU, HumanEval, GSM8K ni de benchmarks generales de razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: entorno a 3,1 GB en BF16/FP16 (1,543.714.304 parámetros), aproximadamente 1,6 GB en carga de 8 bits y unos 0,9-1,0 GB en 4 bits, sin contar caché KV; el repo pesa 6,2 GB, lo que sugiere pesos duplicados o en múltiples formatos.
- GPU recomendadas para producción: A100 40 GB, H100 80 GB o L40S 48 GB para servir con margen y mayor batch; también cabe sobradamente en RTX A6000, RTX 4090, RTX 3090 y A10G de 24 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 6-8 GB o superiores en 4 u 8 bits; en FP16 cabe en 8 GB en adelante.
- Opciones de despliegue: `transformers` (ejemplo oficial con `pipeline`), y por compatibilidad con el formato safetensors y la arquitectura Qwen2, vLLM, TGI y llama.cpp/Ollama. Los tags del Hub incluyen `text-generation-inference` y `endpoints_compatible`, lo que indica compatibilidad prevista con TGI y los endpoints gestionados del Hub.
- Latencia y throughput: no disponible; la model card no publica medidas y depende de la GPU y del motor elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Resultado relevante |
|---|---|---|---|---|---|
| tejes49/buildkart-order-parser-tanglish | 1,543B | no disponible en la model card (base Qwen2.5 32K) | ta, en (tanglish) | apache-2.0 | Exact match 91,7 % / Item F1 96,6 % en test escrito nuevo (60 mensajes) |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,543B | 32K (según documentación del base) | multilingüe | apache-2.0 | no disponible para esta tarea de extracción de pedidos tanglish |
| Línea base de reglas del autor | no aplica | no aplica | ta, en | no disponible | Exact match 63,3 % / Item F1 81,4 % en test escrito nuevo (60 mensajes) |
| versión 1 del mismo ajuste | 1,543B | no disponible | ta, en | apache-2.0 | Exact match 63,3 % / Item F1 86,6 % en test escrito nuevo (60 mensajes) |

Comparativa con otros modelos de extracción de información en lenguas codemezcladas: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Puede convertir una pregunta o una queja en un pedido, o leer mal una cantidad, especialmente las fracciones (mitades).
- Las preguntas sobre stock o entrega se etiquetan como `other`, sin ítems, por lo que no hay extracción de campos en esos casos.
- Solo cubre 18 materiales y 12 unidades documentadas; cualquier otro producto o unidad puede etiquetarse de forma incorrecta.
- Las unidades se conservan tal como las dice el cliente; el tamaño de un "load" varía según la zona, por lo que debe confirmarse antes de facturar o despachar.
- Recomendación explícita del autor: confirmar el pedido con el cliente antes de facturar o despachar.
- Los tests escritos son pequeños (40 y 60 mensajes) y fueron redactados por un asistente de IA, no por clientes reales; las cifras no representan una evaluación con tráfico de producción.
- Entrenamiento exclusivamente sintético (4.000 mensajes en v1 y 4.000 adicionales en v2, sin datos de clientes), lo que puede dejar poco cubierta la variabilidad y el ruido de los mensajes reales.
- El modelo está orientado a una única tarea; su calidad conversacional general y su razonamiento no están evaluados en la model card.
- Sesgos lingüísticos: se centra en tamil romanizado, tamil y english; no hay evaluación de otras lenguas de India ni de otros dialectos del tamil.
- Licencia Apache 2.0: uso comercial permitido con atribución y aviso de licencia; los términos del modelo base Qwen2.5-1.5B-Instruct son también Apache 2.0 según las etiquetas del Hub, aunque deben verificarse en su repositorio.
- Riesgo de alucinación en el esquema JSON: el prompt de sistema exige `null` para valores ausentes, pero el modelo puede completar campos, por lo que se necesita validación de esquema y de negocio aguas abajo.
- Advertencia de formato: el ejemplo oficial de `pipeline` con `messages` asume un valor de retorno con lista de mensajes en `generated_text`; en producción conviene aplicar el chat template y validar el parseo del JSON, que no está garantizado como salida estricta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tejes49/buildkart-order-parser-tanglish
- Dataset de entrenamiento: https://huggingface.co/datasets/tejes49/construction-orders-tanglish
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Tag de versión anterior (v1): no disponible como URL directa en la información proporcionada; se referencia en la model card del mismo repositorio.
- Paper, blog o demo: no disponibles en la información proporcionada.
