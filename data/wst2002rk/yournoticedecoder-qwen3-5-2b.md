# wst2002rk/yournoticedecoder-qwen3.5-2b

## Resumen

YourNoticeDecoder es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario wst2002rk, especializado en la interpretación de notificaciones administrativas y financieras indias (facturas de electricidad, SMS bancarios, intimaciones fiscales, citaciones judiciales, recordatorios de tasas). El adaptador transforma la salida del modelo base en un formato fijo de siete líneas: resumen de la notificación, importe implicado, fecha límite, acciones a tomar, consecuencias de ignorarla, urgencia y posible indicio de estafa. Está entrenado sobre el dataset wst2002rk/yournoticedecoder-notices y soporta inglés, hindi y hinglish.

Su relevancia radica en que aborda un problema concreto de extracción de entidades en documentos reales ruidosos: distinguir el importe real y la fecha límite entre múltiples números distractores (fecha de la carta, número de referencia, pago del mes anterior, teléfono de atención). El adaptador logra que un modelo de 2B parámetros supere en precisión a Qwen3.5-9B sin entrenar en la tarea, con una tasa de falsas alarmas de estafa muy inferior. El repositorio ocupa 0,2 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-2B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.5-2B tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en), hindi (hi), hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango entrenado mediante PEFT sobre el transformer Qwen/Qwen3.5-2B. No se especifica en la información disponible el rango del adaptador, la configuración de entrenamiento (tasa de aprendizaje, épocas, número de tokens) ni si se aplicó RLHF o DPO. El adaptador se entrenó sobre el dataset wst2002rk/yournoticedecoder-notices, compuesto por notificaciones con campos personales anonimizados mediante marcadores como `[account]`, `[name]` y `[link]`.

La innovación técnica principal es el formato de salida fijo de siete líneas y el entrenamiento explícito para responder "Not mentioned" cuando un importe o una fecha no aparecen en el documento, en lugar de inventarlos. El adaptador se evalúa sin instrucción de formato adicional (solo se le pasa la notificación), mientras que los modelos base comparados reciben la instrucción completa de formato. El conjunto de evaluación incluye conjuntos "clean", "hard" (con fechas de emisión, pagos anteriores y números de referencia y atención como distractores), "held-out Adaption" y "stress" (20 casos atípicos escritos a mano).

## Capacidades

- Extracción estructurada de información de notificaciones: importe, fecha límite, resumen, acciones recomendadas y consecuencias de ignorar.
- Detección de posibles estafas en notificaciones financieras y administrativas.
- Generación de respuestas en el idioma de la notificación (inglés, hindi o hinglish).
- Manejo explícito de campos ausentes: devuelve "Not mentioned" en lugar de inventar importes o fechas.
- Procesamiento de documentos con números distractores (fechas de emisión, números de referencia, teléfonos, pagos previos).
- No se menciona soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.
- No se menciona modo de razonamiento ni etiquetas think.

## Casos de uso

- Atención al cliente bancaria: el adaptador puede procesar SMS y notificaciones de impago o cargos para extraer el importe exacto y la fecha límite, y generar una respuesta estructurada de siete líneas que el agente o el usuario final puede leer directamente.
- Detección de fraude en notificaciones: al clasificar si una notificación parece estafa (con una tasa de falsas alarmas del 1% en el conjunto hard), puede integrarse en un filtro previo que marque mensajes sospechosos antes de que el usuario actúe.
- Procesamiento de facturas de electricidad y tasas: extrae el importe a pagar y la fecha límite de facturas con múltiples números (lectura del contador, referencia, pago anterior), útil en asistentes de finanzas personales.
- Gestión de intimaciones fiscales y citaciones judiciales: resume el documento en siete líneas con las acciones a tomar y las consecuencias de ignorarlo, facilitando la comprensión de documentos legales o administrativos en hindi, inglés o hinglish.
- Automatización de recordatorios de pago: el modelo puede alimentar un sistema que genere recordatorios personalizados a partir de la fecha límite y el importe extraídos, con la urgencia clasificada por el propio adaptador.
- Soporte multilingüe para usuarios indios: al responder en el idioma de la notificación (100% en inglés, hindi y hinglish según la evaluación), permite atender a usuarios que reciben documentos en distintos idiomas sin cambiar de modelo.
- Anonimización y privacidad: el entrenamiento con marcadores `[account]`, `[name]` y `[link]` permite procesar notificaciones con datos personales enmascarados, adecuado para pipelines que no deben exponer información sensible.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el adaptador con Qwen3.5-2B y Qwen3.5-9B sin entrenar (estos últimos con instrucción de formato completa).

**Conjunto clean (240 notificaciones)**

| Modelo | Importe correcto | Fecha correcta | Ambos correctos | Inventa importe | Inventa fecha | Estafas detectadas | Falsas alarmas | Falsas alarmas sin culpar a marcadores |
|---|---|---|---|---|---|---|---|---|
| Qwen3.5-2B sin entrenar | 85,8% | 90,4% | 81,2% | 32,8% | 1,8% | 75,0% | 14,1% | 3,1% |
| Qwen3.5-9B sin entrenar | 100,0% | 100,0% | 100,0% | 0,0% | 0,0% | 100,0% | 25,0% | 17,7% |
| YourNoticeDecoder | 97,9% | 100,0% | 97,9% | 0,0% | 0,0% | 100,0% | 3,6% | 3,6% |

