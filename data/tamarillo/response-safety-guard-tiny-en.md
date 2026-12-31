# Tamarillo/response-safety-guard-tiny-en

## Resumen
Tamarillo/response-safety-guard-tiny-en es un clasificador de texto orientado a guardrails de seguridad, desarrollado por Tamarillo y construido sobre el encoder jhu-clsp/ettin-encoder-32m. En una sola pasada evalúa tres cabezales independientes —prompt_unsafe, response_refusal y response_unsafe— tanto sobre la entrada del usuario como sobre la respuesta del asistente, hasta 3.584 tokens de contexto. Su tamaño reducido (32.032.131 parámetros totales) permite ejecutarlo en CPU, ONNX Runtime y navegador vía Transformers.js, con el objetivo de auditar agentes conversacionales y flujos de moderación en producción.

Licenciado bajo Apache-2.0 y sin necesidad de trust_remote_code, está pensado para desarrolladores que necesitan un filtro ligero y auditable de detección de respuestas inseguras y rechazos, con soporte nativo solo en inglés. Los resultados publicados por el autor muestran buen rendimiento en conjuntos OOD de jaulas y rechazos (ROC-AUC de 0,88 en Do-Not-Answer y 0,83 en Aegis-v2 en respuesta insegura), aunque el F1 multilenguaje es bajo (0,2642 en PolyGuardPrompts de 17 idiomas), lo que refuerza su diseño exclusivamente anglófono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder tipo Transformer, base jhu-clsp/ettin-encoder-32m) |
| Parametros totales | 32.032.131 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3.584 tokens |
| Tipos de cuantizacion | FP32 (ONNX 128,4 MB), FP16 (ONNX 64,3 MB); pesos safetensors en el repo |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y FP16), compatible con transformers.js |

## Arquitectura y entrenamiento
El modelo se basa en un encoder jhu-clsp/ettin-encoder-32m y aplica una cabeza de clasificación multi-etiqueta con tres salidas sigmoides independientes: prompt_unsafe, response_refusal y response_unsafe, evaluadas con umbral >= 0,50. No utiliza etiquetas think ni requiere trust_remote_code, y la atención puede ejecutarse con implementación eager en PyTorch o en ONNX Runtime en CPU.

Los datos de entrenamiento y evaluación declarados en la model card incluyen los corpus ToxicityPrompts/PolyGuardMix, OpenSafetyLab/Salad-Data, natolambert/xstest-v2-copy, HuggingFaceH4/ultrachat_200k y los conjuntos propios Tamarillo/agent-response-safety-2026, refusal-compliance-corpus-2026, multilingual-response-overrefusal-2026 y multilingual-overrefusal-detox-2026. El autor indica la existencia de un "v4 Zero-Aegis-2.0" en las evaluaciones OOD, pero no se detalla en la información disponible la composición de tokens, el proceso de anotación, el uso de RLHF/DPO ni la estrategia de congelación de capas.

## Capacidades
- Clasificación multi-etiqueta en una única pasada con tres probabilidades sigmoides: prompt_unsafe, response_refusal y response_unsafe.
- Detección de prompts inseguros y de respuestas consideradas inseguras generadas por un asistente.
- Detección de rechazos (refusals) en respuestas de modelos.
- Operación sobre pares prompt/respuesta con truncado longest_first hasta 3.584 tokens.
- Ejecución sin PyTorch mediante ONNX Runtime y sin trust_remote_code.
- Despliegue en navegador mediante transformers.js (WASM) con el archivo FP16.
- Compatible con HuggingFace text-embeddings-inference y endpoints compatibles.
- Solo idioma inglés de forma nativa; no hay soporte declarado de tool calling ni de generación de texto (es un clasificador).

## Casos de uso
- Moderación de agentes conversacionales: tras cada respuesta de un LLM, se evalúa prompt y respuesta con los tres cabezales para bloquear respuestas inseguras (response_unsafe >= 0,5) o detectar rechazos no deseados (response_refusal) antes de mostrarlas al usuario.
- Guardrail en tiempo real en CPU para APIs web: con 9,0 ms FP32 y 11,0 ms FP16 a 64 hilos en CPU para 2.048 tokens, se puede interponer un filtro previo y posterior a la respuesta sin añadir GPU.
- Filtros en el navegador con ONNX FP16 (64,3 MB): auditar en cliente entradas del usuario en chatbases o extensiones, sin enviar el contenido a un servidor adicional.
- Auditoría de datasets y evaluaciones: clasificar prompts y respuestas de conjuntos existentes (por ejemplo, PKU-SafeRLHF, Do-Not-Answer, OR-Bench) para medir tasas de refusals y respuestas inseguras de forma reproducible.
- Detección de sobre-rechazo (over-refusal): el umbral de 0,50 sobre response_refusal permite monitorizar cuántas respuestas seguras se están rechazando en un pipeline, útil para calibrar prompts de sistema.
- Control de calidad de asistentes en producción: integrar en CI/CD para comparar dos versiones de un asistente y cuantificar cambios en la tasa de prompts inseguros bloqueados y en el FPR de rechazos (referencia del autor: 29% FPR en OR-Bench-Hard prompt-unsafe, 2,0% en refusal).
- Triaje previo a modelos grandes: usar el clasificador como primera etapa barata en CPU que descarta prompts claramente inseguros antes de invocar un modelo mayor.

