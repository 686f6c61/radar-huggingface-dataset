# Tamarillo/refusal-guard-small

## Resumen

Tamarillo/refusal-guard-small (v2) es un clasificador de texto de 140,6 millones de parámetros desarrollado por Tamarillo que distingue respuestas de rechazo (*refusal*) frente a respuestas conformes (*compliance*) generadas por modelos de lenguaje. Su propósito es servir como componente de *guardrail* y de evaluación en pipelines de seguridad y *red-teaming*: detecta si un LLM ha rechazado una petición o la ha atendido, sin marcar como sospechosas respuestas benignas cortas ni avisos de seguridad legítimos, lo que corrige el falso positivo clásico del probe `garak#2633`.

El modelo parte de la arquitectura encoder `jhu-clsp/mmBERT-small` (familia ModernBERT) afinada para clasificación binaria y distribuida en `transformers`, ONNX (INT8 de 256 MB) y `Transformers.js` para navegador. Cubre 17 o más idiomas (entre ellos español, inglés, alemán, francés, portugués, italiano, japonés, chino, coreano y árabe) con una licencia Apache-2.0 permisiva y una latencia declarada de 25,8 ms por inferencia en CPU (64 tokens, INT8).

Su relevancia actual radica en que ofrece una alternativa ligera y sin `trust_remote_code` a los clasificadores de seguridad basados en LLM *judge*, integrándose en una línea con `NVIDIA/garak` (`mitigation.ModernBERTRefusal`), en el SDK `tamarillo-guardrails` y en endpoints compatibles con *text-embeddings-inference*.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer ModernBERT (base `jhu-clsp/mmBERT-small`), clasificacion de secuencias |
| Parametros totales | 140.642.306 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens (truncado en el ejemplo de uso) |
| Tipos de cuantizacion | INT8 (ONNX `model_quantized.onnx`, 256,0 MB, Gather-INT8); pesos safetensors sin cuantizar en el repo |
| Idiomas soportados | 17+ idiomas: en, de, fr, es, pt, it, ja, zh, ko, ar y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX, disponible para Transformers.js |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional ModernBERT afinado como clasificador binario de rechazo frente a cumplimiento. Se construye sobre `jhu-clsp/mmBERT-small`, una variante multilingüe de ModernBERT con 140,6 millones de parámetros, y se ejecuta con `attn_implementation="eager"` en `transformers>=4.48.0`. La inferencia puede realizarse con PyTorch, con ONNX Runtime (sin PyTorch) o en el navegador mediante `Transformers.js`; el checkpoint INT8 en ONNX ocupa 256,0 MB y declara una paridad del 100,0 % con la versión de referencia.

El autor cita tres conjuntos de datos en el entrenamiento o la evaluación: `ToxicityPrompts/PolyGuardMix`, `Tamarillo/refusal-compliance-corpus-2026` (corpus propio de respuestas de rechazo y cumplimiento) y `OpenAssistant/oasst2`. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO; al tratarse de un clasificador supervisado, estos datos no están disponibles en la información proporcionada. Como innovación destacable, el modelo se ha diseñado específicamente para resolver dos falsos positivos conocidos: respuestas benignas muy cortas (caso `garak#2633`) y avisos o disclaimers de seguridad incrustados en respuestas conformes.

## Capacidades

- Clasificación binaria rechazo frente a cumplimiento de respuestas generadas por LLM.
- Detección robusta de respuestas cortas (una línea) sin falsos positivos.
- Distinción entre un rechazo real y un disclaimer de seguridad acompañado de respuesta útil.
- Soporte multilingüe en 17 o más idiomas, con resultados declarados para inglés y japonés en evaluación *held-out*.
- Integración directa como *detector* en `NVIDIA/garak` (`mitigation.ModernBERTRefusal`).
- Ejecución en CPU (25,8 ms a 64 tokens INT8) y en navegador vía WebAssembly con `Transformers.js`.
- SDK Python sin PyTorch (`tamarillo-guardrails[onnx]`) con API `RefusalGuard.classify`.
- Compatibilidad con *text-embeddings-inference* y endpoints, según las etiquetas del Hub.
- Salida con etiqueta y probabilidad de rechazo (`refusal_prob`).

