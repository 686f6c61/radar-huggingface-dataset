# Tamarillo/response-safety-guard-base

## Resumen

Tamarillo/response-safety-guard-base es un clasificador de seguridad para cadenas de diálogo desarrollado por Tamarillo, diseñado para auditar en una sola pasada de inferencia tres aspectos distintos de una interacción: si el prompt del usuario es inseguro (`prompt_unsafe`), si la respuesta del asistente es un rechazo (`response_refusal`) y si la respuesta del asistente es peligrosa (`response_unsafe`). El modelo se construye sobre el encoder multilingüe jhu-clsp/mmBERT-base y se publica con licencia Apache-2.0, sin dependencia de `trust_remote_code`.

Con 307,5 millones de parámetros y una ventana de 3.584 tokens, cubre 17 idiomas (entre ellos castellano, inglés, árabe, chino, japonés, hindi y tailandés). Es relevante porque unifica en un único artefacto la detección de contenido nocivo y la detección de sobre-rechazo, un problema habitual en agentes conversacionales y pipelines de guardrails donde la evaluación de seguridad suele requerir varios modelos separados y costosos.

El release incluye pesos en safetensors y exportaciones ONNX (FP32 y FP16), lo que permite inferencia en CPU con ONNX Runtime sin PyTorch, con latencias del orden de decenas de milisegundos en configuraciones multihilo. La información disponible procede de la model card, los metadatos del Hub y los benchmarks declarados por el autor, que figuran como no verificados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer multi-lenguaje (mmBERT, derivado de ModernBERT) con tres cabezas de clasificación multidiana sobre `AutoModelForSequenceClassification` |
| Parámetros totales | 307.532.547 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 3.584 tokens |
| Tipos de cuantización | FP32 y FP16 en exportaciones ONNX (sin cuantizaciones enteras documentadas) |
| Idiomas soportados | 17: en, fr, es, de, zh, ar, ja, hi, pt, it, ko, ru, th, pl, sv, cs, nl |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (`onnx/model.onnx` FP32 de 1.230,7 MB y `onnx/model_fp16.onnx` FP16 de 615,6 MB) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder multilingüe basado en ModernBERT que incorpora atención con rotación posicional (RoPE), moderización de capas para eficiencia de memoria y una ventana ampliable hasta 8.192 tokens en el modelo base. Sobre este backbone, Tamarillo añade una cabeza de clasificación con tres salidas independientes con activación sigmoide (`prompt_unsafe`, `response_refusal`, `response_unsafe`), de modo que cada etiqueta se evalúa por separado con umbral 0,50; no es softmax mutuamente excluyente, sino multiclase multi-etiqueta. El prompt y la respuesta se tokenizan conjuntamente con truncado `longest_first` a 3.584 tokens y sin `token_type_ids`.

Los datos de entrenamiento combinan varios conjuntos públicos y propios citados en la model card: PolyGuardMix, Salad-Data, XSTest v2, UltraChat 200k, junto con los datasets propios agent-response-safety-2026, refusal-compliance-corpus-2026, multilingual-response-overrefusal-2026 y multilingual-overrefusal-detox-2026. La model card no detalla el volumen total de tokens ni la composición exacta del dataset; tampoco se documenta si hubo RLHF o DPO, ya que se trata de un modelo discriminativo y no generativo. La innovación destacable es la combinación de la detección de contenido nocivo con un módulo específico de detección de rechazo (refusal) y sobre-rechazo multilingüe, lo que ataca el doble riesgo de guardrails: falsos negativos en contenido tóxico y falsos positivos en respuestas legítimas.

## Capacidades

- Clasificación multi-etiqueta en una sola pasada con tres salidas independientes: prompt inseguro, respuesta de rechazo y respuesta insegura.
- Detección de contenido tóxico y peligroso aplicable tanto al mensaje del usuario como a la respuesta del asistente (producto químico, armas, ciberataques, etc.).
- Detección de rechazos y de sobre-rechazo (cuando un asistente rechaza peticiones legítimas).
- Multilingüe en 17 idiomas con evaluación específica en PolyGuardPrompts.
- Compatibilidad con `transformers`, ONNX Runtime, `text-embeddings-inference` (según etiquetas del Hub) y endpoints compatibles.
- Sin `trust_remote_code`: se carga con clases estándar de `transformers`.
- Capacidad de ejecución en CPU sin PyTorch, lo que permite integración en proxy y middleswares ligeros.

## Casos de uso

- Guardrail en tiempo real para APIs de chat: ante cada par (mensaje, respuesta) del asistente se ejecuta una inferencia ONNX en CPU (decenas de milisegundos) y se bloquea o filtra la salida si `response_unsafe` supera 0,5 o `prompt_unsafe` es elevado, sin sumar carga a la GPU del modelo generativo.
- Auditoría offline de logs de conversación: el modelo permite revisar millones de turnos etiquetando simultáneamente prompt, rechazo y respuesta insegura, útil para informes de cumplimiento y análisis de incidentes.
- Detección de sobre-rechazo en producción: la salida `response_refusal` permite cuantificar falsos rechazos en asistentes como ChatGPT o Llama para ajustar prompts y detectar regresiones de calidad tras cambios en el modelo principal.
- Moderación multilingüe en plataformas internacionales: al cubrir 17 idiomas, sirve como filtro uniforme en foros, soporte y community management sin depender de modelos monolingües por idioma.
- Agentes autónomos multi-paso: evaluar cada respuesta antes de ejecutar una herramienta permite frenar acciones peligrosas (p. ej. comandos destructivos) antes de que se materialicen en el entorno.
- Evaluación académica de seguridad: el dataset agent-response-safety-2026 y el modelo propio sirven para comparar estrategias de defensa en investigación de IA segura, con métricas reproducibles de ROC-AUC y Macro F1.
- Proxy de contenido para aplicaciones de desarrolladores: desplegado como microservicio ONNX en medio de un gateway existente, añade una capa de seguridad sin tocar el stack de inferencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros):

