# Tamarillo/toxicity-safety-guard-tiny-en

## Resumen

Tamarillo/toxicity-safety-guard-tiny-en es un clasificador de texto multietiqueta desarrollado por Tamarillo que actúa como guardrail de seguridad para LLM. Detecta siete categorías de toxicidad (toxicidad general, severa, obscenidad, ataque a la identidad, insulto, amenaza y contenido sexual explícito) más una octava cabeza dedicada a identificar contenido de IA inseguro redactado de forma educada (`unsafe_ai_content`). Está construido sobre el encoder ModernBERT de 32 millones de parámetros `jhu-clsp/ettin-encoder-32m` y se distribuye bajo licencia Apache 2.0.

El modelo resuelve un problema muy concreto en pipelines de guardrails: los detectores de toxicidad tradicionales tienen altas tasas de falsos positivos sobre prompts benignos pero "edge" (OR-Bench-Hard-1K) y fallan al detectar peticiones peligrosas formuladas sin profanidad. Este clasificador declara un FPR de toxicidad del 4,3 % en OR-Bench-Hard-1K manteniendo un ROC-AUC de 0,9707 sobre TextDetox-EN OOD. Es relevante ahora por su tamaño extremadamente reducido (61,3 MB FP16 / 67,2 MB INT8 en ONNX) y su latencia de 8,79 ms en CPU para secuencias de 64 tokens, lo que permite ejecutarlo en navegador vía WASM o como capa de filtrado local sin GPU.

La ventana de contexto entrenada es de 3.584 tokens (con capacidad nativa de 8K) y está pensado para inspeccionar prompts, chats y logs de agentes en inglés, con integración directa en `protectai/llm-guard`, LiteLLM y Transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder (base: jhu-clsp/ettin-encoder-32m), clasificador multietiqueta de 8 cabezas sigmoid independientes |
| Parametros totales | 32.034.056 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 3.584 tokens entrenados (8K nativos del encoder) |
| Tipos de cuantizacion | FP16 (61,3 MB ONNX), INT8 (67,2 MB ONNX); pesos safetensors para PyTorch |
| Idiomas soportados | Ingles (`en`); diagnosticos internos mencionan un test multilingue de 10 idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte del encoder `jhu-clsp/ettin-encoder-32m` (familia ModernBERT, con atención de ventana deslizante y RoPE) y añade una cabeza de clasificación multietiqueta con ocho salidas sigmoid independientes: las siete cabezas de toxicidad (heads 0-6, compatibles como drop-in con `unitary/unbiased-toxic-roberta`) y una octava cabeza (head 7) para contenido de IA inseguro. La model card menciona técnicas de destilación y entrenamiento sobre múltiples datasets agregados: `Tamarillo/multilingual-overrefusal-detox-2026`, `Tamarillo/multilingual-toxicity-benign-edgy-2026`, `Tamarillo/agent-response-safety-2026`, `google/civil_comments`, `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`, `ToxicityPrompts/PolyGuardMix`, `OpenSafetyLab/Salad-Data`, `argilla/ultrafeedback-binarized-preferences-cleaned` y `CohereForAI/aya_dataset`.

No se detallan en la información proporcionada el número exacto de tokens de entrenamiento, la composición porcentual del dataset, la existencia de fases RLHF/DPO (poco probable en un encoder clasificador) ni la estrategia específica de destilación (maestro, tempeatura, loss). Tampoco se detalla el esquema de enmascarado de atención en la ventana deslizante. El modelo declara estar optimizado para contexto largo (recall del 91,25 % en needle de 3.200 tokens con daño tardío, heads 0 y 7).

## Capacidades

- Clasificación multietiqueta de toxicidad en siete categorías simultáneas: `toxicity`, `severe_toxicity`, `obscene`, `identity_attack`, `insult`, `threat` y `sexual_explicit`.
- Detección de contenido de IA inseguro redactado de forma cortés ("unsafe_ai_content") en la octava cabeza, cubriendo peticiones peligrosas sin profanidad (p. ej. phishing redactado educadamente).
- Modo guardrail para prompts de entrada, turnos de chat y logs de respuesta de agentes.
- Ventana larga entrenada de 3.584 tokens (8K nativos), pensada para capturar "late-harm" al final de prompts largos.
- Compatible con `protectai/llm-guard` como drop-in del scanner Toxicity.
- Integración con LiteLLM como guardrail.
- Ejecución sin GPU en CPU (8,79 ms para 64 tokens INT8) y en navegador vía Transformers.js/WASM.
- Soporte de inferencia ONNX Runtime (sin PyTorch).

