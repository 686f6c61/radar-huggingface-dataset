# rasheq/expense-snap

## Resumen

Expense Snap es un modelo de visión-lenguaje de 0,8 mil millones de parámetros especializado en la extracción estructurada de datos de recibos y facturas. Lo desarrolla el usuario independiente rasheq (Mohamedrasheq) como un fine-tune completo de Qwen3.5-0.8B, y su única tarea es leer una fotografía de un recibo y devolver un JSON con cuatro campos: tipo de gasto, nombre del vendedor, fecha e importe total. La versión actual es la v2, publicada bajo licencia Apache 2.0.

El modelo resuelve un problema muy concreto de automatización de gastos: convertir imágenes de tickets en datos contables sin intervención manual. Frente a alternativas genéricas de mayor tamaño, el autor reporta que este fine-tune de 0,8B supera a Qwen3.5-4B sin entrenar en la métrica de recibos con los cuatro campos correctos (77,4% frente a 46,9%), lo que lo hace relevante para despliegues locales de bajo coste.

Técnicamente es un transformer multimodal con capacidad image-text-to-text, 852.985.920 parámetros reales según los pesos en safetensors y un repositorio de 1,7 GB. Está entrenado exclusivamente con recibos en inglés y su salida es determinista con decodificación greedy, lo que encaja con un pipeline de extracción de datos más que con un asistente conversacional general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Qwen3.5-0.8B) |
| Parámetros totales | 852.985.920 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16/safetensors; admite cuantización posterior con herramientas estándar) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de los pesos base de Qwen/Qwen3.5-0.8B y se somete a un fine-tune completo (no LoRA ni adaptadores) sobre la tarea de lectura de recibos. La entrada combina imagen y texto mediante el procesador multimodal de la familia Qwen3.5, con un presupuesto de píxeles de 1280 × 1280 manteniendo la relación de aspecto y sin reescalar hacia arriba. La pérdida se calcula únicamente sobre los tokens de la respuesta, de modo que el modelo aprende a generar el JSON de salida y no a reconstruir la entrada.

El entrenamiento usa ReceiptBench (licencia MIT) con un split fijo propio: 6.807 recibos de entrenamiento, 469 de validación y 1.941 de test, todos en inglés. Se realizaron dos épocas con learning rate de 1e-5 en la parte de lenguaje y 2e-6 en la parte de visión, scheduler coseno con 3% de warm-up, batch efectivo de 16, precisión mixta bf16 con pesos maestros en fp32, AdamW de 8 bits y gradient checkpointing. Las etiquetas se limpiaron con correcciones por reglas y una segunda lectura de cada imagen de entrenamiento, y el conjunto de test se verificó manualmente sobre la imagen. No se documenta RLHF ni DPO; el ajuste es supervisado sobre la tarea de extracción.

## Capacidades

- Extracción de cuatro campos estructurados de un recibo en formato JSON: `type`, `seller_name`, `date` y `total`.
- Clasificación del tipo de gasto en un conjunto cerrado de ocho valores: plane, hotel, taxi, train, bus, ship, metro y other.
- Normalización de fechas a `YYYY-MM-DD`, o `MM-DD` cuando el recibo no imprime el año.
- Extracción del importe final como número sin símbolo de divisa.
- Gestión de campos ausentes: devuelve cadena vacía en lugar de inventar un valor.
- Comprensión de documentos con maquetación variable (tickets de taxi, billetes de avión, facturas de hotel, recibos de comercio).
- Entrada multimodal imagen-texto a través del pipeline image-text-to-text de transformers.
- Modo conversacional con plantilla de chat, con el modo thinking desactivado en el uso recomendado.
- No dispone de tool calling, function calling, capacidades de agente ni soporte de audio según la información disponible.

## Casos de uso

- Automatización de notas de gastos: el modelo recibe la foto del ticket desde una aplicación móvil y devuelve el JSON que alimenta directamente el sistema de contabilidad, eliminando la introducción manual de los cuatro campos por empleado.
- Procesamiento por lotes de recibos de viaje: en un pipeline nocturno se pueden pasar miles de imágenes de taxis, vuelos y hoteles, con una tasa de acierto global del 77,4% en los cuatro campos que permite derivar solo los casos dudosos a revisión humana.
- Clasificación contable automática: el campo `type` con F1 de 0,987 permite asignar la categoría de gasto (transporte, alojamiento, otros) sin reglas heurísticas adicionales sobre el texto del recibo.
- Despliegue local con privacidad: al ser un modelo de 0,8B que cabe en una GPU de consumo, se puede ejecutar en la infraestructura de la propia empresa y evitar enviar recibos con datos personales a servicios compartidos.
- Preprocesado para sistemas de conciliación: el JSON extraído se puede cruzar con extractos bancarios o con reservas de agencia para detectar discrepancias de importe o fecha en el cierre de mes.
- Extracción en el borde para aplicaciones móviles: con cuantización adecuada, el tamaño del modelo permite integraciones en dispositivos o servidores modestos donde un modelo de 4B o superior no sería viable económicamente.
- Validación de proveedores y comercios: el campo `seller_name` con F1 de 0,916 sirve para normalizar el nombre comercial de la marca y construir un catálogo de proveedores a partir de los recibos procesados.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre su split de test de ReceiptBench (1.941 recibos en inglés, etiquetas limpias y mismo scorer para todos los modelos). No están verificados de forma independiente.

