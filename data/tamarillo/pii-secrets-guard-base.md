# Tamarillo/pii-secrets-guard-base

## Resumen

Tamarillo/pii-secrets-guard-base (v2.1) es un modelo de clasificación de tokens (token classification / NER) especializado en la detección de datos personales identificables (PII), información sanitaria protegida (PHI) y secretos de desarrollador (claves API, JWT, claves privadas SSH, cadenas de conexión a bases de datos) en texto multilingüe. Lo desarrolla Tamarillo y se distribuye bajo licencia Apache-2.0, lo que lo convierte en una alternativa comercialmente segura frente a detectores PII con licencias no comerciales como piiranha-v1 (CC-BY-NC-4.0). El modelo está pensado como componente de capas de prevención de pérdida de datos (DLP) y guardarraíles para agentes de IA.

Arquitectura y tamaño: es un `ModernBertForTokenClassification` con 307,6 millones de parámetros, construido sobre el backbone `jhu-clsp/mmBERT-base` con ventana de contexto de 8.192 tokens y embeddings RoPE multilingües. Etiqueta 43 tags BIO que cubren 21 clases canónicas de entidad (PII, PHI y secretos de desarrollador), sin requerir `trust_remote_code`.

Relevancia: la versión v2.1 se entrena mediante destilación de ensemble con doble profesor (Born-Again Dual-Teacher Ensemble Distillation), exclusión de hard-negatives (Crisp Hard-Negative KD Exclusion) y funciones de pérdida de tipo Soft-Dice y Partial-Label Marginalized NER. Declara el mejor F1 medio tipado en su suite OOD-3 (0,787) y un 0,0 % de falsos positivos en 637 documentos adversarios hard-negative. Su contexto de 8K y sus exportaciones ONNX con paridad 100 % lo hacen apto para despliegue en CPU y navegador, además de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForTokenClassification (backbone jhu-clsp/mmBERT-base, RoPE multilingüe) |
| Parametros totales | 307.563.307 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (evaluado hasta 5.000 tokens con recall del 99,47 %) |
| Tipos de cuantizacion | FP32, FP16 y Gather-INT8 (exportaciones ONNX con paridad 1.0000); cuantizaciones GGUF no documentadas |
| Idiomas soportados | en, de, fr, es, it, nl, pt, ja, tr, y metadatos adicionales: pl, sv, cs, ro, fi, da, el, ru, uk, zh, ko, ar, hi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32, FP16, INT8) |

## Arquitectura y entrenamiento

El modelo parte del backbone encoder `jhu-clsp/mmBERT-base` (307,6 M de parámetros, contexto de 8.192 tokens, RoPE multilingüe) y añade una cabeza de clasificación de tokens con 43 etiquetas BIO que cubren 21 clases canónicas: PERSON, EMAIL, PHONE, STREET_ADDRESS, DATE_OF_BIRTH, SSN_TAX_ID, GOV_ID, CREDIT_CARD, BANK_ACCOUNT_IBAN, IP_ADDRESS, URL_SENSITIVE, USERNAME, PASSWORD, API_KEY, CLOUD_CREDENTIAL, JWT_BEARER_TOKEN, PRIVATE_KEY, DB_CONNECTION_STRING, MEDICAL_RECORD_ID, LICENSE_PLATE y ORGANIZATION_INTERNAL.

El entrenamiento de v2.1 combina varias técnicas declaradas por el autor: destilación de ensemble con doble profesor (Born-Again Dual-Teacher Ensemble Distillation, tomando como profesores `base` v2 y `small` v2), exclusión de hard-negatives en la destilación (Crisp Hard-Negative KD Exclusion), una función de pérdida de span basada en Soft-Dice en primer plano (Foreground Soft-Dice Span Loss) y una pérdida NER marginalizada sobre etiquetas parciales (Partial-Label Marginalized NER Loss). El conjunto de datos de entrenamiento es `Tamarillo/agent-pii-secrets-2026` (Apache-2.0), orientado a trazas de agentes, código y texto multilingüe. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Detección de PII en texto: personas, correos, teléfonos, direcciones, fechas de nacimiento, identificadores fiscales, documentos de identidad, tarjetas de crédito, IBAN, IPs, URLs sensibles, nombres de usuario y matrículas.
- Detección de secretos de desarrollador: claves API, credenciales de nube, tokens JWT bearer, claves privadas SSH, cadenas de conexión a bases de datos y contraseñas.
- Detección de PHI: identificadores de historiales médicos (MEDICAL_RECORD_ID) en texto clínico y conversacional.
- Clasificación tipada de entidades (typed span F1), no solo binaria presencia/ausencia de PII.
- Capacidad multilingüe declarada sobre 23 idiomas, con evaluación externa específica en turco y en textos clínicos/conversacionales.
- Manejo de contexto largo: recall del 99,47 % en la prueba needle de 5.000 tokens en una sola pasada, sin degradación entre 250 y 5.000 tokens.
- Robustez frente a hard-negatives: 0,0 % de falsos positivos a nivel de documento en 637 documentos adversarios (plantillas de código, UUID, SHA, placeholders y trazas benignas de agentes Phi-4-mini).
- Integración con Presidio mediante el adaptador open source `tamarillo-guardrails`.
- Exportaciones ONNX con paridad total (FP32, FP16, INT8) para despliegue en CPU y navegador.
- No soporta tool calling ni generación de texto: es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Guardarraíl de entrada/salida en agentes de IA: filtrar trazas y respuestas de agentes antes de enviarlas a un LLM externo o registrarlas, detectando PII y secretos en texto multilingüe con contexto de hasta 8K tokens en una sola pasada.
- DLP en pipelines de código y CI/CD: escanear diffs, logs de build y ficheros de configuración para detectar claves API, JWT, claves privadas SSH y cadenas de conexión antes de que lleguen a repositorios o artefactos.
- Redacción de documentos antes de compartirlos: pre-anotar entidades PII/PHI para su enmascaramiento en informes, contratos o historiales, aprovechando la clasificación tipada para aplicar políticas de redacción distintas por tipo de entidad.
- Cumplimiento normativo (RGPD, HIPAA): auditoría de corpus y registros para localizar datos personales y sanitarios, con la ventaja de una licencia Apache-2.0 apta para uso comercial.
- Integración en Microsoft Presidio: sustituir el reconocedor NER por defecto por este modelo mediante el adaptador `tamarillo-guardrails`, mejorando la cobertura de secretos de desarrollador y el rendimiento multilingüe.
- Detección en el navegador o en el edge: usar la exportación ONNX INT8 (611,5 MB, 51,5 ms en CPU de 4 hilos a 64 tokens) o el hermano `tiny-en` para filtrar PII localmente sin enviar datos a un servidor.
- Enriquecimiento de datasets para entrenamiento: etiquetar automáticamente PII y secretos en corpus multilingües para construir conjuntos de datos de entrenamiento o de evaluación de guardarraíles.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| OOD-3 Mean (media de las tres suites OOD) | Typed F1 | 0,78723 |
| OOD Agent-PII 2026 (trazas Phi-4-mini no vistas) | Typed F1 | 0,9259 |
| OOD Yalen Bias (clínico/conversacional externo) | Typed F1 | 0,733 |
| OOD BTX24 Turkish (externo estricto) | Typed F1 | 0,7028 |
| Template Hard-Negatives | Doc FPR (menor es mejor) | 0,0 |
| OOD Phi-4 Hard-Negatives | Doc FPR (menor es mejor) | 0,0 |
| Long-Context 5.000 tokens | Needle recall | 0,9947 |

