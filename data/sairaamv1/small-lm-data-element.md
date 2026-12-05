# sairaamv1/small-lm-data-element

## Resumen

small-lm-data-element es un modelo de clasificación de elementos de datos desarrollado por el usuario sairaamv1, orientado a tareas de gobernanza de datos. Se trata de un encoder BERT de 22,8 millones de parámetros (basado en `nreimers/MiniLM-L6-H384-uncased`) afinado con una arquitectura de dos cabezas: una compuerta binaria que decide si una cadena corta (nombre de columna o abreviatura, como `fst_nm`, `dob` o `created_at`) es dato personal, y una cabeza de 258 clases que asigna la etiqueta canónica de elemento de datos (por ejemplo, `First Name` o `Date of Birth`) solo cuando la compuerta determina que se trata de PII.

El problema que resuelve es concreto: los clasificadores de una sola cabeza sin opción de rechazo fuerzan cualquier entrada a una de las 258 clases, produciendo errores graves. La model card documenta que una versión anterior mapeaba `claims` a "Claim History", `nonce` a "Dietary Preferences" e `is_sso_user` a "SSN (Social Security Number) (US)" con confianzas superiores al 95%. La compuerta binaria permite que entradas no PII (timestamps, claves sustitutas, metadatos de sesión) queden fuera de la clasificación.

El modelo es relevante para pipelines de catálogo de datos, auditoría de esquemas y detección de PII en columnas. Su latencia de 1,84 ms por ejemplo en CPU (un hilo, batch de 1) lo hace viable en entornos sin GPU. La licencia es MIT y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT dual-head (encoder MiniLM-L6-H384-uncased + compuerta binaria + cabeza de 258 clases) |
| Parametros totales | 22.814.086 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens (heredada de MiniLM-L6-H384-uncased) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (con código custom en `modeling_dual_head.py`) |

## Arquitectura y entrenamiento

El modelo parte del encoder `nreimers/MiniLM-L6-H384-uncased` (6 capas, 384 dimensiones ocultas) y añade dos cabezas sobre la representación del token de clasificación: una compuerta binaria (`pii_logits`) y una cabeza de 258 vías (`type_logits`). La arquitectura es custom, no un `AutoModelForSequenceClassification` estándar, y requiere `trust_remote_code=True` para cargarse. El repositorio incluye el fichero `modeling_dual_head.py` con la implementación.

El entrenamiento se realizó sobre un conjunto de nombres de elementos de datos y sus abreviaturas y variantes de capitalización (`first_name` → `fname`, `f_nm`, `firstName`), expandido con variantes sintéticas de estilo de nomenclatura y patrones de abreviatura. Se añadió un conjunto separado de nombres de columna técnicos y de sistema como negativos de PII, generados de la misma forma, más negativos reales del dataset `trl-lab/contextual-sensitive-data`. La model card indica que los scripts de generación están en el repositorio `fieldmap`. No se especifica el número total de tokens de entrenamiento ni si hubo RLHF o DPO (no aplica en un encoder de clasificación). La mejor época fue la 70, con una precisión end-to-end de validación del 96,87%.

## Capacidades

- Clasificación binaria de PII: determina si una cadena corta (nombre de columna, abreviatura, campo de API) corresponde a dato personal.
- Clasificación multietiqueta en 258 clases de elementos de datos canónicos (`First Name`, `Date of Birth`, etc.) cuando la compuerta indica PII.
- Rechazo explícito de entradas no PII: evita forzar timestamps, claves sustitutas, metadatos de almacenamiento o internals de autenticación a una clase de dato personal.
- Procesamiento de cadenas cortas: optimizado para nombres de columna y abreviaturas, no para texto libre largo.
- Inferencia en CPU: 1,84 ms por ejemplo en un solo hilo y batch de 1.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento. Es un encoder de extracción de características, no un modelo generativo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Auditoría de catálogos de datos: recorrer los nombres de columna de un esquema (por ejemplo, un volcado de information_schema) y clasificar cada campo como PII o no PII, generando un inventario de datos personales para cumplimiento (RGPD, CCPA). La compuerta binaria evita falsos positivos en campos técnicos.
- Etiquetado automático de elementos de datos: mapear abreviaturas crípticas (`fst_nm`, `dob`, `ssn_last4`) a etiquetas canónicas de un diccionario de datos corporativo, reduciendo el trabajo manual de steward de datos.
- Detección de PII en pipelines de ingesta: integrar el modelo como paso previo a la carga en un lago de datos para marcar columnas que requieran enmascaramiento o cifrado antes de persistirlas.
- Validación de contratos de API y esquemas: comprobar nombres de campos en especificaciones OpenAPI, esquemas de Salesforce, Stripe o FHIR contra el conjunto de 258 elementos, detectando campos que expongan datos personales.
- Enriquecimiento de linaje de datos: anotar automáticamente columnas en herramientas de catálogo (DataHub, Amundsen, OpenMetadata) con su tipo de dato personal, facilitando búsquedas y políticas de acceso.
- Pre-filtro en revisiones de privacidad: priorizar columnas candidatas a revisión manual en auditorías de privacidad, ya que la latencia de 1,84 ms permite procesar miles de columnas en segundos sin GPU.
- Clasificación en entornos con recursos limitados: desplegar en contenedores sin GPU o en funciones serverless, dado el tamaño de 22,8 M de parámetros y la inferencia en CPU.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Metrica | Valor |
|---|---|
| Precisión end-to-end (gate correcto y tipo correcto si PII) | 96,47% (9.466 ejemplos held-out) |
| Precisión de la compuerta PII | 98,87% |
| Precisión (gate) | 99,19% |
| Recall (gate) | 99,21% |
| F1 (gate) | 99,20% |
| Precisión de tipo dado PII verdadero | 95,89% (6.686 filas PII) |
| Latencia de inferencia en CPU | 1,84 ms/ejemplo (un hilo, batch 1) |
| Mejor época | 70 (precisión end-to-end de validación 96,87%) |

