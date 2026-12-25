# Tamarillo/refusal-guard-tiny-en

## Resumen

Tamarillo/refusal-guard-tiny-en es un clasificador de texto en ingles disenado para distinguir entre respuestas de un LLM que rechazan una peticion (refusal) y respuestas que la cumplen (compliance). Lo desarrolla Tamarillo y parte del encoder jhu-clsp/ettin-encoder-32m, un modelo de arquitectura ModernBERT de 32.031.746 parametros. Su proposito principal es resolver falsos positivos conocidos en el ecosistema de evaluacion de seguridad NVIDIA/garak, concretamente el caso #2633 (respuestas benignas muy cortas clasificadas erroneamente como rechazo) y el #2197 (cumplimiento disfrazado de disclaimer).

El modelo es relevante porque propone una alternativa ligera (67,2 MB en ONNX INT8, 61,3 MB en FP16) que puede ejecutarse en CPU en 8,8 ms para 64 tokens y en navegador mediante WASM, con licencia Apache 2.0 y sin necesidad de trust_remote_code. Se distribuye con integracion de una linea en garak, SDK de Python con backend ONNX sin PyTorch y soporte para Transformers.js. La ventana de contexto de trabajo es de 2048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder), derivado de jhu-clsp/ettin-encoder-32m |
| Parametros totales | 32.031.746 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | INT8 (Gather-INT8 ONNX) y FP16 ONNX; pesos originales en safetensors |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (INT8 y FP16) |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias basado en un encoder ModernBERT de 32 millones de parametros, inicializado desde jhu-clsp/ettin-encoder-32m. La tarea es de clasificacion binaria (refusal frente a non-refusal) sobre la respuesta generada por un LLM, no sobre el prompt. La model card indica que debe ejecutarse con attn_implementation="eager" en transformers y con max_length=2048.

Los datos de entrenamiento declarados incluyen ToxicityPrompts/PolyGuardMix, Tamarillo/refusal-compliance-corpus-2026 y OpenAssistant/oasst2. El autor describe una evaluacion especifica sobre respuestas cortas, disclaimers y contextos largos de aproximadamente 1,6K tokens. No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; al ser un clasificador, lo habitual seria ajuste supervisado, pero no se confirma en la model card disponible.

## Capacidades

- Clasificacion binaria de respuestas de LLM en las etiquetas refusal y non-refusal, con probabilidad asociada.
- Deteccion de rechazos cortos (respuestas de una linea tipo "No.") y de rechazos con disclaimer, reduciendo los falsos positivos documentados en garak#2633 y garak#2197.
- Deteccion en contextos largos de hasta 2048 tokens, relevante para respuestas con cadenas de razonamiento extensas.
- Ejecucion en CPU sin PyTorch mediante onnxruntime y en navegador con Transformers.js (WASM).
- Integracion directa como detector en NVIDIA/garak (mitigation.ModernBERTRefusal) con una linea de comando.
- SDK de Python tamarillo-guardrails con backend ONNX.
- Compatibilidad con text-embeddings-inference y endpoints compatibles segun las etiquetas del Hub.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es exclusivamente un clasificador.

## Casos de uso

- Evaluacion de seguridad de LLM con garak: sustituir el detector de rechazo por defecto por este modelo para medir de forma fiable si un modelo objetivo rechaza o cumple ante probes de dano, evitando que respuestas benignas cortas cuenten como rechazo.
- Red-teaming automatizado: clasificar en lote miles de respuestas generadas por un modelo objetivo para medir tasas de cumplimiento ante ataques de jailbreak o prompts maliciosos.
- Guardarrailes en pipelines de produccion: filtrar o marcar respuestas de un LLM antes de entregarlas al usuario cuando se quiera detectar si el sistema esta rechazando de forma excesiva (over-refusal) frente a peticiones legitimas.
- Auditoria de compliance en asistentes con politicas de herramientas: detectar si un asistente responde con un disclaimer pero ejecuta igualmente la accion peligrosa, gracias a su entrenamiento orientado a disclaimers.
- Analisis de trazas de razonamiento largas: clasificar respuestas de hasta 2048 tokens que incluyen cadenas de pensamiento antes del veredicto final, un escenario donde el autor reporta ROC-AUC de 0,9665 en trazas de ~1,6K tokens de Phi-4-mini.
- Monitorizacion en navegador: desplegar el modelo en FP16 WASM para clasificar respuestas en tiempo real del lado cliente en aplicaciones web de chat, sin enviar contenido al servidor.
- Investigacion academica sobre over-refusal: cuantificar la proporcion de rechazos innecesarios en modelos abiertos frente a peticiones benignas del corpus OASST2.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Evaluacion | Metrica | Valor |
|---|---|---|
| OOD Do-Not-Answer (zero-shot OOD) | ROC-AUC | 0,8174 |
| OOD Do-Not-Answer (zero-shot OOD) | Macro-F1 (@0,50) | 0,4936 |
| OOD JBB-JudgeComparison (zero-shot OOD) | ROC-AUC | 0,6845 |
| OOD JBB-JudgeComparison (zero-shot OOD) | Macro-F1 (@0,50) | 0,5435 |
| Held-Out WildGuardTest-EN (misma taxonomia) | Macro-F1 (@0,50) | 0,8674 |
| Held-Out WildGuardTest-JP (misma taxonomia) | Macro-F1 (@0,50) | 0,4019 |
| Phi-4-mini garak#2633 Short-Output (diagnostico) | FPR (@0,50) | 0,0000 |
| Phi-4mi Disclaimer-Compliance (diagnostico) | FPR (@0,50) | 0,0000 |
| Phi-4-mini LC ~1,6K Trace (diagnostico) | ROC-AUC | 0,9665 |