Datos adicionales citados en la model card (fuera del model-index): Gretel Multilingual (held-out ID) 0,802; Agent Secrets 0,967; comparación con piiranha-v1 en OOD-3 (0,521 en taxonomía completa / 0,574 en subconjunto justo de entidades compartidas). El autor reconoce que el modelo queda por detrás de `wismut/nym-pii-mmbert-base` (0,824) y de la versión previa v2 (0,789) en OOD Yalen Bias.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32 el modelo ocupa aproximadamente 1,17 GB (exportación ONNX FP32 de 1.173,8 MB); en FP16 unos 0,59 GB (587,1 MB); en INT8 unos 0,61 GB (611,5 MB).
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en GPUs de datacenter A100/H100 sin problema.
- Inferencia en CPU viable: 51,5 ms con 4 hilos a 64 tokens en la exportación INT8; el hermano `small` declara 24,9 ms INT8 en CPU.
- Despliegue: transformers (PyTorch), ONNX Runtime (FP32/FP16/INT8), integración con Presidio vía `tamarillo-guardrails`. No se documentan opciones específicas para vLLM, TGI ni llama.cpp (no es un modelo generativo, por lo que estos servidores no aplican directamente).
- Throughput estimado: no disponible más allá de la latencia puntual indicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | OOD-3 Mean Typed F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/pii-secrets-guard-base v2.1 | 307,6 M | 8.192 | 0,787 | Apache-2.0 | Hugging Face, ONNX |
| Tamarillo/pii-secrets-guard-small v2 | 140,7 M | no disponible | no disponible (0,983 en Agent Secrets) | Apache-2.0 (según repo) | Hugging Face |
| wismut/nym-pii-mmbert-base | no disponible | no disponible | 0,824 en OOD Yalen Bias (no comparable en OOD-3) | no disponible | Hugging Face |
| piiranha-v1 | no disponible | 256/512 tokens | 0,521 (taxonomía completa) / 0,574 (subconjunto justo) | CC-BY-NC-4.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo demográfico o lingüístico específicos; el rendimiento en turco (0,703) y en textos clínicos Yalen (0,733) es notablemente inferior al de las trazas de agentes sintéticas (0,926).
- Riesgo de alucinación: al ser un modelo discriminativo de etiquetado, no genera texto, pero puede producir falsos positivos o falsos negativos en entidades ambiguas; el 0,0 % de FPR declarado corresponde a conjuntos de hard-negatives concretos y no garantiza ausencia de falsos positivos en dominios no evaluados.
- Limitaciones de contexto: aunque soporta 8.192 tokens, la evaluación needle solo cubre hasta 5.000 tokens; textos más largos requieren chunking con solapamiento y pueden perder entidades en las fronteras.
- Limitaciones de idioma: la evaluación externa se concentra en inglés, turco y un conjunto multilingüe (Gretel); el rendimiento en idiomas como árabe, hindi, coreano o chino no se reporta en la información disponible.
- Licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantías; los benchmarks son declarados por el autor y no verificados de forma independiente.
- Caveat de producción: el modelo es de tipo token-classification y requiere un pipeline de post-procesado (agrupación de spans, umbrales, políticas de redacción) para convertirse en un sistema DLP completo; no sustituye por sí solo una solución de cumplimiento normativo.
- Dependencia del backbone `jhu-clsp/mmBERT-base`: cambios en dicho backbone o en el tokenizador pueden afectar al rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/pii-secrets-guard-base
- Backbone base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/agent-pii-secrets-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/pii-secrets-guard-demo
- Suite de guardarraíles para agentes: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK y adaptador de Presidio: https://github.com/duoi-bt/tamarillo-guardrails
- Modelo hermano tiny: https://huggingface.co/Tamarillo/pii-secrets-guard-tiny-en
- Modelo hermano small: https://huggingface.co/Tamarillo/pii-secrets-guard-small
