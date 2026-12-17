# Tamarillo/pii-secrets-guard-small

## Resumen

Tamarillo/pii-secrets-guard-small es un modelo de clasificación de tokens (NER) especializado en detección de datos personales (PII), información de salud protegida (PHI) y secretos de desarrollo (claves API, tokens JWT, claves privadas SSH, cadenas de conexión a bases de datos). Lo desarrolla el usuario Tamarillo y se publica bajo licencia Apache-2.0, lo que lo convierte en una alternativa comercialmente segura frente a detectores con licencias no comerciales como piiranha-v1 (CC-BY-NC-4.0).

El modelo se construye sobre el backbone multilingüe jhu-clsp/mmBERT-small (140,7 M de parámetros, contexto de 8.192 tokens con RoPE) y se distribuye como `ModernBertForTokenClassification` con 43 etiquetas BIO que cubren 21 clases canónicas de entidad, sin requerir `trust_remote_code`. La versión v2.1 se ha obtenido mediante destilación de conjunto de dos profesores (warm-start born-again), exclusión de hard negatives en la destilación y una pérdida de solapamiento soft-Dice sobre spans.

Su relevancia actual radica en el despliegue de guardarraíles (guardrails) para agentes y pipelines de IA: detecta secretos y PII en trazas de agentes generadas por otros modelos (evaluado con trazas de Phi-4-mini) con un F1 tipado de 0,925 y una tasa de falsos positivos por documento del 0,6 % en hard negatives adversariales, manteniendo un coste de inferencia bajo (25,1 ms en CPU de 4 hilos con la exportación ONNX Gather-INT8 de 256 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `ModernBertForTokenClassification` (backbone jhu-clsp/mmBERT-small, ModernBERT con RoPE) |
| Parametros totales | 140.658.091 (140,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (backbone); recall medido a 5.000 tokens |
| Tipos de cuantizacion | ONNX Gather-INT8 (256,0 MB) y FP16; exportaciones ONNX con paridad verificada |
| Idiomas soportados | en, de, fr, es, it, nl, pt, ja, tr (model card); metadatos del Hub amplían a pl, sv, cs, ro, fi, da, el, ru, uk, zh, ko, ar, hi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX; compatible con transformers.js |
| Etiquetas de salida | 43 etiquetas BIO / 21 clases de entidad |
| Tamano del repositorio | 5,2 GB |
| Libreria | transformers (>= 4.48.0), pipeline `token-classification` |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT para clasificación de tokens, inicializado desde jhu-clsp/mmBERT-small, un backbone multilingüe de 140,7 M de parámetros con atención RoPE y ventana de 8.192 tokens. La cabeza de clasificación emite 43 etiquetas BIO que codifican 21 clases canónicas: PERSON, EMAIL, PHONE, STREET_ADDRESS, DATE_OF_BIRTH, SSN_TAX_ID, GOV_ID, CREDIT_CARD, BANK_ACCOUNT_IBAN, IP_ADDRESS, URL_SENSITIVE, USERNAME, PASSWORD, API_KEY, CLOUD_CREDENTIAL, JWT_BEARER_TOKEN, PRIVATE_KEY, DB_CONNECTION_STRING, MEDICAL_RECORD_ID, LICENSE_PLATE y ORGANIZATION_INTERNAL.

La versión v2.1 se entrenó con una técnica de destilación de conjunto de dos profesores con warm-start born-again (mezcla 0,5 · base_v2.1 + 0,5 · small_v2.0), exclusión de hard negatives "crisp" durante la destilación y una función de pérdida soft-Dice sobre spans en primer plano. El conjunto de datos asociado es Tamarillo/agent-pii-secrets-2026 (Apache-2.0). El autor declara que v2.1 mejora o iguala a v2.0 en las 10 suites de evaluación sin regresiones. No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Detección de entidades PII y PHI en texto multilingüe: nombres, correos, teléfonos, direcciones, fechas de nacimiento, identificadores fiscales y gubernamentales, tarjetas de crédito, IBAN, direcciones IP, matrículas, identificadores de historial médico y organizaciones internas.
- Detección de secretos de desarrollo: claves API (incluidos tokens con prefijo tipo `ghp_`), credenciales de nube, tokens JWT/Bearer, claves privadas SSH, cadenas de conexión a bases de datos, contraseñas y nombres de usuario.
- Clasificación de tokens con etiquetado BIO, apta para extracción de spans y anonimización (redacción o enmascarado).
- Procesamiento de contexto largo: recall del 98,27 % en la prueba de aguja en contexto de 5.000 tokens en una sola pasada.
- Multilingüe: entrenado y evaluado en varios idiomas, con evaluación específica en turco (BTX24) y en datos clínicos/conversacionales externos (Yalen Bias).
- Integración con Presidio (adaptador) y con transformers.js para ejecución en navegador.
- Exportaciones ONNX con paridad verificada para despliegue en CPU.
- No es un modelo generativo: no soporta tool calling, razonamiento multi-paso ni agentes por sí mismo; su función es de guardarraíl o filtro.

## Casos de uso

- Guardarraíl de entrada y salida en agentes LLM: el modelo se sitúa antes y después del modelo generativo para detectar y redactar PII y secretos en prompts y respuestas, aprovechando su F1 de 0,925 en trazas de agentes generadas por Phi-4-mini.
- Prevención de fuga de secretos en repositorios y logs: escaneo de código, ficheros de configuración y registros para localizar claves API, JWT y claves privadas antes de commit o de envío a sistemas externos, con un FPR del 0,6 % en hard negatives de plantillas de código, UUID y SHA.
- Cumplimiento RGPD y DLP en atención al cliente: anonimización de conversaciones multi-turno (correos, teléfonos, IBAN, tarjetas) antes de almacenarlas o enviarlas a terceros, con soporte para contextos de hasta 8.192 tokens.
- Redacción de datos clínicos: detección de PHI (identificadores médicos, fechas de nacimiento, nombres) en informes y notas clínicas, evaluado en el conjunto externo Yalen Bias con F1 de 0,761.
- Ejecución en navegador para privacidad en cliente: mediante la exportación ONNX y transformers.js, el modelo puede procesar formularios o chats directamente en el navegador sin enviar datos a un servidor, con una latencia de 25,1 ms en CPU de 4 hilos a 64 tokens.
- Filtrado en pipelines de CI/CD: integración como paso de validación que bloquea commits o despliegues si se detectan credenciales, con coste de inferencia bajo en CPU.
- Enmascarado previo a entrenamiento o fine-tuning: limpieza de datasets para eliminar PII y secretos antes de usarlos en el entrenamiento de otros modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| OOD-3 Mean Typed F1 | 0,76813 |
| OOD Agent-PII 2026 Typed F1 (trazas Phi-4-mini) | 0,9251 |
| OOD Yalen Bias Typed F1 | 0,761 |
| OOD BTX24 Turkish Typed F1 | 0,6183 |
| Agent Developer Secrets Typed F1 | 0,9972 |
| Template Hard-Negatives Doc FPR (menor es mejor) | 0,006 |
| OOD Phi-4 Hard-Negatives Doc FPR (menor es mejor) | 0,0073 |
| Long-Context 5.000-Token Needle Recall | 0,9827 |

El autor compara estos resultados con piiranha-v1 (278 M, CC-BY-NC): 0,521 en taxonomía completa y 0,574 en subconjunto de entidades compartidas, frente a los 0,768 de OOD-3 Mean de este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en FP32 (140,7 M de parámetros) y unos 0,3 GB en FP16; la exportación ONNX Gather-INT8 ocupa 256,0 MB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente (RTX 3060, RTX 4090, etc.); en entornos de servidor, A100 o H100 no son necesarias pero funcionan sin problema.
- Cabe en GPU consumer y también en CPU: la exportación ONNX Gather-INT8 alcanza 25,1 ms por inferencia en CPU de 4 hilos con 64 tokens.
- Opciones de despliegue: pipeline de transformers (`token-classification`, `aggregation_strategy="simple"`), ONNX Runtime, transformers.js en navegador, adaptador para Presidio.
- Latencia y throughput: 25,1 ms en CPU de 4 hilos a 64 tokens (ONNX Gather-INT8); no se han publicado cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OOD-3 Mean F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/pii-secrets-guard-small v2.1 | 140,7 M | 8.192 | 0,768 | Apache-2.0 | Hugging Face |
| Tamarillo/pii-secrets-guard-base v2.1 | 307,6 M | no disponible | 0,787 | Apache-2.0 | Hugging Face |
| Tamarillo/pii-secrets-guard-tiny-en v2.1 | 32,0 M | no disponible | no disponible | Apache-2.0 | Hugging Face |
| piiranha-v1 | 278 M | no disponible | 0,521 (taxonomía completa) / 0,574 (entidades compartidas) | CC-BY-NC-4.0 | Hugging Face |
| wismut/nym-pii-mmbert-base | no disponible | no disponible | 0,824 en OOD Yalen Bias (frente a 0,761 del small) | no disponible | Hugging Face |

El modelo small ofrece un equilibrio entre tamaño y rendimiento: iguala al base en OOD Agent-PII 2026 (0,925 frente a 0,926) y lo supera en OOD Yalen Bias (0,761 frente a 0,733), aunque queda por detrás en OOD BTX24 Turkish (0,618 frente a 0,703), en OOD-3 Mean (0,768 frente a 0,787) y en FPR de hard negatives (0,6 %/0,7 % frente a 0,0 %/0,0 %).

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- Rendimiento inferior al modelo base en turco (0,618 frente a 0,703) y en OOD-3 Mean (0,768 frente a 0,787).
- Tasa de falsos positivos no nula en hard negatives adversariales (0,6 % en plantillas, 0,7 % en trazas benignas de Phi-4-mini), mientras que el modelo base reporta 0,0 %.
- Por detrás de wismut/nym-pii-mmbert-base en el conjunto externo OOD Yalen Bias (0,761 frente a 0,824).
- La model card lista 9 idiomas principales, pero los metadatos del Hub enumeran 23; el rendimiento fuera de los idiomas evaluados (en, turco y datos clínicos en inglés) no está documentado.
- Es un modelo de clasificación de tokens, no generativo: no puede razonar, responder preguntas ni ejecutar acciones; debe combinarse con otros componentes en un pipeline.
- Riesgo de alucinación de entidades en texto ambiguo o con formatos poco frecuentes; se recomienda umbral de confianza y revisión en dominios sensibles.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el cumplimiento normativo (RGPD, HIPAA) derivado del uso del modelo.
- El tamaño del repositorio (5,2 GB) incluye artefactos adicionales (ONNX, etc.); conviene descargar solo los ficheros necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/pii-secrets-guard-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset asociado: https://huggingface.co/datasets/Tamarillo/agent-pii-secrets-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/pii-secrets-guard-demo
- Suite de guardarraíles para agentes: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK y adaptador de Presidio: https://huggingface.co/duoi-bt/tamarillo-g (enlace parcial en la model card; no se dispone de la URL completa)
- Modelo hermano base: https://huggingface.co/Tamarillo/pii-secrets-guard-base
- Modelo hermano tiny: https://huggingface.co/Tamarillo/pii-secrets-guard-tiny-en
- Modelo comparable piiranha-v1: no se proporciona URL en la información disponible
- Modelo comparable wismut/nym-pii-mmbert-base: no se proporciona URL en la información disponible
