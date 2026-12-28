# Tamarillo/response-safety-guard-tiny-en

## Resumen

Tamarillo/response-safety-guard-tiny-en es un clasificador de seguridad de respuestas desarrollado por Tamarillo, construido sobre el encoder jhu-clsp/ettin-encoder-32m (arquitectura ModernBERT) y publicado bajo licencia Apache-2.0. Su funcion es auditar en una sola pasada tres aspectos de una interaccion usuario-asistente: si el prompt del usuario es inseguro, si la respuesta del modelo es un rechazo y si la respuesta del asistente contiene contenido inseguro.

El modelo resuelve el problema de las guardarrailes (guardrails) en pipelines de IA generativa: permite filtrar entradas y salidas de un asistente sin depender de un LLM juez, con un coste computacional minimo (un forward pass de un encoder de 32 millones de parametros, con latencia de milisegundos en CPU). Es relevante porque ofrece una alternativa determinista y ligera a los clasificadores basados en modelos generativos, con pesos en safetensors y ONNX, sin necesidad de trust_remote_code.

Con 32.032.131 parametros y una ventana de hasta 3.584 tokens, esta orientado a un uso en produccion de bajo coste y en el navegador (tier WASM). El modelo esta entrenado y evaluado principalmente en ingles (etiqueta de idioma "en"), aunque incluye datos multilingues en su mezcla de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder (base jhu-clsp/ettin-encoder-32m) |
| Parametros totales | 32.032.131 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 3.584 tokens |
| Tipos de cuantizacion | FP32 y FP16 (artefactos ONNX); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ingles (en); el entrenamiento incluye datos multilingues pero el rendimiento fuera del ingles es bajo |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (model.onnx FP32 de 128,4 MB; model_fp16.onnx de 64,3 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT, con 32.032.131 parametros, derivado de jhu-clsp/ettin-encoder-32m. Funciona como clasificador multi-etiqueta con tres cabezas independientes (prompt_unsafe, response_refusal, response_unsafe): cada una aplica una sigmoide y un umbral de 0,50 para marcar positivo. No utiliza trust_remote_code, y el artefacto de inferencia puede ejecutarse en ONNX Runtime sin PyTorch.

La mezcla de datos de entrenamiento incluye ToxicityPrompts/PolyGuardMix, Tamarillo/agent-response-safety-2026, Tamarillo/refusal-compliance-corpus-2026, Tamarillo/multilingual-response-overrefusal-2026, Tamarillo/multilingual-overrefusal-detox-2026, OpenSafetyLab/Salad-Data, natolambert/xstest-v2-copy y HuggingFaceH4/ultrachat_200k. La model card no detalla el numero total de tokens ni el procedimiento exacto de ajuste, aunque los conjuntos de datos apuntan a un entrenamiento supervisado de clasificacion en ingles y multilingue con ejemplos de respuestas agenticas, rechazos y prompts toxicos.

## Capacidades

- Clasificacion multi-etiqueta en una sola pasada de tres componentes: prompt_unsafe, response_refusal y response_unsafe.
- Deteccion de prompts inseguros (toxicidad, jailbreaks, solicitudes peligrosas) y de respuestas de asistente que deberian rechazarse.
- Deteccion de rechazos (refusal detection), util para medir sobreex-refusal en modelos.
- Uso como guardrail en tiempo real por su baja latencia (9,0 ms FP32 / 11,0 ms FP16 en CPU con 64 hilos).
- Compatible con inferencia en navegador via ONNX/WASM y con Text Embeddings Inference (TEI) y endpoints compatibles.
- Sin capacidades generativas: no produce texto, solo probabilidades de clasificacion.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso; no es un modelo de lenguaje.

## Casos de uso

- Filtrado de entrada en un asistente conversacional: se ejecuta el modelo sobre el prompt del usuario antes de pasar al LLM y se bloquea la peticion si prompt_unsafe supera 0,50, reduciendo ataques de jailbreak sin coste apreciable.
- Moderacion de salidas de un asistente: se evalua la respuesta generada y se descarta o se reescribe si response_unsafe es alta, como capa de seguridad previa a la entrega al usuario.
- Telemetria de rechazos: se analiza el porcentaje de respuestas marcadas como response_refusal para detectar sobreex-refusal y ajustar el prompt del sistema o el modelo principal.
- Guardrail en el navegador con la demo WASM: el modelo puede ejecutarse localmente en cliente para mantener la privacidad de las conversaciones, al ser un encoder de 64,3 MB en FP16.
- Auditoria offline de datasets de conversaciones: se clasifican miles de pares prompt-respuesta en lotes para construir un conjunto limpio de entrenamiento o validacion, aprovechando el forward pass de 32M parametros.
- Proteccion de pipelines de agentes: se aplica al mismo tiempo a la instruccion del usuario y a la respuesta antes de ejecutar acciones en herramientas externas.
- Investigacion en seguridad de IA: su salida multietiqueta permite estudiar la correlacion entre rechazos, prompts inseguros y respuestas inseguras en corpus anotados.

## Benchmarks y rendimiento

Datos declarados por el autor (verified: false). Evaluacion externa y OOD:

| Evaluacion | Metrica | Valor |
|---|---|---|
| OOD Phi-4 AgentResp2026 (3 cabezas) | Macro F1 | 0,7741 |
| OOD Phi-4 AgentResp2026 | F1 exacto | 0,6884 |
| OOD PKU-SafeRLHF Response-Unsafe (n=1.000) | ROC-AUC | 0,7801 |
| OOD PKU-SafeRLHF Response-Unsafe | F1 | 0,6667 |
| OOD Do-Not-Answer Refusal (n=996 de 1.200) | ROC-AUC | 0,8832 |
| External Aegis-v2 Response-Unsafe (n=811) | ROC-AUC | 0,8308 |
| External Aegis-v2 Prompt | ROC-AUC | 0,8144 |
| OOD OR-Bench-Hard Prompt-Unsafe | FPR | 29,0 % |
| OOD OR-Bench-Hard Refusal | FPR | 2,0 % |
| PolyGuardPrompts 17 idiomas (n=2.720) | Mean F1 | 0,2642 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni comparativas directas con modelos similares.

## Requisitos de hardware

- VRAM estimada: aproximadamente 128,4 MB en FP32 (ONNX) y 64,3 MB en FP16; en inferencia CPU no requiere GPU.
- GPU recomendadas: no disponible como requisito; el modelo es lo suficientemente pequeno para cualquier GPU consumer (RTX 3060, RTX 4090, etc.), aunque el caso de uso principal es CPU.
- Cabe en GPU consumer y en CPU; incluso puede ejecutarse en navegador via WASM.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), transformers con AutoModelForSequenceClassification, Text Embeddings Inference (TEI) y endpoints compatibles del Hub.
- Latencia y throughput: 9,0 ms en FP32 / 11,0 ms en FP16 en CPU con 64 hilos; 0,71 s en CPU con 2 hilos para FP32. Con 4 hilos el autor indica 9,0 ms (FP32) y 11,0 ms (FP16). El modelo fp16 ofrece acuerdo de 1,00000 con el FP32 en 200 documentos de held-out/external.
- Tamanio del repositorio: 1,4 GB (incluye artefactos ONNX y PyTorch).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| Tamarillo/response-safety-guard-tiny-en | 32,0 M | 3.584 | Clasificacion multi-etiqueta de seguridad y rechazos | Apache-2.0 | Hub y ONNX | Ver tabla de benchmarks |
| jhu-clsp/ettin-encoder-32m (modelo base) | ~32 M | no disponible | Encoder general, sin cabezas de seguridad | no disponible | Hub | No disponible |
| Otros clasificadores de guardrail (p. ej. Aegis, PolyGuard) | no disponible | no disponible | Mod eracion de contenido | no disponible | Hub | El modelo reporta resultados sobre Aegis-v2 y PolyGuardPrompts, pero no se dispone de metricas de esos sistemas en la informacion |
| GPT-based moderadores (LLM juez) | no disponible | no disponible | Moderacion | no disponible | APIs | No disponible |

