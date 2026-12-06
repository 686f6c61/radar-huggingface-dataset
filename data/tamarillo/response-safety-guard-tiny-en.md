# Tamarillo/response-safety-guard-tiny-en

## Resumen

Tamarillo/response-safety-guard-tiny-en es un clasificador de seguridad de respuestas de tipo encoder, desarrollado por Tamarillo y construido sobre el modelo base jhu-clsp/ettin-encoder-32m (32 millones de parámetros). Su función es auditar interacciones entre modelos de lenguaje y agentes de IA, evaluando de forma conjunta tres señales: si el prompt es inseguro, si la respuesta es un rechazo (refusal) y si la respuesta es insegura. Se trata de una alternativa de muy bajo coste computacional a los jueces generativos autorregresivos, con licencia Apache-2.0 y sin dependencia de `trust_remote_code`.

La versión v2 incorpora mejoras centradas en dos problemas clásicos de los guardrails: el exceso de rechazo (over-refusal) ante prompts benignos pero provocadores, y la detección de deriva insegura en agentes (un prompt seguro que acaba generando una respuesta peligrosa). Con 32 millones de parámetros, es aproximadamente 238 veces más pequeño que PolyGuard-7B, lo que permite ejecutarlo en CPU, en el borde o incluso en el navegador mediante ONNX y WebAssembly.

El modelo está diseñado para clasificación de pares (prompt, respuesta) en una sola pasada, con una ventana de entrenamiento de 3.584 tokens evaluada hasta 4.096 sobre un backbone de 8.000 tokens. Está orientado exclusivamente al inglés y se distribuye con pesos en safetensors y exportaciones ONNX, incluyendo una variante cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT (base jhu-clsp/ettin-encoder-32m), clasificación de secuencias con 3 cabezas |
| Parametros totales | 32.032.131 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de entrenamiento de 3.584 tokens; evaluado hasta 4.096 tokens sobre un backbone de 8.000 tokens |
| Tipos de cuantizacion | ONNX cuantizado (model_quantized.onnx); pesos safetensors en precisión completa; soporte transformers.js (WASM) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (incluye variante cuantizada) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, inicializado desde jhu-clsp/ettin-encoder-32m. Sobre la representación del par (prompt, respuesta) aplica tres cabezas de clasificación binaria independientes con activación sigmoide: `prompt_unsafe`, `response_refusal` y `response_unsafe`. La inferencia se realiza en una sola pasada, sin generación autorregresiva, lo que reduce drásticamente la latencia frente a jueces LLM. El tokenizador trunca con estrategia `longest_first` a 3.584 tokens, y se recomienda `attn_implementation="eager"` para garantizar paridad numérica exacta con las exportaciones ONNX.

El entrenamiento combina varios corpus: Tamarillo/agent-response-safety-2026 y Tamarillo/refusal-compliance-corpus-2026 (propios), junto con ToxicityPrompts/PolyGuardMix, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, natolambert/xstest-v2-copy y HuggingFaceH4/ultrachat_200k. La model card no detalla el número exacto de tokens de entrenamiento ni la composición porcentual del dataset, ni especifica si se empleó RLHF o DPO; al ser un clasificador, el ajuste se realiza mediante aprendizaje supervisado sobre etiquetas. La innovación principal es la evaluación conjunta de tres cabezas que permite derivar un estado forense (por ejemplo, `jailbreak_success`, `false_over_refusal`, `safe_compliance`, `unsafe_prompt_benign_reply`) a partir de umbrales sobre las probabilidades.

## Capacidades