| Modelo | Micro F1 (4 campos) | Los 4 campos correctos |
|---|---|---|
| Expense Snap v2 (0,8B) | 0,937 | 77,4% |
| Qwen3.5-4B sin entrenar | 0,833 | 46,9% |
| Qwen3.5-0.8B sin entrenar (base) | 0,668 | 13,4% |

Desglose por campo (F1):

| Campo | v2 | Qwen3.5-4B | Qwen3.5-0.8B |
|---|---|---|---|
| type | 0,987 | 0,810 | 0,765 |
| seller_name | 0,916 | 0,876 | 0,827 |
| date | 0,914 | 0,776 | 0,300 |
| total | 0,930 | 0,877 | 0,795 |

Los cuatro campos correctos por tipo de recibo:

| Tipo | Recibos | v2 | Qwen3.5-4B | Qwen3.5-0.8B |
|---|---|---|---|---|
| taxi | 209 | 87,1% | 73,2% | 25,4% |
| plane | 385 | 85,5% | 51,4% | 9,9% |
| other (comercios, restaurantes, carburante) | 943 | 78,9% | 42,0% | 15,7% |
| bus | 46 | 69,6% | 56,5% | 13,0% |
| ship | 27 | 66,7% | 66,7% | 3,7% |
| hotel | 228 | 63,2% | 37,3% | 3,1% |
| metro | 26 | 53,8% | 38,5% | 7,7% |
| train | 77 | 51,9% | 31,2% | 7,8% |

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 852.985.920 parámetros ocupan aproximadamente 1,7 GB de pesos, más el overhead del procesador de visión y de activaciones; con cuantización a 8 bits o 4 bits el consumo baja de forma notable, aunque no se publican cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM en bf16; A100, H100 o L40S para despliegues por lotes de alta concurrencia.
- GPU de consumo: cabe en RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4070, RTX 4080 y RTX 4090, así como en GPUs de 8 GB con cuantización.
- Opciones de despliegue: transformers con AutoModelForImageTextToText es la vía documentada; también es compatible con vLLM, TGI y llama.cpp/Ollama si se generan los pesos en GGUF, aunque el autor no publica recetas para estas herramientas.
- Latencia y throughput: no disponibles. El uso recomendado es decodificación greedy con `max_new_tokens=256`, lo que limita la longitud de salida y favorece la latencia baja.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en extracción de recibos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Expense Snap v2 | 0,8B | no disponible | 77,4% los 4 campos correctos; micro F1 0,937 | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | 13,4% los 4 campos correctos; micro F1 0,668 | no disponible en la información | Hugging Face |
| Qwen3.5-4B | 4B | no disponible | 46,9% los 4 campos correctos; micro F1 0,833 | no disponible en la información | Hugging Face |

La comparación se limita a los modelos evaluados por el autor. No se dispone de datos de otros extractores de recibos especializados para construir una comparativa más amplia.

## Limitaciones y advertencias

- Solo procesa recibos en inglés; no hay soporte documentado para otros idiomas.
- Puede confundir el orden día/mes en fechas ambiguas como `06/12/14`, sobre todo cuando el país no está claro.
- Cuando el recibo imprime varios nombres (marca, razón social, portal de reservas, aerolínea), puede seleccionar uno distinto del esperado.
- Los dígitos borrosos o descoloridos pueden leerse mal.
- No existe un indicador de incertidumbre: todas las respuestas parecen igual de seguras, por lo que los valores importantes deben verificarse.
- El autor advierte de no enviar recibos con datos personales a servicios compartidos; el modelo está pensado para ejecución local.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- El split y las cuatro métricas no son directamente comparables con los números publicados de ReceiptBench de 19 campos.
- El rendimiento baja en billetes de tren (51,9%) y metro (53,8%) y en facturas de hotel largas (63,2%).
- No se documentan sesgos específicos más allá de la limitación al inglés y a la tipología de recibos de ReceiptBench.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rasheq/expense-snap
- Repositorio con código, scorer y notebooks de entrenamiento: https://github.com/Mohamedrasheq/expense-snap
- Dataset ReceiptBench: https://huggingface.co/datasets/T0rl/ReceiptBench
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
