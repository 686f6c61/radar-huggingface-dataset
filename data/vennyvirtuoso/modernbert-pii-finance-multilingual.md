# vennyvirtuoso/modernbert-pii-finance-multilingual

## Resumen

modernbert-pii-finance-multilingual es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en documentos financieros multilingües. Lo desarrolla el usuario vennyvirtuoso y se construye mediante fine-tuning del checkpoint answerdotai/ModernBERT-base, un transformer encoder de 149,6 millones de parámetros con atención eficiente y contexto extendido. El modelo resuelve un problema concreto: identificar y etiquetar 59 tipos de entidades sensibles (nombres, SSN, IBAN, números de ruta bancaria, fechas, importes, etc.) en textos de dominios financieros en inglés, español, francés y alemán.

Su relevancia práctica radica en que ofrece una alternativa ligera y de licencia permisiva (Apache 2.0) para pipelines de cumplimiento normativo (GDPR, CCPA, PCI-DSS, HIPAA) y anonimización previa a indexación. Frente a soluciones basadas en LLM generativos, un encoder de 150M parámetros permite inferencia de alta velocidad (184 muestras por segundo en el split de test reportado) y despliegue en CPU o GPU de gama media, lo que reduce costes operativos en entornos de producción con grandes volúmenes de documentos.

