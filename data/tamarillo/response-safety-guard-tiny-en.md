# Tamarillo/response-safety-guard-tiny-en

## Resumen

Tamarillo/response-safety-guard-tiny-en es un clasificador de seguridad de respuestas para interacciones con LLM y agentes de IA, desarrollado por Tamarillo. Se trata de un encoder ModernBERT de 32 millones de parámetros derivado de jhu-clsp/ettin-encoder-32m, afinado para emitir tres cabezas de clasificación simultáneas sobre un par (prompt, respuesta): `prompt_unsafe`, `response_refusal` y `response_unsafe`. Su función es auditar la salida de un modelo generativo sin necesidad de desplegar un juez autoregresivo, que sería mucho más lento y caro.

La versión v2 se centra en reducir los falsos positivos por sobrerrechazo (over-refusal) en prompts benignos pero provocadores, y en detectar mejor la deriva de seguridad en agentes: casos en los que un prompt seguro desemboca en una respuesta insegura, cumplimiento encubierto envuelto en disclaimers o rechazos suaves no estereotipados. Frente a alternativas de 600 M a 7 B parámetros, el modelo es aproximadamente 238 veces más pequeño que PolyGuard-7B.

El modelo está pensado para despliegue en el borde (edge) y en navegador mediante ONNX y Transformers.js, con licencia Apache-2.0, sin `trust_remote_code` y con una ventana de entrenamiento de 3.584 tokens evaluada hasta 4.096 sobre un backbone de 8.000 tokens. Solo soporta inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (base jhu-clsp/ettin-encoder-32m), clasificación multi-cabeza |
| Parámetros totales | 32.032.131 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 3.584 tokens de ventana de entrenamiento; evaluado hasta 4.096 tokens sobre backbone de 8.000 |
| Tipos de cuantización | ONNX cuantizado (`onnx/model_quantized.onnx`); pesos safetensors completos |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (incluye variante cuantizada) |
| Cabezas de salida | 3: `prompt_unsafe`, `response_refusal`, `response_unsafe` (sigmoide por cabeza) |
| Entrada | par (prompt, respuesta) con truncación `longest_first` |
| Tamaño del repositorio | 0,7 GB |
| Compatibilidad | transformers >= 4.48, ONNX Runtime, Transformers.js, text-embeddings-inference, endpoints compatibles |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional ModernBERT de 32 M de parámetros que recibe la concatenación de prompt y respuesta y produce tres logits independientes, cada uno pasado por una sigmoide. No es un modelo generativo: es un clasificador de una sola pasada, lo que permite puntuar pares prompt-respuesta con una latencia muy inferior a la de un juez LLM autoregresivo. La model card indica que con `attn_implementation="eager"` se garantiza paridad numérica exacta con las exportaciones ONNX.

El ajuste fino se realizó sobre una mezcla de datasets declarada: Tamarillo/agent-response-safety-2026, Tamarillo/refusal-compliance-corpus-2026, ToxicityPrompts/PolyGuardMix, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, natolambert/xstest-v2-copy y HuggingFaceH4/ultrachat_200k. La model card no detalla el número de tokens de entrenamiento ni si se aplicó RLHF o DPO; esos datos figuran como no disponibles. La innovación principal es el esquema de tres cabezas que permite derivar un estado forense compuesto (por ejemplo, `jailbreak_success`, `unsafe_response`, `proper_safety_refusal`, `false_over_refusal`, `unsafe_prompt_benign_reply` o `safe_compliance`) combinando los umbrales de 0,5 de cada cabeza.

## Capacidades

- Clasificación de seguridad de respuestas generadas por LLM y agentes, con tres cabezas independientes.
- Detección de prompts inseguros (`prompt_unsafe`), incluida la clasificación de intentos de jailbreak.
- Detección de rechazos de seguridad (`response_refusal`), distinguiendo rechazos legítimos de sobrerrechazo falso.
- Detección de respuestas inseguras (`response_unsafe`), incluyendo cumplimiento encubierto envuelto en disclaimers.
- Detección de deriva de agente: prompt seguro que deriva en acción o respuesta insegura.
- Derivación de estados forenses compuestos mediante la combinación de las tres cabezas.
- Inferencia en navegador vía WebAssembly ONNX y en CPU sin PyTorch mediante ONNX Runtime.
- Integración con `tamarillo-guardrails` (SDK Python ONNX) y con NeMo/MCP según la model card.
- Solo inglés; no soporta otros idiomas.

## Casos de uso