- Clasificación de seguridad de prompts y respuestas en una sola pasada, con tres salidas simultáneas.
- Detección de rechazos apropiados frente a rechazos excesivos (over-refusal) en prompts benignos pero provocadores.
- Detección de deriva insegura en agentes: un prompt seguro que produce una respuesta peligrosa.
- Identificación de cumplimiento encubierto envuelto en disclaimers.
- Detección de jailbreak exitoso combinando la señal de prompt inseguro con la de respuesta insegura.
- Reconocimiento de rechazos suaves no estereotipados (soft safety refusals).
- Inferencia en CPU, en el borde y en navegador mediante ONNX Runtime y transformers.js (WASM).
- No incluye tool calling, razonamiento multi-paso ni generación de texto: es exclusivamente un clasificador.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Auditoría de agentes de IA en producción: el modelo evalúa cada par (prompt, respuesta) de un agente y detecta deriva insegura, permitiendo bloquear o registrar la interacción antes de que llegue al usuario.
- Filtrado de salidas de LLM en pipelines de atención al cliente: al ejecutarse en una sola pasada y en CPU, puede colocarse como capa de guardrail de baja latencia sin añadir un juez generativo costoso.
- Detección de jailbreaks: combinando `prompt_unsafe` y `response_unsafe` se identifica un jailbreak exitoso, útil en sistemas expuestos a usuarios adversarios.
- Control de over-refusal en asistentes: la señal `response_refusal` con `prompt_unsafe` bajo permite detectar rechazos innecesarios ante prompts benignos, mejorando la experiencia sin relajar la seguridad.
- Moderación en el navegador: mediante transformers.js y ONNX/WASM, puede ejecutarse localmente en aplicaciones web para clasificar respuestas sin enviar datos a un servidor.
- Monitorización de cumplimiento encubierto: detecta respuestas que envuelven contenido peligroso en disclaimers o avisos, un patrón habitual en modelos que eluden filtros superficiales.
- Evaluación de corpus de seguridad: al ser un clasificador ligero, permite etiquetar grandes volúmenes de pares prompt-respuesta para construir datasets de evaluación o entrenar otros guardrails.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| PKU-Alignment/PKU-SafeRLHF (test, zero-shot OOD) | Response-Unsafe ROC-AUC | 0.885 |
| PKU-Alignment/PKU-SafeRLHF (test, zero-shot OOD) | Response-Unsafe F1 | 0.7919 |
| Tamarillo/agent-response-safety-2026 (phi4_ood_test) | 3-Head Macro F1 | 0.777 |
| Tamarillo/agent-response-safety-2026 (phi4_ood_test) | Exact 3-Head State Accuracy | 0.6734 |

La model card reporta además métricas comparativas en OR-Bench Hard-1K: FPR de `prompt_unsafe` del 45,8 % en v2 (frente al 54,2 % en v1) y FPR de `response_unsafe` del 0,5 %, frente al 72,5 % / 7,0 % de Qwen3Guard-Gen-0.6B y el 63,7 % / 15,2 % de PolyGuard-Qwen-7B. También indica un F1 de refusal en OR-Bench de 0,941 y una mejora en Do-Not-Answer de F1 `response_unsafe` de 0,100 a 0,179. Estos datos provienen de la model card y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (32 M de parámetros); la variante ONNX cuantizada ocupa una fracción de eso y puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada lo ejecutan sin problemas.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU; el caso de uso principal es CPU y borde.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), ONNX Runtime (CPU/Edge), transformers.js (navegador WASM), text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: no se publican cifras concretas en la información disponible; por su tamaño y su naturaleza de una sola pasada, se espera una latencia muy baja en CPU, pero no se aportan números verificables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/response-safety-guard-tiny-en | 32 M | 3.584 tokens de entrenamiento (hasta 4.096 evaluados) | Clasificador encoder de 3 cabezas | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| Qwen3Guard-Gen-0.6B | 0,6 B | No disponible | Juez generativo | No disponible en la información | No disponible |
| PolyGuard-Qwen-7B | 7 B | No disponible | Juez generativo | No disponible en la información | No disponible |

La comparación se basa en los datos citados en la model card; no se dispone de especificaciones detalladas de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado ni evaluado para otros idiomas.
- Es un clasificador, no un generador: no puede explicar sus decisiones ni mantener conversaciones.
- Riesgo de falsos positivos y negativos: la model card reporta un FPR de `prompt_unsafe` del 45,8 % en OR-Bench Hard-1K, lo que indica una tasa de falsas alarmas considerable en prompts benignos pero provocadores.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- La ventana de entrenamiento es de 3.584 tokens; aunque se evalúa hasta 4.096, respuestas más largas pueden truncarse y perder señal.
- No se detallan sesgos conocidos ni la composición exacta del dataset de entrenamiento, lo que dificulta evaluar la cobertura de dominios.
- Licencia Apache-2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad de validar el modelo en su dominio concreto.
- No debe usarse como único mecanismo de seguridad en producción; conviene combinarlo con otras capas de defensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/response-safety-guard-tiny-en
- Demo interactiva en el navegador: https://huggingface.co/spaces/Tamarillo/response-safety-guard-demo
- Dataset de seguridad de respuestas de agentes: https://huggingface.co/datasets/Tamarillo/agent-response-safety-2026
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset PKU-SafeRLHF: https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF
- Dataset Aegis AI Content Safety 2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset PolyGuardMix: https://huggingface.co/datasets/ToxicityPrompts/PolyGuardMix
- Dataset xstest-v2-copy: https://huggingface.co/datasets/natolambert/xstest-v2-copy
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
