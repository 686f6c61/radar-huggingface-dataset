# Tamarillo/pii-secrets-guard-tiny-en

## Resumen

Tamarillo/pii-secrets-guard-tiny-en es un modelo de clasificación de tokens (token-classification) de 32,0 millones de parámetros desarrollado por Tamarillo, especializado en la detección de información personal identificable (PII), datos de salud protegidos (PHI) y secretos de desarrollador o de agentes de IA en texto en inglés y en registros de código. Se construye sobre el encoder jhu-clsp/ettin-encoder-32m y está pensado como guardrail de DLP (data loss prevention) en tiempo de ejecución para agentes de IA, con integración declarada con Microsoft Presidio, ONNX Runtime y Transformers.js.

La versión 2.1 introduce destilación de spans entre tokenizadores distintos (CrossTokSpanKD) y destilación de características en la penúltima capa a partir de un ensamble congelado en bf16, lo que eleva el F1 medio en tres suites estrictamente OOD de 0,527 a 0,677 con solo 32 millones de parámetros. Declara 21 clases canónicas de PII, PHI y secretos, una ventana de contexto de 7.999 tokens y latencias de 9,1 ms en CPU con ONNX FP32 (122,5 MB) o 11,0 ms con ONNX FP16 (61,3 MB) en WASM de navegador.

Su relevancia actual radica en que ofrece detección de secretos y PII con licencia Apache-2.0, sin trust_remote_code y con pesos exportados a ONNX y safetensors, lo que permite desplegarlo en el borde o en el navegador como filtro previo o posterior a las llamadas de un agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder, base jhu-clsp/ettin-encoder-32m) |
| Parametros totales | 32.047.531 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 7.999 tokens |
| Tipos de cuantizacion | FP32 y FP16 (exportaciones ONNX); no se detallan otras |
| Idiomas soportados | en (ingles); nombres en escritura latina |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model_fp16.onnx y variante FP32) |
| Pipeline | token-classification |
| Tarea | Deteccion de PII, PHI y secretos (21 clases) |
| Tamano del repositorio | 1,0 GB |
| Etiquetas de razonamiento | no aplica (modelo de clasificacion, no generativo) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32 millones de parámetros derivado de jhu-clsp/ettin-encoder-32m, con tokenizador BPE de 50K, y se usa como clasificador de tokens con etiquetado de spans tipados. La versión 2.1 añade dos técnicas de destilación: CrossTokSpanKD, que alinea spans mediante puntos medios de caracteres entre tokenizadores incompatibles (el BPE de 50K de Ettin frente al SentencePiece de 256K de mmBERT), y Dual Penultimate Feature-KD, que destila características de la penúltima capa desde un ensamble congelado en bf16 compuesto por un modelo base de 768 dimensiones (peso 0,55) y uno small de 384 dimensiones (peso 0,45); los proyectores se descartan en inferencia, por lo que no añaden coste.

Los datos de entrenamiento provienen de Tamarillo/agent-pii-secrets-2026, nvidia/Nemotron-PII, gretelai/gretel-pii-masking-en-v1, gretelai/synthetic_pii_finance_multilingual y Wismut/nym-pii-multilingual-data, complementados con una porción de diversidad de nombres globales en escritura latina y calibración con negativos duros. El número exacto de tokens de entrenamiento, la composición detallada del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada (el modelo no es generativo, por lo que las técnicas de alineación tipo RLHF no aplican de forma estándar).

## Capacidades

