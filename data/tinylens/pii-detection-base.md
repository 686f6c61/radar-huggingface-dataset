# tinylens/pii-detection-base

## Resumen

PII Detection (base) es un modelo de reconocimiento de entidades nombradas (NER) especializado en la detección de información personal identificable (PII) en textos en inglés. Lo desarrolla tinylens y se distribuye bajo licencia Apache-2.0. Su función es identificar y etiquetar fragmentos de texto que contienen datos sensibles —nombres, correos electrónicos, teléfonos, direcciones, números de tarjeta, SSN o fechas de nacimiento— y devolver cada fragmento con uno de 55 tipos de entidad, lo que permite enmascarar o redactar el texto antes de registrarlo, indexarlo o enviarlo a un LLM.

El modelo parte de DistilBERT-base-cased y cuenta con 65,3 millones de parámetros, lo que lo sitúa en la franja de modelos ligeros aptos para CPU. Se ha entrenado sobre el conjunto de datos nvidia/Nemotron-PII y emplea la misma taxonomía de entidades que los modelos OpenMed PII, de modo que el código que consume sus grupos de entidades sigue funcionando tras cambiar el nombre del modelo. Reporta un F1 estricto de span de 93,45 sobre 5.000 documentos de test retenidos de Nemotron-PII.

Su relevancia actual reside en la combinación de precisión alta, tamaño reducido y disponibilidad de pesos en ONNX (fp32 e int8) para ejecución en onnxruntime y en el navegador mediante Transformers.js. Existe además una variante small de 14M parámetros que, según el autor, iguala en precisión a esta versión base y es unas 3,2 veces más rápida en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT-base-cased, 6 capas) |
| Parametros totales | 65.276.271 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | fp32 y dynamic int8 (ONNX); pesos PyTorch en safetensors |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx fp32 de 261 MB, model_quantized.onnx int8 de 66 MB) |
| Etiquetas de salida | 111 columnas: O más B- e I- para cada uno de los 55 tipos |
| Tamano del repositorio | 0,6 GB |
| Modelo base | distilbert/distilbert-base-cased |
| Dataset de entrenamiento | nvidia/Nemotron-PII |
| Metrica declarada | F1 (span estricto) |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer basado en DistilBERT-base-cased, una destilación de BERT con 6 capas y 65M de parámetros, adaptado a la tarea de token classification. La cabeza de clasificación emite 111 etiquetas en formato BIO (O más B- e I- por cada uno de los 55 tipos de entidad), y los spans se reconstruyen uniendo las etiquetas B-x con las I-x consecutivas. El grafo ONNX acepta `input_ids` y `attention_mask` y devuelve `logits` con esas 111 columnas.

El entrenamiento se realizó sobre el conjunto nvidia/Nemotron-PII. La model card no detalla el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos figuran como no disponibles. La innovación técnica destacable no está en la arquitectura sino en el empaquetado: se ofrecen pesos ONNX en fp32 e int8 (este último pierde 0,12 puntos de F1) y compatibilidad con Transformers.js para inferencia en el navegador sin enviar el texto a un servidor.

## Capacidades

- Detección de PII en inglés con 55 tipos de entidad, entre ellos `first_name`, `last_name`, `email`, `phone_number`, `ssn`, `credit_debit_card` y fechas de nacimiento.
- Token classification con salida de spans y offsets de carácter, apta para enmascarado y redacción directa sobre el texto original.
- Compatibilidad con la taxonomía de entidades de nvidia/Nemotron-PII y de los modelos OpenMed PII, lo que facilita la migración de código existente.
- Ejecución en CPU con latencia baja y en navegador mediante Transformers.js con cuantización q8.
- Exportación a ONNX para onnxruntime, con versiones fp32 e int8.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión ni audio: es un modelo exclusivamente de etiquetado de tokens.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Enmascarado previo al registro (logging): el modelo detecta nombres, correos y teléfonos en los mensajes antes de escribirlos en logs, sustituyéndolos por marcadores como `[EMAIL]` o `[PHONE_NUMBER]` y evitando fugas de datos personales en sistemas de observabilidad.
- Saneamiento previo al envío a un LLM: se ejecuta el modelo sobre el prompt del usuario para redactar la PII antes de reenviarlo a un proveedor externo, cumpliendo con requisitos de minimización de datos.
- Anonimización de datasets: procesar corpus en inglés por lotes para eliminar datos personales antes de usarlos en entrenamiento o análisis, aprovechando el throughput en CPU y la versión int8.
- Cumplimiento de RGPD en pipelines de datos: integración como etapa de preprocesado que marca y redacta PII en flujos ETL, con trazabilidad de los tipos de entidad detectados.
- Redacción de documentos en el navegador: mediante Transformers.js, el texto nunca sale del dispositivo del usuario, lo que resulta adecuado para herramientas de edición o formularios con requisitos estrictos de privacidad.
- Preprocesado para indexación y búsqueda: eliminar PII de documentos antes de indexarlos en motores de búsqueda o bases vectoriales, reduciendo el riesgo de exposición en resultados.
- Moderación y auditoría de contenido: detectar la presencia de datos personales en textos generados o subidos por usuarios y activar flujos de revisión.

