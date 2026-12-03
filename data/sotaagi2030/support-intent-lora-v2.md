# SOTAagi2030/support-intent-lora-v2

## Resumen

Support Intent Adapter (identificador `SOTAagi2030/support-intent-lora-v2`) es un adaptador LoRA de clasificación de intenciones desarrollado por el usuario SOTAagi2030. Se construye sobre `distilbert-base-uncased` y su función es enrutar tickets entrantes de atención al cliente hacia una de las 29 intenciones que consume el router de tickets del sistema. No es un servicio de clasificación autónomo: la model card lo describe explícitamente como un componente que se sirve junto al router existente.

El modelo resuelve un problema acotado de ingeniería de producción: la clasificación rápida y calibrada de tickets de soporte en inglés. Al tratarse de un adaptador PEFT sobre un transformer encoder de 66 millones de parámetros, el coste computacional es muy bajo en comparación con alternativas generativas, lo que encaja en pipelines de alta volumetría donde la latencia importa más que la riqueza semántica de la respuesta.

La relevancia de esta ficha es limitada pero concreta: el autor publica métricas de evaluación sobre un split de 12.000 tickets, incluida una puntuación compuesta de 0,8137 con pesos definidos (0,45 accuracy, 0,35 slot F1, 0,20 robustez). La información disponible no incluye detalles sobre la composición del dataset de entrenamiento ni sobre el proceso de anotación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT) con adaptador LoRA para clasificación de secuencias |
| Parametros totales | No disponible (el adaptador LoRA es un subconjunto; el modelo base DistilBERT tiene 66 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base DistilBERT soporta 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (entrenado sobre tickets en inglés del snapshot Q1 2026) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos PEFT (adaptador LoRA) sobre el modelo base `distilbert-base-uncased`; no se especifica el formato de fichero |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `distilbert-base-uncased`, un transformer encoder destilado de BERT con 6 capas y 66 millones de parámetros. La cabeza de clasificación se configura con `num_labels=29`, correspondiente a las 29 intenciones del router de tickets. El adaptador LoRA se entrena mediante la librería PEFT.

Según la model card, el run seleccionado es `run_epsilon`, con 5.200 pasos de entrenamiento y una tasa de aprendizaje máxima de 0,0001. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (poco probables en un clasificador de este tipo). El adaptador espera la misma normalización de texto que aplica el router antes de la inferencia: minúsculas y enmascaramiento de URLs. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de intenciones de tickets de soporte en 29 categorías predefinidas.
- Extracción de slots (slot F1 de 0,792 en el split de evaluación), lo que sugiere capacidad de identificar entidades o argumentos dentro del ticket.
- Calibración de probabilidades (puntuación de calibración de 0,803), adecuada para umbrales de confianza en producción.
- Robustez ante variaciones de entrada (puntuación de robustez de 0,716).
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales.
- Capacidad multilingüe no validada: el autor indica que no se ha probado sobre tráfico en otros idiomas.

## Casos de uso

- Enrutamiento automático de tickets en un centro de soporte: el adaptador clasifica cada ticket entrante en una de las 29 intenciones y el router lo dirige al equipo correspondiente. Su latencia baja (puntuación de latencia de 0,918) lo hace adecuado para volúmenes altos.
- Priorización de colas de atención: la calibración de 0,803 permite fijar umbrales de confianza y derivar a revisión humana los tickets con probabilidad baja, reduciendo errores de enrutamiento.
- Extracción de slots para prellenar formularios: el slot F1 de 0,792 permite identificar campos como producto, tipo de incidencia o número de pedido dentro del texto del ticket.
- Detección de intenciones de escalado (con reservas): aunque el autor advierte que las intenciones legacy de escalado están pendientes de retirada y no se han validado, el adaptador podría usarse para marcar tickets candidatos a escalar, siempre con revisión humana.
- Monitorización de tendencias de soporte: al clasificar grandes volúmenes de tickets históricos, se pueden agregar las intenciones para detectar picos de incidencias por categoría.
- Integración en pipelines de CI/CD de sistemas de soporte: al ser un adaptador PEFT ligero, se puede versionar y desplegar junto con el router, permitiendo pruebas A/B entre versiones del adaptador con el mismo modelo base.
- Clasificación por lotes de tickets archivados: el bajo coste computacional del modelo base permite procesar lotes grandes en CPU o GPU modesta para análisis retrospectivo.

## Benchmarks y rendimiento

Los datos provienen del split de evaluación de 12.000 tickets mantenido por el autor. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Métrica | Baseline | Adaptador publicado |
|---|---|---|
| Intent accuracy | 0,781 | 0,874 |
| Slot F1 | 0,702 | 0,792 |
| Robustez | 0,655 | 0,716 |
| Calibración | 0,744 | 0,803 |
| Latencia (score) | 0,860 | 0,918 |

La puntuación compuesta (0,8137) usa los pesos: intent accuracy 0,45, slot F1 0,35 y robustez 0,20. No se detalla qué modelo o configuración constituye el baseline.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el modelo base DistilBERT (66 M de parámetros) más el adaptador LoRA, que añade un coste marginal.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 o superior permite inferencia por lotes con holgura. Para entrenamiento del adaptador, una RTX 3090 o A100 acelera el proceso, aunque el tamaño del modelo permite entrenar en GPU de gama media.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM; también es viable en CPU para inferencia por lotes con latencia aceptable.
- Opciones de despliegue: transformers + PEFT (según el ejemplo de la model card), integración en servidores de inferencia basados en transformers; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos generativos).
- Latencia y throughput: no se proporcionan valores absolutos en milisegundos ni tokens por segundo; solo una puntuación relativa de latencia de 0,918 frente a 0,860 del baseline.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el adaptador se apoya en `distilbert-base-uncased`, pero no se han publicado comparaciones con otros clasificadores de intenciones ni con adaptadores LoRA similares.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| support-intent-lora-v2 | No disponible (base: 66 M) | No disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con tickets en inglés del snapshot Q1 2026; no validado en tráfico multilingüe.
- No validado sobre tickets con cuerpo vacío.
- No validado sobre las intenciones legacy de escalado que están programadas para retirarse; su uso en esos casos puede producir clasificaciones erróneas.
- Depende de la normalización de texto del router (minúsculas y enmascaramiento de URLs); usarlo con otra normalización puede degradar el rendimiento.
- No es un servicio autónomo: la model card indica que debe servirse junto al router existente.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en intenciones poco representadas o ambiguas.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre un snapshot temporal concreto, puede reflejar sesgos de distribución de los tickets de ese periodo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El repositorio tiene 0,0 GB de tamaño declarado y 42 descargas, lo que sugiere que los pesos pueden no estar completamente subidos o que el adaptador es extremadamente pequeño; conviene verificar la integridad de los ficheros antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/SOTAagi2030/support-intent-lora-v2
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Librería PEFT: https://github.com/huggingface/peft
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
