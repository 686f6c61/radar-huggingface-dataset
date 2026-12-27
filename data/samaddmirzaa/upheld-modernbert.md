# samaddmirzaa/upheld-modernbert

## Resumen

Upheld es un modelo de clasificación de texto en inglés, desarrollado por el usuario samaddmirzaa, que estima la probabilidad de que el Housing Ombudsman británico (el defensor del pueblo de la vivienda social en Reino Unido) resuelva una queja con uno de cuatro resultados: no estimada (*not upheld*), fallo de servicio (*service failure*), mala administración (*maladministration*) o mala administración grave (*severe maladministration*).

Se trata de un ajuste fino de `answerdotai/ModernBERT-base` (149.017.348 parámetros) sobre 26.640 incidencias extraídas de decisiones publicadas por el Housing Ombudsman entre 2023 y 2025. El autor añade una capa de atención enmascarada (*masked average* sobre los tokens), dropout y una capa lineal, y lo entrenó con un bucle de PyTorch en una GPU de portátil de 8 GB.

Su relevancia radica en que es un clasificador pequeño, calibrado y desplegable en hardware asequible que supera con claridad a una línea base de TF-IDF con regresión logística y a un LLM generalista sin entrenamiento específico (Amazon Nova 2 Lite) en la misma tarea. Es una herramienta orientada a explorar y priorizar casos, no a sustituir asesoramiento legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-base con atención enmascarada (masked average) sobre tokens, dropout y capa lineal |
| Parametros totales | 149.017.348 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tarea (pipeline) | text-classification |
| Etiquetas de salida | not upheld, service failure, maladministration, severe maladministration |
| Tamaño del repositorio | 0,6 GB |
| Modelo base | answerdotai/ModernBERT-base |
| Región | us |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un transformer encoder moderno. Sobre él, el autor aplica una agregación por promedio enmascarado de los tokens (*masked average*), añade dropout y coloca una capa lineal final que produce las cuatro distribuciones de probabilidad de resultado. No se han documentado innovaciones adicionales como decodificación especulativa o atención lineal específicas del ajuste.

El conjunto de entrenamiento consta de 26.640 incidencias provenientes de decisiones publicadas en la web del Housing Ombudsman entre 2023 y 2025. Solo se emplean el enunciado de la incidencia (*issue*) y los hechos del caso (*facts*), nunca el razonamiento del defensor. No se menciona el uso de RLHF o DPO; el ajuste se realizó con un bucle de PyTorch. El conjunto de test está formado por 2.590 incidencias decididas en marzo de 2026, todas posteriores a los datos de entrenamiento, y se evaluó una única vez tras fijar todas las decisiones de diseño.

## Capacidades

