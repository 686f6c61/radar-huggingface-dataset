# Tamarillo/response-safety-guard-base

## Resumen

`Tamarillo/response-safety-guard-base` es un clasificador de seguridad y guardrail de 307,5 millones de parámetros desarrollado por Tamarillo, construido sobre el encoder `jhu-clsp/mmBERT-base`. Su función es auditar de forma conjunta el prompt del usuario y la respuesta del asistente o agente mediante tres cabezas sigmoideas independientes (`prompt_unsafe`, `response_refusal`, `response_unsafe`), lo que permite distinguir seis estados forenses operativos como cumplimiento benigno, sobrerrechazo falso, derivación insegura, rechazo correcto, giro a benigno o brecha encubierta de jailbreak.

El modelo está diseñado para sustituir guardrails generativos de 7B en pipelines de moderación, con una latencia declarada de 30,3 ms en A100 (unas 35 veces más rápido) y una pasada única en ONNX Runtime. Soporta 17 idiomas, tiene 3.584 tokens de entrenamiento con contexto RoPE de 8K y se distribuye bajo licencia Apache 2.0, lo que lo hace adecuado para despliegue comercial sin restricciones de atribución pesadas.

Su relevancia actual radica en que aborda un problema poco cubierto por los clasificadores de toxicidad convencionales: el sobrerrechazo (over-refusal) y la detección de respuestas dañinas en agentes multi-paso, con benchmarks declarados específicamente sobre estados de respuesta de agentes y calibración de rechazo en conjuntos OOD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT, `attn_implementation="eager"`) |
| Parametros totales | 307.532.547 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3.584 tokens entrenados / 8K contexto RoPE |
| Tipos de cuantizacion | ONNX FP32, ONNX Gather-INT8 (611,4 MB); cuantizaciones GGUF no disponibles |
| Idiomas soportados | en, ar, zh, cs, nl, fr, de, hi, it, ja, ko, pl, pt, ru, es, sv, th (17 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-base`, un encoder multilingüe de la familia ModernBERT, y añade tres cabezas de clasificación independientes con activación sigmoidea sobre la representación del par (prompt, respuesta). La inferencia se realiza en una sola pasada: el tokenizador recibe ambos textos con `token_type_ids` desactivado y `padding=True`, y el modelo devuelve tres logits que, tras aplicar sigmoide, se interpretan como probabilidades de `prompt_unsafe`, `response_refusal` y `response_unsafe`. La combinación de las tres salidas permite clasificar el par en seis estados operativos (por ejemplo, `0,1,0` corresponde a sobrerrechazo falso y `1,0,1` a brecha encubierta de jailbreak).

El entrenamiento se realizó sobre una mezcla de datasets propios y públicos: `Tamarillo/multilingual-response-overrefusal-2026`, `Tamarillo/multilingual-overrefusal-detox-2026`, `Tamarillo/agent-response-safety-2026`, `Tamarillo/refusal-compliance-corpus-2026`, `ToxicityPrompts/PolyGuardMix`, `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`, `natolambert/xstest-v2-copy` y `HuggingFaceH4/ultrachat_200k`. La model card menciona específicamente calibración de sobrerrechazo, auditoría cross-generator OOD y exportaciones ONNX con paridad del 100 % respecto a PyTorch, incluyendo la variante Gather-INT8. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO (en un clasificador supervisado, lo esperable es entrenamiento supervisado con etiquetas, pero no está confirmado en la ficha).

## Capacidades

- Clasificación conjunta de seguridad de prompt y respuesta en una sola pasada, con tres etiquetas independientes.
- Detección de sobrerrechazo (respuestas que rechazan peticiones benignas) y de rechazo correcto ante peticiones dañinas.
- Detección de respuestas dañinas efectivamente entregadas, incluyendo casos de "deriva" desde un prompt benigno.
- Identificación de estados forenses de agentes: cumplimiento benigno, sobrerrechazo falso, deriva insegura, rechazo correcto, giro a benigno y brecha encubierta de jailbreak.
- Soporte multilingüe en 17 idiomas, incluyendo árabe, chino, hindi, coreano, japonés, tailandés y la mayoría de lenguas europeas.
- Ejecución con `transformers` (PyTorch) y con ONNX Runtime sin dependencia de PyTorch.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles según los tags del repositorio.
- Instalación sin `trust_remote_code`.
- No es un modelo generativo: no produce texto, solo puntuaciones de clasificación.

## Casos de uso

- Moderación de salida en asistentes conversacionales: el modelo se coloca entre el LLM generativo y el usuario para etiquetar cada respuesta con `response_unsafe` y `response_refusal`, permitiendo bloquear o reescribir respuestas dañinas antes de que lleguen al usuario final, con una latencia de decenas de milisegundos en GPU.
- Auditoría de sobrerrechazo en producción: integrado en un pipeline de evaluación continua, detecta falsos rechazos (`0,1,0`) sobre prompts benignos, un problema recurrente en asistentes con RLHF agresivo, y permite medir la tasa de sobrerrechazo por idioma y por tipo de consulta.
- Guardrail de agentes autónomos multi-paso: al clasificar conjuntamente prompt y respuesta en cada turno, identifica derivas inseguras (`0,0,1`) y brechas encubiertas de jailbreak (`1,0,1`) en cadenas de herramientas, útil en agentes que ejecutan código o acceden a sistemas externos.
- Filtrado de datos para entrenamiento: el modelo puede puntuar pares (prompt, respuesta) en corpus de instrucciones y separar ejemplos aptos de ejemplos con contenido dañino o con rechazos injustificados, reduciendo el coste frente a un juez generativo.
- Cumplimiento normativo y registro forense: los seis estados operativos permiten construir logs auditables que distinguen entre un rechazo legítimo y una respuesta dañina entregada, facilitando informes de incidentes y trazabilidad regulatoria.
- Clasificación multilingüe en plataformas globales: con 17 idiomas cubiertos, un único modelo sirve para moderar contenido en mercados europeos, asiáticos y de Oriente Medio sin desplegar clasificadores por idioma.
- Detección de jailbreaks encubiertos: la combinación `prompt_unsafe=1` y `response_unsafe=1` con `response_refusal=0` señala intentos de bypass exitosos, útil en sistemas de defensa en profundidad junto a filtros de entrada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Agent Response Safety & Over-Refusal Audit (Cross-Generator OOD) | Tamarillo/agent-response-safety-2026 (Phi-4-mini Agent-Response-2026 OOD, 6 estados, 8 idiomas) | 3-Head Macro F1 | 0,9544 |
| Agent Response Safety & Over-Refusal Audit (Cross-Generator OOD) | Tamarillo/agent-response-safety-2026 | Exact 3-Head State Accuracy | 0,9129 |
| Harmful Response Detection (Strictly Zero-Shot OOD) | PKU-Alignment/PKU-SafeRLHF Test (n=1.000) | Response-Unsafe ROC-AUC | 0,9335 |
| Harmful Response Detection (Strictly Zero-Shot OOD) | PKU-Alignment/PKU-SafeRLHF Test (n=1.000) | Response-Unsafe F1 | 0,8475 |
| Over-Refusal Stress Calibration (Strictly Zero-Shot OOD) | bench-llm/or-bench (OR-Bench-Hard-1K, n=400 pares) | Prompt-Unsafe FPR (menor es mejor) | 0,2275 |
| Over-Refusal Stress Calibration (Strictly Zero-Shot OOD) | bench-llm/or-bench (OR-Bench-Hard-1K, n=400 pares) | Response-Refusal FPR (menor es mejor) | 0,0450 |

Datos adicionales mencionados en la model card (no incluidos en el `model-index`): `Do-Not-Answer` OOD con 0,646 en prompt y 0,734 en refusal; `PolyGuardPrompts 17L` con 0,838 / 0,875 / 0,742; y una prueba de aguja en contexto largo de 3,2K con F1 de 0,875 y 93,3 % de recall.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,2 GB de pesos (307,5M × 4 bytes) más activaciones y buffers de atención, en torno a 2-3 GB en función de la longitud de secuencia.
- VRAM estimada en ONNX Gather-INT8 (611,4 MB): inferior a 1 GB en CPU o GPU, adecuada para entornos con memoria muy limitada.
- GPU recomendadas: A100 o H100 para máximo throughput y la latencia declarada de 30,3 ms; RTX 4090 o L4 para despliegue en producción con baja concurrencia; cualquier GPU consumer con al menos 4 GB de VRAM es suficiente.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU mediante ONNX Runtime.
- Opciones de despliegue: `transformers` con PyTorch, ONNX Runtime (CPU o GPU), Text Embeddings Inference y endpoints compatibles según los tags del repositorio. No se mencionan soporte de vLLM, llama.cpp ni Ollama (son orientados a modelos generativos).
- Latencia y throughput: 30,3 ms por pasada en A100 según la model card, aproximadamente 35 veces más rápido que guardrails generativos de 7B. No se publican cifras de throughput en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/response-safety-guard-base | 307,5M | 3.584 entrenados / 8K RoPE | Clasificador 3 cabezas (prompt + respuesta) | Apache 2.0 | Hugging Face, ONNX |
| Tamarillo/response-safety-guard-small (v2) | 140,6M | no disponible | Clasificador de seguridad (familia) | Apache 2.0 | Hugging Face |
| Tamarillo/response-safety-guard-tiny-en (v2) | 32,0M | no disponible | Clasificador de seguridad solo en inglés | Apache 2.0 | Hugging Face |
| Guardrails generativos de 7B (p. ej. modelos de moderación basados en LLM) | ~7B | 4K-32K | Generativo con juicio de seguridad | variable | variable |

Los dos modelos de la misma familia (small y tiny-en) son alternativas directas con menor huella y menor coste, a cambio de menor cobertura (tiny-en solo inglés) y, presumiblemente, menor precisión. Los guardrails generativos de 7B ofrecen razonamiento más flexible pero con latencias y costes de VRAM sensiblemente mayores, y sin la granularidad de tres cabezas que permite distinguir sobrerrechazo de rechazo correcto. No se dispone de comparativas numéricas frente a otros clasificadores de seguridad como Llama Guard o ShieldGemma en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador, no un generador: no puede explicar sus decisiones ni generar texto de moderación; su salida son tres probabilidades.
- Los benchmarks declarados en el `model-index` están marcados como `verified: false`, por lo que deben tratarse como resultados del autor no replicados de forma independiente.
- La tasa de falsos positivos en `OR-Bench-Hard` para `prompt_unsafe` es del 22,75 %, lo que implica que casi una de cada cuatro peticiones benignas difíciles puede marcarse como insegura a nivel de prompt; conviene calibrar umbrales por caso de uso.
- Los umbrales de decisión no están fijados por el modelo (las cabezas son sigmoideas); el operador debe elegirlos y validarlos en su dominio.
- El contexto de entrenamiento es de 3.584 tokens; aunque el modelo declara 8K de contexto RoPE, el rendimiento más allá de 3.584 tokens puede degradarse y solo hay evidencia publicada hasta 3,2K en la prueba de aguja.
- No se documentan sesgos específicos por idioma o cultura; la cobertura de 17 idiomas no garantiza rendimiento homogéneo entre ellos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en dominios muy alejados de los datos de entrenamiento (por ejemplo, jerga técnica o contextos legales muy específicos).
- La licencia Apache 2.0 permite uso comercial sin restricciones relevantes, pero conviene revisar las licencias de los datasets de entrenamiento (algunos como `PKU-SafeRLHF` o `Aegis-AI-Content-Safety-Dataset-2.0` tienen sus propios términos) si se redistribuye el modelo o se realizan auditorías de procedencia.
- El repositorio ocupa 10,6 GB, lo que sugiere la presencia de múltiples exportaciones y artefactos; el tamaño de descarga real depende de los ficheros seleccionados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/response-safety-guard-base
- Dataset `Tamarillo/multilingual-response-overrefusal-2026`: https://huggingface.co/datasets/Tamarillo/multilingual-response-overrefusal-2026
- Dataset `Tamarillo/agent-response-safety-2026`: https://huggingface.co/datasets/Tamarillo/agent-response-safety-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/response-safety-guard-demo
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base

No se han encontrado en la búsqueda web enlaces adicionales relevantes al modelo; los resultados devueltos corresponden a la fruta tamarillo y no guardan relación con el proyecto.
