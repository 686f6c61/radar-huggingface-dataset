# Sheree1986/complaintsense-deberta

## Resumen

ComplaintSense-DeBERTa es un clasificador de texto basado en DeBERTa-v3-base, desarrollado por el usuario Sheree1986 para la competición TRI AI Community Prediction Competition (Cohort 10). El modelo resuelve la clasificación automática de reclamaciones de clientes en 10 categorías operativas (acceso a cuenta, facturación, atención al cliente, envío, fraude, consultas generales, defectos de producto, devoluciones, cancelación de suscripción y garantía/reparación). Su relevancia radica en que alcanzó el primer puesto en la clasificación pública de la competición con un Macro F1 de 0,92116, partiendo de un conjunto de datos muy reducido (380 reclamaciones etiquetadas en 76 familias de intención).

El pipeline combina preentrenamiento de dominio sobre 13.552 reseñas de aplicaciones móviles, un ensemble de 15 modelos entrenados con validación cruzada agrupada por familia, agregación transductiva de probabilidades a nivel de familia en el conjunto de test y reglas deterministas de desambiguación semántica. El repositorio ocupa 0,4 GB y contiene pesos en formato PyTorch.

La ficha se basa exclusivamente en la model card publicada; no hay información sobre parámetros exactos, licencia, idiomas ni formatos de cuantización más allá de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3-base (fine-tuning para clasificación) |
| Parametros totales | no disponible (DeBERTa-v3-base tiene aproximadamente 184M, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los datos de entrenamiento son reseñas en inglés de Jumia, Glovo y Bolt Food) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (tag `pytorch` en Hugging Face) |

## Arquitectura y entrenamiento

El modelo parte de DeBERTa-v3-base y se entrena en dos etapas. Primero, preentrenamiento de dominio sobre 13.552 reseñas de aplicaciones móviles extraídas de Jumia, Glovo y Bolt Food, para que el modelo aprenda fraseología típica de reclamaciones antes de ver los datos oficiales de la competición. Después, fine-tuning con validación cruzada `StratifiedGroupKFold` agrupada por `FamilyId`, 5 folds y 3 semillas aleatorias, generando un ensemble de 15 modelos. Mantener las familias de paráfrasis completas en un solo lado del split evita fuga de datos y permite una evaluación out-of-fold honesta.

Se aplica regularización de doble vista: los modelos se entrenan simultáneamente sobre la reclamación original y sobre el texto canónico (sin envoltorios de presentación como "Hi support..."), con una pérdida de divergencia KL simétrica para forzar invariancia al fraseo. Además, se generaron 1.520 variaciones sintéticas en cuatro estilos (directo corto, narrativo emocional, jerga informal y técnico formal); el benchmark controlado mostró que estas variaciones no mejoraban la generalización frente a la línea base limpia (0,7105 frente a 0,7019 de F1), lo que llevó a centrar el esfuerzo en la confusión entre límites de intención. En inferencia se reconstruyen las familias del conjunto de test mediante distancia de cadenas sobre texto canónico, se promedian los vectores de probabilidad de las 5 variantes de cada familia y se aplica un router determinista de posprocesado (`apply_semantic_guardrails`) con reglas priorizadas para desambiguar consultas generales, acceso a cuenta frente a fraude y reclamaciones de garantía, devolución y suscripción.

## Capacidades

- Clasificación de texto en 10 categorías operativas de reclamaciones: `account_access`, `billing`, `customer_service`, `delivery_shipping`, `fraud_unauthorized`, `general_inquiry`, `product_defect`, `refund_return`, `subscription_cancel` y `warranty_repair`.
- Desambiguación semántica fina entre intenciones solapadas (por ejemplo, bloqueo de cuenta frente a cargo fraudulento ya ejecutado).
- Invariancia al fraseo gracias al entrenamiento de doble vista con pérdida KL simétrica.
- Agregación transductiva a nivel de familia: agrupa variantes de una misma reclamación y promedia sus probabilidades para reducir ruido por fila individual.
- Posprocesado determinista con reglas de prioridad para consultas neutrales, reclamaciones de garantía, devoluciones y cambios de suscripción.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un clasificador discriminativo.
- Capacidad multilingüe: no disponible; los datos de entrenamiento son en inglés.

## Casos de uso

