# Tamarillo/pii-secrets-guard-base

## Resumen

Tamarillo/pii-secrets-guard-base es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII), datos de salud protegidos (PHI) y secretos de desarrollador en el contexto de agentes de IA. Lo desarrolla Tamarillo y se distribuye bajo licencia Apache-2.0. Resuelve un problema concreto de seguridad: la fuga de datos sensibles en trazas de agentes, prompts y logs, actuando como capa de guardrail o DLP (data loss prevention) en tiempo de ejecución.

La versión v2 es un clasificador de 307,5 millones de parámetros construido sobre jhu-clsp/mmBERT-base, con una ventana de contexto de 8.192 tokens y soporte para más de 22 idiomas. Detecta 21 clases canónicas de PII, PHI y secretos en una sola pasada forward, sin generación autoregresiva, lo que reduce latencia y evita el riesgo de alucinación típico de los modelos generativos usados como filtros.

Su relevancia actual radica en que está pensado específicamente para el ecosistema de agentes (MCP, tool calling, pipelines de CI/CD) y para despliegues ligeros: exporta a ONNX, funciona con Transformers.js en el navegador y es compatible como drop-in con Microsoft Presidio. La v2 mejora de forma notable la generalización fuera de distribución (OOD) y la precisión sobre negativos difíciles como UUID, hashes Git o placeholders.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-base) para token classification |
| Parametros totales | 307.563.307 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | ONNX cuantizado (model_quantized.onnx); FP16 en variantes ligeras; safetensors en precisión completa |
| Idiomas soportados | en, de, fr, es, it, pt, nl, pl, sv, cs, ro, tr, fi, da, el, ru, uk, ja, zh, ko, ar, hi (22+) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (incluye versión cuantizada) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT (mmBERT-base), adaptado a la tarea de token classification con una cabeza de etiquetado por token. No emplea generación autoregresiva: produce directamente una etiqueta por token en una sola pasada forward, lo que lo hace adecuado para filtrado de alto rendimiento en tiempo real. La ventana de 8.192 tokens permite procesar trazas de agente y documentos largos sin truncar.

El entrenamiento combina varios corpus: el dataset propio Tamarillo/agent-pii-secrets-2026 (corpus Apache-2.0 de spans exactos), nvidia/Nemotron-PII y Nemotron-PII-Japan, gretelai/gretel-pii-masking-en-v1, gretelai/synthetic_pii_finance_multilingual y Wismut/nym-pii-multilingual-data. La innovación técnica destacada en la model card es una "Partial-Label Marginalized NER Loss" que elimina conflictos de etiquetas entre datasets (falsos negativos cruzados) y mejora la generalización OOD. Se reporta también un ajuste específico para mantener baja la tasa de falsos positivos en negativos difíciles (código limpio, UUID, hashes Git, placeholders).

## Capacidades

- Detección de 21 clases canónicas de PII, PHI y secretos de desarrollador en una sola pasada forward.
- Detección de secretos de agente y desarrollador (claves de API, URIs de base de datos con credenciales, tokens) con F1 de 0,957 en la clase agent_secrets según la model card.
- Clasificación multilingüe en más de 22 idiomas, incluidos turco, japonés, chino, coreano, árabe, hindi y ruso.
- Manejo de contexto largo de hasta 8.192 tokens, apto para trazas de agente y documentos extensos.
- Baja tasa de falsos positivos sobre negativos difíciles: 0,2 % de FPR a nivel de documento en código limpio/UUID/Git-SHA y 0,7 % en trazas benignas estrictamente OOD.
- Recuperación (recall) del 99,3 % en la tarea "needle" a 5.000 tokens.
- Compatibilidad con Microsoft Presidio como componente drop-in.
- Exportación a ONNX y ejecución en navegador vía Transformers.js (WebAssembly).
- No soporta tool calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.

## Casos de uso