- Detección de PII en inglés: nombres, correos, direcciones, identificadores, datos financieros y de salud (PHI), con 21 clases canónicas.
- Detección de secretos de desarrollador y de agentes: claves de API (por ejemplo OPENAI_API_KEY), URIs de base de datos con credenciales, tokens y cadenas de conexión en registros y código.
- Clasificación de spans tipados (typed span) con etiquetado por tipo de entidad, apta para anonimización o enmascarado posterior.
- Manejo de contexto largo: ventana de 7.999 tokens, con recuperación declarada del 98,8 % en la prueba de aguja a 5.000 tokens.
- Calibración frente a negativos duros: FPR del 0,7 % en negativos duros de Phi-4-mini estrictamente OOD.
- Integración con Microsoft Presidio como reconocedor personalizado.
- Exportación a ONNX Runtime (CPU, sin PyTorch) y a Transformers.js para inferencia en navegador vía WASM.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es un clasificador de tokens.

## Casos de uso

- Guardrail de DLP para agentes de IA: el modelo se ejecuta antes de enviar prompts o después de recibir respuestas para enmascarar PII y secretos; su latencia de 9,1 ms en CPU y su ventana de 7.999 tokens permiten filtrar trazas completas de agente sin añadir un cuello de botella perceptible.
- Detección de fugas de credenciales en registros y código: analiza líneas de log que contienen claves de API, URIs con usuario y contraseña o tokens; su F1 de 0,989 en la clase agent_secrets lo hace adecuado para pipelines de escaneo de repositorios o de telemetría.
- Cumplimiento y anonimización en atención al cliente: identifica nombres, correos e identificadores en transcripciones antes de almacenarlas o reenviarlas a terceros, reduciendo el riesgo de exposición de datos personales.
- Filtrado en el navegador con Transformers.js: al disponer de ONNX FP16 de 61,3 MB, puede ejecutarse en WASM del lado del cliente para enmascarar datos antes de que salgan del dispositivo en formularios o chats web.
- Integración en Microsoft Presidio: se registra como reconocedor de entidades personalizado para ampliar la cobertura de Presidio con secretos de desarrollador y clases específicas de agentes.
- Auditoría de sesgos y evaluación de sesgo narrativo: los benchmarks OOD sobre YalenLabs/yalen-pii-ner-bias-audit permiten usar el modelo como referencia en auditorías de detección de PII en textos narrativos, aunque con F1 de 0,6036.
- Clasificación de datos en pipelines de entrenamiento: detectar y eliminar PII de datasets antes de entrenar modelos, aprovechando la ventana de 7.999 tokens para documentos largos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false` en el model-index):

| Benchmark (tarea OOD) | Metrica | Valor |
|---|---|---|
| Strictly OOD 2026 Agent-Trace PII & Secrets (Phi-4-mini) | Typed Span F1 | 0,8955 |
| Strictly OOD Narrative Bias PII (YalenLabs) | Typed Span F1 | 0,6036 |
| Strictly OOD Turkish Privacy PII (BTX24) | Typed Span F1 | 0,5314 |

El autor declara además un F1 medio en tres suites estrictamente OOD de 0,677 para la v2.1 (frente a 0,527 en la v2), un F1 de 0,989 en la clase agent_secrets, una recuperación del 98,8 % en la prueba de aguja a 5.000 tokens y un FPR del 0,7 % en negativos duros de Phi-4-mini. También indica que supera a piiranha-v1 (0,555) e isotonic-deberta-v3 (0,457) en la media de dos suites OOD de terceros (YalenLabs + BTX24, 0,568). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no ser un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 128 MB en FP32 (122,5 MB ONNX) y 64 MB en FP16 (61,3 MB ONNX), más el overhead del runtime.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con más de 1 GB de VRAM es suficiente. El modelo está optimizado para CPU y WASM.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU sin GPU.
- Opciones de despliegue: Transformers (AutoModelForTokenClassification, sin trust_remote_code), ONNX Runtime (CPUExecutionProvider), Transformers.js (WASM en navegador) y Microsoft Presidio como reconocedor personalizado.
- Latencia y throughput estimados: 9,1 ms por pasada en CPU con ONNX FP32 (122,5 MB) y 11,0 ms con ONNX FP16 (61,3 MB) en WASM de navegador, según el autor. No se detalla throughput en GPU.
- Nota de paridad numérica: el autor recomienda `attn_implementation="eager"` para paridad exacta con las exportaciones ONNX; SDPA o FlashAttention pueden usarse en GPU para mayor rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OOD declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/pii-secrets-guard-tiny-en v2.1 | 32,0 M | 7.999 tokens | F1 medio 3 suites OOD: 0,677; agent_secrets F1 0,989 | Apache-2.0 | Hugging Face, ONNX, Transformers.js |
| Tamarillo/pii-secrets-guard-base | 308 M (9,6x mayor) | no disponible | F1 0,895 en ood_agent_pii_2026 (a 0,6 pp del tiny); FPR plantilla 0,2 % | no disponible en la informacion | Hugging Face |
| Tamarillo/pii-secrets-guard-small | no disponible | no disponible | FPR plantilla 2,0 % | no disponible en la informacion | Hugging Face |
| piiranha-v1 | no disponible | no disponible | media 2-OOD 0,555 | no disponible | no disponible |
| isotonic-deberta-v3 | no disponible | no disponible | media 2-OOD 0,457 | no disponible | no disponible |

El autor posiciona tiny-en v2.1 como el modelo con mejor F1 en la clase agent_secrets entre los 12 modelos evaluados, y como una alternativa de 32 millones de parámetros que se acerca a 0,6 pp del modelo base de 308 millones en el benchmark ood_agent_pii_2026.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado principalmente en inglés; en el benchmark OOD de turco (BTX24) obtiene un F1 de 0,5314, lo que indica un rendimiento limitado fuera del inglés. En narrativa con sesgo (YalenLabs) obtiene 0,6036.
- Riesgo de alucinación: al ser un clasificador de tokens, no genera texto; el riesgo se traslada a falsos positivos y falsos negativos en la detección de entidades.
- Falsos positivos en plantillas: el autor declara de forma explícita un FPR del 6,4 % en documentos de negativos duros de plantilla (frente a 2,0 % en la v2 y 0,2 % en base v2), especialmente cuando un UUID aleatorio sigue a "X-API-Key header is missing. Trace <UUID>". Recomienda usar base o small cuando se requiera un FPR casi nulo en plantillas.
- Limitación de contexto e idioma: ventana de 7.999 tokens e inglés como idioma principal; no se garantiza rendimiento en otros idiomas aunque el dataset incluya datos multilingües.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantías; no se indican restricciones adicionales.
- Caveats para producción: los resultados del model-index están marcados como no verificados (`verified: false`); el autor recomienda `attn_implementation="eager"` para paridad con ONNX. La cobertura de 21 clases es específica del conjunto definido por el autor y puede no cubrir tipos de PII o secretos fuera de esa taxonomía.
- El modelo no sustituye a un sistema DLP completo: es un componente de clasificación que debe combinarse con políticas de enmascarado, revisión humana y controles adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/pii-secrets-guard-tiny-en
- Demo interactivo en navegador (WASM ONNX): https://huggingface.co/spaces/Tamarillo/pii-secrets-guard-demo
- Suite de guardrails para agentes: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset de entrenamiento principal: https://huggingface.co/datasets/Tamarillo/agent-pii-secrets-2026
- Dataset NVIDIA Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Gretel PII masking EN: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Dataset Gretel PII finance multilingüe: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Dataset Wismut nym-pii-multilingual: https://huggingface.co/datasets/Wismut/nym-pii-multilingual-data
- Benchmark OOD YalenLabs: https://huggingface.co/datasets/YalenLabs/yalen-pii-ner-bias-audit
- Benchmark OOD BTX24 turco: https://huggingface.co/datasets/BTX24/turkish-privacy-pii-ner

Nota: las búsquedas web realizadas devolvieron únicamente resultados sobre la planta tamarillo (Solanum betaceum), sin relación con este modelo; no se han encontrado papers, blogs ni repositorios adicionales relevantes.