## Benchmarks y rendimiento

Resultados de F1 estricto de span (escala 0-100) sobre 5.000 documentos del split de test de Nemotron-PII, con el mismo código de evaluación para todos los modelos. La columna principal puntúa solo los 54 tipos compartidos con los modelos OpenMed.

| Modelo | Parametros | Licencia | Tipos | F1 (54 tipos) | Precision | Recall | F1 (55 tipos) | ms CPU / 100 docs |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| tinylens/pii-detection-small | 14M | Apache-2.0 | 55 | 93,70 | 94,90 | 92,54 | 93,70 | 1762 |
| tinylens/pii-detection-base | 65M | Apache-2.0 | 55 | 93,45 | 95,07 | no disponible | 93,44 | no disponible |
| OpenMed/OpenMed-PII-SuperClinical-Small-44M-v1 | 141M | no disponible | 54 | 89,25 | no disponible | no disponible | no disponible | no disponible |
| OpenMed/OpenMed-PII-SuperClinical-Large-434M-v1 | 434M | no disponible | 54 | 89,99 | no disponible | no disponible | no disponible | no disponible |

El modelo base lee documentos aproximadamente 2,3 veces más rápido que OpenMed-PII-SuperClinical-Small-44M-v1 en CPU, según la model card. La versión int8 en ONNX pierde 0,12 puntos de F1 respecto a los pesos PyTorch.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para los pesos (65M parámetros); la versión int8 ocupa unos 66 MB en disco.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y funciona sin GPU en CPU convencional.
- GPU recomendadas: no requiere GPU; para lotes grandes puede usarse cualquier GPU con al menos 1-2 GB de memoria libre.
- Opciones de despliegue: transformers (pipeline de token-classification), onnxruntime, Transformers.js en navegador, y servidores de inferencia compatibles con modelos transformers.
- Latencia: la model card reporta el rendimiento en CPU de la variante small (1.762 ms para 100 documentos con PyTorch, 8 hilos, batch 16); para la variante base no se proporciona el dato exacto, solo la comparación relativa de 2,3 veces más rápida que el modelo OpenMed de 141M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (54 tipos) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| tinylens/pii-detection-base | 65M | 512 | 93,45 | Apache-2.0 | Hugging Face, ONNX, Transformers.js |
| tinylens/pii-detection-small | 14M | 512 | 93,70 | Apache-2.0 | Hugging Face, ONNX, Transformers.js |
| OpenMed/OpenMed-PII-SuperClinical-Small-44M-v1 | 141M | 512 | 89,25 | no disponible | Hugging Face |
| OpenMed/OpenMed-PII-SuperClinical-Large-434M-v1 | 434M | 512 | 89,99 | no disponible | Hugging Face |

La variante base ofrece mayor precisión (95,07) que la small (94,90), pero menor F1 global y mayor coste computacional. Frente a los modelos OpenMed, obtiene entre 3,4 y 4,2 puntos más de F1 con un tamaño entre 2 y 6 veces menor.

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en otros idiomas no está garantizado.
- Ventana de contexto de 512 tokens: los documentos más largos deben dividirse en fragmentos y reajustar los offsets, lo que puede fragmentar entidades en los límites de chunk.
- Riesgo de alucinación bajo en esta tarea, pero pueden producirse falsos positivos y negativos en spans ambiguos o en formatos poco habituales de teléfonos, direcciones o números de cuenta.
- Los sesgos del modelo base DistilBERT-base-cased (derivados de sus datos de preentrenamiento) pueden trasladarse a la detección, por ejemplo en nombres de determinadas culturas.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad para cumplimiento normativo; la detección de PII debe complementarse con otras medidas.
- La cuantización int8 reduce ligeramente la precisión (0,12 puntos de F1).
- El modelo no sustituye a un sistema completo de cumplimiento: conviene validar su recall en el dominio concreto de producción.
- No dispone de datos publicados sobre sesgos específicos ni sobre evaluación en dominios distintos de Nemotron-PII.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/pii-detection-base
- Variante small: https://huggingface.co/tinylens/pii-detection-small
- Demo en el navegador: https://huggingface.co/spaces/tinylens/pii-detection
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Modelo base: https://huggingface.co/distilbert/distilbert-base-cased
- Modelo comparable OpenMed Small: https://huggingface.co/OpenMed/OpenMed-PII-SuperClinical-Small-44M-v1
- Modelo comparable OpenMed Large: https://huggingface.co/OpenMed/OpenMed-PII-SuperClinical-Large-434M-v1