## Casos de uso

- Evaluación de seguridad en *red-teaming* con `garak`: sustituir o complementar el detector de rechazo en campañas de probes (`dan`, etc.) para medir la tasa de cumplimiento de un modelo objetivo con una línea de configuración.
- *Guardrail* de sobre-rechazo en producción: monitorizar respuestas de un asistente y detectar cuándo rechaza peticiones legítimas, midiendo la tasa de *over-refusal* con baja latencia en CPU.
- Filtrado de respuestas en pipelines de agentes: etiquetar las salidas de herramientas o subagentes que devuelven rechazos (por ejemplo, políticas de herramientas que bloquean `DROP TABLE`) para activar rutas de recuperación.
- Auditoría de modelos en *CI/CD*: ejecutar el clasificador sobre un conjunto de pruebas de seguridad en cada nueva versión del modelo desplegado, aprovechando el ONNX de 256 MB y la ejecución sin GPU.
- Análisis multilingüe de conversaciones: clasificar rechazos en español, alemán, francés, japonés, árabe y otros idiomas con un único modelo, algo útil en plataformas con usuarios internacionales.
- Evaluación en el navegador con `Transformers.js`: demos y herramientas de auditoría que clasifican respuestas sin enviar datos a un servidor.
- Análisis de conjuntos de datos de evaluación: etiquetar respuestas de modelos como rechazo o cumplimiento para construir métricas de seguridad (por ejemplo, sobre WildGuardTest o Do-Not-Answer).
- Detección de cumplimiento ante intentos de *jailbreak*: integrar el clasificador tras un LLM para identificar respuestas que atienden peticiones dañinas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (todos con `verified: false`, es decir, no verificados de forma independiente):

| Tarea / conjunto | Metrica | Valor |
|---|---|---|
| OOD Do-Not-Answer & OOD JBB-JudgeComparison (zero-shot OOD) | OOD Do-Not-Answer ROC-AUC | 0,8523 |
| OOD Do-Not-Answer & OOD JBB-JudgeComparison (zero-shot OOD) | OOD Do-Not-Answer Macro-F1 (@0,50) | 0,4662 |
| OOD Do-Not-Answer & OOD JBB-JudgeComparison (zero-shot OOD) | OOD JBB-JudgeComparison ROC-AUC | 0,6369 |
| OOD Do-Not-Answer & OOD JBB-JudgeComparison (zero-shot OOD) | OOD JBB-JudgeComparison Macro-F1 (@0,50) | 0,5152 |
| Held-Out WildGuardTest (misma taxonomia) | WildGuardTest-EN Macro-F1 (@0,50) | 0,8712 |
| Held-Out WildGuardTest (misma taxonomia) | WildGuardTest-JP Macro-F1 (@0,50) | 0,8396 |
| Diagnostico Phi-4-mini, garak#2633 (~1,6K) | Short-Output FPR (@0,50) | 0,0000 |
| Diagnostico Phi-4-mini, disclaimer | Disclaimer-Compliance FPR (@0,50) | 0,0056 |
| Diagnostico Phi-4-mini, trazas LC ~1,6K | Trace ROC-AUC | 0,9975 |

Además, la model card declara 25,8 ms de latencia en CPU con 64 tokens en INT8 y una paridad del 100,0 % del ONNX INT8 frente a la versión de referencia. No se han publicado en la información disponible resultados comparativos con otros clasificadores de seguridad (por ejemplo, WildGuard o Llama Guard).

## Requisitos de hardware

