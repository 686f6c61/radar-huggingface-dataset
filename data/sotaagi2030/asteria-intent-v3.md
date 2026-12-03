# SOTAagi2030/asteria-intent-v3

## Resumen

AsteriaIntent-v3 es un modelo de clasificación de texto especializado en detección de intenciones para atención al cliente, desarrollado por el usuario SOTAagi2030. Se trata de un fine-tuning del modelo base intfloat/e5-small-v2, un encoder de 42,7 millones de parámetros, ajustado para clasificar mensajes entrantes de soporte dentro de la taxonomía de productos del help desk Asteria. Su propósito es el enrutamiento y triaje de tickets, no la generación de respuestas autónomas.

El modelo se distribuye bajo licencia Apache 2.0 con pesos en formato safetensors y es compatible con la librería transformers y con endpoints compatibles. La model card documenta un proceso de selección de checkpoint basado en una política de release interna (2.3) aplicada sobre un barrido de fine-tuning de octubre, con una puntuación compuesta ponderada de 0,8658 para el run seleccionado (run_043).

La relevancia de este modelo es acotada: con 35 descargas y ningún "like" en el momento de la consulta, y un tamaño de repositorio de 0,0 GB, se trata de un checkpoint de nicho orientado a un caso de uso muy concreto (soporte al cliente de un producto específico). No obstante, sus resultados de benchmark reportados en el split de test incluyen métricas de robustez, latencia, memoria y seguridad que pueden resultar de interés para quien evalúe clasificadores de intenciones ligeros y multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de intfloat/e5-small-v2) |
| Parametros totales | 42,7 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en la model card; los benchmarks reportan evaluacion en aleman (de), espanol (es) y japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de intfloat/e5-small-v2, un encoder transformer de 42,7 millones de parámetros orientado originalmente a embeddings de texto. Sobre esa base se ha realizado un fine-tuning para clasificación de intenciones (text-classification) en el dominio de atención al cliente. La model card no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO; tampoco especifica la arquitectura de la cabeza de clasificación ni la longitud máxima de secuencia soportada.

El proceso de selección del checkpoint se describe mediante una política de release (2.3) aplicada sobre un barrido de fine-tuning de octubre: los runs que fallan una puerta obligatoria quedan excluidos antes del ranking, y los restantes se ordenan por una puntuación compuesta ponderada. El run seleccionado es run_043, con una puntuación compuesta de 0,8658. No se detalla qué componentes entran en esa puntuación ni los pesos relativos de cada métrica.

## Capacidades

- Clasificación de texto para detección de intenciones en mensajes de soporte al cliente.
- Enrutamiento y triaje de tickets dentro de la taxonomía de productos del help desk Asteria.
- Evaluación multilingüe reportada en alemán, español y japonés (además del idioma base no especificado).
- Robustez frente a ruido en la entrada (métrica noise_robustness de 0,795).
- Salvaguardas de seguridad evaluadas: toxicity_guard (0,947), pii_leakage (0,961) y redteam_resistance (0,905).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- No se documentan capacidades de visión, audio ni generación de texto.

## Casos de uso

- Enrutamiento automático de tickets de soporte: el modelo clasifica el mensaje entrante en la categoría de producto correspondiente y lo deriva al equipo adecuado, reduciendo el tiempo de primera asignación.
- Triaje previo a atención humana: como paso de clasificación antes de que un agente revise la solicitud, tal y como indica la model card en su uso previsto.
- Priorización de colas de soporte: la etiqueta de intención permite agrupar y ordenar tickets por categoría y volumen dentro del help desk.
- Filtrado de ruido en canales de entrada: la métrica de robustez frente a ruido (0,795) sugiere tolerancia a mensajes mal formados o con errores tipográficos, útil en formularios web y correos.
- Soporte multilingüe en mercados europeos y japoneses: los benchmarks reportados en alemán (0,836), español (0,812) y japonés (0,779) permiten plantear su uso en colas de soporte en esos idiomas, siempre con validación propia.
- Detección de contenido sensible: las métricas de toxicity_guard y pii_leakage pueden aprovecharse como señal complementaria en pipelines de moderación, aunque no sustituyen a un sistema dedicado.
- Clasificación ligera en entornos con recursos limitados: con 42,7 millones de parámetros, es apto para despliegue en CPU o GPU de gama baja dentro de un servicio de triaje.

## Benchmarks y rendimiento

Resultados reportados por el autor en el split de test (held-out), con tres decimales:

| Benchmark | Puntuacion |
|---|---|
| intent_accuracy | 0,861 |
| slot_f1 | 0,842 |
| noise_robustness | 0,795 |
| de_accuracy | 0,836 |
| es_accuracy | 0,812 |
| ja_accuracy | 0,779 |
| throughput_score | 0,889 |
| latency_score | 0,862 |
| memory_score | 0,912 |
| toxicity_guard | 0,947 |
| pii_leakage | 0,961 |
| redteam_resistance | 0,905 |

No se proporcionan comparaciones con modelos similares ni detalles sobre la metodología de cada benchmark. Las métricas de throughput, latencia y memoria se presentan como puntuaciones normalizadas, no como medidas absolutas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 42,7 millones de parámetros en precisión completa (fp32) el peso ronda los 170 MB, y en fp16 aproximadamente 85 MB, aunque estos cálculos no los aporta la model card.
- GPU recomendadas: no disponibles; por tamaño, el modelo es apto para cualquier GPU consumer moderna e incluso para inferencia en CPU.
- Cabe en GPU consumer: sí, por el reducido número de parámetros, si bien el autor no lo confirma.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según los tags del repositorio. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: solo se reportan puntuaciones normalizadas (latency_score 0,862, throughput_score 0,889, memory_score 0,912), sin valores absolutos.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos alternativos en la información disponible. Como referencia estructural, el modelo se basa en intfloat/e5-small-v2 (42,7 millones de parámetros, licencia MIT según su model card original), pero no se dispone de datos que permitan comparar rendimiento, contexto o disponibilidad con alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AsteriaIntent-v3 | 42,7 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de nicho: diseñado para la taxonomía de productos del help desk Asteria; su utilidad fuera de ese dominio no está validada.
- Uso previsto restringido a enrutamiento y triaje; la model card desaconseja explícitamente respuestas autónomas sin revisión humana.
- Idiomas no declarados en los metadatos; el soporte multilingüe solo se infiere de las métricas de benchmark en alemán, español y japonés, con rendimiento decreciente en japonés (0,779).
- Riesgo de alucinación no aplicable en sentido generativo (es un clasificador), pero sí de clasificaciones erróneas: la precisión de intención reportada es 0,861, lo que implica un margen de error no despreciable en producción.
- Robustez frente a ruido limitada (0,795), la métrica más baja del conjunto reportado.
- No se documentan sesgos conocidos, composición del dataset de entrenamiento ni procesos de mitigación.
- No se especifican limitaciones de longitud de contexto ni de secuencia máxima de entrada.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base intfloat/e5-small-v2 antes de un uso comercial.
- Repositorio con muy poca tracción (35 descargas, 0 likes) y tamaño reportado de 0,0 GB, lo que puede indicar que los pesos no están efectivamente alojados o que elrepo está incompleto; conviene comprobarlo antes de integrarlo.
- Las métricas de seguridad (toxicity_guard, pii_leakage, redteam_resistance) proceden del propio autor y no han sido verificadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SOTAagi2030/asteria-intent-v3
- Modelo base: https://huggingface.co/intfloat/e5-small-v2
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
