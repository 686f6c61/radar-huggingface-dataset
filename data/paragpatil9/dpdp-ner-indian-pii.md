# paragpatil9/dpdp-ner-indian-pii

## Resumen
`dpdp-ner-indian-pii` es un modelo publicado en Hugging Face por el usuario paragpatil9, orientado por su nombre a la detección de entidades nombradas (NER) sobre información personal identificable (PII) en el contexto normativo de la India (Digital Personal Data Protection Act, DPDP). Se distribuye bajo licencia MIT y no presenta más documentación que el propio identificador y la licencia.

La model card no proporciona arquitectura, tamaño, contexto, idiomas ni detalles de entrenamiento, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta. Por tanto, no es posible confirmar si se trata de un modelo fine-tuned sobre un encoder BERT/RoBERTa o de otra familia, ni qué etiquetas NER exactas define.

Su relevancia potencial reside en cubrir una necesidad específica: el reconocimiento y anonimización de PII india (como Aadhaar, PAN, números de teléfono o cuentas bancarias) para flujos de cumplimiento normativo. Sin embargo, cualquier evaluación rigurosa requiere inspeccionar los archivos del repositorio, ya que la información pública disponible es mínima.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento
No se ha publicado información sobre la arquitectura del modelo, el número de parámetros, la composición del dataset ni fases de entrenamiento, ajuste fino o alineación. La única metainformación disponible es la licencia MIT y la etiqueta de región `us` del repositorio.

Tampoco se documenta si el modelo se entrenó sobre corpus indios en inglés, hindi u otras lenguas oficiales de la India, lo que impide verificar el alcance real del etiquetado NER. Se recomienda consultar la estructura del repositorio (config.json, tokenizer, pesos) para obtener estos datos.

## Capacidades
- La model card no documenta capacidades más allá del nombre del modelo; no se confirma el conjunto de etiquetas NER (por ejemplo, Aadhaar, PAN, teléfono, dirección, email).
- No hay evidencia publicada de soporte de tool calling ni function calling.
- No hay evidencia de capacidades de agente o razonamiento multi-paso.
- No se documentan capacidades multilingües.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso
- Enmascarado de PII en documentos indios: se aplicaría el modelo para detectar entidades sensibles y redactar o tokenizar antes de almacenar datos, aprovechando el enfoque específico del modelo en el dominio DPDP.
- Cumplimiento de la DPDP Act en pipelines de ingesta: integración como paso NER sobre logs, formularios o correos para clasificar datos personales antes de su indexación.
- Anonimización en datasets de entrenamiento: uso para filtrar PII de corpus antes de compartirlos con terceros o publicarlos en abierto.
- Redacción de informes regulatorios: detección automática de identificadores para revisiones humanas en auditorías de privacidad.
- Detección en conversaciones de soporte: aplicación previa al envío de transcripciones a sistemas externos o a proveedores de IA, minimizando exposición de datos personales.
- Enrutado de tickets con datos sensibles: marcar tickets que contengan PII para tratarlos por una vía con controles reforzados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. No es posible indicar métricas de precisión, recall o F1 para NER ni comparaciones con modelos similares.

## Requisitos de hardware
- No disponible: la información proporcionada no incluye el número de parámetros ni formato de pesos, por lo que no se puede estimar VRAM.
- No se puede confirmar si cabe en GPUs de consumo (RTX 3060, RTX 4090, etc.).
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI u otros motores.
- No se documentan latencia ni throughput estimados.

## Comparativa con modelos similares
No disponible: no hay información suficiente sobre el modelo para compararlo con alternativas de la misma categoría (por ejemplo, otros modelos NER para PII).

## Limitaciones y advertencias
- Ausencia de model card detallada: no se pueden verificar datos de entrenamiento, sesgos ni cobertura de idiomas o dominios.
- Riesgo de alucinación o falsos positivos/negativos desconocido: no hay métricas publicadas para confiar en la precisión del etiquetado NER en producción.
- La licencia MIT permite uso comercial, pero el cumplimiento normativo (DPDP Act) es responsabilidad del integrador.
- El repositorio tiene 0 descargas y 0 likes; conviene verificar la integridad y los archivos antes de desplegar.
- El etiquetado de región `us` en el repositorio podría no reflejar el alcance real del modelo, diseñado según su nombre para datos indios.
- No se documenta la longitud de contexto soportada, lo que puede afectar a la detección en documentos largos.

## Enlaces
- Hugging Face: https://huggingface.co/paragpatil9/dpdp-ner-indian-pii