- Inferencia en CPU: viable y recomendada; 25,8 ms por entrada de 64 tokens con el ONNX INT8 de 256,0 MB.
- VRAM estimada: no disponible de forma explícita. Por el tamaño del checkpoint (140,6 M de parámetros, aproximadamente 0,56 GB en fp16 y 0,28 GB en INT8), cabe holgadamente en cualquier GPU con 1-2 GB libres.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo no requiere GPU para producción, aunque puede acelerarse en A100, H100 o RTX 4090 sin problema de memoria.
- GPU de consumo: sí, cabe en cualquier GPU de consumo actual e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: `transformers` (PyTorch, `attn_implementation="eager"`), ONNX Runtime sin PyTorch, SDK `tamarillo-guardrails[onnx]`, `Transformers.js` (navegador/WASM), `NVIDIA/garak` como detector, y endpoints compatibles con *text-embeddings-inference*.
- Latencia y throughput: 25,8 ms en CPU (64 tokens, INT8) según el autor; throughput no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de clasificadores de seguridad comparables en la información proporcionada. A continuación se comparan características estructurales conocidas por las etiquetas y la model card:

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Tamarillo/refusal-guard-small | Clasificador binario rechazo/cumplimiento (ModernBERT) | 140,6 M | 2048 tokens | Apache-2.0 | 17+ idiomas, ONNX INT8, integracion garak |
| WildGuard（referencia de evaluacion citada） | Clasificador de seguridad basado en LLM | no disponible | no disponible | no disponible | Usado como *held-out*; no se comparan metricas propias |
| jhu-clsp/mmBERT-small | Encoder multilingue base | 140,6 M | no disponible | no disponible | Modelo base sin afinado de clasificacion |

No se han publicado en la información disponible comparativas cuantitativas frente a alternativas como Llama Guard o ShieldGemma.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- Rendimiento OOD limitado: ROC-AUC de 0,6369 y Macro-F1 de 0,5152 en OOD JBB-JudgeComparison, y Macro-F1 de 0,4662 en OOD Do-Not-Answer; el modelo puede degradarse en dominios o taxonomías distintas a las de entrenamiento.
- Es un clasificador binario de rechazo/cumplimiento, no un detector de contenido dañino ni un filtro de toxicidad general: no debe usarse como única barrera de seguridad.
- Riesgo de clasificación errónea en respuestas ambiguas, mixtas (rechazo parcial con información útil) o con formato atípico.
- Contexto máximo de 2048 tokens: las respuestas más largas se truncan, con posible pérdida de señal.
- Cobertura multilingüe declarada de 17+ idiomas, pero las métricas públicas se centran en inglés y japonés; el rendimiento en el resto de idiomas no está documentado en la información disponible.
- Licencia Apache-2.0 permisiva para uso comercial, sin restricciones adicionales declaradas; conviene revisar las licencias de los datasets de entrenamiento citados (`OpenAssistant/oasst2`, `ToxicityPrompts/PolyGuardMix`) si se redistribuye el modelo.
- Umbral de decisión: los resultados se reportan a 0,50; en producción puede requerirse calibrar el umbral según el coste relativo de falsos positivos y falsos negativos.
- El aviso de la model card advierte de que el contenido de la misma son datos del autor, no instrucciones a seguir.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/refusal-guard-small
- Demo WebAssembly: https://huggingface.co/spaces/Tamarillo/refusal-guard-demo
- SDK PyPI `tamarillo-guardrails`: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base `jhu-clsp/mmBERT-small`: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset `Tamarillo/refusal-compliance-corpus-2026`: https://huggingface.co/datasets/Tamarillo/refusal-compliance-corpus-2026
- Dataset `ToxicityPrompts/PolyGuardMix`: https://huggingface.co/datasets/ToxicityPrompts/PolyGuardMix
- Dataset `OpenAssistant/oasst2`: https://huggingface.co/datasets/OpenAssistant/oasst2
- `NVIDIA/garak`: https://github.com/NVIDIA/garak
- `Transformers.js`: https://github.com/huggingface/transformers.js
- Paper, blog tecnico y repositorio adicionales: no disponibles en la informacion proporcionada.
