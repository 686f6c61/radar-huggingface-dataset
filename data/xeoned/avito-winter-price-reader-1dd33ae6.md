# XeOneD/avito-winter-price-reader-1dd33ae6

## Resumen

El modelo `XeOneD/avito-winter-price-reader-1dd33ae6` es un extractor de respuestas (question answering extractivo) especializado en identificar la mención literal de la máxima oferta de precio realizada por el comprador dentro de un diálogo en ruso. Lo publica el usuario XeOneD en Hugging Face como artefacto de un proyecto denominado Avito_winter, y está construido a partir del encoder `ai-forever/ruRoberta-large` (revisión `5192d064ca6ac67c14c40e017ce41612e010f05f`), al que se le han añadido cabezas personalizadas.

El problema que resuelve es concreto: dado un hilo de mensajes entre comprador y vendedor, junto con el orden de los mensajes, los roles y la vertical del anuncio, el modelo devuelve el fragmento textual exacto que contiene la mayor propuesta de precio del comprador, o la etiqueta `NONE` si no existe. No es un modelo generativo ni un chatbot: es un componente de extracción de spans pensado para integrarse en un pipeline de análisis de conversaciones de compraventa.

Su relevancia es limitada y muy específica: se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y sin idiomas declarados en los metadatos. Con 354.868.611 parámetros y un repo de 1,4 GB, su interés es principalmente como ejemplo de fine-tuning de un encoder grande para una tarea de extracción estructurada sobre diálogo, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base ruRoberta-large) con cabezas de extracción de spans personalizadas |
| Parametros totales | 354.868.611 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32/fp16; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible en metadatos; el modelo card describe la tarea sobre diálogos en ruso |
| Licencia | no disponible |
| Formato de pesos | safetensors (con vocab.json y merges.txt para tokenización) |

## Arquitectura y entrenamiento

La arquitectura parte de `ruRoberta-large`, un encoder tipo RoBERTa adaptado al ruso, y sobre él se añaden dos cabezas específicas. La primera cabeza compara las posiciones del comprador con la del rechazo (para localizar la oferta frente a una negativa). La segunda cabeza estima el final del span dentro de la misma réplica, condicionada por el inicio detectado. Las probabilidades de las líneas idénticas se suman. El modelo incorpora el orden de los mensajes, los roles de los participantes y la vertical del anuncio como señales de entrada.

El entrenamiento se realizó sobre 19.022 diálogos durante tres épocas, fine-tuneando conjuntamente el encoder y las cabezas. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO (no aplica en un modelo extractivo de este tipo). Tampoco se detalla ninguna innovación técnica adicional más allá del diseño de las dos cabezas y la agregación de probabilidades por línea.

## Capacidades

- Extracción de spans: devuelve el fragmento textual literal con la máxima oferta de precio del comprador o `NONE`.
- Comprensión de diálogo multi-turno: usa el orden de los mensajes y los roles (comprador/vendedor) como entrada.
- Condicionamiento por vertical: incorpora la vertical del anuncio para ajustar la predicción.
- Manejo de negativas: la primera cabeza distingue la oferta del comprador frente a un rechazo.
- Salida estructurada: produce un span delimitado (inicio y fin) dentro de una réplica, no texto libre.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (no disponible en la información).
- Capacidades multilingües: no declaradas; la tarea está descrita sobre ruso.

## Casos de uso

