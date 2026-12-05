# Tamarillo/pii-secrets-guard-tiny-en

## Resumen

Tamarillo/pii-secrets-guard-tiny-en es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII), información de salud protegida (PHI) y secretos de desarrollador en entornos de agentes de IA. Lo desarrolla Tamarillo y se publica bajo licencia Apache-2.0. La versión 2 del modelo emplea una arquitectura ModernBert de tipo encoder con 32,05 millones de parámetros, derivada de jhu-clsp/ettin-encoder-32m, y está diseñada para funcionar en el borde (edge) y en el navegador mediante ONNX y transformers.js, sin necesidad de `trust_remote_code`.

El modelo resuelve un problema concreto de seguridad en producción: la filtración accidental de datos sensibles (correos, teléfonos, direcciones, claves API, URIs de bases de datos, tokens de acceso) en las trazas y prompts de agentes de IA. Clasifica 21 clases canónicas de PII, PHI y secretos en una sola pasada forward, con una ventana de contexto de 7.999 tokens, lo que permite analizar documentos y logs completos sin truncar.

Su relevancia actual radica en que combina un tamaño muy reducido (32M de parámetros, repositorio de 0,7 GB) con un rendimiento declarado notable en detección de secretos de agente (F1 de 0,957 en la clase agent_secrets) y una tasa de falsos positivos baja en negativos duros (2,0% de FPR a nivel de documento en código limpio, UUID y hashes Git). Esto lo hace adecuado como capa de guardrails (DLP) en pipelines de agentes y en aplicaciones web sin depender de GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBert (encoder transformer), basada en jhu-clsp/ettin-encoder-32m |
| Parámetros totales | 32.047.531 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 7.999 tokens |
| Tipos de cuantización | FP16 (ONNX, 61,3 MB); el repositorio incluye safetensors y ONNX; no se detallan otras cuantizaciones en la información disponible |
| Idiomas soportados | inglés (en); incluye código y logs |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model_fp16.onnx) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBert, inicializado desde jhu-clsp/ettin-encoder-32m (32M de parámetros). Se utiliza como clasificador de tokens con etiquetado BIO para 21 clases canónicas de PII, PHI y secretos. La inferencia estándar se realiza con `AutoModelForTokenClassification` y `attn_implementation="eager"` para garantizar paridad numérica exacta con las exportaciones ONNX; en GPU puede usarse SDPA o FlashAttention para mayor throughput.

El entrenamiento combina tres conjuntos de datos: Tamarillo/agent-pii-secrets-2026 (corpus propio de spans exactos, Apache-2.0), nvidia/Nemotron-PII y gretelai/gretel-pii-masking-en-v1. La innovación técnica destacada es una función de pérdida NER con marginalización de etiquetas parciales (Partial-Label Marginalized NER Loss), que elimina conflictos de etiquetas entre datasets y reduce falsos negativos. La model card no detalla el número total de tokens de entrenamiento ni si hubo RLHF o DPO; esos datos no están disponibles.

## Capacidades

- Detección de PII: personas, correos, teléfonos, direcciones, fechas de nacimiento, números de registro médico (MRN) y otras clases canónicas.
- Detección de PHI: información de salud protegida en textos clínicos y trazas de agentes.
- Detección de secretos de desarrollador y agente: claves API (por ejemplo, OPENAI_API_KEY), URIs de bases de datos con credenciales, tokens de acceso, IPs y otros identificadores.
- Clasificación de tokens con etiquetado BIO y 21 clases canónicas en una sola pasada forward.
- Soporte de contexto largo de 7.999 tokens, adecuado para documentos y logs extensos.
- Manejo de negativos duros: placeholders, UUIDs y hashes Git SHA para reducir falsos positivos.
- Integración con Microsoft Presidio mediante mapeo de entidades.
- Despliegue en navegador vía transformers.js (WASM) y en CPU vía ONNX Runtime sin PyTorch.
- Capacidades multilingües: limitadas al inglés (en), con código y logs.
- No se documentan capacidades de tool calling, agentes multi-step, visión ni audio; el modelo es exclusivamente un clasificador de tokens.

## Casos de uso

