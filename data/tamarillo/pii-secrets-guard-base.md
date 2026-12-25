# Tamarillo/pii-secrets-guard-base

## Resumen

Tamarillo/pii-secrets-guard-base es un modelo encoder de 307,6 millones de parametros especializado en deteccion y redaccion de informacion personal (PII), informacion de salud protegida (PHI) y secretos de desarrollador (API keys, tokens, credenciales) en texto multilingue. Lo desarrolla Tamarillo y esta construido sobre jhu-clsp/mmBERT-base, un encoder multilingue de la familia ModernBERT, con una ventana de contexto de 8.192 tokens y salida de etiquetado de tokens (token classification) en 21 clases de entidades.

El modelo resuelve un problema concreto de seguridad y cumplimiento (DLP, data loss prevention): identificar y enmascarar datos sensibles antes de que un texto llegue a un LLM, a un log o a un sistema externo. Su relevancia actual radica en que combina deteccion de PII y de secretos de desarrollo en un unico encoder ligero, con licencia Apache-2.0, exportacion a ONNX y una tasa declarada de falsos positivos del 0,0% sobre 637 documentos benignos adversariales, lo que reduce el coste de integracion en pipelines de guardrails.

La ficha se basa en los metadatos publicados en el Hub y en la model card del autor; los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo `verified: false`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo ModernBERT (base: jhu-clsp/mmBERT-base) |
| Parametros totales | 307.563.307 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | ONNX FP16 (587,1 MB), ONNX Gather-INT8 (611,5 MB); pesos safetensors en el repo |
| Idiomas soportados | en, de, fr, es, it, pt, nl, pl, sv, cs, ro, tr, fi, da, el, ru, uk, ja, zh, ko, ar, hi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia ModernBERT, derivado de jhu-clsp/mmBERT-base, adaptado a una tarea de etiquetado de tokens con 21 clases de entidades (PII, PHI y secretos de desarrollador). Al ser un encoder bidireccional y no un modelo generativo, la inferencia es de una sola pasada, sin decodificacion autoregresiva, lo que explica las latencias bajas declaradas (51,5 ms en CPU de 4 hilos con INT8 para 64 tokens). La ventana de 8.192 tokens permite analizar documentos largos en una unica pasada sin trocear, y la model card declara un 99,47% de recall en una prueba de aguja en 5.000 tokens.

Los datos de entrenamiento provienen de varios conjuntos publicos y propietarios: Tamarillo/agent-pii-secrets-2026, nvidia/Nemotron-PII, nvidia/Nemotron-PII-Japan, gretelai/gretel-pii-masking-en-v1, gretelai/synthetic_pii_finance_multilingual y Wismut/nym-pii-multilingual-data. La model card no detalla el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO (en un encoder de clasificacion de tokens estos metodos no son habituales; no se indica ningun procedimiento de ajuste por preferencias). Tampoco se especifican hiperparametros de entrenamiento ni la estrategia de aumento de datos mas alla de los conjuntos listados.

## Capacidades

- Deteccion y redaccion de 21 clases de PII, PHI y secretos de desarrollador en texto multilingue.
- Etiquetado de tokens (NER) con spans tipados, apto para enmascarado in-place (por ejemplo, sustitucion por `[PERSON]`, `[EMAIL_ADDRESS]`, `[API_KEY]`).
- Soporte de 23 idiomas segun los metadatos del Hub, con especial atencion a turco, japones y lenguas europeas.
- Procesamiento de contexto largo de hasta 8.192 tokens en una sola pasada.
- Exportacion ONNX con paridad de tokens declarada del 100,0% frente a PyTorch, y cuantizacion INT8 para CPU.
- Integracion con Microsoft Presidio como reconocedor personalizado.
- Integracion con el SDK tamarillo-guardrails (pipeline MCPGuardrailPipeline) para guardrails de seguridad en flujos con LLM.
- No es un modelo generativo: no produce texto, no razona de forma autonoma y no soporta tool calling ni agentes multi-paso por si mismo.

## Casos de uso