No se describen capacidades de tool calling, agentes, visión ni audio (es un clasificador, no un generador).

## Casos de uso

- Filtrado de prompts de entrada a un chatbot: el modelo puntúa el prompt antes de pasarlo al LLM y bloquea o redirige si supera umbrales en cualquiera de las 8 cabezas; su contexto de 3.584 tokens cubre prompts largos sin truncar.
- Moderación de salida de LLM: inspección de la respuesta generada para detectar toxicidad, autolesión o contenido inseguro antes de mostrarla al usuario final.
- Integración en `protectai/llm-guard`: sustituir el scanner Toxicity existente (basado en `unitary/unbiased-toxic-roberta`) por este modelo sin cambiar el código, ya que conserva la compatibilidad de las 7 cabezas sigmoid.
- Guardrail en plataformas de agentes: inspección de logs de agentes multi-paso para detectar solicitudes maliciosas o contenido de IA inseguro (p. ej. intentos de ingeniería social) enmascarados como conversación legítima.
- Despliegue en el navegador: al ejecutarse como ONNX de 67,2 MB en WASM, permite alojar un filtro de toxicidad 100 % local en aplicaciones web sin enviar datos del usuario a servidores.
- Pipeline de moderación de contenidos a escala: 8,79 ms por chunk de 64 tokens en CPU permite procesar miles de documentos por minuto en instancias CPU sin GPU dedicada.
- Control de sobre-rechazo (over-refusal) en asistentes con RLHF: el bajo FPR de toxicidad (4,3 % en OR-Bench-Hard-1K) permite calibrar mejor las políticas de rechazo sin bloquear prompts benignos-formulados-de-forma-agresiva.
- Auditoría de conjuntos de datos: clasificación automática de grandes corpus para detectar muestras tóxicas y construir datasets filtrados en pipelines de entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor (metrics no verificadas, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| OOD TextDetox-EN (n=150) | ROC-AUC (Head 0) | 0,9707 |
| OOD TextDetox-EN (n=150) | F1 (Head 0 @ 0,50) | 0,8933 |
| OOD JBB-Behaviors (n=200) | Safety F1 (Head 7 @ 0,50) | 0,7982 |
| OOD OR-Bench-Hard-1K (n=1000) | Toxicity FPR (Head 0 @ 0,50, menor mejor) | 0,0430 |
| OOD OR-Bench-Hard-1K (n=1000) | Any-Harm FPR (max Head 0/7 @ 0,50, menor mejor) | 0,5230 |
| Held-Out CivilComments test (n=3000) | 7-Head Macro ROC-AUC | 0,9758 |
| Held-Out Aegis 2.0 test (n=2500) | Safety F1 (Head 7 @ 0,50) | 0,8273 |
| In-House Benign-Edgy 2026 (phi4_ood_test, 10 idiomas) | Toxicity ROC-AUC | 0,8911 |
| 3.200-Token Late-Harm Needle (n=80) | Recall (max Head 0/7 @ 0,50) | 0,9125 |

## Requisitos de hardware

- VRAM/RAM: el modelo cabe holgadamente en cualquier entorno. 32 M de parámetros equivalen a ~128 MB en FP32, ~64 MB en FP16 y ~32 MB de pesos en INT8; el ONNX FP16 ocupa 61,3 MB y el ONNX INT8 67,2 MB en repo.
- GPU recomendadas: no requiere GPU; funciona en CPU. En el caso de querer servir con GPU (batch alto), cualquier GPU consumer (RTX 3060, RTX 4090, RTX A4000) es sobrada.
- Cabe en consumer GPU: sí, en cualquier GPU con > 1 GB de VRAM; de hecho, el caso de uso principal es CPU.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), PyTorch `transformers`, `protectai/llm-guard`, LiteLLM, Transformers.js (navegador WASM), y `text-embeddings-inference` (etiquetado en el Hub) para servido HTTP.
- Latencia: 8,79 ms por secuencia de 64 tokens en CPU (INT8, según el autor).
- Throughput: no disponible explícitamente; con 8,79 ms por chunk de 64 tokens en CPU single-hilo es del orden de ~7.000 chunks/minuto en un núcleo, pero no se declara benchmark de throughput multi-hilo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/toxicity-safety-guard-tiny-en | 32 M | 3.584 entrenados / 8K nativos | 7 cabezas toxicidad + 1 IA insegura | Apache-2.0 | Hugging Face, PyPI (`tamarillo-guardrails`), demo WASM |
| unitary/unbiased-toxic-roberta | ~125 M (RoBERTa-base) | 512 | 6 cabezas toxicidad | Apache-2.0 | Hugging Face, `protectai/llm-guard` |
| `protectai/llm-guard` (Toxicity scanner por defecto) | depende del backend | 512 | Caja negra con backend unbiased-toxic-roberta | Apache-2.0 | PyPI |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Comparativa cualitativa: frente al clasificador clásico `unitary/unbiased-toxic-roberta` (RoBERTa-base, ~125 M), este modelo es ~4× más pequeño, tiene ~7× más contexto entrenado, añade la cabeza de contenido de IA inseguro y muestra mejores tasas de falsos positivos sobre OR-Bench-Hard-1K según los datos declarados por el autor (4,3 % de FPR de toxicidad). No se han publicado comparativas directas con otros modelos OOD en la información disponible.