- Triaje automático de tickets de soporte: el clasificador asigna cada reclamación entrante a una de las 10 categorías operativas, lo que permite enrutarla al equipo adecuado sin intervención manual y reducir el tiempo de primera respuesta.
- Detección y priorización de fraude: la categoría `fraud_unauthorized` junto con las reglas de guardrail separa cargos no autorizados ya ejecutados de simples fallos de acceso, lo que ayuda a escalar los casos críticos a un equipo antifraude.
- Gestión de devoluciones y garantías: las categorías `refund_return` y `warranty_repair` con sus puertas de intención exactas permiten automatizar la apertura de expedientes de devolución o de reclamación de garantía con la documentación correcta.
- Análisis de voz del cliente a escala: clasificar grandes volúmenes de reseñas de apps y formularios web para construir paneles de tendencias por categoría y detectar picos de quejas en envíos o facturación.
- Enrutamiento multicanal: el modelo está pensado para flujos de email, redes sociales, formularios web y chat, de modo que un mismo motor clasifique la reclamación independientemente del canal de entrada.
- Filtrado de consultas generales: la categoría `general_inquiry` y la regla de guardrail asociada desvían preguntas neutras (horarios, funcionalidades) fuera de las colas de incidencias, lo que libera capacidad del equipo de soporte.
- Anonimización y etiquetado previo para entrenamiento: usar el clasificador como etiquetador débil sobre corpus no etiquetados para ampliar el conjunto de entrenamiento de un futuro modelo.

## Benchmarks y rendimiento

Datos publicados en la model card (Macro F1):

| Version del pipeline | Innovaciones clave | OOF / Dev Macro F1 | Public LB Score |
|---|---|---|---|
| Baseline | TF-IDF de caracteres + regresión logística | 0,4497 | — |
| Stage 1 Neural | DeBERTa único + preentrenamiento con reseñas | 0,5866 | — |
| Stage 2 Neural | Ensemble de 15 modelos + pérdida KL de doble vista | 0,7105 | 0,69201 |
| Solución final | Ensemble DeBERTa + agregación de test + guardrails | 0,8862 | 0,92116 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un DeBERTa-v3-base en fp32 ronda los 0,7 GB de pesos, y el ensemble de 15 modelos multiplica ese requisito por 15 si se sirve completo.
- GPU recomendadas: no disponible en la model card; por tamaño, una GPU consumer con 8-16 GB de VRAM puede alojar el ensemble en fp16, y una A100 o H100 permitiría servir el ensemble con mayor paralelismo.
- Cabe en GPU consumer: probablemente sí para el modelo individual; el ensemble completo requiere planificación de memoria.
- Opciones de despliegue: no se indican en la model card; al ser un modelo PyTorch de Hugging Face, es compatible con bibliotecas estándar de transformers, y podría exportarse a ONNX o cuantizarse, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ComplaintSense-DeBERTa | no disponible (base DeBERTa-v3-base) | no disponible | Macro F1 0,92116 en la competición TRI | no disponible | Hugging Face |
| DeBERTa-v3-base genérico | ~184M | 512 tokens | no aplica a esta tarea sin fine-tuning | MIT (modelo base) | Hugging Face |
| TF-IDF + regresión logística (baseline de la competición) | no aplica | no aplica | Macro F1 0,4497 | no disponible | no disponible |

No se dispone de comparaciones con otros clasificadores de reclamaciones publicados en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de datos oficial es muy pequeño (380 reclamaciones, 76 familias de intención), por lo que el rendimiento fuera de la distribución de la competición puede degradarse.
- La agregación transductiva y las reglas de guardrail están diseñadas para la estructura del conjunto de test de la competición (32 familias, 5 paráfrasis por escenario); en producción no se dispone de esa estructura de familias, por lo que parte del pipeline no es directamente trasladable.
- Las reglas de guardrail son deterministas y específicas del dominio; pueden no generalizar a otros sectores o a variaciones de fraseo no vistas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea en fronteras de intención (por ejemplo, acceso a cuenta frente a fraude) si el texto es ambiguo.
- Idiomas soportados no disponibles; los datos de entrenamiento son en inglés, por lo que el rendimiento en castellano es incierto.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026; no hay evidencia de validación externa independiente.
- El modelo no genera texto ni soporta tool calling; cualquier caso de uso que requiera generación debe combinarse con otro modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Sheree1986/complaintsense-deberta
- Competición TRI AI Community Prediction Competition: https://aisaturdayslagos.github.io/cohort_structure/cohort10/projects.html