- Guardrail de agentes de IA en producción: se intercala en el pipeline del agente para etiquetar y bloquear PII y secretos antes de que salgan del sistema, aprovechando la ventana de 8.192 tokens para cubrir trazas completas.
- DLP en logs y telemetría: se ejecuta sobre logs de aplicaciones y trazas de agentes para detectar credenciales, URIs con contraseña e IPs internas antes de almacenarlos o exportarlos.
- Enmascaramiento previo a envío a LLM de terceros: se usa como filtro de entrada para redactar PII antes de reenviar prompts a APIs externas, con la baja tasa de falsos positivos para no degradar el texto útil.
- Integración en CI/CD: se aplica sobre commits, mensajes y artefactos para detectar secretos filtrados (claves de API, tokens) antes de publicar, con soporte para hashes Git y UUID como negativos para evitar ruido.
- Cumplimiento normativo (GDPR, HIPAA): se emplea para auditar y clasificar datos personales y de salud en repositorios y bases documentales multilingües, aprovechando el soporte de más de 22 idiomas.
- Despliegue en el navegador o en el edge: mediante ONNX y Transformers.js se ejecuta localmente en el cliente para redactar PII en formularios o chats sin enviar datos a un servidor.
- Enmascaramiento en datos financieros sintéticos: se usa sobre datasets como gretel-pii-masking para validar y anonimizar registros antes de compartirlos con equipos de analítica.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre conjuntos estrictamente OOD, métrica Typed Span F1:

| Suite OOD | Dataset | Typed Span F1 |
|---|---|---|
| Agent-Trace PII & Secrets (Phi-4-mini) | Tamarillo/agent-pii-secrets-2026 (phi4_ood_test) | 0,9019 |
| Narrative Bias PII (YalenLabs) | YalenLabs/yalen-pii-ner-bias-audit | 0,7889 |
| Turkish Privacy PII (BTX24) | BTX24/turkish-privacy-pii-ner | 0,5943 |

Datos adicionales reportados en la model card (declarados por el autor): media de F1 en las tres suites OOD de 0,762 en v2 frente a 0,636 en v1; F1 de la clase agent_secrets de 0,957 (frente a 0,937 en v1); FPR a nivel de documento del 0,2 % en negativos difíciles y del 0,7 % en trazas benignas OOD; recall del 99,3 % a 5.000 tokens.

## Requisitos de hardware

- Inferencia en CPU: viable con el export ONNX cuantizado (model_quantized.onnx), sin necesidad de GPU.
- VRAM estimada: en FP16, aproximadamente 0,6 GB para los pesos (307 M de parámetros); en FP32, alrededor de 1,2 GB. El uso real depende del tamaño de lote y de la longitud de secuencia (hasta 8.192 tokens).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente; para alto throughput, A100 o H100 con SDPA/FlashAttention.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM en FP16.
- Opciones de despliegue: transformers (AutoModelForTokenClassification), ONNX Runtime (CPU/edge), Transformers.js (navegador/Node.js), Microsoft Presidio como componente.
- Latencia y throughput: no disponibles de forma numérica en la información proporcionada; al ser un encoder de una sola pasada y 307 M de parámetros, se espera latencia baja en CPU y alta en GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| Tamarillo/pii-secrets-guard-base | 307,6 M | 8.192 | Token classification (PII/secretos) | Apache-2.0 | Multilingüe 22+, ONNX, Presidio |
| Microsoft Presidio (analyzer por defecto) | no disponible (basado en modelos NER pequeños) | no disponible | Detección de PII | MIT | Compatible como drop-in; el modelo de Tamarillo puede sustituir su analyzer |
| Modelos NER genéricos (p. ej. basados en BERT/XLM-R) | 100-500 M típicamente | 512 típicamente | NER general | variable | No especializados en secretos de agente ni en contexto largo |

No se dispone de comparativas numéricas publicadas frente a alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- El rendimiento OOD en turco es notablemente inferior (F1 0,5943) que en inglés o en la suite de agente; conviene validar por idioma antes de producción.
- Es un clasificador, no un generador: no razona, no sigue instrucciones ni soporta tool calling.
- Riesgo de falsos negativos en formatos de secreto no vistos durante el entrenamiento; la detección de secretos debe combinarse con otras capas (escaneo de secretos, reglas).
- La tasa de falsos positivos, aunque baja, no es nula; en código limpio se reporta 0,2 % a nivel de documento, lo que puede requerir umbrales ajustados.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las licencias de los datasets de entrenamiento subyacentes para usos derivados.
- La información sobre latencia y throughput en producción no está disponible; habría que medirla en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/pii-secrets-guard-base
- Dataset propio: https://huggingface.co/datasets/Tamarillo/agent-pii-secrets-2026
- Demo en navegador (WASM ONNX): https://huggingface.co/spaces/Tamarillo/pii-secrets-guard-demo
- Suite de guardrails: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Nemotron-PII-Japan: https://huggingface.co/datasets/nvidia/Nemotron-PII-Japan
- Dataset Gretel PII masking: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Dataset Gretel PII finance multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Dataset Wismut nym PII multilingual: https://huggingface.co/datasets/Wismut/nym-pii-multilingual-data
