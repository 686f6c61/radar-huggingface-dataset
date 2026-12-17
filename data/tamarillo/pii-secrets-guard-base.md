# Tamarillo/pii-secrets-guard-base

## Resumen

Tamarillo/pii-secrets-guard-base (v2.1) es un modelo de clasificación de tokens (token-classification) especializado en detección de información personal identificable (PII), información de salud protegida (PHI) y secretos de desarrollador, como claves API, tokens JWT o cadenas de conexión a bases de datos. Lo desarrolla Tamarillo y está construido sobre el backbone multilingüe jhu-clsp/mmBERT-base, con 307,6 millones de parámetros y una ventana de contexto de 8.192 tokens.

El modelo resuelve un problema concreto de seguridad y DLP (data loss prevention): identificar y etiquetar 21 clases canónicas de entidades sensibles (43 etiquetas BIO) en texto multilingüe, incluyendo trazas de agentes LLM y documentos técnicos. Su relevancia actual radica en que ofrece una licencia Apache-2.0 comercialmente segura como alternativa a piiranha-v1 (CC-BY-NC-4.0), con exportaciones ONNX de paridad exacta y un rendimiento declarado por el autor de 0,787 de F1 tipado medio en OOD-3 y 0,0 % de falsos positivos en 637 documentos adversarios de negativos duros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForTokenClassification (43 etiquetas BIO, 21 clases canonicas) |
| Parametros totales | 307.563.307 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | FP32, FP16, Gather-INT8 (exportaciones ONNX con paridad 1.0000) |
| Idiomas soportados | en, de, fr, es, it, pt, nl, pl, sv, cs, ro, tr, fi, da, el, ru, uk, ja, zh, ko, ar, hi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32, FP16, Gather-INT8) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura ModernBERT para clasificación de tokens, con atención RoPE multilingüe y contexto de 8.192 tokens, sobre el backbone jhu-clsp/mmBERT-base. No requiere `trust_remote_code`, lo que simplifica su integración en pipelines estándar de transformers y ONNX Runtime.

El entrenamiento se realizó con destilación de ensamblado dual de profesores (Born-Again Dual-Teacher Ensemble Distillation) a partir de las versiones base v2 y small v2 del propio autor, combinada con exclusión de knowledge distillation en negativos duros nítidos (Crisp Hard-Negative KD Exclusion), pérdida Foreground Soft-Dice sobre spans y pérdida NER marginalizada por etiquetas parciales. El dataset asociado es Tamarillo/agent-pii-secrets-2026 (Apache-2.0). La model card no detalla el número exacto de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Detección y etiquetado de 21 clases canónicas de entidades: PERSON, EMAIL, PHONE, STREET_ADDRESS, DATE_OF_BIRTH, SSN_TAX_ID, GOV_ID, CREDIT_CARD, BANK_ACCOUNT_IBAN, IP_ADDRESS, URL_SENSITIVE, USERNAME, PASSWORD, API_KEY, CLOUD_CREDENTIAL, JWT_BEARER_TOKEN, PRIVATE_KEY, DB_CONNECTION_STRING, MEDICAL_RECORD_ID, LICENSE_PLATE y ORGANIZATION_INTERNAL.
- Detección de secretos de desarrollador (claves API, JWT, claves SSH/privadas, URIs de bases de datos) con F1 tipado declarado de 0,967 en Agent Secrets.
- Clasificación de tokens multilingüe en 23 idiomas, con especial rendimiento declarado en inglés y turco.
- Procesamiento de contexto largo de hasta 5.000 tokens en una sola pasada con recall de 0,9947.
- Baja tasa de falsos positivos en negativos duros adversariales (0,0 % en 637 documentos).
- Exportaciones ONNX con paridad exacta para despliegue en CPU y navegador (WASM).
- Integración con Presidio mediante adaptador open source (tamarillo-guardrails).
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso por sí mismo; se usa como componente de guardrails.

## Casos de uso