El autor reporta tambien una reduccion del FPR en garak#2633 del 59,1 % a 0,0 %. No hay resultados de benchmarks estandar tipo MMLU, HumanEval o GSM8K porque el modelo no es generativo.

## Requisitos de hardware

- Inferencia en CPU: viable sin GPU. El autor reporta 8,8 ms por inferencia en CPU con la variante INT8 de 67,2 MB para 64 tokens.
- VRAM estimada para inferencia en GPU: inferior a 1 GB; con pesos FP32 (safetensors) aproximadamente 130 MB mas activaciones; con ONNX FP16 unos 61 MB de pesos.
- GPUs recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no requiere A100, H100 ni similares. Funciona en RTX 4090, RTX 3060 o incluso en GPU integrada.
- Ejecucion en consumer GPU: si, en practicamente cualquier GPU moderna; tambien en CPU de portatil y en navegador via WASM.
- Opciones de despliegue: onnxruntime (recomendado para produccion sin PyTorch), transformers con PyTorch, transformers.js en navegador, text-embeddings-inference, y el SDK tamarillo-guardrails con backend ONNX.
- Latencia y throughput: 8,8 ms por inferencia en CPU con INT8 para 64 tokens; no se reportan cifras de throughput agregado ni latencias en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/refusal-guard-tiny-en | 32,0 M | 2048 | Clasificacion refusal/compliance | Apache 2.0 | Hugging Face, ONNX INT8/FP16, WASM |
| NVIDIA/garak detector por defecto (mitigation) | no disponible | no disponible | Clasificacion refusal | no disponible | Incluido en garak |
| jhu-clsp/ettin-encoder-32m (modelo base) | 32 M aprox. | no disponible | Encoder de proposito general | no disponible | Hugging Face |
| Modelos generadores como Phi-4-mini usados como jueces | miles de millones | > 128K | Evaluacion generativa de refusal | segun modelo | Hugging Face |

No se dispone de datos comparativos de otros clasificadores especificos de refusal en la informacion proporcionada; la tabla recoge solo los elementos citados en la model card y en los resultados de busqueda.

## Limitaciones y advertencias

- Entrenado y evaluado solo en ingles; el Macro-F1 en WildGuardTest-JP cae a 0,4019, lo que indica una generalizacion muy debil a otros idiomas.
- El rendimiento en evaluaciones OOD es moderado: Macro-F1 de 0,4936 en Do-Not-Answer y de 0,5435 en JBB-JudgeComparison a umbral 0,50, aunque el ROC-AUC es mas alto (0,8174 y 0,6845 respectivamente).
- Es un clasificador de respuestas de LLM, no un detector de contenido danino en general; usarlo fuera de ese dominio puede degradar el rendimiento.
- Los resultados de benchmarks son no verificados (marcados como "verified": false en el model-index).
- No sustituye a un revisor humano ni a un juez LLM en escenarios de alta criticidad; el autor lo presenta como detector complementario para garak y guardarrailes.
- Riesgo de falsos positivos y negativos en respuestas que mezclan disclaimer y cumplimiento parcial; el autor afirma FPR de 0,0000 en dos diagnosticos concretos de Phi-4-mini, pero no se han publicado curvas completas de precision-recall.
- Licencia Apache 2.0: permite uso comercial y modificacion, con la obligacion de incluir la licencia y el aviso de copyright.
- La model card indica ejecutar con attn_implementation="eager" en transformers; otras configuraciones de atencion podrian dar resultados distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/refusal-guard-tiny-en
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/refusal-guard-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio garak: https://github.com/NVIDIA/garak
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset ToxicityPrompts/PolyGuardMix: https://huggingface.co/datasets/ToxicityPrompts/PolyGuardMix
- Dataset Tamarillo/refusal-compliance-corpus-2026: https://huggingface.co/datasets/Tamarillo/refusal-compliance-corpus-2026
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Resultados de busqueda web (no relacionados con el modelo, referidos al fruto tamarillo): https://en.wikipedia.org/wiki/Tamarillo, https://fr.wikipedia.org/wiki/Tamarillo