- Clasificación multietiqueta probabilística de incidencias en quejas de vivienda social en Reino Unido, con cuatro niveles de resultado.
- Salida calibrada: las probabilidades se aproximan al resultado real (en cinco grupos iguales de test, la probabilidad media de ser estimada queda a menos de 4 puntos del resultado observado).
- Discriminación de la categoría "estimada o no" con AUC reportado de 0,726.
- Clasificación ordinal con QWK (quadratic weighted kappa) de 0,380 y Macro-F1 de 0,392 en test.
- Capacidades multilingües limitadas al inglés (según los metadatos, idioma `en`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Priorización de quejas en servicios de vivienda social: el modelo asigna una probabilidad a cada incidencia para ordenar por riesgo de mala administración, permitiendo a los equipos de gestión dirigir recursos a los casos con mayor probabilidad de fallo.
- Triaje preliminar en asociaciones de inquilinos o servicios de asesoramiento comunitario: se puede clasificar el enunciado de una queja y obtener un indicador orientativo antes de decidir si conviene escalarla al Ombudsman.
- Análisis retrospectivo de carteras de quejas: aplicar el modelo a históricos de una organización para detectar patrones en las incidencias más problemáticas (reparaciones, fugas, humedad, gestión de quejas) y priorizar auditorías internas.
- Evaluación comparativa de líneas base: sirve como referencia cuantitativa para cualquier equipo que construya un clasificador específico en el dominio legal, dado que supera a TF-IDF con regresión logística y a un LLM generalista en la misma tarea.
- Integración en paneles de control de cumplimiento: el modelo puede ejecutarse en lotes sobre registros de quejas para alimentar métricas de riesgo por tipo de incidencia y alertar cuando la probabilidad de mala administración supera un umbral configurable.
- Investigación académica sobre predicción en el dominio del Ombudsman: el enfoque entrenado en texto del propio informe permite reproducir análisis sobre qué rasgos de los hechos correlacionan con cada nivel de resolución, siempre que se aplique el desplazamiento de años (`shift_years`) que el autor indica.
- Clasificación de incidencias nuevas en pipelines de intake: para entradas que sigan el formato del informe del Ombudsman (no texto redactado por el inquilino), el modelo puede asignar categorías en un bucle de inferencia por lotes en una GPU de 8 GB.

## Benchmarks y rendimiento

Datos reportados por el autor sobre un conjunto de test de 2.590 incidencias decididas en marzo de 2026, con intervalos de confianza al 95 % por remuestreo de casos completos:

| Modelo | QWK | Macro-F1 | AUC (estimada o no) |
|---|---|---|---|
| TF-IDF + regresión logística | 0,270 (0,232 a 0,314) | 0,326 | 0,657 |
| Upheld (ModernBERT ajustado) | 0,380 (0,343 a 0,410) | 0,392 | 0,726 |
| Amazon Nova 2 Lite (sin entrenamiento, 1.000 incidencias) | no disponible | no disponible | 0,550 (frente a 0,720 del modelo) |

El autor también informa de que el 52 % de los niveles predichos son exactamente correctos y el 84 % quedan dentro de un nivel del resultado real. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la información disponible.

## Requisitos de hardware

- El modelo tiene 149 millones de parámetros y un repositorio de 0,6 GB, por lo que la inferencia cabe en GPUs de consumo.
- El autor lo entrenó en una GPU de portátil de 8 GB, por lo que se ha validado en hardware de consumo con esa capacidad.
- La VRAM para inferencia en fp32 rondaría los 0,6 GB de pesos más la activación y el contexto; en cuantización a fp16 o int8 se reduce sustancialmente, aunque el autor no documenta opciones de cuantización.
- Opciones de despliegue: el código de ejemplo usa `transformers` con un cargador propio (`upheld.data.make_loader`) y un bucle por lotes (`batch_size=1`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- No se han publicado datos de latencia ni throughput para este modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Dominio / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| Upheld (samaddmirzaa/upheld-modernbert) | 149 M | Clasificación de incidencias del Housing Ombudsman | Apache-2.0 | Hugging Face |
| answerdotai/ModernBERT-base | ~149 M | Encoder base para clasificación / embeddings | Apache-2.0 | Hugging Face |
| TF-IDF + regresión logística (línea base del autor) | no aplica (modelo estadístico) | misma tarea | no disponible | proyecto del autor |
| Amazon Nova 2 Lite (prompt sin entrenamiento) | no disponible | generalista, evaluación en la misma tarea | no disponible | servicio comercial |

No se identifican en la información proporcionada otros modelos comparables del mismo dominio.

## Limitaciones y advertencias

- No es asesoramiento legal: muchas predicciones individuales son incorrectas y debe usarse como orientación probabilística.
- Rara vez reconoce la mala administración grave (solo 2 de 28 casos en validación); una probabilidad baja no significa que el caso no sea grave.
- Es más débil en la gestión de quejas (AUC de validación 0,64) que en reparaciones, fugas y humedad (0,74).
- Aprendió de casos que llegaron al Ombudsman; la mayoría de las quejas nunca lo hacen y pueden resolverse de forma distinta.
- Está entrenado sobre los hechos tal como los describe el informe del Ombudsman; el texto redactado por inquilinos no ha sido probado.
- Los años en los hechos deben desplazarse para que el último evento quede en 2025, según lo indica el autor (`shift_years` en el código).
- Entrenado solo en inglés; no hay soporte ni evaluación en castellano.
- Licencia Apache-2.0: permite uso comercial con atribución, aunque no se detallan más obligaciones en la información disponible.
- El conjunto de datos original (texto de las decisiones) no se incluye en el repositorio.
- Creado y actualizado el mismo día (27 de diciembre de 2026), con cero descargas y cero likes en el momento de la consulta: no hay validación comunitaria de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samaddmirzaa/upheld-modernbert
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Decisiones del Housing Ombudsman (fuente de datos mencionada en la model card): https://www.housing-ombudsman.org.uk/
