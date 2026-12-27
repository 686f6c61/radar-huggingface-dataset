# tejes49/buildkart-order-parser-tanglish

## Resumen

`tejes49/buildkart-order-parser-tanglish` es un modelo de extraccion de informacion ajustado a partir de Qwen2.5-1.5B-Instruct, publicado por el usuario tejes49. Su tarea es convertir mensajes de pedido de materiales de construccion escritos en Tanglish (tamil escrito con alfabeto latino, con mezcla de ingles) en JSON estructurado con campos de material, tamano, grado, marca, cantidad, unidad y dia de entrega. Resuelve un problema muy concreto: normalizar texto informal y code-mixed en pedidos procesables por un sistema de gestion de tienda de materiales.

La version 2 se entrena sobre 4.000 mensajes sinteticos adicionales generados a partir de listas de palabras, sin datos reales de clientes, y declara una cobertura de 18 materiales y 12 unidades. Con 1.543.714.304 parametros, licencia Apache-2.0 y arquitectura Qwen2 de decoder-only, es lo bastante pequeno para desplegarse en GPU consumer y como endpoint compatible con text-generation-inference.

Su relevancia actual es la especializacion extrema: frente a un modelo general, este ajuste mejora la coincidencia exacta de 72,3 % a 89,7 % en el conjunto sintetico y alcanza 91,7 % en un test escrito nuevo de 60 mensajes, segun la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), ajuste de instrucciones |
| Parametros totales | 1.543.714.304 (1,54 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo distribuye safetensors sin cuantizar) |
| Idiomas soportados | tamil (ta) y ingles (en); entrenado sobre Tanglish code-mixed |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano de repo 6,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal y 1.543.714.304 parametros en pesos completos. El ajuste se orienta a una salida JSON estricta condicionada por un mensaje de sistema que define el esquema (`intent`, `items`, `delivery`), la lista de 18 materiales y las 12 unidades aceptadas. No se mencionan tecnicas de RLHF o DPO especificas para este ajuste; la model card solo describe los datos.

El entrenamiento se hizo en dos fases: la version 1 uso 4.000 mensajes sinteticos generados a partir de listas de palabras, y la version 2 continuo con otros 4.000 mensajes nuevos, sin datos de clientes reales. La comparativa de la model card indica que la version 2 sube la coincidencia exacta de 72,3 % a 89,7 % en un conjunto sintetico de 300 mensajes con palabras retenidas fuera del entrenamiento, y de 63,3 % a 91,7 % en un test escrito nuevo de 60 mensajes; la F1 de items pasa de 91,8 % a 94,6 % y de 86,6 % a 96,6 % respectivamente. Se conserva la version 1 bajo la etiqueta `v1`.

## Capacidades

- Generacion de texto con salida JSON estructurada segun el esquema indicado en el mensaje de sistema.
- Extraccion de entidades de pedido: material, tamano, grado, marca, cantidad, unidad y dia de entrega.
- Clasificacion de intencion en tres clases: `order`, `price_query` y `other`.
- Comprension de texto code-mixed Tanglish, tamil y terminos en ingles de construccion.
- Conversacion multi-turno en formato de mensajes con roles `system`, `user` y `assistant`.
- Manejo explicito de valores ausentes mediante `null`, con instruccion de no inventar datos.
- Exclusion de items cancelados por el cliente.
- Compatible con text-generation-inference y endpoints compatibles.

## Casos de uso

