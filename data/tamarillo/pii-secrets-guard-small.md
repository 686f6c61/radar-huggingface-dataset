# Tamarillo/pii-secrets-guard-small

## Resumen

Tamarillo/pii-secrets-guard-small es un modelo de clasificación de tokens orientado a la detección y redacción de información personal (PII), datos de salud (PHI) y secretos de desarrollador en texto multilingüe. Lo publica la organización Tamarillo bajo licencia Apache-2.0 y se distribuye para su uso con `transformers`, ONNX y `transformers.js`, con el preprocesado y la integración orientados a frameworks de gobernanza como Microsoft Presidio y pipelines de tipo MCP.

El modelo se construye sobre `jhu-clsp/mmBERT-small` (arquitectura ModernBERT multilingüe) y cuenta con 140.658.091 parámetros de pesos. Detecta 21 clases de entidades en textos de hasta 8.192 tokens y está optimizado para despliegue en CPU: el autor declara una latencia de 25,1 ms con 64 tokens en 4 hilos y un artefacto ONNX Gather-INT8 de 256,0 MB. Cubre 22 idiomas, entre ellos inglés, alemán, francés, español, italiano, neerlandés, portugués, japonés, turco, ruso, árabe, hindi, chino y coreano.

Su relevancia actual estriba en el uso de guardarraíles para agentes y aplicaciones con LLM: filtrar PII y credenciales antes de enviar texto a un modelo de terceros o antes de registrar logs. El autor declara un F1 de 0,997 en detección de secretos de desarrollador y tasas de falsos positivos por documento del 0,6 % y del 0,7 % en conjuntos de negativos difíciles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT multilingüe (base `jhu-clsp/mmBERT-small`), clasificación de tokens |
| Parametros totales | 140.658.091 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8.192 tokens según el autor; los ejemplos usan `max_length=2048` |
| Tipos de cuantizacion | ONNX Gather-INT8 (`onnx/model_quantized.onnx`, 256,0 MB); pesos safetensors en el repositorio |
| Idiomas soportados | 22: en, de, fr, es, it, nl, pt, pl, sv, cs, ro, tr, fi, da, el, ru, uk, ja, zh, ko, ar, hi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX; compatible con transformers.js (WASM) |

## Arquitectura y entrenamiento

El modelo es un encoder de tipo ModernBERT multilingüe afinado para etiquetado de secuencias (NER) con esquema BIO. Parte de `jhu-clsp/mmBERT-small`, un modelo de 140 millones de parámetros que sirve de base para clasificación de tokens en 22 idiomas. La cabecera de clasificación emite etiquetas `B-`/`I-`/`O` por token, lo que permite reconstruir entidades por rangos de offsets. El repositorio incluye artefactos ONNX con cuantización Gather-INT8 para inferencia sin PyTorch y exportaciones compatibles con `transformers.js`, además de no requerir `trust_remote_code`.

El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO; al tratarse de un modelo de NER, lo habitual es entrenamiento supervisado con pérdida de entropía cruzada por token. Los conjuntos de datos declarados en la model card son `Tamarillo/agent-pii-secrets-2026`, `nvidia/Nemotron-PII`, `nvidia/Nemotron-PII-Japan`, `gretelai/gretel-pii-masking-en-v1`, `gretelai/synthetic_pii_finance_multilingual` y `Wismut/nym-pii-multilingual-data`. El autor publica además resultados de evaluación fuera de dominio sobre un conjunto OOD-3 que combina Agent-PII 2026 (generado con Phi-4-mini), Yalen Bias y BTX24 en turco.

## Capacidades

- Detección y redacción de 21 clases de PII, PHI y secretos de desarrollador en texto multilingüe.
- Clasificación de tokens con etiquetas BIO y extracción de entidades por offsets, apta para sustitución por marcadores (por ejemplo, `[PERSON]`, `[EMAIL_ADDRESS]`, `[API_KEY]`).
- Detección de secretos de desarrollador (claves de API, tokens) con F1 declarado de 0,997 en el conjunto Agent Developer Secrets.
- Procesamiento de documentos largos: recuperación declarada de 0,9827 en una prueba de aguja en 5.000 tokens.
- Multilingüe en 22 idiomas, con datos específicos para japonés y turco.
- Compatible con Microsoft Presidio como detector de sustitución directa.
- Inferencia en CPU (ONNX Runtime) y en navegador vía `transformers.js`/WASM.
- Integración mediante el SDK `tamarillo-guardrails` y pipelines de guardarraíles MCP.
- No dispone de generación de texto, razonamiento generativo ni tool calling: es exclusivamente un modelo de etiquetado.

## Casos de uso