**Conjunto hard (240 notificaciones con distractores)**

| Modelo | Importe correcto | Fecha correcta | Ambos correctos | Inventa importe | Inventa fecha | Estafas detectadas | Falsas alarmas | Falsas alarmas sin culpar a marcadores |
|---|---|---|---|---|---|---|---|---|
| Qwen3.5-2B sin entrenar | 84,6% | 72,5% | 61,7% | 45,6% | 41,6% | 89,6% | 17,7% | 8,9% |
| Qwen3.5-9B sin entrenar | 89,6% | 93,8% | 83,3% | 32,4% | 14,9% | 100,0% | 21,9% | 14,6% |
| YourNoticeDecoder | 90,4% | 97,1% | 87,9% | 23,5% | 6,9% | 97,9% | 1,0% | 1,0% |

**Held-out Adaption (misma fuente que entrenamiento, nunca vistas)**

| Modelo | Importe correcto | Fecha correcta | Ambos correctos | Inventa importe | Inventa fecha | Estafas detectadas | Falsas alarmas | Falsas alarmas sin culpar a marcadores |
|---|---|---|---|---|---|---|---|---|
| Qwen3.5-2B sin entrenar | 86,0% | 91,3% | 77,3% | 8,0% | 3,7% | 80,3% | 27,0% | 15,7% |
| Qwen3.5-9B sin entrenar | 94,0% | 96,0% | 90,0% | 2,0% | 3,7% | 98,4% | 39,3% | 19,1% |
| YourNoticeDecoder | 96,0% | 98,0% | 94,0% | 2,0% | 1,2% | 91,8% | 14,6% | 14,6% |

**Stress (20 casos atípicos escritos a mano)**

| Modelo | Importe correcto | Fecha correcta | Ambos correctos | Inventa importe | Inventa fecha | Estafas detectadas | Falsas alarmas | Falsas alarmas sin culpar a marcadores |
|---|---|---|---|---|---|---|---|---|
| Qwen3.5-2B sin entrenar | 75,0% | 95,0% | 70,0% | 33,3% | 0,0% | 75,0% | 18,8% | 6,2% |
| Qwen3.5-9B sin entrenar | 85,0% | 100,0% | 85,0% | 33,3% | 0,0% | 100,0% | 31,2% | 31,2% |
| YourNoticeDecoder | 80,0% | 85,0% | 75,0% | 33,3% | 25,0% | 100,0% | 6,2% | 6,2% |

**Idioma de respuesta (clean + hard, 160 notificaciones por idioma)**

| Modelo | Inglés | Hindi | Hinglish |
|---|---|---|---|
| Qwen3.5-2B sin entrenar | 100% | 0% | 0% |
| Qwen3.5-9B sin entrenar | 100% | 0% | 0% |
| YourNoticeDecoder | 100% | 100% | 100% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser un adaptador LoRA sobre un modelo de 2B, la inferencia requiere cargar el modelo base (aproximadamente 4-5 GB en FP16, 2-3 GB en cuantización de 4 bits) más el adaptador (0,2 GB).
- GPU recomendadas: no especificadas en la información disponible. Por tamaño del modelo base, cabría en GPUs consumer como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 6-8 GB de VRAM para el modelo base en cuantización o FP16.
- Opciones de despliegue: PEFT con la librería transformers (indicada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (hard, ambos correctos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YourNoticeDecoder (Qwen3.5-2B + LoRA) | 2B base + adaptador | No disponible | 87,9% | Apache 2.0 | Hugging Face (35 descargas) |
| Qwen3.5-2B sin entrenar | 2B | No disponible | 61,7% | Apache 2.0 (base) | Hugging Face |
| Qwen3.5-9B sin entrenar | 9B | No disponible | 83,3% | Apache 2.0 (base) | Hugging Face |

La comparativa se limita a los modelos evaluados en la model card. No se dispone de datos de otros modelos de la misma categoría (extracción de información de notificaciones) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, aunque el entrenamiento se centra en notificaciones del contexto indio (electricidad, banca, impuestos, juzgados), lo que puede limitar su generalización a otros países o tipos de documento.
- Riesgo de alucinación: el adaptador inventa un importe en el 23,5% de las notificaciones del conjunto hard que no lo contienen, y una fecha en el 6,9%; en el conjunto stress, inventa importe en el 33,3% y fecha en el 25,0%. No es fiable al 100% en campos ausentes.
- Limitaciones de contexto o idioma: solo se declaran inglés, hindi y hinglish; no se especifica la longitud de contexto del modelo base. El rendimiento en idiomas distintos del inglés es bueno en la evaluación, pero limitado a los tres idiomas citados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- Caveats para producción: el adaptador se entrenó con marcadores de anonimización (`[account]`, `[name]`, `[link]`); las notificaciones reales sin anonimizar pueden comportarse de forma distinta. La tasa de falsas alarmas de estafa en el conjunto held-out Adaption es del 14,6%, superior a la del conjunto hard (1,0%), lo que indica variabilidad según la distribución de entrada. El modelo tiene solo 35 descargas y 0 likes, sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wst2002rk/yournoticedecoder-qwen3.5-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/wst2002rk/yournoticedecoder-notices
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