Precisión por categoría en el conjunto de test (solo filas PII):

| Categoria | Precision |
|---|---|
| Health & Biometric Data | 84,6% |
| Device & Technology Data | 89,6% |
| Service & Booking Data | 92,3% |
| Employment Data | 92,6% |
| Identity Data | 93,1% |

Benchmark fuera de distribución sobre cuatro fuentes independientes:

| Fuente | Precision |
|---|---|
| `trl-lab/contextual-sensitive-data` (mapeado, 128 filas) | 84,4% |
| Vocabularios públicos de API/esquema (Salesforce, Schema.org, Stripe, Shopify, FHIR/OpenMRS; 64 filas) | 93,8% |
| Lote fresco de PII (Workday, Okta, Twilio, PayPal, HubSpot, GitHub, DMV; 26 filas) | 92,3% |
| Lote fresco de no PII (AWS, Kafka, Datadog, Segment; 24 filas) | 95,8% |
| Combinado | 88,8% |

La model card advierte que las dos primeras fuentes pueden estar contaminadas por memorización (algunas palabras erróneas acabaron en el vocabulario de entrenamiento); las dos fuentes frescas son las cifras honestas de generalización.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (22,8 M de parámetros, aproximadamente 91 MB de pesos) más el overhead del runtime; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU. Funciona en CPU con 1,84 ms por ejemplo en un solo hilo. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) acelera el throughput en batch.
- Cabe en GPU consumer: sí, en todas, incluidas las integradas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (obligatorio por la arquitectura custom); el formato safetensors es compatible con `Text Embeddings Inference` solo si se exporta a un formato estándar, lo que requiere adaptar las cabezas. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, dado que no es un modelo generativo.
- Latencia y throughput: 1,84 ms por ejemplo en CPU (un hilo, batch 1). El throughput en batch y con GPU no está documentado (no disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| small-lm-data-element | 22,8 M | 384 tokens | Clasificación PII + 258 elementos de datos | MIT | Hugging Face |
| BERT-base-uncased (clasificación estándar) | 110 M | 512 tokens | Clasificación de texto genérica | Apache 2.0 | Hugging Face |
| MiniLM-L6-H384-uncased (encoder base) | 22,7 M | 384 tokens | Extracción de características | Apache 2.0 | Hugging Face |
| Modelos de detección de PII generativos (p. ej., basados en LLM) | miles de millones | variable | Detección de PII en texto libre | variable | variable |

La comparativa directa con detectores de PII especializados en nombres de columna no está disponible en la información proporcionada. El modelo se distingue por la compuerta de rechazo y la taxonomía cerrada de 258 elementos, capacidades que los clasificadores BERT estándar no ofrecen.

## Limitaciones y advertencias

- Solo soporta inglés; los nombres de columna en otros idiomas o con convenciones no inglesas no están cubiertos.
- La model card advierte explícitamente: no confiar en el modelo para esquemas reales no vistos sin datos de entrenamiento más representativos. La precisión fuera de distribución combinada es del 88,8%, con caída al 84,4% en una de las fuentes.
- Riesgo de memorización: parte de la puntuación en dos de las cuatro fuentes OOD puede deberse a que palabras erróneas acabaron en el vocabulario de entrenamiento.
- Categorías con precisión más baja: Health & Biometric Data (84,6%) y Device & Technology Data (89,6%), relevantes en dominios sanitarios y de telemetría.
- La compuerta binaria puede producir falsos negativos (PII clasificada como no PII) con recall del 99,21%, lo que en un contexto de cumplimiento implica que una pequeña fracción de datos personales podría pasar desapercibida.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio del autor; conviene auditar `modeling_dual_head.py` antes de desplegarlo en producción.
- No es un modelo generativo: no puede explicar sus decisiones ni generar informes; solo devuelve logits de clasificación.
- Licencia MIT: permite uso comercial, pero sin garantías del autor; la responsabilidad sobre errores de clasificación en cumplimiento normativo recae en el integrador.
- No se documentan sesgos demográficos ni evaluación de equidad; el entrenamiento con datos sintéticos puede introducir sesgos en la taxonomía de 258 clases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sairaamv1/small-lm-data-element
- Dataset de negativos reales: https://huggingface.co/datasets/trl-lab/contextual-sensitive-data
- Encoder base: https://huggingface.co/nreimers/MiniLM-L6-H384-uncased
