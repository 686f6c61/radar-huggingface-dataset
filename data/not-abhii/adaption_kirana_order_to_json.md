# not-abhii/adaption_kirana_order_to_json

## Resumen

Dhai es un adaptador LoRA sobre el modelo base Qwen3.5-2B, desarrollado por el usuario not-abhii, que convierte pedidos de la tienda de ultramarinos india (kirana) escritos en hinglish o hindi a JSON estructurado con artículos, cantidades y unidades. El modelo resuelve la extracción de información de texto coloquial con mezcla de idiomas y errores ortográficos, un problema habitual en sistemas de pedidos por chat o voz en el mercado indio.

El adaptador se entrenó con 9.000 pedidos sintéticos generados automáticamente, con etiquetas derivadas del generador y no de un modelo. El repositorio ocupa 0,1 GB y emplea la librería PEFT con rango LoRA 16 y alpha 32. El modelo base Qwen3.5-2B aporta la ventana de contexto y la capacidad multilingüe, mientras que el adaptador especializa la salida en un esquema JSON fijo.

Es relevante porque demuestra un flujo de trabajo completo de adaptación de dominio con datos sintéticos, evaluación por coincidencia exacta y comparación estadística (intervalo bootstrap y prueba de McNemar) frente al modelo base y a una versión anterior del propio adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16, alpha 32) sobre Qwen3.5-2B (transformer, familia Qwen3.5) |
| Parametros totales | No disponible (modelo base de 2B; el adaptador LoRA no especifica su recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (hi) e inglés (en); texto de entrada en hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre Qwen3.5-2B, entrenado durante 6 épocas con tasa de aprendizaje 2e-4 y 8.596 filas utilizadas, sin datos de relleno adicionales. El entrenamiento se realizó con AutoScientist en modalidad supervisada. Un detalle técnico crítico es que el adaptador se entrenó sobre la clase `AutoModelForImageTextToText`, cuyos nombres de capa difieren de `AutoModelForCausalLM`; cargarlo con esta última hace que PEFT omita todos los pesos entrenados y devuelva el modelo sin ajustar.

Los datos de entrenamiento son 9.000 pedidos generados sintéticamente, con etiquetas producidas por el generador. 6.000 de ellos incorporan unas 230 tiendas adicionales, nombres de producto inventados, errores ortográficos y más formas de saludo, corrección y cancelación. Ninguno de los diez artículos del conjunto de test `new_items` aparece en entrenamiento, y una prueba automática lo verifica. La versión 2 amplió los datos tras observar que la versión 1 rendía mal con artículos nuevos. Además, se reescribieron 1.000 pedidos con Adaptive Data sin entrenar sobre el resultado, y se detectó que algunas cantidades se habían alterado (por ejemplo, "sava sau gm" de 125 g pasó a 150 g); la puntuación de calidad de Adaption bajó de 7,0 a 5,2. Un análisis de frecuencia mostró que las palabras de cantidad *paune* (5,9 %) y *sadhe* (6,3 %) eran las más raras, por lo que se añadieron pedidos con ellas.

## Capacidades

- Extracción de información: convierte pedidos de kirana en hinglish o hindi a JSON con el esquema `{"items":[{"item","qty","unit"}],"needs_clarification"}`.
- Normalización de cantidades y unidades: interpreta expresiones coloquiales como "dhai kilo" (2,5 kg) o "paune do litre" (1,75 l) y las mapea a unidades del conjunto kg, g, l, ml, pcs, packet, dozen, inr.
- Gestión de correcciones y cancelaciones: aplica cambios en el pedido y excluye lo que no se está pidiendo.
- Detección de ambigüedad: marca `needs_clarification` a true cuando un artículo no tiene cantidad.
- Transcripción a escritura romana: los nombres de artículo se devuelven en alfabeto latino.
- Soporte de conversación de un solo turno con plantilla de chat de Qwen; el prompt debe mantenerse exactamente como se indica.
- Generación de texto general heredada del modelo base Qwen3.5-2B.
- No dispone de tool calling, capacidades de agente multi-paso, visión ni audio verificadas en la información disponible.

## Casos de uso

- Digitalización de pedidos por WhatsApp en comercios kirana: el modelo recibe el mensaje del cliente en hinglish y devuelve el JSON que alimenta el sistema de inventario o facturación, aprovechando su entrenamiento específico en vocabulario coloquial de cantidades.
- Integración en asistentes de voz para pedidos telefónicos: tras la transcripción de voz a texto, el adaptador estructura la petición; el autor advierte de que solo se probó texto, no voz, por lo que requiere validación adicional.
- Automatización de pedidos en plataformas de reparto de barrio: el JSON de salida se puede insertar directamente en una cola de preparación, con el campo `needs_clarification` para derivar a un operador humano los pedidos incompletos.
- Extracción de información en pipelines de datos para estudios de consumo: permite convertir corpus de pedidos en hinglish a tablas estructuradas para análisis de demanda por artículo y unidad.
- Base para adaptaciones de dominio similares: el flujo de datos sintéticos, evaluación por coincidencia exacta y comparación estadística sirve de plantilla para otros dominios de extracción de información en idiomas mixtos.
- Filtrado y limpieza de pedidos con correcciones: el modelo aplica cancelaciones y cambios dentro del mismo mensaje, útil en sistemas de comercio conversacional donde el cliente rectifica antes de confirmar.

## Benchmarks y rendimiento

Resultados publicados en la model card. La métrica es coincidencia exacta: un solo artículo, cantidad o unidad incorrectos invalidan el pedido completo.

| Conjunto | n | rules | base | base_fewshot | v1 | v2 |
|---|---|---|---|---|---|---|
| Todos los tests generados | 600 | 34,2 | 4,3 | 9,2 | 47,2 | 64,0 |
| same_style | 200 | 90,5 | 4,0 | 9,5 | 93,5 | 100,0 |
| new_phrasing | 200 | 7,0 | 4,0 | 9,5 | 35,0 | 53,0 |
| new_items | 200 | 5,0 | 5,0 | 8,5 | 13,0 | 39,0 |
| hand_written | 40 | 57,5 | 17,5 | 25,0 | 65,0 | 87,5 |
| item F1 (generado) | 600 | 48,4 | 12,1 | 27,1 | 57,8 | 77,9 |

Sobre los 600 pedidos generados, v2 obtiene un 64,0 % de pedidos completamente correctos frente al 4,3 % del modelo base sin entrenar. Supera a v1 en 16,8 puntos (intervalo bootstrap del 95 %: +13,3 a +20,3; 116 pedidos corregidos, 15 empeorados; prueba de McNemar exacta p = 1,6e-20). En la comparación propia de AutoScientist sobre pedidos reservados, el modelo entrenado gana el 92 % de las veces.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo de 2B, el requisito depende del modelo base y de la cuantización elegida.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 2B del modelo base, aunque no se especifican modelos concretos.
- Opciones de despliegue: la model card muestra carga con `transformers` y `peft` (`PeftModel.from_pretrained(...).merge_and_unload()`), con `device_map="auto"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (exact match, 600 tests) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dhai v2 (este) | LoRA sobre 2B | No disponible | 64,0 % | Apache 2.0 | Hugging Face (53 descargas) |
| Dhai v1 | LoRA sobre 2B | No disponible | 47,2 % | Apache 2.0 | No disponible como repo separado en la información |
| Qwen3.5-2B base | 2B | No disponible | 4,3 % | No disponible en la ficha | Hugging Face |
| Parser por reglas (rules) | No aplica | No aplica | 34,2 % | No disponible | Código en el repositorio del autor |

No se dispone de otros modelos comparables de extracción de pedidos en hinglish en la información proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento son sintéticos; clientes reales escribirán formulaciones no vistas.
- Errores conocidos en grafías inusuales de números ("dhayi", "doh", "aek") y en artículos nunca vistos, donde solo acierta el 39 %.
- La muestra de 40 pedidos escritos a mano es pequeña y no es completamente independiente: motivó un cambio en el generador (recuentos sin unidad como "5 nimbu").
- Dos de los 600 pedidos de test generados terminan un artículo con "do chahiye", ambiguo entre cantidad y deseo; sus etiquetas lo tratan como sin cantidad.
- Solo se probó texto, no voz; no cubre palabras regionales ni otros idiomas.
- La versión 2 se diseñó con las categorías débiles de la versión 1 en mente, por lo que su mejora en esas categorías puede ser algo optimista.
- La reescritura con Adaptive Data alteró cantidades en algunos pedidos; ambas versiones se entrenaron con el texto original.
- Riesgo de alucinación en artículos o cantidades no presentes en el pedido; el esquema JSON y la evaluación por coincidencia exacta mitigan pero no eliminan este riesgo.
- Caveat técnico de producción: cargar el adaptador con `AutoModelForCausalLM` en lugar de `AutoModelForImageTextToText` omite silenciosamente todos los pesos entrenados.
- El prompt debe mantenerse exactamente como se documenta; cambios en el esquema o en las instrucciones pueden degradar la salida.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan sesgos específicos más allá de los derivados de los datos sintéticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/not-abhii/adaption_kirana_order_to_json
- Dataset: https://huggingface.co/datasets/not-abhii/dhai-hinglish-kirana-orders
- Código y tests: https://github.com/abhishek-k11/dhai
- Demo en Kaggle: https://www.kaggle.com/code/abhish1412/dhai-quickstart
- Benchmark en Kaggle: https://www.kaggle.com/code/abhish1412/dhai-benchmark-compare
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