- Guardrails en tiempo de ejecución de agentes de IA: el modelo se inserta en el pipeline del agente para inspeccionar prompts, respuestas y trazas antes de enviarlas a un LLM externo, detectando PII y secretos con contexto de 7.999 tokens y una sola pasada forward.
- DLP en navegador: mediante transformers.js y ONNX FP16 (61,3 MB), se puede ejecutar la detección de PII directamente en el cliente antes de enviar formularios o mensajes a un servidor, evitando fugas de datos en el origen.
- Redacción automática de logs y trazas: en pipelines de observabilidad, el modelo identifica claves API, URIs con credenciales e IPs en logs de producción para enmascararlos antes de almacenarlos o enviarlos a sistemas de terceros.
- Cumplimiento y auditoría de datos: integrado con Microsoft Presidio, permite anonimizar datasets y documentos para cumplir con RGPD u otras normativas, aprovechando el mapeo de 21 clases canónicas.
- Protección de datos clínicos: detección de PHI (nombres de pacientes, MRN, fechas de nacimiento) en textos clínicos y trazas de agentes sanitarios, con contexto suficiente para documentos completos.
- Filtrado en pipelines de CI/CD: análisis de commits, variables de entorno y artefactos para detectar secretos hardcodeados antes de publicar, con FPR bajo en hashes Git SHA y UUIDs.
- Enmascaramiento en aplicaciones de atención al cliente: detección de correos y teléfonos en conversaciones multi-turno antes de persistir el historial, reduciendo el riesgo de exposición de datos personales.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| Strictly OOD 2026 Agent-Trace PII & Secrets (Phi-4-mini) | Typed Span F1 | 0,764 |
| Strictly OOD Narrative Bias PII (YalenLabs) | Typed Span F1 | 0,5427 |
| Strictly OOD Turkish Privacy PII (BTX24) | Typed Span F1 | 0,2744 |
| Media de las 3 suites OOD | Typed Span F1 | 0,527 (v1: 0,464) |
| Clase agent_secrets (21 clases) | F1 | 0,957 (v1: 0,886) |
| FPR en negativos duros (código limpio, UUID, Git SHA) | FPR por documento | 2,0% (0,7% en trazas benignas OOD de Phi-4-mini) |
| Recall de aguja (needle) a 5.000 tokens | Recall | 98,6% |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo FP16 ONNX ocupa 61,3 MB, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU con ONNX Runtime. En GPU, cualquier modelo consumer (RTX 3060 o superior) es más que suficiente; A100/H100 no son necesarios.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales e incluso en entornos sin GPU.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (CPU/edge), transformers.js (navegador/Node.js, WASM), Microsoft Presidio.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el modelo está diseñado para ser "ultra-rápido" en edge y navegador, pero no se publican cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Las alternativas habituales en detección de PII (como los modelos de la familia Presidio o clasificadores NER genéricos) no se comparan numéricamente en la model card. Por tanto, la comparativa cuantitativa se indica como no disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tamarillo/pii-secrets-guard-tiny-en | 32,05M | 7.999 tokens | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado principalmente en inglés; el rendimiento en otros idiomas es bajo (F1 de 0,2744 en el conjunto turco OOD), por lo que no es adecuado para detección multilingüe sin ajuste.
- Riesgo de alucinación: como clasificador de tokens, no genera texto, pero puede producir falsos positivos y falsos negativos; la tasa de FPR declarada es del 2,0% en negativos duros, y el recall no es perfecto.
- Limitaciones de contexto: la ventana es de 7.999 tokens; textos más largos deben truncarse o dividirse, lo que puede perder entidades en los extremos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribución; no se documentan restricciones adicionales.
- Caveats para producción: los benchmarks son declarados por el autor y no están verificados de forma independiente; el rendimiento en dominios OOD (especialmente no ingleses) es limitado; se recomienda validar con datos propios antes de desplegar en producción.
- El modelo no es un LLM: no genera texto ni razona; es exclusivamente un clasificador de tokens para detección de PII y secretos.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/pii-secrets-guard-tiny-en
- Dataset propio: https://huggingface.co/datasets/Tamarillo/agent-pii-secrets-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/pii-secrets-guard-demo
- Suite de guardrails: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Gretel PII masking: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Dataset de auditoría de sesgos YalenLabs: https://huggingface.co/datasets/YalenLabs/yalen-pii-ner-bias-audit
- Dataset turco de privacidad: https://huggingface.co/datasets/BTX24/turkish-privacy-pii-ner