- Atencion al cliente por chat en tienda de materiales: el modelo transforma el mensaje informal del cliente en un pedido JSON que el ERP puede validar y confirmar. Es adecuado porque su esquema cubre exactamente los campos que necesita un pedido de materiales.
- Toma de pedidos por WhatsApp desde obra: mensajes sin tildes ni formato como "20mm jalli 2 unit, msand 1 load, cement 50 mootai naalaiku venum" se convierten en items estructurados con dia de entrega.
- Deteccion de consultas de precio o quejas: gracias a la intencion `price_query` y `other`, el sistema puede desviar mensajes que no son pedidos a un flujo humano en lugar de crear ordenes falsas.
- Integracion en pipelines de cotizacion: el JSON de salida se puede mapear a catalogos de materiales y unidades para calcular presupuestos, siempre tras la confirmacion del cliente.
- Enrutado de pedidos a reparto: el campo `delivery` permite clasificar pedidos por urgencia o dia solicitado antes de asignar ruta o almacen.
- Analitica de demanda: agregar los `items` extraidos de miles de mensajes permite estimar que materiales y tamanos se piden con mas frecuencia por zona.
- Prototipado de asistentes de venta multilingues: al estar basado en Qwen2.5-1.5B, puede alojarse junto a otros servicios en una sola GPU consumer y servir de base para adaptaciones a otros sectores.

## Benchmarks y rendimiento

Datos de la model card (coincidencia exacta del mensaje completo e F1 de items):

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

Notas de la model card: el conjunto sintetico usa palabras retenidas fuera del entrenamiento; los dos tests escritos son pequenos y fueron escritos por un asistente de IA, no por clientes reales. La version 2 se ajusto para corregir errores del test escrito antiguo, por lo que el test escrito nuevo se considera la referencia mas justa. No hay resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3 GB en fp16/bf16 por los 1,54 B de parametros, mas cache KV segun la longitud de contexto (dato no disponible); en cuantizacion de 8 bits o 4 bits bajaría aproximadamente a 1,6 GB y 1 GB, aunque el repo no distribuye pesos cuantizados.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3050/3060, RTX 4060 y superiores son suficientes. A100 y H100 son validas pero sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers (`pipeline`), text-generation-inference y endpoints compatibles (segun las etiquetas del Hub). Ollama y llama.cpp no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| buildkart-order-parser-tanglish (v2) | 1,54 B | no disponible | 89,7 % exact match sintetico, 91,7 % escrito nuevo | Apache-2.0 | Hub de Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,54 B | no disponible | no evaluado en esta tarea | Apache-2.0 | Hub de Hugging Face |
| Reglas heuristicas (referencia de la model card) | no aplica | no aplica | 24,3 % exact match sintetico, 63,3 % escrito nuevo | no aplica | no aplica |

No se dispone de otros modelos especializados en extraccion de pedidos de construccion en Tanglish en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo puede convertir una pregunta o una queja en un pedido, o leer mal una cantidad, especialmente mitades.
- Las preguntas sobre stock o entrega se etiquetan como `other` sin items, lo que puede requerir un flujo humano adicional.
- Cobertura limitada a 18 materiales (m_sand, p_sand, river_sand, aggregate, cement, tmt_steel, binding_wire, red_brick, fly_ash_brick, aac_block, hollow_block, floor_tile, paint, wall_putty, electrical_wire, pvc_pipe, plywood, nails); cualquier otro material puede etiquetarse mal.
- Errores conocidos: pierde pedidos muy cortos como "cement venum", puede omitir un item en pedidos largos, etiqueta mal el segundo tamano del mismo material, pierde algunas palabras de entrega ("innaikke") o devuelve valores fuera de la lista ("immediate"), y puede leer preguntas de precio, quejas o descuentos como pedidos.
- Las unidades se conservan tal como las dice el cliente; el tamano de una "load" varia segun la zona, por lo que debe confirmarse.
- Cobertura linguistica limitada a tamil e ingles en registro code-mixed; no hay evaluacion en otros idiomas.
- Entrenado exclusivamente con datos sinteticos: el rendimiento en mensajes reales de clientes puede ser inferior al de los tests publicados.
- No debe facturarse ni despacharse un pedido sin confirmacion del cliente.
- Licencia Apache-2.0: permite uso comercial, pero conviene mantener el aviso de licencia y la atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tejes49/buildkart-order-parser-tanglish
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/tejes49/construction-orders-tanglish
- Repositorio de codigo, paper o demo: no disponible en la informacion proporcionada.
