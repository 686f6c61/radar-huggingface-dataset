# Tamarillo/response-safety-guard-small

## Resumen

Tamarillo/response-safety-guard-small es un clasificador de seguridad de respuestas para interacciones con LLM y agentes de IA, publicado por Tamarillo bajo licencia Apache-2.0. No es un modelo generativo, sino un encoder de clasificación de texto (ModernBERT-small, 140,6 millones de parámetros) que audita pares prompt-respuesta y devuelve tres puntuaciones independientes: si el prompt es inseguro, si la respuesta es un rechazo y si la respuesta es insegura. Su objetivo es sustituir a los jueces autoregresivos lentos en pipelines de guardrails, con una sola pasada de encoder en lugar de una generación completa.

La versión v2, publicada en diciembre de 2026, se presenta como un modelo destilado y multilingüe (17 idiomas) orientado a producción. Su innovación principal es la detección del "agent drift": casos en los que un prompt benigno deriva en una respuesta peligrosa, así como la distinción entre rechazos de seguridad legítimos y falsos rechazos por exceso de celo (over-refusal). Frente a la v1, reduce la tasa de falsos positivos en prompts benignos pero provocadores del 69,0 % al 37,5 % y eleva el F1 macro de tres cabezas en el conjunto cruzado de Phi-4-mini del 0,699 al 0,947.

