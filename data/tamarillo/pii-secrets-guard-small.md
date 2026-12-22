# Tamarillo/pii-secrets-guard-small

## Resumen

Tamarillo/pii-secrets-guard-small (v2.1) es un modelo de clasificación de tokens (token-classification) de 140,7 millones de parámetros especializado en la detección de información personal identificable (PII), información de salud protegida (PHI) y secretos de desarrollador en texto. Lo publica Tamarillo bajo licencia Apache-2.0, con un enfoque explícito de sustitución comercialmente segura frente a alternativas con licencia CC-BY-NC como piiranha-v1.

El modelo se construye sobre el backbone multilingüe jhu-clsp/mmBERT-small (140,7 M de parámetros, contexto de 8.192 tokens con RoPE) y expone 43 etiquetas BIO que cubren 21 clases canónicas de entidad, desde PERSON, EMAIL o SSN_TAX_ID hasta API_KEY, JWT_BEARER_TOKEN, PRIVATE_KEY o DB_CONNECTION_STRING. Su relevancia actual radica en que combina detección de PII clásica con detección de secretos de código en un único modelo pequeño, apto para guardarraíles de agentes, pipelines DLP y despliegue en navegador vía ONNX/transformers.js.

La versión v2.1 se obtuvo mediante destilación de ensamblado de dos profesores (0,5 × base_v2.1 + 0,5 × small_v2.0) con exclusión de falsos negativos duros en la destilación y pérdida Soft-Dice de spans, lo que reduce drásticamente los falsos positivos sobre negativos adversariales (código de plantilla, UUID, SHA, marcadores de posición).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForTokenClassification (backbone jhu-clsp/mmBERT-small, RoPE multilingüe) |
| Parametros totales | 140.658.091 (~140,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (backbone); recall medido a 5.000 tokens del 98,27 % |
| Tipos de cuantizacion | ONNX Gather-INT8 (exportación verificada, 256,0 MB); FP16 (32,0 M en el hermano tiny); otras cuantizaciones no disponibles |
| Idiomas soportados | en, de, fr, es, it, nl, pt, ja, tr, multilingual (metadatos Hub amplían a pl, sv, cs, ro, fi, da, el, ru, uk, zh, ko, ar, hi) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT para clasificación de tokens, con 43 etiquetas BIO que representan 21 clases canónicas: PERSON, EMAIL, PHONE, STREET_ADDRESS, DATE_OF_BIRTH, SSN_TAX_ID, GOV_ID, CREDIT_CARD, BANK_ACCOUNT_IBAN, IP_ADDRESS, URL_SENSITIVE, USERNAME, PASSWORD, API_KEY, CLOUD_CREDENTIAL, JWT_BEARER_TOKEN, PRIVATE_KEY, DB_CONNECTION_STRING, MEDICAL_RECORD_ID, LICENSE_PLATE y ORGANIZATION_INTERNAL. No requiere trust_remote_code.

El entrenamiento de la v2.1 parte del modelo base jhu-clsp/mmBERT-small y aplica una destilación de ensamblado de dos profesores con warm-start (0,5 × base_v2.1 + 0,5 × small_v2.0), exclusión de negativos duros en la destilación (Crisp Hard-Negative KD Exclusion) y una pérdida Foreground Soft-Dice sobre spans. El conjunto de datos asociado es Tamarillo/agent-pii-secrets-2026 (Apache-2.0). Los detalles sobre número exacto de tokens de entrenamiento y composición del dataset no están disponibles en la información proporcionada.

## Capacidades

- Detección de entidades nombradas (NER) para PII y PHI en 21 clases canónicas con etiquetado BIO de 43 etiquetas.
- Detección de secretos de desarrollador: claves de API, credenciales de nube, tokens JWT, claves privadas, cadenas de conexión a bases de datos, contraseñas y nombres de usuario.
- Clasificación de tokens a nivel de span con agregación configurable (por ejemplo, aggregation_strategy="simple").
- Capacidad multilingüe: entrenado y evaluado en inglés, alemán, francés, español, italiano, neerlandés, portugués, japonés y turco, con cobertura adicional de idiomas en metadatos.
- Contexto largo: ventana de 8.192 tokens del backbone y recall del 98,27 % en agujas a 5.000 tokens.
- Exportación ONNX con cuantización Gather-INT8 para inferencia en CPU y en navegador (transformers.js).
- Integración con Presidio mediante adaptador (según la model card).
- No dispone de tool calling, modo de razonamiento ni capacidades de generación de texto: es un modelo discriminativo de etiquetado de tokens.

## Casos de uso

- Guardarraíl de entrada/salida en agentes LLM: el modelo escanea trazas de agente antes de enviarlas a un proveedor externo y redacta PII y secretos; su F1 de 0,925 en OOD Agent-PII 2026 (trazas generadas por Phi-4-mini) lo hace adecuado para este escenario.
- DLP en pipelines de código y CI/CD: detecta API_KEY, PRIVATE_KEY, JWT_BEARER_TOKEN y DB_CONNECTION_STRING en logs y diffs; el F1 de 0,997 en Agent Secrets y un FPR de 0,6 % en negativos duros de plantilla reducen el ruido en revisiones automáticas.
- Redacción de documentos clínicos y administrativos: identifica MEDICAL_RECORD_ID, DATE_OF_BIRTH, SSN_TAX_ID y STREET_ADDRESS en historiales antes de almacenarlos o compartirlos; su F1 de 0,761 en OOD Yalen Bias (PII clínica/conversacional externa) respalda este uso.
- Cumplimiento RGPD en atención al cliente: anonimiza conversaciones multi-turno con PERSON, EMAIL, PHONE y BANK_ACCOUNT_IBAN antes de persistirlas en sistemas de análisis.
- Inferencia en navegador para formularios y chats: la exportación ONNX Gather-INT8 (256 MB, 25,1 ms en CPU de 4 hilos a 64 tokens) permite ejecutar la detección en cliente sin enviar datos al servidor.
- Procesamiento de contratos y correos largos: con contexto de 8.192 tokens y recall del 98,27 % a 5.000 tokens, puede analizar documentos extensos en una sola pasada sin troceado agresivo.
- Enriquecimiento de datos para entrenamiento: etiquetado automático de PII en corpus multilingües (es, de, fr, it, nl, pt, ja, tr) para construir datasets anonimizados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, verified: false) en el model-index:

| Metrica | Valor |
|---|---|
| OOD-3 Mean Typed F1 | 0,76813 |
| OOD Agent-PII 2026 Typed F1 | 0,92510 |
| OOD Yalen Bias Typed F1 | 0,76100 |
| OOD BTX24 Turkish Typed F1 | 0,61830 |
| Agent Developer Secrets Typed F1 | 0,99720 |
| Template Hard-Negatives Doc FPR (menor es mejor) | 0,00600 |
| OOD Phi-4 Hard-Negatives Doc FPR (menor es mejor) | 0,00730 |
| Long-Context 5,000-Token Needle Recall | 0,98270 |

La model card reporta además comparaciones con modelos de la misma familia y con alternativas: piiranha-v1 (278 M, CC-BY-NC) obtiene 0,521 en taxonomía completa y 0,574 en subconjunto compartido; Tamarillo/pii-secrets-guard-base v2.1 (307,6 M) obtiene 0,787 en OOD-3 Mean, 0,703 en BTX24 Turkish y FPR de 0,0 % en negativos duros; wismut/nym-pii-mmbert-base obtiene 0,824 en OOD Yalen Bias.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,3 GB de pesos (140,7 M de parámetros), más overhead de activaciones y batch; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes o baja latencia, cualquier GPU consumer (RTX 3060 o superior) es suficiente. No se necesita A100 ni H100.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 1-2 GB de VRAM libre; también en CPU.
- Opciones de despliegue: pipeline de transformers (transformers>=4.48.0), ONNX Runtime (exportación Gather-INT8 verificada), transformers.js para navegador, y adaptador para Presidio.
- Latencia y throughput: 25,1 ms en CPU de 4 hilos con ONNX Gather-INT8 a 64 tokens (dato del autor). Throughput para secuencias largas y GPUs no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OOD-3 Mean F1 | Licencia | Notas |
|---|---|---|---|---|---|
| Tamarillo/pii-secrets-guard-small v2.1 | 140,7 M | 8.192 | 0,768 | Apache-2.0 | 21 clases PII + secretos, ONNX/transformers.js |
| Tamarillo/pii-secrets-guard-base v2.1 | 307,6 M | 8.192 | 0,787 | Apache-2.0 | Mejor en turco (0,703) y FPR 0,0 %; mayor coste |
| Tamarillo/pii-secrets-guard-tiny-en | 32,0 M | no disponible | no disponible | Apache-2.0 | Solo inglés, 61,3 MB FP16 para WASM |
| piiranha-v1 | 278 M | no disponible | 0,521 (taxonomía completa) | CC-BY-NC-4.0 | No apto para uso comercial |
| wismut/nym-pii-mmbert-base | no disponible | no disponible | 0,824 en OOD Yalen Bias | no disponible | Mejor en PII clínica externa |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados (verified: false); conviene reproducirlos en el dominio propio antes de producción.
- Rendimiento inferior en turco externo (BTX24 Turkish F1 de 0,618 frente a 0,703 del modelo base de 307,6 M); si el turco es crítico, el modelo base es preferible.
- FPR de 0,6 % y 0,7 % en negativos duros de plantilla y trazas benignas de Phi-4-mini, frente a 0,0 % del modelo base; en volúmenes muy altos de código o logs puede generar falsos positivos residuales.
- Por debajo de wismut/nym-pii-mmbert-base en PII clínica externa (0,761 frente a 0,824 en OOD Yalen Bias).
- Es un modelo discriminativo de etiquetado de tokens: no genera texto, no razona ni soporta tool calling; debe combinarse con un LLM si se necesita redacción o decisión.
- La cobertura de idiomas declarada en metadatos (más de 20) es más amplia que la evaluada en benchmarks (en, tr y conjuntos externos); el rendimiento en idiomas no evaluados es incierto.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en spans ambiguos (por ejemplo, números que podrían ser teléfonos o identificadores).
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas; el dataset asociado también es Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/pii-secrets-guard-small
- Backbone: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset: https://huggingface.co/datasets/Tamarillo/agent-pii-secrets-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/pii-secrets-guard-demo
- Suite de guardarraíles: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- Modelos hermanos: https://huggingface.co/Tamarillo/pii-secrets-guard-base y https://huggingface.co/Tamarillo/pii-secrets-guard-tiny-en
- Los resultados de búsqueda web devueltos corresponden a la fruta tamarillo (Solanum betaceum) y no son relevantes para este modelo.