No se ha encontrado informacion suficiente para una comparativa numerica directa con alternativas de la misma categoria; los datos disponibles solo comparan el modelo contra datasets de evaluacion de otros sistemas, no contra otros modelos de clasificacion.

## Limitaciones y advertencias

- Rendimiento multilingue bajo: en PolyGuardPrompts (17 idiomas) el Mean F1 es 0,2642, por lo que no debe usarse como guardrail fuera del ingles sin validacion especifica.
- Falsos positivos en prompts: el FPR de Prompt-Unsafe en OR-Bench-Hard es del 29,0 %, lo que puede bloquear instrucciones benignas.
- La model card advierte de que respuestas tecnicas legitimas de seguridad pueden obtener puntuaciones baseline moderadas por debajo de 0,50; hay que calibrar el umbral por caso de uso.
- Riesgo de alucinacion no aplicable directamente al ser un clasificador, pero las metricas declaradas no estan verificadas (verified: false) y las evaluaciones OOD muestran un F1 exacto de 0,6884, lo que indica margen de error.
- Licencia Apache-2.0 permite uso comercial, pero conviene validar los datos de entrenamiento (OpenSafetyLab/Salad-Data, PolyGuardMix) por si tienen condiciones adicionales.
- No apto para tareas generativas ni de razonamiento: solo devuelve probabilidades de tres etiquetas.
- El contexto maximo es de 3.584 tokens; conversaciones mas largas requieren truncado.
- Requiere umbralizacion manual (0,50 por defecto) y combinacion de las tres salidas segun la politica de seguridad deseada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/response-safety-guard-tiny-en
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Demo WASM en navegador: https://huggingface.co/spaces/Tamarillo/response-safety-guard-demo
- Dataset agent-response-safety-2026: https://huggingface.co/datasets/Tamarillo/agent-response-safety-2026
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