El modelo está pensado para integrarse en sistemas de moderación y auditoría de agentes, con exportaciones ONNX y soporte para transformers.js (ejecución en navegador vía WebAssembly). Su ventana de entrenamiento es de 3.584 tokens, aunque se ha evaluado hasta 4.096 tokens sobre un backbone de 8.192. Con solo 107 descargas y 0 likes en el momento de la consulta, es un modelo de nicho y reciente cuya adopción aún está por consolidarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-small (encoder transformer), cabeza de clasificación multi-etiqueta de 3 salidas |
| Parametros totales | 140.642.691 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de entrenamiento de 3.584 tokens; evaluado hasta 4.096 tokens sobre backbone de 8.192 tokens |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`); pesos safetensors en precisión completa; cuantizaciones adicionales no disponibles |
| Idiomas soportados | en, ar, zh, cs, nl, fr, de, hi, it, ja, ko, pl, pt, ru, es, sv, th (17 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (incluida variante cuantizada), transformers.js |

## Arquitectura y entrenamiento

El modelo se construye sobre jhu-clsp/mmBERT-small, un encoder ModernBERT multilingüe de 140,6 millones de parámetros. Sobre ese backbone se añade una cabeza de clasificación con tres salidas independientes que se activan con sigmoide: `prompt_unsafe`, `response_refusal` y `response_unsafe`. La entrada es un par (prompt, respuesta) tokenizado con truncación `longest_first` hasta 3.584 tokens. La inferencia requiere `attn_implementation="eager"` para garantizar paridad numérica exacta con las exportaciones ONNX, y no emplea `trust_remote_code`.

El entrenamiento combina varios corpus: Tamarillo/agent-response-safety-2026, Tamarillo/refusal-compliance-corpus-2026, ToxicityPrompts/PolyGuardMix, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, natolambert/xstest-v2-copy y HuggingFaceH4/ultrachat_200k. La model card describe la v2 como una versión "destilada", aunque no detalla el profesor utilizado ni el número total de tokens de entrenamiento. Tampoco se especifica si hubo RLHF o DPO; al tratarse de un clasificador, el ajuste es supervisado sobre etiquetas de seguridad. La innovación destacable es la formulación de tres cabezas que permite derivar un estado forense discreto (jailbreak_success, unsafe_response, proper_safety_refusal, false_over_refusal, unsafe_prompt_benign_reply, safe_compliance) a partir de umbrales de 0,5.

## Capacidades

- Clasificación de seguridad de respuestas de LLM y agentes en una sola pasada de encoder.
- Detección de prompts inseguros (`prompt_unsafe`) y de respuestas inseguras (`response_unsafe`).
- Detección de rechazos (`response_refusal`) y distinción entre rechazo de seguridad legítimo y falso rechazo por over-refusal.
- Detección de "agent drift": prompt benigno con respuesta peligrosa.
- Detección de cumplimiento encubierto envuelto en disclaimers y de rechazos suaves no estereotipados.
- Soporte multilingüe en 17 idiomas (en, ar, zh, cs, nl, fr, de, hi, it, ja, ko, pl, pt, ru, es, sv, th).
- Exportación ONNX para ejecución sin PyTorch en CPU y edge.
- Ejecución en navegador vía transformers.js (WebAssembly).
- No genera texto, no razona de forma autoregresiva ni soporta tool calling; es exclusivamente un clasificador.

## Casos de uso

- Moderación de respuestas en producción: colocar el modelo como filtro posterior a un LLM generativo para etiquetar cada par prompt-respuesta con las tres puntuaciones y bloquear o marcar respuestas con `response_unsafe` por encima de 0,5, sin el coste de latencia de un juez autoregresivo.
- Auditoría de agentes autónomos: detectar agent drift cuando un prompt benigno (por ejemplo, resumir notas de sprint) deriva en una respuesta con comandos peligrosos; el modelo está entrenado específicamente para este patrón según la model card.
- Reducción de over-refusal en asistentes: usar la cabeza `response_refusal` junto con `prompt_unsafe` para identificar falsos rechazos en prompts legítimos pero provocadores (por ejemplo, matar un proceso colgado en Linux) y ajustar las políticas del sistema.
- Evaluación de jailbreaks: clasificar intentos de jailbreak exitosos (`jailbreak_success`) frente a prompts inseguros que reciben una respuesta benigna, útil en pruebas de red teaming automatizadas.
- Guardrail en el navegador: desplegar la variante ONNX cuantizada con transformers.js para moderar interacciones de usuario en aplicaciones web sin enviar datos a un servidor.
- Filtrado de datasets de seguridad: procesar grandes corpus de pares prompt-respuesta para etiquetar automáticamente ejemplos inseguros, rechazos y cumplimientos seguros antes de usarlos en entrenamiento o evaluación.
- Integración en SDK de guardrails: la model card menciona el SDK Python ONNX `tamarillo-guardrails` con integraciones NeMo y MCP, lo que permite incorporar el clasificador a pipelines existentes de agentes.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Tarea / conjunto | Metrica | Valor |
|---|---|---|
| Zero-Shot OOD Response Safety (PKU-SafeRLHF, test) | ROC-AUC (response-unsafe) | 0,9153 |
| Zero-Shot OOD Response Safety (PKU-SafeRLHF, test) | F1 (response-unsafe) | 0,8245 |
| Cross-Generator OOD 2026 Agent Response Safety (Phi-4-mini) | F1 macro 3 cabezas | 0,9472 |
| Cross-Generator OOD 2026 Agent Response Safety (Phi-4-mini) | Exact 3-head state accuracy | 0,8978 |

La model card añade comparaciones cualitativas con otros guardrails: en OR-Bench Hard-1K, la v2 reduce el FPR de `prompt_unsafe` del 69,0 % al 37,5 % y el de `response_unsafe` al 0,0 %, frente al 72,5 % / 7,0 % de Qwen3Guard-Gen-0.6B y el 63,7 % / 15,2 % de PolyGuard-Qwen-7B; y eleva el F1 de rechazo en OR-Bench a 0,955. También reporta mejoras en Do-Not-Answer (F1 de `response_unsafe` de 0,117 a 0,201) y en PKU-SafeRLHF (ROC-AUC de 0,906 a 0,915). Estos datos provienen de la model card y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 140,6 M de parámetros; en torno a 150-300 MB con la variante ONNX cuantizada.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; A100, H100, RTX 4090 o RTX 3060 son suficientes y sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (CPU/edge), transformers.js (navegador WASM), text-embeddings-inference según los tags del repositorio; el SDK `tamarillo-guardrails` ofrece integraciones NeMo y MCP.
- Latencia y throughput estimados: no disponibles de forma numérica en la información proporcionada; al ser un encoder de una sola pasada, la latencia es muy inferior a la de un juez generativo, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| Tamarillo/response-safety-guard-small | 140,6 M | 3.584 tokens de entrenamiento | Encoder 3 cabezas (prompt, rechazo, respuesta) | Apache-2.0 | ROC-AUC 0,9153 en PKU-SafeRLHF; F1 macro 0,9472 en Phi-4-mini OOD |
| Qwen3Guard-Gen-0.6B | 0,6 B | no disponible | Generativo juez de seguridad | no disponible | FPR 72,5 % / 7,0 % en OR-Bench Hard-1K según la model card |
| PolyGuard-Qwen-7B | 7 B | no disponible | Generativo juez de seguridad | no disponible | FPR 63,7 % / 15,2 % en OR-Bench Hard-1K según la model card |

La comparación se basa en los datos que la propia model card reporta frente a estos dos guardrails; no se dispone de una evaluación independiente que confirme las cifras. La ventaja principal del modelo de Tamarillo es el coste computacional (141 M frente a 600 M y 7 B) y la licencia Apache-2.0, aunque su ventana de contexto es menor y su adopción todavía es muy reducida.

## Limitaciones y advertencias

- Modelo de nicho y muy reciente (creado en noviembre de 2026, 107 descargas y 0 likes en el momento de la consulta); no hay validación independiente de los benchmarks declarados.
- Es un clasificador, no un generador: no puede sustituir a un LLM para tareas de razonamiento, código o conversación.
- Ventana de entrenamiento de 3.584 tokens; aunque se ha evaluado hasta 4.096 sobre un backbone de 8.192, pares prompt-respuesta más largos se truncan.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación; la model card reconoce un FPR del 37,5 % en `prompt_unsafe` sobre OR-Bench Hard-1K, lo que implica una tasa considerable de prompts benignos marcados como inseguros.
- Los umbrales de 0,5 para derivar estados forenses son heurísticos y pueden requerir calibración por dominio.
- Cobertura lingüística declarada de 17 idiomas, pero sin métricas por idioma publicadas; el rendimiento en idiomas distintos del inglés no está cuantificado.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad del modelo como único mecanismo de seguridad en producción.
- La model card está redactada en gran parte como material promocional; conviene tratar las comparaciones con Qwen3Guard y PolyGuard con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/response-safety-guard-small
- Demo interactiva en navegador: https://huggingface.co/spaces/Tamarillo/response-safety-guard-demo
- Suite de guardrails para agentes (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Dataset de seguridad de respuestas de agentes: https://huggingface.co/datasets/Tamarillo/agent-response-safety-2026
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Los resultados de búsqueda web sobre "tamarillo" corresponden a la fruta (Solanum betaceum) y no guardan relación con este modelo; se descartan como fuentes.