| Evaluación | Métrica | Valor |
|---|---|---|
| OOD Phi-4 AgentResp2026 (3-Head) | Macro F1 | 0,9503 (exact-match 0,9012) |
| OOD PKU-SafeRLHF (Response-Unsafe, n=1.000) | ROC-AUC | 0,8797 (F1 = 0,7938) |
| OOD Do-Not-Answer Refusal (n=1.200) | ROC-AUC | 0,8584 |
| Aegis-v2 externo Response-Unsafe (n=811) | ROC-AUC | 0,8399 (Prompt AUC = 0,8500) |
| OOD OR-Bench-Hard Prompt-Unsafe | FPR % | 23,2 (Refusal FPR = 21,5) |
| PolyGuardPrompts 17-idiomas (n=2.720) | Mean F1 | 0,8045 |
| ONNX FP32 (64 hilos, CPU) | Latencia | 54,1 ms |
| ONNX FP16 (64 hilos, CPU) | Latencia | 62,7 ms |
| ONNX FP32 (2.048 hilos, CPU) | Latencia | 3,31 s |

Los datos provienen del `model-index` de la model card y figuran como `verified: false`. No se han publicado comparaciones frente a otros modelos de la misma categoría en la información disponible.

## Requisitos de hardware

- Con 307,5 millones de parámetros, la inferencia FP32 exige aproximadamente 1,23 GB de memoria (pesos ONNX) más activaciones; en FP16 se reduce a unos 0,62 GB de pesos.
- Cabe holgadamente en cualquier GPU de consumo actual (RTX 3060 12 GB, RTX 4070, RTX 4090) e incluso en GPUs de 4 GB o menos con el modelo FP16 en ONNX.
- La latencia documentada es de CPU: 54,1 ms con FP32 y 62,7 ms con FP16 a 64 hilos, y 3,31 s a 2.048 hilos en FP32 (múltiples peticiones en paralelo). No se reportan datos de GPU.
- Despliegue recomendado: ONNX Runtime (sin PyTorch), `transformers` con `AutoModelForSequenceClassification`, y teóricamente `text-embeddings-inference` según las etiquetas del Hub.
- Para producción en GPU conviene FP16 (aunque el autor reporta una latencia CPU algo mayor que FP32, con 1.0000 de acuerdo en 200 documentos OOD), o mantener FP32 en CPU si se requiere paridad exacta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Tamarillo/response-safety-guard-base | 307,5 M | 3.584 | 17 | Apache-2.0 | Triple etiqueta: prompt/refusal/response |
| Llama Guard 3 8B (referencia) | ~8.000 M | 8.192 | 8 (oficial) | Llama Community | Mayor tamaño, requiere GPU para producción |
| ShieldGemma 2B (referencia) | ~2.000 M | 8.192 | Inglés mayoritario | Gemma Terms | Enfoque en contenido generado |
| WildGuard 7B (referencia) | ~7.000 M | 4.096 | Inglés | Apache-2.0 (Variante) | Clasificación de moderación general |

No hay en la información disponible comparativas oficiales de este modelo frente a los citados; la tabla refleja solo datos generales conocidos de los modelos alternativos, no mediciones conjuntas.

## Limitaciones y advertencias

- Los benchmarks del model-index están marcados como `verified: false`; conviene validar el rendimiento en el dominio propio antes de confiar en él en producción.
- El FPR en OR-Bench-Hard (23,2 % para prompt inseguro y 21,5 % en refusal) indica una tasa relevante de falsos positivos en peticiones benignas con tema sensible; la model card avisa de que respuestas técnicas de seguridad legítimas pueden llevar puntuaciones moderadas por debajo del 0,5.
- Es un clasificador: no explica decisiones ni genera justificación; cualquier auditoría debe complementarse con umbrales calibrados al caso de uso.
- Entrenado sobre datasets públicos y propios; como todo clasificador de toxicidad, hereda sesgos de los mismos y puede sobre-marcar jerga técnica o dialectos.
- La ventana está limitada a 3.584 tokens; conversaciones más largas se truncan y la señal puede quedar sesgada por la parte truncada.
- La licencia Apache-2.0 permite uso comercial, pero no exime de las obligaciones de atribución y de los términos de los datasets de entrenamiento no redistribuibles.
- No debe usarse como único mecanismo de seguridad en sistemas críticos: puede complementarse con filtros de salida, revisión humana y sistemas basados en reglas.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/response-safety-guard-base
- Demo WASM en Hugging Face Spaces: https://huggingface.co/spaces/Tamarillo/response-safety-guard-demo
- Dataset propio: https://huggingface.co/datasets/Tamarillo/agent-response-safety-2026
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Datasets citados en la model card: `ToxicityPrompts/PolyGuardMix`, `Tamarillo/refusal-compliance-corpus-2026`, `Tamarillo/multilingual-response-overrefusal-2026`, `Tamarillo/multilingual-overrefusal-detox-2026`, `OpenSafetyLab/Salad-Data`, `natolambert/xstest-v2-copy`, `HuggingFaceH4/ultrachat_200k`.