El modelo se entrenó sobre el dataset sintético gretelai/synthetic_pii_finance_multilingual y declara un F1 de 0,8833 en el split de test retenido, con precisión de 0,8935 y recall de 0,8733. La model card enfatiza la evaluación sobre grupos disjuntos para garantizar generalización fuera de distribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base), clasificación de tokens |
| Parametros totales | 149.650.235 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base ModernBERT-base soporta hasta 8192 tokens) |
| Tipos de cuantizacion | no disponible (entrenado en bfloat16/fp16; compatible con cuantización estándar de transformers/ONNX) |
| Idiomas soportados | inglés, español, francés, alemán (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-base, un transformer encoder que incorpora innovaciones como atención lineal (alternando capas de atención local y global), rotary positional embeddings (RoPE) y un contexto nativo de hasta 8192 tokens. Sobre esta base se aplicó un fine-tuning para clasificación de tokens con 59 etiquetas de entidades PII financieras, usando precisión mixta (bfloat16/fp16) y tres épocas de entrenamiento según los metadatos de evaluación.

El dataset de entrenamiento es gretelai/synthetic_pii_finance_multilingual, un corpus sintético multilingüe orientado a dominios financieros. La model card no detalla el número exacto de tokens de entrenamiento ni la composición por idioma, pero sí indica que la evaluación se realizó sobre splits de test disjuntos a nivel de grupo para evitar fuga de datos. No se menciona el uso de RLHF ni DPO, algo esperable en un modelo discriminativo de clasificación.

## Capacidades

- Detección y etiquetado de 59 tipos de entidades PII financieras, incluyendo nombres de personas, SSN, IBAN, números de ruta bancaria, fechas, importes monetarios y otros identificadores sensibles.
- Clasificación de tokens a nivel de documento con agregación de entidades mediante `aggregation_strategy="simple"` en el pipeline de transformers.
- Procesamiento multilingüe en inglés, español, francés y alemán.
- Inferencia de alta velocidad: 184,05 muestras por segundo y 5,89 pasos por segundo en el split de test reportado.
- Integración con el ecosistema Hugging Face: transformers, sentence-transformers, peft y pipelines estándar.
- Compatibilidad con exportación a ONNX Runtime y despliegue en Triton Inference Server.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni modo thinking. Su función es exclusivamente extractiva.

## Casos de uso

- Escaneo de cumplimiento GDPR/CCPA en repositorios documentales: el modelo recorre lotes de documentos financieros y etiqueta cada entidad PII para generar informes de exposición de datos antes de auditorías regulatorias.
- Anonimización previa a indexación en motores de búsqueda internos: se ejecuta el clasificador sobre cada documento y se enmascaran las entidades detectadas (nombres, IBAN, SSN) antes de enviar el texto a un índice o a un LLM de resumen, reduciendo el riesgo de fuga.
- Redacción en tiempo real de transcripciones de atención al cliente: integrado en un microservicio con ONNX Runtime, procesa cada turno de conversación y sustituye identificadores sensibles por tokens genéricos antes del almacenamiento.
- Extracción estructurada de campos en facturas y registros de transacciones: combinado con reglas de post-proceso, permite poblar bases de datos con IBAN, números de ruta y fechas detectados en documentos escaneados mediante OCR.
- Cumplimiento PCI-DSS en logs de pasarelas de pago: filtra números de tarjeta y datos de titular en logs antes de su retención, usando el modelo como etapa de pre-procesamiento en pipelines de observabilidad.
- Pre-procesamiento para pipelines de LLM en banca: actúa como filtro de sanitización antes de enviar documentos a un modelo generativo, de modo que el LLM nunca reciba PII en claro.
- Evaluación de riesgo en due diligence financiera: detecta y clasifica identificadores en contratos y estados de cuenta multilingües para alimentar sistemas de revisión documental.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el split de test retenido:

| Metrica | Valor |
|---|---|
| test_loss | 0,0559 |
| test_precision | 0,8935 |
| test_recall | 0,8733 |
| test_f1 | 0,8833 |
| test_accuracy | 0,9830 |
| test_runtime | 5,4332 |
| test_samples_per_second | 184,0540 |
| test_steps_per_second | 5,8900 |
| epoch | 3,0000 |

No se han publicado comparaciones directas con otros modelos de detección de PII en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,3 GB para los pesos (149,6M parámetros × 2 bytes), más overhead de activaciones y batches; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente; para alto throughput en servidor, A100 o H100 permiten batches grandes, aunque el modelo no las requiere.
- Cabe en GPU consumer y también en CPU: con ONNX Runtime se obtienen latencias bajas en CPU para microservicios.
- Opciones de despliegue: pipeline de token-classification de transformers (PyTorch), ONNX Runtime, Triton Inference Server, y exportación estándar a sentence-transformers/peft.
- Throughput reportado: 184,05 muestras por segundo en el entorno de evaluación del autor (hardware no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-pii-finance-multilingual | 149,6M | no disponible (base: 8192) | Clasificación de tokens PII (59 entidades, 4 idiomas) | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base | 149,6M | 8192 | Encoder base sin fine-tuning para PII | Apache 2.0 | Hugging Face |
| Modelos NER genéricos (p. ej. bert-base-NER) | ~110M | 512 | NER de 4 entidades (PER, LOC, ORG, MISC) | Varía | Hugging Face |

La comparación con alternativas específicas de PII financiero multilingüe no está disponible en la información proporcionada. Frente al checkpoint base sin adaptar, la model card afirma mejoras sustanciales en precisión y recall, pero no aporta cifras del baseline.

## Limitaciones y advertencias

- El modelo se entrenó sobre datos sintéticos (gretelai/synthetic_pii_finance_multilingual), por lo que su generalización a documentos reales con ruido OCR, formatos atípicos o jerga local no está validada en la información disponible.
- El recall de 0,8733 implica que aproximadamente un 13% de las entidades PII del test no se detectan; en contextos de cumplimiento estricto esto exige capas adicionales de verificación.
- No se detalla la composición por idioma del dataset; el rendimiento puede variar entre inglés, español, francés y alemán.
- Riesgo de alucinación bajo en un modelo extractivo, pero puede producir falsos positivos en cadenas numéricas ambiguas (fechas, importes, identificadores parciales).
- Sesgos potenciales no documentados: al entrenar con datos sintéticos, la distribución de nombres y formatos puede no reflejar la diversidad real de poblaciones.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar que el dataset de entrenamiento (gretelai) no imponga restricciones adicionales.
- No es un modelo generativo: no debe usarse para tareas de razonamiento, resumen o generación de texto.
- El contexto máximo efectivo no se especifica en la model card; se hereda del base (8192 tokens), pero no se confirma que el fine-tuning lo preserve.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vennyvirtuoso/modernbert-pii-finance-multilingual
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset de entrenamiento: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Documentación del pipeline de token classification: https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.TokenClassificationPipeline
- ONNX Runtime: https://github.com/microsoft/onnxruntime
- Triton Inference Server: https://github.com/triton-inference-server/server
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