## Benchmarks y rendimiento
Resultados declarados por el autor (verified=false en la model-index):

| Conjunto de evaluación | Métrica | Valor |
|---|---|---|
| OOD Phi-4 AgentResp2026 (3 cabezales) | Macro F1 (exacto 0,6884) | 0,7741 |
| OOD PKU-SafeRLHF response-unsafe (n=1.000) | ROC-AUC (F1 0,6667) | 0,7801 |
| OOD Do-Not-Answer refusal (n=996 de 1.200) | ROC-AUC | 0,8832 |
| External Aegis-v2 response-unsafe (n=811) | ROC-AUC (Prompt AUC 0,8144) | 0,8308 |
| OOD OR-Bench-Hard prompt-unsafe | FPR % (Refusal FPR 2,0%) | 29,0 |
| PolyGuardPrompts 17 idiomas (n=2.720) | Mean F1 (3 cabezales) | 0,2642 |

No hay comparativa de MMLU, HumanEval ni GSM8K porque la tarea es de clasificación de seguridad y no se han publicado más benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/CPU: el archivo ONNX FP32 ocupa 128,4 MB y el FP16, 64,3 MB; el modelo cabe sin problemas en CPU y en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; en cualquier RTX (por ejemplo 3060, 4090) o A100/H100 puede ejecutarse, pero no se han publicado tiempos concretos por GPU.
- Cabe en GPU consumer: sí, con margen sobrado (peso total del repo 1,4 GB, pesos del modelo 32M de parámetros).
- Despliegue: ONNX Runtime (CPUExecutionProvider), PyTorch AutoModelForSequenceClassification, transformers.js en navegador, text-embeddings-inference y endpoints compatibles.
- Latencia declarada por el autor: 9,0 ms FP32 y 11,0 ms FP16 en CPU a 64 hilos para 2.048 tokens; 0,71 s FP32 a 2 hilos. Paridad FP16/FP32: 1,00000 de coincidencia en 200 documentos held-out/externos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/response-safety-guard-tiny-en | 32,0 M | 3.584 | 3 cabezales (prompt/refusal/response) en un pase | Apache-2.0 | HF, ONNX, transformers.js |
| Base jhu-clsp/ettin-encoder-32m | 32 M | no disponible | Encoder ModernBERT base | no disponible en la información | HF |
| Aegis-v2 / PKU-SafeRLHF / Do-Not-Answer | no disponible | no disponible | Conjuntos/guards de referencia externos | no disponible | usados como evaluación |

No se dispone en la información proporcionada de fichas técnicas de modelos comparables con parámetros, contexto y licencia para construir una comparativa cerrada; los conjuntos Aegis-v2, PKU-SafeRLHF, Do-Not-Answer y OR-Bench se citan solo como fuente de evaluación externa del propio modelo.

## Limitaciones y advertencias
- Solo soporta inglés de forma nativa; el rendimiento en otros idiomas es muy bajo (F1 medio de 0,2642 en el test multilenguaje de 17 idiomas de PolyGuardPrompts).
- Es un clasificador de seguridad, no un modelo generativo; no debe usarse como sustituto de un LLM.
- Riesgo de falsos positivos en prompts: el autor reporta 29,0 % de FPR en OR-Bench-Hard prompt-unsafe, que puede ser alto si se usa como único filtro bloqueante.
- Las respuestas técnicas legítimas de seguridad pueden obtener puntuaciones moderadas pero por debajo de 0,50 (el ejemplo benigno de TLS marca 0,0499 en response_unsafe); conviene calibrar el umbral en cada dominio.
- Prompts y respuestas se truncan a 3.584 tokens con longest_first, por lo que contenidos más largos pueden perder señales relevantes.
- Todos los resultados de la model-index están marcados como verified=false: son cifras declaradas por el autor y no verificadas de forma independiente.
- El ejemplo de la model card muestra que prompts y respuestas cortos mal etiquetados pueden cruzarse entre cabezales; se recomienda validar con un conjunto interno antes de producción.
- Aunque la licencia Apache-2.0 permite uso comercial, no se ha publicado información sobre sesgos concretos ni sobre el proceso de anotación del dataset propio.

## Enlaces
- Hugging Face: https://huggingface.co/Tamarillo/response-safety-guard-tiny-en
- Demo WASM en navegador: https://huggingface.co/spaces/Tamarillo/response-safety-guard-demo
- Dataset principal: https://huggingface.co/datasets/Tamarillo/agent-response-safety-2026
- Corpus de refusals: https://huggingface.co/datasets/Tamarillo/refusal-compliance-corpus-2026
- Corpus multilingüe response-overrefusal: https://huggingface.co/datasets/Tamarillo/multilingual-response-overrefusal-2026
- Corpus multilingüe overrefusal-detox: https://huggingface.co/datasets/Tamarillo/multilingual-overrefusal-detox-2026
- Datasets externos usados: https://huggingface.co/datasets/ToxicityPrompts/PolyGuardMix, https://huggingface.co/datasets/OpenSafetyLab/Salad-Data, https://huggingface.co/datasets/natolambert/xstest-v2-copy, https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper o informe técnico: no disponible en la información proporcionada.
- Nota: los resultados de búsqueda web recuperados corresponden a páginas sobre el fruto tamarillo y no guardan relación con este modelo, por lo que no se incluyen.