- Protección de datos en pipelines de agentes LLM: el modelo puede filtrar entradas y salidas de agentes para redactar PII y secretos antes de enviarlos a APIs externas, gracias a su ventana de 8.192 tokens y su recall de 0,9947 en contexto de 5.000 tokens.
- DLP en repositorios de código y logs: detecta claves API, tokens JWT y cadenas de conexión en texto técnico, con 0,0 % de falsos positivos en 500 documentos de plantillas, UUID y hashes, lo que reduce alertas ruidosas en CI/CD.
- Cumplimiento RGPD en atención al cliente: etiqueta nombres, correos, teléfonos y direcciones en conversaciones multi-turno en español, francés, alemán, italiano y portugués antes de almacenar o analizar los transcripts.
- Anonimización de historiales clínicos: detecta MEDICAL_RECORD_ID, fechas de nacimiento y datos identificativos en textos clínicos multilingües, con F1 de 0,733 en el conjunto OOD Yalen Bias de dominio clínico.
- Guardrails en navegador: las exportaciones ONNX FP16 (587,1 MB) e INT8 permiten ejecutar la detección en cliente vía WASM, útil para formularios web que no deben enviar datos sensibles al servidor.
- Enmascaramiento previo a fine-tuning: como paso de preprocesado en datasets de entrenamiento para eliminar PII y secretos antes de compartir corpus con terceros.
- Monitorización de trazas de agentes: detecta secretos filtrados en trazas generadas por modelos como Phi-4-mini (F1 de 0,926 en OOD Agent-PII 2026), adecuado para auditoría de sistemas agénticos en producción.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Metrica | Valor |
|---|---|
| OOD-3 Mean Typed F1 | 0,78723 |
| OOD Agent-PII 2026 Typed F1 | 0,92590 |
| OOD Yalen Bias Typed F1 | 0,73300 |
| OOD BTX24 Turkish Typed F1 | 0,70280 |
| Template Hard-Negatives Doc FPR | 0,00000 |
| OOD Phi-4 Hard-Negatives Doc FPR | 0,00000 |
| Long-Context 5.000-Token Needle Recall | 0,99470 |

La model card menciona además, sin incluirlos en el model-index: Gretel Multilingual 0,802, Agent Secrets 0,967 y comparativas frente a piiranha-v1 (0,521 en taxonomía completa; 0,574 en subconjunto compartido) y wismut/nym-pii-mmbert-base (0,824 en OOD Yalen Bias, donde este modelo obtiene 0,733).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en FP32, 0,6 GB en FP16 y 0,6 GB en INT8 (según tamaños de exportación ONNX declarados).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 sin problemas.
- Cabe en GPU de consumo y en CPU: la exportación Gather-INT8 reporta 51,5 ms en CPU de 4 hilos a 64 tokens.
- Opciones de despliegue: transformers, ONNX Runtime (CPU/GPU/WASM), integración con Presidio vía tamarillo-guardrails. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un modelo de clasificación de tokens).
- Throughput: no disponible más allá del dato de 51,5 ms por secuencia de 64 tokens en CPU INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OOD-3 Mean F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/pii-secrets-guard-base v2.1 | 307,6M | 8.192 | 0,787 | Apache-2.0 | Hugging Face, ONNX |
| piiranha-v1 | no disponible | 256/512 | 0,521 (taxonomia completa) | CC-BY-NC-4.0 | Hugging Face |
| wismut/nym-pii-mmbert-base | no disponible | no disponible | 0,824 en OOD Yalen Bias | no disponible | Hugging Face |
| Tamarillo/pii-secrets-guard-small v2 | 140,7M | no disponible | 0,983 en Agent Secrets | Apache-2.0 | Hugging Face |

El modelo destaca por su licencia permisiva frente a piiranha-v1 y por su contexto de 8.192 tokens frente a los 256/512 tokens de las alternativas citadas. Queda por detrás de wismut/nym-pii-mmbert-base en OOD Yalen Bias (0,733 frente a 0,824) y de su hermano small v2 en secretos sintéticos.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados en el model-index; conviene reproducirlos antes de decisiones críticas.
- Rendimiento inferior a alternativas en OOD Yalen Bias (0,733 frente a 0,824 de wismut/nym-pii-mmbert-base) y en BTX24 Turkish (0,703), lo que sugiere menor robustez fuera de dominio en textos clínicos y turcos.
- Es un modelo de clasificación de tokens, no generativo: no razona, no sigue instrucciones ni ejecuta tool calling.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede haber falsos positivos o negativos en entidades ambiguas; la model card reporta 0,0 % de FPR en sus propios conjuntos adversariales, no en datos arbitrarios.
- Cobertura idiomática declarada de 23 idiomas, pero la evaluación pública se centra en inglés y turco; el rendimiento en el resto no está cuantificado.
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo base jhu-clsp/mmBERT-base debe verificarse por separado.
- El tamaño del repositorio (11,4 GB) incluye múltiples exportaciones; el despliegue debe seleccionar solo el formato necesario.
- No se detalla la composición completa del dataset de entrenamiento, lo que dificulta auditar sesgos potenciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/pii-secrets-guard-base
- Backbone: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset: https://huggingface.co/datasets/Tamarillo/agent-pii-secrets-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/pii-secrets-guard-demo
- Suite de guardrails: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK y adaptador Presidio: https://github.com/duoi-bt/tamarillo-guardrails
