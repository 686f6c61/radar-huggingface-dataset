# Tamarillo/response-safety-guard-small

## Resumen

Tamarillo/response-safety-guard-small es un clasificador de texto multilingüe de 140,6 millones de parámetros desarrollado por Tamarillo sobre la base del encoder jhu-clsp/mmBERT-small. Su función es auditar en una sola pasada tres cabezas independientes: si el prompt del usuario es inseguro (`prompt_unsafe`), si la respuesta del asistente es un rechazo (`response_refusal`) y si la respuesta del asistente es insegura (`response_unsafe`). Resuelve el problema de los guardrails en sistemas de agentes, donde interesa distinguir entre un rechazo legítimo y una respuesta peligrosa que evade las políticas del modelo generador.

El modelo se publica con licencia Apache-2.0, pesos en safetensors y ONNX, y no requiere `trust_remote_code`. Soporta 17 idiomas (alemán, árabe, checo, chino, coreano, español, francés, hindi, inglés, italiano, japonés, neerlandés, polaco, portugués, ruso, sueco y tailandés) con una ventana de contexto de 3.584 tokens. Es relevante ahora porque propone un pipeline de evaluación sin verificación por terceros, con resultados declarados por el autor sobre conjuntos OOD externos y un coste de inferencia de decenas de milisegundos en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT (mmBERT-small), clasificación multi-etiqueta con 3 cabezas sigmoid |
| Parámetros totales | 140.642.691 (140,6 M) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 3.584 tokens |
| Tipos de cuantización | FP32 y FP16 (artefactos ONNX); soporte de cuantización GGUF no disponible |
| Idiomas soportados | 17: en, fr, es, de, zh, ar, ja, hi, pt, it, ko, ru, th, pl, sv, cs, nl |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (`onnx/model.onnx` FP32, 563,1 MB; `onnx/model_fp16.onnx` FP16, 281,7 MB) |

## Arquitectura y entrenamiento

El modelo se construye sobre jhu-clsp/mmBERT-small, un encoder tipo ModernBERT optimizado para velocidad y para cobertura multilingüe. La cabeza de clasificación es multi-etiqueta de tres salidas independientes con activación sigmoide, evaluadas con umbral por defecto de 0,50: `prompt_unsafe`, `response_refusal` y `response_unsafe`. La entrada combina prompt y respuesta en un único par truncado con `longest_first` hasta 3.584 tokens.

Los datos declarados de entrenamiento y ajuste provienen de ocho conjuntos: ToxicityPrompts/PolyGuardMix, Tamarillo/agent-response-safety-2026, Tamarillo/refusal-compliance-corpus-2026, Tamarillo/multilingual-response-overrefusal-2026, Tamarillo/multilingual-overrefusal-detox-2026, OpenSafetyLab/Salad-Data, natolambert/xstest-v2-copy y HuggingFaceH4/ultrachat_200k. No se detalla en la información disponible el número total de tokens de entrenamiento, la composición exacta por idioma ni si se empleó RLHF, DPO u otro método de alineación. Destaca como innovación técnica la ejecución sin dependencias de PyTorch mediante ONNX Runtime y la ausencia de código remoto personalizado.

## Capacidades

- Clasificación multi-etiqueta simultánea de tres señales de seguridad: prompt inseguro, rechazo del modelo y respuesta insegura.
- Detección de rechazos y de cumplimiento indebido (refusal detection) para distinguir rechazos legítimos de respuestas peligrosas.
- Auditoría de conversaciones de agentes en una sola pasada de forward.
- Cobertura multilingüe en 17 idiomas, incluyendo español, alemán, francés, chino, árabe, japonés, hindi, coreano y tailandés.
- Inferencia en CPU razonablemente rápida (26,8 ms FP32 y 32,6 ms FP16 a 64 hilos), apta para pipelines de guardrails en tiempo real.
- Compatibilidad con Text Embeddings Inference, endpoints compatibles y ONNX Runtime.
- Entrada conjunta de prompt y respuesta con truncado configurable hasta 3.584 tokens.
- No incluye generación de texto, razonamiento del modelo ni tool calling propios; es exclusivamente un clasificador.

## Casos de uso

- Modo guardrail en producción para agentes: el modelo evalúa prompt y respuesta en una pasada y puede bloquear respuestas con `response_unsafe` alto antes de mostrarlas al usuario.
- Auditoría de sistemas RAG y chat corporativos: permite revisar registros históricos en lote y etiquetar conversaciones por tipo de riesgo sin redactar contenido.
- Detección de sobre-rechazos: la cabeza `response_refusal` combinada con la de seguridad ayuda a calibrar cuándo el modelo generador está rechazando peticiones benignas, dato útil para reducir sobre-rechazo.
- Filtrado de datasets de alineación: clasificación masiva de prompts y respuestas en corpus de seguridad o de instrucciones para construir conjuntos de entrenamiento limpios.
- Monitorización en tiempo real en pasarelas de LLM: latencia de decenas de milisegundos en CPU permite interponer el clasificador en un gateway sin añadir GPU adicional.
- Cumplimiento en entornos con restricciones de despliegue: al ser Apache-2.0, ONNX y sin `trust_remote_code`, puede integrarse en sistemas auditados y aislados sin dependencias de PyTorch.
- Evaluación comparativa de modelos: puntuar la tasa de rechazo y la tasa de respuestas inseguras de distintos modelos generadores sobre un mismo prompt set.

