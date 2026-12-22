# ProKope-AI/ProKope-Redact-8K

## Resumen

ProKope-Redact-8K es un modelo de extracción de características y etiquetado de tokens (token classification) especializado en detección y redacción de información personal identificable (PII). Lo desarrolla ProKope-AI como un fine-tune de answerdotai/ModernBERT-large, una arquitectura encoder-only de tipo transformer diseñada para contextos largos. El modelo resuelve el problema de localizar entidades sensibles (nombres, direcciones, identificadores financieros, etc.) en documentos de hasta 8.000 tokens, un escenario habitual en pipelines de cumplimiento normativo y anonimización de datos.

Su relevancia radica en combinar la eficiencia de un encoder (sin decodificación autoregresiva) con una ventana de contexto de 8K, lo que permite procesar documentos completos en una sola pasada y con menor coste computacional que un modelo generativo equivalente. Incorpora una cabeza de tipo GlobalPointer, técnica habitual para reconocimiento de entidades con spans solapados o anidados, y se entrenó sobre datasets de PII como nvidia/Nemotron-PII y conjuntos sintéticos de Gretel. El acceso está restringido (gated) y la licencia es propietaria de ProKope.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (ModernBERT-large) con cabeza GlobalPointer |
| Parametros totales | 394.968.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (indicado por el sufijo 8K del nombre) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | prokope-proprietary (licencia "other", acceso gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de answerdotai/ModernBERT-large, un encoder transformer moderno que introduce mejoras sobre BERT clásico: atención con rotary positional embeddings (RoPE), alternancia entre atención local y global, y soporte nativo de secuencias largas. Sobre esa base, ProKope-AI añade una cabeza de token classification basada en GlobalPointer, un mecanismo que modela los spans de entidades como pares inicio-fin en una matriz, lo que facilita detectar entidades solapadas o anidadas frente a un clasificador BIO tradicional.

El entrenamiento se realizó como fine-tuning supervisado sobre datasets de PII: nvidia/Nemotron-PII, gretelai/synthetic_pii_finance_multilingual y gretelai/gretel-pii-masking-en-v1. No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en tareas de etiquetado). Tampoco se documentan innovaciones adicionales como decodificación especulativa, al no ser un modelo generativo.

## Capacidades

- Detección y etiquetado de entidades PII en texto en inglés (nombres, direcciones, identificadores, datos financieros, etc.).
- Redacción/anonimización de documentos: identificación de spans sensibles para su posterior enmascarado.
- Procesamiento de contexto largo (hasta 8K tokens), adecuado para documentos completos sin troceado agresivo.
- Extracción de características (feature-extraction) para pipelines downstream.
- Soporte de spans solapados o anidados gracias a la cabeza GlobalPointer.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Capacidades multilingües: limitadas al inglés según los metadatos.

## Casos de uso

- Anonimización de historiales clínicos o documentos legales: el modelo localiza nombres, direcciones y números de identificación en documentos de hasta 8K tokens, permitiendo enmascararlos antes de almacenarlos o compartirlos con terceros.
- Cumplimiento de RGPD/GDPR en pipelines de datos: integrado como paso previo a la ingesta en data lakes, detecta PII en textos en inglés y marca los spans para su redacción automática.
- Procesamiento de documentos financieros: entrenado parcialmente con datasets financieros sintéticos, es adecuado para localizar números de cuenta, tarjetas o identificadores fiscales en extractos y contratos.
- Preprocesado para entrenamiento de modelos: filtrar o redactar PII de corpus antes de usarlos para fine-tuning de LLMs, reduciendo riesgos legales.
- Enmascarado en logs y telemetría: aplicar el modelo sobre registros de aplicaciones para eliminar datos personales antes de enviarlos a sistemas de observabilidad.
- Auditoría de conjuntos de datos: ejecutar el modelo sobre datasets existentes para cuantificar la presencia de PII y generar informes de exposición.
- Enrutado y clasificación documental: usar las etiquetas de entidades como señal auxiliar para clasificar documentos por sensibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los tags del repositorio mencionan `eval-results`, `piibench` y `pii-zero`, pero no se proporcionan cifras concretas (F1, precisión, recall) en los metadatos accesibles.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~1,6 GB (395M parámetros × 4 bytes); en fp16/bf16: ~0,8 GB; en int8: ~0,4 GB.
- Cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, así como en CPU para cargas por lotes.
- GPU recomendadas para producción de alto throughput: A100, H100 o L40S, aunque el modelo es lo bastante pequeño para no requerirlas.
- Opciones de despliegue: transformers (librería nativa, con `trust_remote_code` por el código custom de la cabeza GlobalPointer), y potencialmente ONNX o TorchScript para servir; no se documenta soporte en vLLM, llama.cpp ni Ollama (no es un modelo generativo).
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un encoder de 395M parámetros con contexto de 8K, se espera un throughput alto en GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProKope-Redact-8K | 395M | 8K | Detección PII (token classification) | Propietaria (gated) | Hugging Face, acceso restringido |
| answerdotai/ModernBERT-large | 395M | 8K | Encoder general (base) | Apache 2.0 | Hugging Face, abierto |
| Microsoft Presidio (basado en spaCy/transformers) | Variable | Depende del backend | Detección PII | MIT | Código abierto |
| Piiranha (modelo PII basado en DeBERTa) | ~180M | 512 | Detección PII | no disponible | Hugging Face |

ProKope-Redact-8K se diferencia de ModernBERT-large por estar especializado en PII y por su cabeza GlobalPointer, a costa de una licencia propietaria y acceso restringido. Frente a soluciones como Presidio, ofrece un modelo único entrenado específicamente para la tarea, aunque con menor flexibilidad de personalización. La comparación con Piiranha es favorable en contexto (8K frente a 512), pero no hay datos de benchmarks para confirmar diferencias de precisión.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre datasets sintéticos y de dominio financiero, puede tener menor cobertura en dominios no representados (por ejemplo, textos médicos o jurídicos específicos).
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la detección de entidades, lo que en un pipeline de redacción puede dejar PII sin enmascarar o enmascarar texto inocuo.
- Limitaciones de idioma: solo inglés; no debe usarse con textos en castellano u otros idiomas sin validación previa.
- Restricciones de licencia: licencia propietaria de ProKope con acceso gated; es necesario aceptar condiciones en Hugging Face y revisar los términos para uso comercial.
- Caveat de producción: requiere `trust_remote_code` por el código custom de la cabeza GlobalPointer, lo que implica auditar el código antes de desplegarlo en entornos sensibles.
- No es un modelo generativo: no puede sustituir a un LLM en tareas de resumen o reescritura; su salida son etiquetas de spans.

## Enlaces

- Hugging Face: https://huggingface.co/ProKope-AI/ProKope-Redact-8K
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Dataset nvidia/Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset gretelai/synthetic_pii_finance_multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Dataset gretelai/gretel-pii-masking-en-v1: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