- **Guardarraíl de entrada para agentes y aplicaciones con LLM:** el modelo redacta PII y credenciales antes de que el prompt salga hacia un proveedor externo; su ventana de 8.192 tokens permite cubrir prompts largos con contexto recuperado.
- **Sanitización de logs y telemetría:** aplicar el detector sobre líneas de log y trazas permite enmascarar correos, identificadores y claves antes de almacenarlas o enviarlas a un SIEM, con una tasa declarada de falsos positivos por documento del 0,6 %.
- **Prevención de fuga de secretos en repositorios y pipelines CI/CD:** el F1 de 0,997 declarado en secretos de desarrollador lo hace adecuado para inspeccionar diffs, mensajes de commit o salidas de herramientas antes de publicar artefactos.
- **Cumplimiento RGPD en atención al cliente:** detección y redacción de nombres, direcciones, teléfonos y correos en conversaciones multilingües, con cobertura de los idiomas europeos incluidos en el modelo.
- **Anonimización de documentación clínica:** uso como componente de un pipeline de PHI para revisiones previas a la publicación de historiales o informes, sustituyendo entidades por marcadores neutrales.
- **Procesamiento en el cliente (navegador o dispositivo):** la exportación a `transformers.js` permite redactar texto en el navegador sin enviar los datos al servidor, útil para formularios web y demos interactivas.
- **Evaluación de datos sintéticos y de terceros:** filtrar conjuntos de datos comprados o generados antes de incorporarlos a un entrenamiento, reduciendo el riesgo de PII residual.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index`, no verificados (`verified: false`):

| Metrica | Valor |
|---|---|
| OOD-3 Mean Typed F1 | 0,76813 |
| OOD Agent-PII 2026 Typed F1 | 0,92510 |
| OOD Yalen Bias Typed F1 | 0,76100 |
| OOD BTX24 Turkish Typed F1 | 0,61830 |
| Agent Developer Secrets Typed F1 | 0,99720 |
| Template Hard-Negatives Doc FPR (menor es mejor) | 0,00600 |
| OOD Phi-4 Hard-Negatives Doc FPR (menor es mejor) | 0,00730 |
| Long-Context 5.000-Token Needle Recall | 0,98270 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no aplican a un modelo de clasificación de tokens) en la información disponible.

## Requisitos de hardware

- **Inferencia en CPU:** el autor reporta 25,1 ms con 64 tokens, 4 hilos y el modelo ONNX Gather-INT8; el artefacto cuantizado ocupa 256,0 MB.
- **VRAM en GPU:** no disponible de forma explícita; con 140,7 millones de parámetros en fp16 se espera alrededor de 300 MB de pesos, más activaciones, por lo que cabe holgadamente en GPUs de consumo.
- **GPUs recomendadas:** cualquiera con 2 GB o más de VRAM para fp16; A100/H100 solo se justificarían por volumen de peticiones, no por tamaño del modelo.
- **GPU de consumo:** compatible con RTX 3050 o superiores y con Apple Silicon vía MPS; también se ejecuta sin GPU.
- **Opciones de despliegue:** `transformers` (PyTorch), ONNX Runtime (incluido el ejemplo sin PyTorch en la model card), `transformers.js`/WASM en navegador, Microsoft Presidio como detector y el SDK `tamarillo-guardrails`.
- **Latencia y throughput:** latencia declarada de 25,1 ms en CPU para 64 tokens con 4 hilos; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| Tamarillo/pii-secrets-guard-small | 140,7 M | 8.192 tokens | NER multilingüe de PII y secretos | Apache-2.0 | OOD-3 F1 0,768; FPR duro 0,6 % / 0,7 % |
| Microsoft Presidio (detectores base) | No aplica (reglas + modelos) | Configurable | Reglas, diccionarios y NER | MIT | Se puede integrar este modelo como detector |
| Modelos NER de tipo xlm-roberta-base/large | 278 M–560 M | 512 tokens | NER generalista | MIT / Apache-2.0 | No específicos de secretos; sin cuantización INT8 documentada |
| Modelos de PII en inglés tipo GLiNER o DetectPII | 200 M–1 B | Variable | NER zero-shot o específica | Variable | Cobertura multilingüe y de secretos no garantizada |

Las alternativas disponibles no ofrecen cifras comparables directamente en los mismos conjuntos de evaluación (OOD-3, Agent Developer Secrets), por lo que la comparación de rendimiento no está disponible.

## Limitaciones y advertencias

- Los resultados del `model-index` están marcados como `verified: false`: son declarados por el autor y no han sido validados de forma independiente.
- El rendimiento fuera de dominio cae de forma apreciable en algunos idiomas: F1 de 0,6183 en BTX24 turco y 0,761 en Yalen Bias, por debajo del 0,925 de Agent-PII 2026.
- Las tasas de falsos positivos del 0,6 % y del 0,7 % por documento implican que, en corpus de miles de documentos, se producirán redacciones indebidas que conviene revisar por muestreo.
- No se dispone de datos sobre sesgos por demografía, geografía o idioma más allá de las métricas agregadas.
- El modelo no genera texto ni razona: no puede sustituir a un LLM para clasificación semántica fina ni para decidir si una entidad es relevante en contexto.
- Aunque la licencia Apache-2.0 permite uso comercial y modificación, la model card no detalla restricciones derivadas de los conjuntos de datos de entrenamiento (Gretel, NVIDIA, Wismut); conviene revisar sus licencias antes de usos sensibles.
- El repositorio ocupa 5,2 GB por la coexistencia de pesos safetensors, exportaciones ONNX y artefactos auxiliares; describir y desplegar solo el artefacto necesario.
- No se documenta la longitud efectiva de entrenamiento respecto a los 8.192 tokens declarados; el ejemplo de la model card usa `max_length=2048`, por lo que la ventana completa debería validarse en el propio caso de uso.
- La demo pública en Spaces ejecuta un modelo más pequeño (`tiny-en`) en el navegador, no este modelo de 140,7 M.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/pii-secrets-guard-small
- Demostración en navegador (WASM): https://huggingface.co/spaces/Tamarillo/pii-secrets-guard-demo
- SDK en PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Conjunto Tamarillo/agent-pii-secrets-2026: https://huggingface.co/datasets/Tamarillo/agent-pii-secrets-2026
- Conjunto nvidia/Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Conjunto nvidia/Nemotron-PII-Japan: https://huggingface.co/datasets/nvidia/Nemotron-PII-Japan
- Conjunto gretelai/gretel-pii-masking-en-v1: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Conjunto gretelai/synthetic_pii_finance_multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Conjunto Wismut/nym-pii-multilingual-data: https://huggingface.co/datasets/Wismut/nym-pii-multilingual-data
