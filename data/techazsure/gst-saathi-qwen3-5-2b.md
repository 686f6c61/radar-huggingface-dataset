# TechAZsure/gst-saathi-qwen3.5-2b

## Resumen

GST Saathi v7 es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por TechAZsure, especializado en responder consultas sobre las tasas del GST (Goods and Services Tax) de India vigentes a 17 de diciembre de 2026. El modelo resuelve un problema concreto: los modelos generales responden de memoria y fallan aproximadamente la mitad de las tasas vigentes tras las sucesivas reformas del GST indio (septiembre de 2025, febrero, mayo y noviembre de 2026), incluso con 31B o 397B parámetros.

El adaptador enseña al modelo de 2B parámetros un paso intermedio: reformular la consulta del usuario (en cualquier script indio) como una búsqueda corta en inglés, recuperar las entradas oficiales y responder en el idioma de la pregunta con el desglose CGST/SGST/IGST, código HSN y notificación de origen. El repositorio ocupa 0,5 GB y el modelo está pensado para ejecutarse en GPU de portátil de 4 GB dentro de una aplicación de espacio de trabajo fiscal para pequeños comerciantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3.5-2B) |
| Parametros totales | No disponible (modelo base de 2B; tamano del adaptador no especificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (usado en benchmarks); otras cuantizaciones no disponibles |
| Idiomas soportados | en, hi, bn, mr, te, ta, gu, kn, ml, pa, or, as, ur (13 idiomas en la model card; la metadata de Hugging Face lista 7: en, hi, ta, bn, mr, te, gu) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (librería PEFT) aplicado sobre Qwen/Qwen3.5-2B. No se detalla la arquitectura interna del modelo base ni el número de tokens de entrenamiento. El adaptador se entrenó con Adaptive Data y AutoScientist de Adaption Labs sobre el dataset TechAZsure/gst-rates-india-2026, que contiene las entradas oficiales de tasas del GST indio.

La innovación técnica destacada es el flujo de dos pasos: el modelo primero genera una consulta de búsqueda corta en inglés a partir de la pregunta en cualquier script indio, y después responde a partir de las entradas recuperadas (las 5 entradas que ve el modelo). La model card indica que la búsqueda por palabras clave acierta la entrada correcta solo el 28,7% de las veces cuando la pregunta está en un script indio, por lo que este paso intermedio es crítico. La versión v7 añade entrenamiento con nombres de artículos escritos como los imprimen los proveedores y una página de "Check a bill" para auditar facturas desde una foto.

## Capacidades

- Generación de texto conversacional sobre tasas del GST indio con desglose CGST/SGST/IGST, código HSN y notificación de origen.
- Respuesta en el idioma y script de la pregunta (13 idiomas: inglés, hinglish y 12 idiomas indios).
- Reformulación de consultas multilingües a consultas de búsqueda en inglés para recuperación de entradas oficiales.
- Lectura de facturas de proveedor desde foto y verificación línea por línea contra la tasa vigente en la fecha de la factura.
- Redacción de solicitudes de nota de crédito cuando se detecta una tasa incorrecta.
- Importación de artículos desde Tally o Excel y marcado de tasas obsoletas.
- Generación de GSTR-1 (B2B, B2CL, B2CS, resumen HSN, tabla de documentos) en JSON y CSV para el portal GST.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible explícitamente; el flujo de dos pasos (consulta de búsqueda + respuesta) está integrado en la aplicación.

## Casos de uso

- Atención al cliente para comerciantes: responder "¿qué GST tiene X?" en el idioma del usuario (incluidos scripts indios) con la tasa vigente, el código HSN y la notificación, evitando respuestas de memoria desactualizadas.
- Auditoría de facturas de proveedor: subir una foto de la factura, extraer cada línea y compararla contra la tasa vigente en la fecha de la factura, generando una solicitud de nota de crédito si hay sobrecargo o infracargo.
- Importación de catálogos desde Tally o Excel: emparejar cada producto con su entrada oficial y marcar los que llevan una tasa que ya no está en vigor.
- Emisión de facturas con la tasa correcta según la fecha: el modelo ayuda a aplicar la tasa vigente en la fecha de emisión y auditar cambios posteriores.
- Generación de GSTR-1 mensual: construir el JSON y CSV del portal GST a partir de las facturas, con avisos para facturas que requieren nota de crédito o débito.
- Formación y soporte a contables: consultas en 12 idiomas indios con la tasa verificada contra la entrada oficial, mostrando la tasa en el idioma del usuario.
- Integración en flujos de feedback: los informes de usuarios ("Wrong?") se convierten en filas de entrenamiento en el formato del modelo para reenviar a Adaptive Data y AutoScientist.

## Benchmarks y rendimiento

La model card presenta resultados sobre 2.529 preguntas held-out en 12 idiomas indios (300 preguntas evaluadas, 25 por idioma, 8 bits, greedy). La tabla compara el modelo con Gemma 4 31B y Qwen 3.5 397B (ambos alojados por Adaption, en modo closed-book). La información proporcionada está truncada: solo se muestran las filas de Gemma 4 31B (42,7% de tasa correcta, 61,0% de encabezado HSN correcto) y el inicio de la fila de Qwen 3.5 397B. No se incluyen los resultados completos de GST Saathi v7 en la información disponible.

Dato adicional de la model card: en nombres de artículos escritos como los imprimen los proveedores, v7 encuentra la tasa vigente en el 94,0% de las líneas (v5: 87,6%).

## Requisitos de hardware

- VRAM estimada: el modelo está pensado para ejecutarse en una GPU de portátil de 4 GB (modelo base de 2B + adaptador LoRA, cuantizado a 8 bits en los benchmarks).
- GPU recomendadas: no se especifican modelos concretos; la model card menciona "4 GB laptop GPU" y ejecución en GPUs gratuitas de Kaggle.
- Cabe en GPU de consumo: sí, según la model card, en GPU de portátil de 4 GB.
- Opciones de despliegue: la aplicación se distribuye como un contenedor Docker único; no se detallan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa GST correcta | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GST Saathi v7 (Qwen3.5-2B + LoRA) | 2B (base) | No disponible | No disponible en la información truncada | apache-2.0 | Hugging Face (adaptador PEFT) |
| Gemma 4 31B (hosted, closed-book) | 31B | No disponible | 42,7% | No disponible | Hosted por Adaption |
| Qwen 3.5 397B (hosted, closed-book) | 397B | No disponible | No disponible (fila truncada) | No disponible | Hosted por Adaption |

La comparativa se limita a los datos de la model card; los dos modelos grandes responden closed-book sin acceso a las entradas oficiales, por lo que la comparación mide la ventaja de la recuperación frente a la memoria del modelo.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en GST indio; fuera de ese dominio su comportamiento no está caracterizado.
- Las tasas cambian con frecuencia (reformas en septiembre de 2025, febrero, mayo y noviembre de 2026); el modelo refleja las tasas vigentes a 17 de diciembre de 2026 y quedará desactualizado con futuras notificaciones.
- La model card advierte que los modelos generales fallan aproximadamente la mitad de las tasas vigentes; el propio modelo depende de la recuperación de entradas oficiales y de la aplicación que lo rodea.
- Riesgo de alucinación en tasas no cubiertas por las entradas recuperadas; la aplicación mitiga mostrando la tasa verificada desde la entrada oficial, no desde el modelo.
- La metadata de Hugging Face lista 7 idiomas, mientras que la model card declara 13; conviene verificar el soporte real de los scripts adicionales.
- Licencia apache-2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe respetarse.
- El adaptador es un PEFT/LoRA: requiere cargar el modelo base Qwen/Qwen3.5-2B además del adaptador.
- No se dispone de datos de sesgos, latencia ni throughput en la información proporcionada.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/TechAZsure/gst-saathi-qwen3.5-2b
- Dataset: https://huggingface.co/datasets/TechAZsure/gst-rates-india-2026
- Results explorer (Space): https://huggingface.co/spaces/TechAZsure/gst-saathi
- Notebook para probar el modelo en Kaggle: https://www.kaggle.com/code/techazsure/gst-saathi-try-it-ask-and-check-a-bill
- Notebook para reproducir el benchmark: https://www.kaggle.com/code/techazsure/gst-saathi-reproduce-the-benchmark
- Aplicación y código: https://github.com/Shaik-Althaf-Techazsure/gst-saathi
- Adaption Labs: https://adaptionlabs.ai
