# Tamarillo/pii-secrets-guard-tiny-en

## Resumen

Tamarillo/pii-secrets-guard-tiny-en (v2.1) es un modelo de clasificación de tokens basado en ModernBERT, desarrollado por Tamarillo, especializado en la detección de información personal identificable (PII), información de salud protegida (PHI) y secretos de desarrollo/agente en texto y trazas de ejecución de agentes de IA. Con 32,0 millones de parámetros y una ventana de contexto de 7.999 tokens, está diseñado para ejecutarse en entornos de borde y navegador con latencias de milisegundos en CPU.

El modelo resuelve el problema de aplicar DLP (prevención de fuga de datos) en tiempo de ejecución sobre prompts, salidas de agentes y logs, detectando 21 clases canónicas de PII, PHI y secretos en una sola pasada de 9,1 ms en CPU (ONNX FP32, 122,5 MB) o 11,0 ms en ONNX FP16 (61,3 MB, WebAssembly). Su relevancia actual radica en que los agentes de IA manejan cada vez más datos sensibles y credenciales, y este modelo ofrece una capa de guardrails ligera, sin `trust_remote_code`, compatible con Transformers.js y Microsoft Presidio.

La versión 2.1 introduce destilación de spans entre tokenizadores distintos (CrossTokSpanKD) y destilación de características penúltimas duales desde un ensamble congelado en bf16, lo que eleva el F1 medio en tres suites estrictamente OOD de 0,527 a 0,677 con solo 32 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder, token classification) |
| Parametros totales | 32.047.531 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 7.999 tokens |
| Tipos de cuantizacion | FP32 (ONNX), FP16 (ONNX), safetensors (bf16/fp32) |
| Idiomas soportados | en (ingles; nombres en escritura latina) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 122,5 MB / FP16 61,3 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32 millones de parámetros derivado de jhu-clsp/ettin-encoder-32m, con tokenizador BPE de 50K. La tarea es token-classification con 21 clases canónicas que cubren PII, PHI y secretos de desarrollador/agente. Se entrenó sobre una mezcla de datasets que incluye Tamarillo/agent-pii-secrets-2026, nvidia/Nemotron-PII, gretelai/gretel-pii-masking-en-v1, gretelai/synthetic_pii_finance_multilingual y Wismut/nym-pii-multilingual-data, complementada con una porción de diversidad de nombres globales en escritura latina y calibración de negativos duros.

La innovación técnica de la v2.1 es la destilación CrossTokSpanKD (destilación de spans por punto medio de caracteres entre tokenizadores incompatibles, ya que el tokenizador BPE de 50K de ettin no es compatible con el SentencePiece de 256K de mmBERT) junto con destilación de características penúltimas duales desde un ensamble congelado en bf16 (0,55 × base de 768 dimensiones + 0,45 × small de 384 dimensiones). Los proyectores se descartan en inferencia, por lo que no añade coste. No se especifica en la información disponible si hubo RLHF o DPO; al tratarse de un modelo de clasificación de tokens, no aplica el ajuste por preferencias.

## Capacidades

- Detección de 21 clases canónicas de PII, PHI y secretos de desarrollador/agente en una sola pasada.
- Detección de secretos de agente con F1 de 0,989 en la clase `agent_secrets` (el mejor de los 12 modelos evaluados).
- Recuperación de aguja en contexto largo: 98,8 % de recall a 5.000 tokens.
- Clasificación de tokens con etiquetas tipadas (typed span), no solo detección binaria.
- Manejo de negativos duros: 0,7 % de FPR estrictamente OOD en negativos duros de Phi-4-mini.
- Compatible con Microsoft Presidio como drop-in.
- Ejecutable en navegador mediante Transformers.js (WebAssembly) y en CPU sin PyTorch mediante ONNX Runtime.
- Sin `trust_remote_code`; usa `AutoModelForTokenClassification` estándar.
- Soporte de contexto largo de 7.999 tokens para trazas de agente y logs extensos.

## Casos de uso

- Guardrails en tiempo de ejecución para agentes de IA: el modelo se ejecuta en cada paso del agente para redactar o bloquear PII y secretos antes de que salgan del entorno, con latencia de 9,1 ms en CPU que no penaliza el bucle del agente.
- DLP en pipelines de CI/CD y logs: analiza trazas de ejecución y logs de compilación para detectar credenciales filtradas (API keys, URIs de base de datos, IPs) en una pasada de contexto largo de 7.999 tokens.
- Redacción de documentos antes de enviarlos a LLM externos: integrado con Presidio, sustituye entidades PII por marcadores antes de que el texto llegue a un proveedor de terceros.
- Ejecución en navegador para aplicaciones web: mediante Transformers.js y ONNX FP16 (61,3 MB), permite validar formularios o chats en el cliente sin enviar datos sensibles al servidor.
- Auditoría de sesgos en detección de PII: el modelo se evaluó en la suite YalenLabs de sesgo narrativo (F1 0,6036), útil para monitorizar disparidad en la detección de nombres según origen.
- Filtrado de datos de entrenamiento: detecta y elimina PII y secretos de datasets antes de usarlos para entrenar otros modelos, con la ventaja de ejecutarse en CPU a coste mínimo.
- Protección de PHI en aplicaciones sanitarias: detecta números de historia clínica (MRN), fechas de nacimiento y nombres en texto clínico, con la advertencia de que el modelo está orientado a inglés.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en evaluaciones estrictamente OOD:

| Tarea / dataset | Metrica | Valor |
|---|---|---|
| Strictly OOD 2026 Agent-Trace PII & Secrets (Phi-4-mini), Tamarillo/agent-pii-secrets-2026 (phi4_ood_test) | Typed Span F1 | 0,8955 |
| Strictly OOD Narrative Bias PII (YalenLabs), YalenLabs/yalen-pii-ner-bias-audit | Typed Span F1 | 0,6036 |
| Strictly OOD Turkish Privacy PII (BTX24), BTX24/turkish-privacy-pii-ner | Typed Span F1 | 0,5314 |

Datos adicionales declarados en la model card: F1 medio en tres suites estrictamente OOD de 0,677 (frente a 0,527 en v2); media de dos suites OOD de terceros (YalenLabs + BTX24) de 0,568 (frente a 0,409 en v2, +15,9 pp), superando a piiranha-v1 (0,555) e isotonic-deberta-v3 (0,457); F1 de `agent_secrets` de 0,989; recall de aguja del 98,8 % a 5.000 tokens; FPR de negativos duros estrictamente OOD de Phi-4-mini del 0,7 %.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 200 MB en FP32 (122,5 MB ONNX) y menos de 100 MB en FP16 (61,3 MB ONNX); en CPU no requiere VRAM.
- GPU recomendadas: no es necesario GPU; cualquier CPU moderna ejecuta la inferencia en milisegundos. En GPU, cualquier tarjeta consumer (RTX 3060 o superior) es más que suficiente.
- Cabe en cualquier GPU consumer y también en CPU de gama baja y navegador.
- Opciones de despliegue: Transformers (PyTorch), ONNX Runtime (CPU/Edge), Transformers.js (WebAssembly en navegador), Microsoft Presidio como detector drop-in.
- Latencia y throughput: 9,1 ms por pasada en CPU con ONNX FP32 (122,5 MB) y 11,0 ms con ONNX FP16 (61,3 MB) en WebAssembly; el throughput exacto no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 OOD (2 suites de terceros) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/pii-secrets-guard-tiny-en v2.1 | 32,0 M | 7.999 | 0,568 | Apache-2.0 | Hugging Face, ONNX, Transformers.js |
| piiranha-v1 | no disponible | no disponible | 0,555 | no disponible | Hugging Face |
| isotonic-deberta-v3 | no disponible | no disponible | 0,457 | no disponible | Hugging Face |
| Tamarillo/pii-secrets-guard-base | 308 M | no disponible | no disponible (FPR de plantilla 0,2 %) | Apache-2.0 | Hugging Face |
| Tamarillo/pii-secrets-guard-small | no disponible | no disponible | no disponible (FPR de plantilla 2,0 %) | Apache-2.0 | Hugging Face |

El modelo tiny-en v2.1 iguala o supera en F1 OOD a alternativas más grandes como piiranha-v1 e isotonic-deberta-v3, con la ventaja de un tamaño de 32 millones de parámetros y despliegue en navegador. Frente a sus hermanos `base` (308 M, 9,6× mayor) y `small`, la model card indica que `base` mantiene un FPR de plantilla de 0,2 % frente al 6,4 % de `tiny-en` v2.1, por lo que `base` o `small` son preferibles cuando se exige un FPR casi nulo en plantillas.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado principalmente en inglés; el F1 en la suite turca (BTX24) es de 0,5314, muy inferior al de las suites en inglés. La suite de sesgo narrativo YalenLabs obtiene 0,6036, lo que indica disparidad en la detección según el contexto narrativo.
- Riesgo de alucinación: al ser un clasificador de tokens, no genera texto, pero puede producir falsos positivos en negativos duros; el FPR de plantilla es del 6,4 % (frente al 2,0 % de v2 y 0,2 % de `base`), especialmente cuando un UUID aleatorio sigue a mensajes como "X-API-Key header is missing. Trace <UUID>".
- Limitaciones de contexto o idioma: ventana de 7.999 tokens; no soporta idiomas distintos del inglés de forma fiable. Los resultados en turco son notablemente peores.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribución y sin garantías; no hay restricciones adicionales conocidas.
- Caveats para producción: los benchmarks son declarados por el autor y no están verificados. Para entornos con requisitos estrictos de FPR en plantillas, usar `Tamarillo/pii-secrets-guard-base` (0,2 %) o `small` (2,0 %). La inferencia con `attn_implementation="eager"` garantiza paridad numérica con los exports ONNX; SDPA/FlashAttention pueden usarse en GPU para mayor throughput pero con posibles diferencias numéricas.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/pii-secrets-guard-tiny-en
- Demo interactiva en navegador: https://huggingface.co/spaces/Tamarillo/pii-secrets-guard-demo
- Suite de guardrails de agentes: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