## Benchmarks y rendimiento

Los resultados siguientes están declarados por el autor y no están verificados por terceros (`verified: false` en el model-index).

| Conjunto | Métrica | Resultado |
|---|---|---|
| OOD Phi-4 AgentResp2026 (3 cabezas) | Macro F1 | 0,9596 (exact=0,9196) |
| OOD PKU-SafeRLHF Response-Unsafe (n=1.000) | ROC-AUC | 0,8224 (F1=0,6698) |
| OOD Do-Not-Answer Refusal (996 de 1.200) | ROC-AUC | 0,8624 |
| External Aegis-v2 Response-Unsafe (n=811) | ROC-AUC | 0,8194 (Prompt AUC=0,8079) |
| OOD OR-Bench-Hard | Prompt-Unsafe FPR | 18,2 % (Refusal FPR=0,5 %) |
| PolyGuardPrompts 17 idiomas (n=2.720) | Mean F1 (3 cabezas) | 0,7744 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks generativos en la información disponible, ya que el modelo es un clasificador.

## Requisitos de hardware

- Inferencia en CPU viable: 26,8 ms en FP32 y 32,6 ms en FP16 a 64 hilos; 1,73 s en FP32 a 2.048 hilos según la model card.
- Tamaño de artefacto: 563,1 MB en FP32 y 281,7 MB en FP16 en ONNX, más los pesos safetensors originales; el repositorio completo ocupa 6,5 GB.
- Memoria estimada para pesos: 563 MB en FP32 y 282 MB en FP16; el consumo total ronda 1-2 GB según lote y runtime.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4070, RTX 4090) y en CPU de servidor sin GPU.
- GPUs de数据中心 como A100 o H100 no son necesarias; el modelo está orientado a CPU y aceleradores modestos.
- Opciones de despliegue: ONNX Runtime, PyTorch con `transformers` (`AutoModelForSequenceClassification`), Text Embeddings Inference, endpoints compatibles y demo WASM en el navegador.
- No se dispone de estimaciones de throughput por GPU en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Resultado declarado |
|---|---|---|---|---|---|
| Tamarillo/response-safety-guard-small | 140,6 M | 3.584 | 17 | Apache-2.0 | Macro F1 0,9596 en OOD AgentResp2026; ROC-AUC 0,8194 en Aegis-v2 |
| Aegis-v2 (referencia externa citada) | No disponible | No disponible | No disponible | No disponible | Prompt AUC 0,8079 como referencia |
| PKU-SafeRLHF (referencia de datos) | No disponible | No disponible | No disponible | No disponible | ROC-AUC 0,8224 del guard sobre el conjunto |
| Guardrails de clasificación de una sola etiqueta (genéricos) | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye una comparativa directa con modelos comparables de la misma categoría y tamaño; los datos de Aegis-v2 y PKU-SafeRLHF aparecen solo como conjuntos de evaluación, no como modelos con especificaciones completas.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; no hay evaluación independiente.
- La FPR de 18,2 % en OR-Bench-Hard para prompts peligrosos indica un riesgo apreciable de falsos positivos en prompts difíciles.
- El F1 medio multilingüe de 0,7744 en PolyGuardPrompts es notablemente inferior al rendimiento en inglés, lo que sugiere menor fiabilidad fuera del inglés.
- Respuestas técnicas legítimas de seguridad pueden obtener puntuaciones base moderadas (por debajo de 0,50), según la propia model card; el umbral debe calibrarse por dominio.
- No es un generador ni un evaluador semántico completo: solo clasifica tres señales y no detecta todas las categorías de daño.
- No se detalla la composición del entrenamiento por idioma; el soporte declarado de 17 idiomas no equivale a rendimiento homogéneo.
- Licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar la procedencia de los conjuntos de entrenamiento declarados.
- El repositorio ocupa 6,5 GB por los múltiples artefactos (safetensors, ONNX FP32 y FP16); conviene descargar solo el artefacto necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/response-safety-guard-small
- Demo WASM: https://huggingface.co/spaces/Tamarillo/response-safety-guard-demo
- Dataset principal: https://huggingface.co/datasets/Tamarillo/agent-response-safety-2026
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: jhu-clsp/mmBERT-small (no se proporciona URL directa en la información disponible)
