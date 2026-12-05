# Tamarillo/pii-secrets-guard-small

## Resumen

Tamarillo/pii-secrets-guard-small es un modelo de clasificación de tokens (token-classification) especializado en la detección de información personal identificable (PII), datos de salud protegidos (PHI) y secretos de desarrollador y de agentes de IA. Lo desarrolla Tamarillo y se publica bajo licencia Apache-2.0. Su función es actuar como capa de prevención de fuga de datos (DLP) y guardarraíl en tiempo de ejecución para agentes de IA, pipelines de CI/CD y aplicaciones que procesan texto sensible.

La versión 2 es un modelo destilado de 140.658.091 parámetros construido sobre jhu-clsp/mmBERT-small, con una ventana de contexto de 8.192 tokens y soporte declarado para más de 22 idiomas. Detecta 21 clases canónicas de PII, PHI y secretos en una sola pasada forward, sin necesidad de `trust_remote_code`, y se distribuye también en formato ONNX y para Transformers.js, lo que permite despliegues en CPU, edge y navegador.

Su relevancia actual radica en el auge de los agentes de IA que manejan credenciales y datos de usuario: el modelo ofrece una barrera determinista y ligera (apta para CPU) que complementa a los LLM generativos, con mejoras notables en generalización fuera de distribución (OOD) respecto a la versión 1 y con una tasa de falsos positivos declarada del 2,0 % sobre negativos duros como UUID o hashes Git.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-small) |
| Parametros totales | 140.658.091 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`); FP16 para variantes ligeras; safetensors en precisión completa |
| Idiomas soportados | en, de, fr, es, it, pt, nl, pl, sv, cs, ro, tr, fi, da, el, ru, uk, ja, zh, ko, ar, hi (22 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX, Transformers.js (WASM) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT (familia mmBERT-small de JHU-CLSP) configurado para clasificación de tokens con 21 clases de entidad más la clase `O`. Emplea atención estándar (se recomienda `attn_implementation="eager"` para paridad numérica exacta con los exports ONNX, aunque en GPU puede usarse SDPA o FlashAttention para mayor throughput). No requiere código remoto personalizado.

El entrenamiento combina varios corpus: el dataset propio Tamarillo/agent-pii-secrets-2026 (corpus Apache-2.0 de spans exactos orientado a trazas de agentes), nvidia/Nemotron-PII y Nemotron-PII-Japan, gretelai/gretel-pii-masking-en-v1, gretelai/synthetic_pii_finance_multilingual y Wismut/nym-pii-multilingual-data. La innovación técnica declarada es una función de pérdida NER con marginalización de etiquetas parciales (Partial-Label Marginalized NER Loss) que elimina conflictos de etiquetas falsos negativos entre datasets. No se especifica en la información disponible el número total de tokens de entrenamiento ni si hubo RLHF o DPO (no aplicable habitualmente en token-classification).

## Capacidades

- Detección de 21 clases canónicas de PII, PHI y secretos de desarrollador/agente en una sola pasada forward.
- Reconocimiento de entidades como nombres, correos, teléfonos, direcciones, identificadores médicos (MRN), IPs, URIs de base de datos y claves de API (por ejemplo, claves con prefijo `sk-proj-`).
- Detección de secretos de agente y credenciales embebidas en texto, con F1 declarado de 0,983 en la clase `agent_secrets`.
- Clasificación multilingüe en 22 idiomas, incluidos español, alemán, francés, turco, japonés, chino, coreano, árabe e hindi.
- Manejo de contexto largo de hasta 8.192 tokens, adecuado para trazas de agente y logs.
- Capacidad de distinguir negativos duros (UUID, hashes Git SHA, placeholders como `your-api-key-here`) con una tasa declarada de falsos positivos del 2,0 %.
- Despliegue en CPU sin PyTorch mediante ONNX Runtime y en navegador/Node.js mediante Transformers.js.
- Integración directa con Microsoft Presidio como reemplazo drop-in.
- No es un modelo generativo: no produce texto, razonamiento, código ni matemáticas; su salida son etiquetas por token.
- No se declara soporte de tool calling ni de agentes multi-step por parte del propio modelo (es un componente de guardarraíl, no un agente).

## Casos de uso

- Guardarraíl DLP en agentes de IA: interceptar la salida o entrada del agente antes de enviarla a un LLM externo y enmascarar correos, claves de API o datos de salud, aprovechando el contexto de 8.192 tokens para trazas completas.
- Sanitización de logs y trazas de producción: procesar líneas de log con URIs de base de datos, IPs y credenciales embebidas (por ejemplo, `postgresql://usuario:password@host`) antes de almacenarlas o enviarlas a un SIEM.
- Cumplimiento RGPD y HIPAA: detección previa al almacenamiento de PII y PHI en bases de datos o datasets de analítica, con clasificación por tipo de entidad para aplicar políticas de retención diferenciadas.
- Integración en pipelines CI/CD: escanear commits, mensajes y artefactos en busca de secretos (claves de API, tokens) antes de fusionar, con la ventaja de distinguir hashes Git SHA legítimos de secretos reales.
- Enmascaramiento en atención al cliente: preprocesar conversaciones multi-turno para redactar datos personales antes de pasarlas a un modelo generativo o a un sistema de ticketing.
- Despliegue en navegador o edge: usar la variante ONNX/Transformers.js para redactar PII en el cliente (formularios, chats) sin enviar datos a un servidor, reduciendo exposición.
- Sustitución de Presidio en entornos con requisitos de latencia: al ser un modelo de 141M ejecutable en CPU, puede reemplazar analizadores basados en reglas o modelos mayores en flujos de redacción de alto volumen.