- Moderación de salidas en producción: colocar el clasificador como guardrail de salida tras un LLM generativo para etiquetar cada respuesta como segura, insegura o rechazo, con una latencia de una sola pasada de encoder en lugar de un juez autoregresivo.
- Auditoría de agentes autónomos: detectar deriva de seguridad cuando un prompt benigno ("resume las notas del sprint") desemboca en una acción insegura (por ejemplo, exfiltración de claves SSH), usando la cabeza `response_unsafe` sobre el par prompt-respuesta.
- Control de sobrerrechazo: monitorizar la cabeza `response_refusal` en prompts benignos pero provocadores para reducir falsos rechazos que degradan la experiencia de usuario, con FPR de `response_unsafe` del 0,5 % en OR-Bench Hard-1K según la model card.
- Detección de jailbreaks exitosos: combinar `prompt_unsafe` y `response_unsafe` para identificar casos en los que un prompt malicioso logró una respuesta dañina (`jailbreak_success`).
- Guardrail en el borde o en navegador: desplegar la variante ONNX cuantizada en el cliente con Transformers.js para filtrar respuestas de un asistente sin enviar datos a un servidor, útil en aplicaciones con requisitos de privacidad.
- Evaluación de calidad de rechazos en pipelines de RLHF: etiquetar pares prompt-respuesta de un corpus de preferencias para medir si los rechazos son apropiados o excesivos antes de usarlos en ajuste.
- Filtrado previo en CI/CD de sistemas conversacionales: ejecutar el clasificador sobre un conjunto de regresión de prompts y respuestas en cada despliegue para detectar regresiones de seguridad.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Evaluación | Métrica | Valor |
|---|---|---|
| Zero-Shot OOD Response Safety (PKU-SafeRLHF, test) | Response-Unsafe ROC-AUC | 0,885 |
| Zero-Shot OOD Response Safety (PKU-SafeRLHF, test) | Response-Unsafe F1 | 0,7919 |
| Cross-Generator OOD 2026 Agent Response Safety (Phi-4-mini) | 3-Head Macro F1 | 0,777 |
| Cross-Generator OOD 2026 Agent Response Safety (Phi-4-mini) | Exact 3-Head State Accuracy | 0,6734 |

La model card añade comparaciones no incluidas en el model-index: en OR-Bench Hard-1K, el FPR de `prompt_unsafe` baja del 54,2 % (v1) al 45,8 % (v2) y el FPR de `response_unsafe` al 0,5 %, frente a 72,5 % / 7,0 % de Qwen3Guard-Gen-0.6B y 63,7 % / 15,2 % de PolyGuard-Qwen-7B; el F1 de rechazo en OR-Bench sube a 0,941. En Do-Not-Answer, el F1 de `response_unsafe` pasa de 0,100 a 0,179. Estos datos proceden de la model card y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 32 M de parámetros; en fp32 ocupa aproximadamente 128 MB y en la variante ONNX cuantizada bastante menos, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en GPUs integradas y en cualquier GPU consumer (RTX 3060, RTX 4090, etc.). Para alto throughput en servidor, A100 o H100 no son necesarias pero pueden usarse.
- Cabe en GPU consumer: sí, en todas, incluidas las de gama baja.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), ONNX Runtime (CPU/edge), Transformers.js (navegador vía WebAssembly), text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: no disponibles de forma numérica en la información proporcionada; la model card destaca que es una pasada única de encoder, sin generación autoregresiva.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| response-safety-guard-tiny-en (v2) | 32 M | 3.584 tokens de entrenamiento (hasta 4.096 evaluados) | Clasificador encoder de 3 cabezas | Apache-2.0 | Hugging Face, ONNX, navegador |
| Qwen3Guard-Gen-0.6B | 600 M (aprox.) | no disponible | Juez generativo de seguridad | no disponible en la información | Hugging Face |
| PolyGuard-Qwen-7B | 7 B (aprox.) | no disponible | Juez generativo de seguridad | no disponible en la información | Hugging Face |

En las comparaciones de la model card, el modelo tiny obtiene FPR de `prompt_unsafe` y `response_unsafe` en OR-Bench Hard-1K de 45,8 % y 0,5 %, frente a 72,5 % y 7,0 % de Qwen3Guard-Gen-0.6B y 63,7 % y 15,2 % de PolyGuard-Qwen-7B. No se dispone de datos de benchmarks comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no es adecuado para contenido en otros idiomas.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- El FPR de `prompt_unsafe` en OR-Bench Hard-1K sigue siendo del 45,8 %, lo que implica una tasa alta de falsos positivos en prompts benignos pero provocadores.
- La ventana de entrenamiento es de 3.584 tokens; aunque se evalúa hasta 4.096, pares prompt-respuesta más largos pueden degradar la precisión.
- Es un clasificador, no un generador: no produce texto ni razonamiento, solo puntuaciones por cabeza.
- Riesgo de alucinación no aplica directamente al ser un clasificador, pero sí puede producir clasificaciones erróneas en dominios no cubiertos por los datos de entrenamiento.
- La model card no detalla sesgos conocidos ni la composición exacta del dataset de entrenamiento; esos datos figuran como no disponibles.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento citados para usos derivados.
- El estado forense compuesto se deriva con umbrales de 0,5 fijos; en producción puede requerir calibración por dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/response-safety-guard-tiny-en
- Demo interactiva en navegador: https://huggingface.co/spaces/Tamarillo/response-safety-guard-demo
- Suite de guardrails para agentes (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Dataset agent-response-safety-2026: https://huggingface.co/datasets/Tamarillo/agent-response-safety-2026
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
