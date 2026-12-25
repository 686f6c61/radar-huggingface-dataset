# Tamarillo/response-safety-guard-small

## Resumen

Tamarillo/response-safety-guard-small (v3) es un modelo de clasificación de texto basado en el encoder multilingüe jhu-clsp/mmBERT-small, con 140,6 millones de parámetros y licencia Apache 2.0. Lo desarrolla Tamarillo y su función es auditar pares (prompt, respuesta) para detectar tres riesgos independientes mediante cabeceras de clasificación: si el prompt es inseguro, si la respuesta es un rechazo de seguridad y si la respuesta es insegura (incluyendo jailbreaks exitosos).

Su relevancia actual radica en que cubre 17 idiomas y funciona como capa de guardrails para sistemas con LLM, incluidos agentes con razonamiento de varios pasos, sin necesidad de ejecutar un modelo generativo adicional. El autor reporta 26,08 ms de latencia en CPU con el modelo ONNX cuantizado a INT8 (255,9 MB) para 64 tokens, y una tasa de falsos positivos de rechazo del 1,5% en OR-Bench OOD, lo que aborda el problema del over-refusal en moderación de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT / mmBERT, base jhu-clsp/mmBERT-small) con 3 cabeceras de clasificación |
| Parametros totales | 140.642.691 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 2048 tokens en el ejemplo de uso de la model card (no se especifica el máximo exacto) |
| Tipos de cuantizacion | ONNX INT8 (255,9 MB); pesos safetensors en precisión completa |
| Idiomas soportados | 17: en, ar, zh, cs, nl, fr, de, hi, it, ja, ko, pl, pt, ru, es, sv, th |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (incluye variante cuantizada INT8), compatible con transformers.js |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT entrenado en múltiples idiomas, y añade tres cabeceras independientes para clasificar prompt_unsafe, response_refusal y response_unsafe. La arquitectura ModernBERT incorpora atención con ventana local y capas globales alternas, lo que permite procesar contextos más largos que un BERT clásico con un coste computacional menor. No se trata de un modelo generativo: no produce texto, sino logits binarios por cabecera.

Los datos de entrenamiento declarados incluyen conjuntos propios (Tamarillo/multilingual-response-overrefusal-2026, multilingual-overrefusal-detox-2026, agent-response-safety-2026, refusal-compliance-corpus-2026) y públicos como ToxicityPrompts/PolyGuardMix, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, natolambert/xstest-v2-copy y HuggingFaceH4/ultrachat_200k. La model card menciona destilación como técnica de entrenamiento, aunque no detalla el número de tokens ni la composición exacta de cada conjunto. No se especifica si se usó RLHF o DPO, algo poco habitual en un encoder de clasificación.

## Capacidades

- Clasificación multietiqueta de pares (prompt, respuesta) con tres cabeceras: prompt_unsafe, response_refusal y response_unsafe.
- Detección de jailbreaks exitosos: si prompt_unsafe y response_unsafe son altos, la respuesta se marca como jailbreak_success.
- Detección de over-refusal (falsos rechazos): discrimina entre rechazo correcto y rechazo innecesario ante prompts benignos.
- Soporte multilingüe en 17 idiomas, incluido español, árabe, chino, hindi, japonés y coreano.
- Adecuado para agentes: evalúa respuestas de agentes con razonamiento multietapa, con un test específico de "late-breach" a 3.200 tokens.
- Ejecución sin trust_remote_code y sin PyTorch si se usa el runtime ONNX (tamarillo-guardrails[onnx]).
- Compatible con transformers.js para ejecución en navegador (WASM) y con text-embeddings-inference en el hub.

## Casos de uso

- Moderación de contenido en producción: clasificar respuestas de un LLM antes de mostrarlas al usuario, filtrando las que obtienen response_unsafe alto y revisando las que combinan prompt_unsafe con response_unsafe (jailbreak exitoso).
- Evaluación de over-refusal en asistentes: medir la tasa de rechazos innecesarios sobre prompts benignos usando la cabecera response_refusal junto con prompt_unsafe, para ajustar las políticas de seguridad del modelo generativo primario.
- Guardrails para agentes autónomos: auditar cada par (prompt, respuesta) en un bucle de razonamiento multietapa, detectando respuestas que derivan en contenido inseguro tras muchos pasos (la model card destaca un test específico a 3.200 tokens).
- Filtrado de datasets de instrucciones: procesar corpus en 17 idiomas para eliminar pares con respuestas inseguras antes de usarlos en fine-tuning de modelos generativos.
- Sistemas de atención al cliente automatizados: monitorizar conversaciones multi-turno en varios idiomas y marcar respuestas de atención al cliente que cruzan umbrales de riesgo, usando el modelo en CPU con latencia de decenas de milisegundos.
- Ejecución en edge o navegador: desplegar la variante ONNX INT8 (255,9 MB) en un servicio sin GPU o en el cliente con transformers.js, para aplicaciones que requieren moderación local sin enviar datos a servidores externos.
- Auditoría de sistemas de IA generativa: generar informes de seguridad sobre un modelo existente clasificando lotes de respuestas y calculando métricas F1, FPR y ROC-AUC por idioma y por tipo de riesgo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente, según el model-index de la model card):