## Benchmarks y rendimiento

Resultados declarados por el autor (Typed Span F1, no verificados de forma independiente):

| Evaluación | Dataset | F1 v2 | F1 v1 |
|---|---|---|---|
| Strictly OOD 2026 Agent-Trace PII & Secrets (Phi-4-mini) | Tamarillo/agent-pii-secrets-2026 (phi4_ood_test) | 0,914 | 0,683 |
| Strictly OOD Narrative Bias PII (YalenLabs) | YalenLabs/yalen-pii-ner-bias-audit | 0,7324 | 0,712 |
| Strictly OOD Turkish Privacy PII (BTX24) | BTX24/turkish-privacy-pii-ner | 0,6048 | 0,516 |
| Media de las tres suites OOD | — | 0,750 | 0,637 |

Datos adicionales declarados en la model card: F1 de 0,983 en la clase `agent_secrets` (21 clases), tasa de falsos positivos de documento del 2,0 % en negativos duros (0,7 % en trazas benignas OOD de Phi-4-mini) y recall de aguja del 99,5 % a 5.000 tokens. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible (no aplicables a un modelo de token-classification).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 141M de parámetros (aproximadamente 0,56 GB de pesos más activaciones); en ONNX cuantizado, del orden de 150-200 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en A100, H100, RTX 4090, RTX 3090 y GPUs de gama media. El modelo está optimizado para CPU.
- Cabe en cualquier GPU consumer e incluso en CPU y en navegador (variante ONNX/Transformers.js).
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (CPU/edge), Transformers.js (WASM en navegador/Node.js), Microsoft Presidio como reemplazo drop-in. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a token-classification encoder).
- Latencia y throughput: no disponibles de forma numérica en la información proporcionada; el autor declara recall del 99,5 % a 5.000 tokens, lo que sugiere viabilidad en contextos largos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Tamarillo/pii-secrets-guard-small v2 | 141M | 8.192 | 22 | Apache-2.0 | PII + PHI + secretos de agente |
| Tamarillo/pii-secrets-guard-tiny-en | no disponible (61,3 MB FP16) | no disponible | en | no disponible en la información | Variante ligera para navegador |
| Microsoft Presidio (analizadores) | basado en reglas + modelos | no aplicable | varios | MIT (herramienta) | Framework de redacción, no modelo único |
| Modelos NER genéricos (p. ej. BERT-base NER) | ~110M | 512 | normalmente en | variable | NER general, sin clases de secretos |

La comparativa con alternativas de la misma categoría es limitada: no se dispone en la información proporcionada de datos de rendimiento de Presidio ni de otros detectores de PII directamente comparables. La ventaja diferencial declarada frente a la v1 es la mejora de la media OOD de 0,637 a 0,750 y del F1 de secretos de 0,889 a 0,983.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El rendimiento OOD en turco es notablemente inferior (F1 0,6048) frente al resto de suites; el soporte multilingüe es desigual según el idioma.
- Es un modelo de clasificación de tokens, no generativo: no razona, no genera código ni responde preguntas; debe combinarse con otros componentes.
- Riesgo de falsos negativos en PII o secretos con formatos novedosos no vistos en entrenamiento; la tasa de falsos positivos declarada (2,0 %) implica que parte del tráfico legítimo puede redactarse incorrectamente.
- La ventana de 8.192 tokens implica truncamiento en documentos más largos, con posible pérdida de entidades en los extremos.
- Licencia Apache-2.0 permite uso comercial, pero el usuario debe validar el cumplimiento normativo (RGPD, HIPAA) en su contexto; el modelo no garantiza por sí solo el cumplimiento.
- No se dispone de información sobre sesgos demográficos o lingüísticos más allá de la suite de auditoría de sesgo narrativo (F1 0,7324), que sugiere margen de mejora.
- La información sobre latencia y throughput en producción no está disponible; conviene medirla en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/pii-secrets-guard-small
- Dataset propio: https://huggingface.co/datasets/Tamarillo/agent-pii-secrets-2026
- Demo en navegador (WASM ONNX): https://huggingface.co/spaces/Tamarillo/pii-secrets-guard-demo
- Suite de guardarraíles para agentes: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Nemotron-PII-Japan: https://huggingface.co/datasets/nvidia/Nemotron-PII-Japan
- Dataset Gretel PII masking: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Dataset Gretel synthetic PII finance multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Dataset nym-pii-multilingual: https://huggingface.co/datasets/Wismut/nym-pii-multilingual-data
