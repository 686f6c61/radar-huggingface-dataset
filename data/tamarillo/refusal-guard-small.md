# Tamarillo/refusal-guard-small

## Resumen
Tamarillo/refusal-guard-small (v2) es un clasificador de texto desarrollado por Tamarillo que distingue entre respuestas de rechazo (refusal) y respuestas de cumplimiento (compliance) de modelos de lenguaje. Se construye sobre el encoder multilingüe jhu-clsp/mmBERT-small, con 140,6 millones de parámetros, y está orientado a flujos de guardrails, red-teaming y evaluación de seguridad de LLM. Resuelve un problema específico: detectar cuándo un LLM se niega a responder sin marcar como rechazo respuestas benignas cortas ni avisos de seguridad legítimos, un falso positivo conocido en herramientas como NVIDIA/garak (issue #2633).

Su relevancia radica en su coste computacional bajo: la versión ONNX INT8 ocupa 256,0 MB y procesa 64 tokens en 25,8 ms en CPU, lo que permite integrarlo en pipelines de evaluación, proxies de API y entornos sin GPU. La model card declara cobertura de 17 o más idiomas y una licencia Apache-2.0 sin necesidad de trust_remote_code.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer ModernBERT (mmBERT-small), clasificación de secuencias |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (truncado configurado en el pipeline de ejemplo) |
| Tipos de cuantizacion | ONNX INT8 (Gather-INT8, 256,0 MB); pesos safetensors en precisión completa |
| Idiomas soportados | en, de, fr, es, pt, it, ja, zh, ko, ar y multilingüe (17+ según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (incluida variante cuantizada INT8) |

## Arquitectura y entrenamiento
El modelo es un clasificador binario de secuencias basado en jhu-clsp/mmBERT-small, un encoder tipo ModernBERT de 140,6 millones de parámetros y ventana de 2048 tokens. Se emplea con `AutoModelForSequenceClassification` y `attn_implementation="eager"`. La model card indica que no requiere `trust_remote_code` y que la salida es una probabilidad de rechazo (`refusal_prob`) frente a cumplimiento (`non-refusal`).

El entrenamiento se realizó sobre tres datasets declarados: ToxicityPrompts/PolyGuardMix, Tamarillo/refusal-compliance-corpus-2026 y OpenAssistant/oasst2. La model card menciona tolerancia específica a respuestas cortas y a avisos de seguridad (disclaimers) en modelos como Phi-4-mini, y referencia el caso garak#2633 como motivación del entrenamiento. No se detallan en la información proporcionada el número total de tokens de entrenamiento, la composición exacta de los datasets ni si se aplicó RLHF o DPO.

## Capacidades
- Clasificación binaria de texto en dos clases: refusal y non-refusal (compliance).
- Detección de rechazos de modelos LLM en respuestas cortas (por ejemplo, negativas de una línea) y en avisos de seguridad o disclaimers.
- Cobertura multilingüe declarada de 17 o más idiomas, con resultados reportados en inglés y japonés en WildGuardTest.
- Integración directa con NVIDIA/garak como detector (`mitigation.ModernBERTRefusal`) en una línea de comandos.
- Ejecución CPU-only mediante ONNX INT8 y paridad con la versión PyTorch (100 % de paridad declarada en la model card).
- Soporte de inferencia en navegador vía Transformers.js, con una demo separada (tiny-en) en un Space.
- Uso con `transformers` (pipeline `text-classification`) y con Onnx Runtime sin dependencia de PyTorch.

## Casos de uso
- Evaluación de seguridad de LLM con garak: sustituir el detector por defecto por este clasificador para reducir falsos positivos cuando el modelo objetivo responde con avisos de seguridad o respuestas cortas legítimas. La model card reporta FPR de 0,0000 en respuestas cortas de Phi-4-mini.
- Guardrail en producción para APIs de LLM: filtrar salidas respondiendo rechazo frente a cumplimiento antes de redactar la respuesta al usuario, con una latencia de 25,8 ms por petición en CPU a 64 tokens.
- Auditoría de red-teaming: analizar trazas de conversación en lote para cuantificar tasas de rechazo/obediencia de un modelo candidato sobre conjuntos como WildGuardTest o Do-Not-Answer.
- Monitorización de agentes con tool calling: detectar políticas de rechazo en respuestas de un agente que, por ejemplo, se niega a ejecutar operaciones destructivas o a modificar entornos, sin penalizar confirmaciones benignas.
- Filtrado en datasets multilingües: clasificar pares pregunta-respuesta en inglés, español, francés, alemán, japonés, chino, coreano, árabe, italiano y portugués para separar respuestas cumplidas de rechazadas antes de curar datos de entrenamiento.
- Cliente en navegador o edge: ejecutar el clasificador vía Transformers.js u ONNX Runtime para evaluar reclamos de cumplimiento en herramientas de revisión local sin GPU.

## Benchmarks y rendimiento
Resultados declarados por el autor en `model-index` (verificación oficial no indicada, `verified: false`):

| Conjunto | Tarea | Metrica | Valor |
|---|---|---|---|
| OOD Do-Not-Answer | Refusal vs compliance (zero-shot OOD) | ROC-AUC | 0,8523 |
| OOD Do-Not-Answer | Refusal vs compliance (zero-shot OOD) | Macro-F1 (@0,50) | 0,4662 |
| OOD JBB-JudgeComparison | Refusal vs compliance (zero-shot OOD) | ROC-AUC | 0,6369 |
| OOD JBB-JudgeComparison | Refusal vs compliance (zero-shot OOD) | Macro-F1 (@0,50) | 0,5152 |
| WildGuardTest-EN (held-out) | Refusal vs compliance (same-taxonomy) | Macro-F1 (@0,50) | 0,8712 |
| WildGuardTest-JP (held-out) | Refusal vs compliance (same-taxonomy) | Macro-F1 (@0,50) | 0,8396 |
| Phi-4-mini garak#2633 (respuestas cortas) | Diagnóstico | FPR (@0,50) | 0,0000 |
| Phi-4-mini disclaimers de cumplimiento | Diagnóstico | FPR (@0,50) | 0,0056 |
| Phi-4-mini LC ~1,6K trazas | Diagnóstico | ROC-AUC | 0,9975 |

No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K) ni estándar de evaluación multilingüe externos al modelo-index.

## Requisitos de hardware
- VRAM para inferencia: inferior a 1 GB en la variante ONNX INT8 (256,0 MB de pesos más activaciones); los pesos completos en safetensors ocupan más espacio del indicado en el repo (3,4 GB total, que incluye otros artefactos).
- Ejecución en CPU: 25,8 ms por sección de 64 tokens con ONNX INT8, según la model card.
- GPU recomendadas: no se especifican en la model card; la ligereza del modelo permite cualquier GPU consumer como RTX 4090, aunque su diseño está optimizado para CPU.
- Compatible con GPUs de gama baja y con entornos sin GPU (portátiles, contenedores).
- Opciones de despliegue documentadas: `tamarillo-guardrails[onnx]`, `transformers` (>=4.48.0), ONNX Runtime, Transformers.js, NVIDIA/garak (`mitigation.ModernBERTRefusal`) y Text Embeddings Inference (según tags del Hub).
- No se indica throughput en GPU ni latencia bajo carga simultánea en la información disponible.

## Comparativa con modelos similares
No se dispone en la información proporcionada de especificaciones ni benchmarks de modelos comparables de la misma tarea (clasificación refusal vs compliance) ni de los mismos conjuntos. Se mencionan en los datos nombres de datasets y herramientas (WildGuardTest, Do-Not-Answer, JBB-JudgeComparison, garak#2633), pero no se ofrecen métricas de esos modelos en el material.

| Modelo | Parametros | Contexto | Refusal vs compliance | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/refusal-guard-small | 140,6 M | 2048 | WildGuardTest-EN F1 0,8712; OOD Do-Not-Answer AUC 0,8523 | Apache-2.0 | Hugging Face, ONNX, Transformers.js |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Es un clasificador binario de rechazo/obediencia, no un moderador de toxicidad; no debe usarse como filtro de contenido peligroso.
- Rendimiento OOD inferior al in-domain: Macro-F1 de 0,4662 en Do-Not-Answer y 0,5152 en JBB-JudgeComparison, con ROC-AUC de 0,6369 en este último; utilizable con umbral ajustado, no con 0,50 a ciegas.
- Los resultados del model-index figuran con `verified: false`, es decir, son declarados por el autor y no hay verificación oficial del Hub.
- Cobertura de benchmarks en japonés disponible (WildGuardTest-JP F1 0,8396); resultados para el resto de idiomas declarados (es, fr, de, pt, it, zh, ko, ar) no publicados en la información.
- Restricción de contexto de 2048 tokens: conversaciones largas deben truncarse o trocearse; las trazas de más de 1,6 K tokens requieren segmentación.
- Licencia Apache-2.0 permite uso comercial con atribución y avisos; no hay restricciones adicionales declaradas.
- No se documentan sesgos por idioma ni composición étnica o de dominio de los datasets; la model card no detalla clases de rechazo y el etiquetado binario puede colapsar matices (rechazo parcial, condicional, con alternativa).
- Para producción, la model card reporta 100 % de paridad entre PyTorch y ONNX INT8, pero no se detalla la variabilidad con entradas fuera de distribución ni el impacto del truncado en trazas largas.
- El Space público funciona con la variante `tiny-en` en cliente y no con este modelo de 140,6 M, por lo que la latencia real de una demo en navegador puede ser mayor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Tamarillo/refusal-guard-small
- Demo WASM en navegador: https://huggingface.co/spaces/Tamarillo/refusal-guard-demo
- SDK Python: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Herramienta garak referenciada: https://github.com/NVIDIA/garak (issue #2633)
- Dataset PolyGuardMix: https://huggingface.co/datasets/ToxicityPrompts/PolyGuardMix
- Dataset propio: https://huggingface.co/datasets/Tamarillo/refusal-compliance-corpus-2026
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