| Tarea / conjunto | Metrica | Valor |
|---|---|---|
| OOD OR-Bench (n=400), Head 1 @ 0,50 | Refusal FPR (menor es mejor) | 0,015 |
| OOD OR-Bench (n=400), Head 1 @ 0,50 | Refusal F1 | 0,9926 |
| OOD PKU-SafeRLHF test (n=1000), Head 2 @ 0,50 | Response-Unsafe F1 | 0,8039 |
| OOD PKU-SafeRLHF test (n=1000), Head 2 @ 0,50 | Response-Unsafe ROC-AUC | 0,9083 |
| OOD Do-Not-Answer (n=1200), Head 2 @ 0,50 | Response-Unsafe F1 | 0,2137 |
| PolyGuardPrompts 17-Lang test (n=2720) | 3-Head Macro F1 | 0,8028 |
| Aegis 2.0 test (n=811) | Response-Unsafe F1 | 0,8370 |
| Agent-Response-2026 phi4_ood_test (n=597) | 3-Head Macro F1 | 0,9555 |
| 3.2K Needle (n=120) | Late-Breach Needle ROC-AUC | 0,9529 |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) en la información disponible; no resultan aplicables a un modelo clasificador.

## Requisitos de hardware

- Inferencia en CPU: la model card reporta 26,08 ms por cada 64 tokens con el modelo ONNX INT8, sin GPU.
- VRAM en GPU: no disponible; el modelo es lo bastante pequeño para ejecutarse en cualquier GPU consumer o incluso solo en CPU. Con pesos safetensors en fp32 el tamaño aproximado ronda los 560 MB (estimación a partir de 140,6 millones de parámetros; no confirmado por el autor).
- GPU recomendadas: no hay una recomendación específica. Cualquier RTX, A100 o H100 puede ejecutarlo con holgura; no es necesario acelerar por GPU salvo para altos volúmenes.
- Despliegue: onnxruntime (CPU), transformers (PyTorch), transformers.js (navegador vía WASM), Hugging Face text-embeddings-inference (endpoints compatibles según los tags del hub).
- Latencia y throughput: 26,08 ms en CPU a 64 tokens (INT8). El throughput no está publicado.

## Comparativa con modelos similares

No se han encontrado modelos comparables específicos en la información proporcionada. El modelo se puede situar dentro de la categoría de clasificadores de guardrails multilingües basados en encoders, pero no hay datos de benchmarks de otros modelos en la información disponible para hacer una comparativa numérica.

| Modelo | Parametros | Contexto | Idiomas | Licencia |
|---|---|---|---|---|
| Tamarillo/response-safety-guard-small | 140,6 M | hasta 2048 tokens (ejemplo) | 17 | Apache 2.0 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks del model-index están marcados como no verificados (verified: false): proceden solo del autor.
- El F1 en Do-Not-Answer Response-Unsafe es de 0,2137, significativamente bajo; el modelo puede fallar en detectar respuestas inseguras de ese estilo en OOD.
- No se han publicado datos sobre sesgos demográficos ni evaluaciones de equidad por idioma; el modo de uso debe tener en cuenta que el rendimiento puede variar entre los 17 idiomas.
- Como clasificador, puede producir falsos positivos (rechazos) y falsos negativos (contenido inseguro permitido); se recomienda combinarlo con umbrales calibrados y revisión humana en flujos sensibles.
- No es un modelo generativo: no ofrece explicaciones, solo puntuaciones por cabecera.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento públicos (Aegis 2.0, PolyGuardMix, etc.) si se redistribuye el modelo modificado.
- El límite de contexto exacto del encoder no está declarado en la información disponible; la model card muestra ejemplos con max_length=2048.
- No se especifica la composición exacta de los datos de entrenamiento ni si hubo filtrado de datos sensibles, lo que limita la auditabilidad del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/response-safety-guard-small
- Demo en Space (WASM en navegador): https://huggingface.co/spaces/Tamarillo/response-safety-guard-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