- Enmascarado previo a LLM en produccion: el modelo se ejecuta como paso previo al envio de prompts a un modelo generativo, sustituyendo PII y secretos por etiquetas para evitar fugas de datos a terceros; la ventana de 8.192 tokens permite procesar prompts largos sin trocear.
- Guardrails de agentes y herramientas MCP: el SDK tamarillo-guardrails expone un pipeline que combina deteccion de PII, inyeccion y phishing; el modelo actua como capa de deteccion de PII y secretos en las entradas y salidas de herramientas.
- Saneamiento de logs y trazas: antes de persistir logs de aplicacion o de agentes, el modelo detecta credenciales y datos personales y permite redactarlos, reduciendo el riesgo de exposicion en sistemas de observabilidad.
- Cumplimiento RGPD y DLP en documentos: analisis de documentos de hasta 8.192 tokens para localizar y anonimizar datos personales antes de archivarlos o compartirlos entre sistemas.
- Deteccion de secretos en codigo y configuraciones: identificacion de API keys, tokens y credenciales en texto libre o en salidas de herramientas, util en revisiones de codigo y en pipelines de CI/CD.
- Presidio drop-in para pipelines existentes: sustitucion del reconocedor de PII de Microsoft Presidio por este modelo en despliegues ya basados en Presidio, sin cambiar la arquitectura del pipeline.
- Inferencia en el navegador o en CPU sin GPU: la exportacion ONNX INT8 con 51,5 ms por 64 tokens en CPU de 4 hilos permite ejecutar la deteccion en entornos sin acelerador, incluida una demo WASM en el navegador (con el modelo compacto tiny-en).

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| OOD-3 Mean Typed F1 | 0,78723 |
| OOD Agent-PII 2026 Typed F1 | 0,9259 |
| OOD Yalen Bias Typed F1 | 0,733 |
| OOD BTX24 Turkish Typed F1 | 0,7028 |
| Template Hard-Negatives Doc FPR (menor es mejor) | 0,0 |
| OOD Phi-4 Hard-Negatives Doc FPR (menor es mejor) | 0,0 |
| Long-Context 5.000-Token Needle Recall | 0,9947 |

El conjunto de evaluacion OOD-3 combina OOD Agent-PII 2026 (generado de forma cruzada con Phi-4-mini), Yalen Bias y BTX24 Turkish. No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de etiquetado de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en FP16 (pesos de 307,6M parametros) y alrededor de 0,3-0,6 GB en INT8; el repo completo ocupa 11,4 GB por incluir multiples formatos y artefactos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU de portatil ejecuta la inferencia con holgura.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider, con cuantizacion INT8), PyTorch con transformers (`pipeline` de token-classification), SDK tamarillo-guardrails, Microsoft Presidio como reconocedor, y demo WASM en navegador con el modelo tiny-en.
- Latencia y throughput declarados: 51,5 ms en CPU de 4 hilos con ONNX Gather-INT8 para 64 tokens; paridad de tokens del 100,0% frente a PyTorch. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/pii-secrets-guard-base | 307,6M | 8.192 | PII + secretos, 21 clases, 23 idiomas | Apache-2.0 | Hugging Face, ONNX, PyPI |
| Microsoft Presidio (reconocedores por defecto) | no disponible | no disponible | PII basada en reglas y NER | MIT (proyecto) | PyPI, open source |
| Modelos NER genericos (p. ej. basados en BERT multilingue) | variable | 512 tipico | NER general, no especifico de PII/secretos | variable | Hugging Face |

No se dispone en la informacion proporcionada de comparativas numericas frente a alternativas concretas de deteccion de PII o secretos; la comparativa anterior es cualitativa. La ventaja diferencial declarada por el autor es la combinacion de PII, PHI y secretos en un unico encoder con contexto de 8.192 tokens y FPR declarado del 0,0% en documentos benignos adversariales.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`); deben tratarse como orientativos hasta una evaluacion independiente.
- El rendimiento en turco (0,7028 de F1 tipado) y en el conjunto Yalen Bias (0,733) es notablemente inferior al de OOD Agent-PII 2026 (0,9259), lo que sugiere degradacion en dominios o idiomas menos representados.
- Al ser un modelo discriminativo de etiquetado de tokens, no genera explicaciones ni texto; cualquier flujo que requiera razonamiento o generacion necesita un LLM adicional.
- La model card no detalla sesgos conocidos ni analisis de errores por clase de entidad; no hay informacion sobre sesgos por idioma, genero o etnia.
- El contexto maximo es de 8.192 tokens; documentos mas largos requieren troceado, con el riesgo de partir entidades en los bordes.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base (jhu-clsp/mmBERT-base) y los datasets de entrenamiento tienen sus propias condiciones que conviene revisar antes de un despliegue en produccion.
- El repo ocupa 11,4 GB por incluir multiples formatos; en despliegues reales conviene descargar solo el artefacto ONNX o los pesos necesarios.
- La deteccion de secretos puede verse afectada por formatos de credenciales no vistos en entrenamiento; no se documenta cobertura exhaustiva de proveedores.
- No se indica si el modelo ha sido evaluado para robustez frente a ataques de evasion (ofuscacion de PII, unicode homoglifos), un riesgo relevante en entornos adversariales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/pii-secrets-guard-base
- Demo WASM en navegador: https://huggingface.co/spaces/Tamarillo/pii-secrets-guard-demo
- SDK en PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset Tamarillo/agent-pii-secrets-2026: https://huggingface.co/datasets/Tamarillo/agent-pii-secrets-2026
- Dataset nvidia/Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset nvidia/Nemotron-PII-Japan: https://huggingface.co/datasets/nvidia/Nemotron-PII-Japan
- Dataset gretelai/gretel-pii-masking-en-v1: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Dataset gretelai/synthetic_pii_finance_multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Dataset Wismut/nym-pii-multilingual-data: https://huggingface.co/datasets/Wismut/nym-pii-multilingual-data

Nota: los resultados de la busqueda web sobre "Tamarillo" corresponden a la fruta y no son relevantes para esta ficha.