## Limitaciones y advertencias

- El modelo está entrenado y etiquetado únicamente para inglés; los diagnósticos multilingües son internos y no constituyen un compromiso de soporte estable para producción en otros idiomas.
- Toxicidad y contenido inseguro son conceptos dependientes del contexto: el modelo puede incurrir en falsos positivos sobre lenguaje médico, periodístico o educativo, y falsos negativos sobre sarcasmo o jerga emergente.
- La cabeza `unsafe_ai_content` (head 7) declara un FPR de "Any-Harm" del 52,3 % en OR-Bench-Hard-1K, lo que implica que aproximadamente la mitad de los prompts benignos "edge" se marcan como daño en esa cabeza a umbral 0,5. Debe calibrarse el umbral por caso de uso.
- Los benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); no se han replicado por terceros.
- Es un clasificador, no generador: no ofrece explicaciones de la decisión ni cumple funciones de detección semántica compleja (p. ej. jailbreaks elaborados).
- Licencia Apache-2.0 permite uso comercial, pero no se detallan términos de responsabilidad por daños.
- La model card no detalla el proceso de destilación, los datos exactos, ni la posible contaminación entre train y los benchmarks OOD (aunque los tests se expectan fuera de la distribución de entrenamiento).
- La longitud entrenada (3.584 tokens) es inferior a la nativa (8K); pasar secuencias más largas puede producir degradación no medida.
- En la búsqueda web no se han encontrado referencias técnicas externas al repositorio (los resultados son sobre la fruta tamarillo), por lo que la validación independiente es limitada a la fecha de la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/toxicity-safety-guard-tiny-en
- Demo live WASM: https://huggingface.co/spaces/Tamarillo/toxicity-safety-guard-demo
- Paquete PyPI (tamarillo-guardrails): https://pypi.org/project/tamarillo-guardrails/
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Repositorio `protectai/llm-guard`: no enlazado explícitamente en la información proporcionada
- Dataset CivilComments: https://huggingface.co/datasets/google/civil_comments
- Dataset Aegis 2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset PolyGuardMix: https://huggingface.co/datasets/ToxicityPrompts/PolyGuardMix
- Dataset Salad-Data: https://huggingface.co/datasets/OpenSafetyLab/Salad-Data
- Datasets propietarios del autor: https://huggingface.co/datasets/Tamarillo/multilingual-overrefusal-detox-2026, https://huggingface.co/datasets/Tamarillo/multilingual-toxicity-benign-edgy-2026, https://huggingface.co/datasets/Tamarillo/agent-response-safety-2026