- Análisis de conversaciones de compraventa: integrar el modelo en un pipeline que procese hilos de chat y extraiga automáticamente la oferta máxima del comprador para alimentar un CRM o un panel de seguimiento comercial.
- Automatización de la moderación de precios: detectar en tiempo real si un comprador ha propuesto un precio y cuál es, para disparar alertas o reglas de negocio en plataformas de clasificados.
- Enriquecimiento de datasets: usar el extractor para etiquetar grandes volúmenes de diálogos históricos con la oferta detectada y construir series temporales de presión de compra por vertical.
- Segmentación por vertical: aprovechar el condicionamiento por vertical del anuncio para aplicar umbrales distintos en categorías como Services, donde el modelo card advierte de pocos positivos y mayor riesgo de error.
- Evaluación de agentes de venta: comparar la oferta extraída por el modelo con la registrada por un agente humano para auditar la calidad de la negociación.
- Investigación sobre extracción de spans en diálogo: servir como referencia reproducible de fine-tuning de un encoder grande con cabezas personalizadas para tareas de QA extractivo sobre conversaciones.
- Preprocesado para modelos generativos: usar el span extraído como contexto compacto que alimente un modelo mayor de resumen o de generación de informes de venta.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Macro-F1 (con umbrales por vertical elegidos en 814 diálogos de train) | 0,89697 | val, 3.621 diálogos |
| Macro-F1 (tras suavizado de umbrales) | 0,90187 | val, misma muestra |

El propio autor advierte que la evaluación puede ser optimista. En la vertical Services solo hay 47 positivos en validación, por lo que la métrica en esa categoría es poco fiable. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 354,9 M de parámetros, en fp32 serían aproximadamente 1,4 GB de pesos; en fp16 unos 0,7 GB; en int8 unos 0,35 GB. Estas cifras son estimaciones a partir del número de parámetros, no datos publicados.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para fp32, incluidas RTX 3060, RTX 4060, RTX 4090, A100 o H100. Cabe holgadamente en GPU de consumo.
- Despliegue: al no ser compatible con `RobertaForQuestionAnswering` estándar, requiere el clase `Reader` del proyecto Avito_winter (notebook `15_predict.ipynb`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que en cualquier caso no aplican a un encoder extractivo de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XeOneD/avito-winter-price-reader-1dd33ae6 | 354,9 M | no disponible | QA extractivo sobre diálogo (precio) | no disponible | Hugging Face, 0 descargas |
| ai-forever/ruRoberta-large | no disponible en la información | no disponible | Encoder base ruso (MLM) | no disponible en la información | Hugging Face |
| Modelos QA extractivos estándar tipo `RobertaForQuestionAnswering` | variable | variable | QA extractivo genérico | variable | Hugging Face |

La comparación directa con alternativas de la misma categoría (extractores de precio en diálogo) no está disponible: no se conocen modelos públicos equivalentes en la información proporcionada. El modelo base `ruRoberta-large` es el punto de referencia natural, pero sus especificaciones completas no se detallan aquí.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; el riesgo legal es alto para producción.
- Idiomas no declarados en metadatos: aunque la tarea está descrita sobre ruso, no hay confirmación formal del alcance lingüístico.
- Riesgo de confusión entre precios: el modelo card advierte que puede tomar un precio pasado por el actual.
- Errores de delimitación: puede fallar en los límites del span extraído o rechazar una respuesta correcta.
- Desequilibrio en la vertical Services: solo 47 positivos en validación, lo que hace la métrica poco fiable en esa categoría.
- Evaluación potencialmente optimista: el propio autor lo señala; los umbrales se eligieron sobre train y se validaron en val.
- El resultado de la extracción no debe interpretarse como el precio real de la transacción.
- Incompatibilidad con la cabeza estándar de Hugging Face: requiere código propio (`Reader`), lo que complica la integración y el mantenimiento.
- Sin descargas ni likes: no hay evidencia de uso en producción ni de validación externa.
- Riesgo de alucinación de span: al ser extractivo, no inventa texto libre, pero puede seleccionar un fragmento incorrecto del diálogo.

## Enlaces

- Hugging Face: https://huggingface.co/XeOneD/avito-winter-price-reader-1dd33ae6
- Modelo base ruRoberta-large: https://huggingface.co/ai-forever/ruRoberta-large
- Repositorio del proyecto Avito_winter (notebook `15_predict.ipynb`): no disponible como enlace directo en la información proporcionada.
