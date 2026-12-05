# Tamarillo/ai-text-forensics-guard-tiny-en

## Resumen

Tamarillo/ai-text-forensics-guard-tiny-en es un clasificador de texto en ingles disenado para detectar si un texto ha sido generado por una IA, incluyendo el caso adversarial de textos que han pasado por un "humanizador" de LLM. Lo desarrolla el usuario Tamarillo y se construye sobre el encoder jhu-clsp/ettin-encoder-32m, un ModernBERT de 32 millones de parametros. La tarea es de clasificacion binaria: la etiqueta 0 corresponde a humano y la 1 a ai_generated.

La version v2 (actualizada en noviembre de 2026) se centra en dos problemas practicos de los detectores de IA: los falsos positivos sobre textos escritos por personas no nativas en ingles (ESL) y la evasion mediante reescritura con humanizadores. El autor declara una reduccion del FPR sobre ensayos IELTS del 19,8 % al 7,0 % y una mejora del TPR@5%FPR frente a texto humanizado de Phi-4-mini del 0,20 al 0,98.

Con solo 32 millones de parametros, contexto de 2.048 tokens entrenados (8.192 nativos por RoPE), licencia Apache-2.0 y exportaciones ONNX y Transformers.js, el modelo esta pensado para despliegue en el borde, en navegador o como guardrail de bajo coste en pipelines de observabilidad y seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder (ModernBertForSequenceClassification) |
| Parametros totales | 32.031.746 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens entrenados; 8.192 nativos por RoPE |
| Tipos de cuantizacion | ONNX fp16 y ONNX fp32 (model_fp16.onnx, model.onnx); cuantizaciones GGUF no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (Python y WebAssembly) |
| Modelo base | jhu-clsp/ettin-encoder-32m |
| Tarea | Clasificacion de texto binaria (0=humano, 1=ai_generated) |
| Etiquetas de salida | human, ai_generated |
| Temperatura de calibracion | 1,0378 (calibration.json) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer ModernBERT de 32 millones de parametros, cargado mediante la clase estandar AutoModelForSequenceClassification sin necesidad de trust_remote_code. La cabeza de clasificacion produce dos logits (humano frente a IA). El autor indica que la inferencia con attn_implementation="eager" garantiza paridad numerica exacta con las exportaciones ONNX, mientras que SDPA o FlashAttention pueden activarse en GPU para mayor throughput.

El entrenamiento combina varios corpus: el dataset propio Tamarillo/ai-text-forensics-2026 (con pares limpios y humanizados), liamdugan/raid, yaful/MAGE y ChristophSchuhmann/essays-with-instructions (ensayos academicos humanos anteriores a 2022, usados para reducir falsos positivos sobre ESL sin fuga de datos IELTS). La innovacion principal es una perdida asimetrica de bajo FPR (fp_weight=1,65) y una consistencia simetrica KL entre pares limpio y humanizado, que penaliza que el clasificador cambie de decision cuando un texto IA se reescribe con un humanizador. No se detalla el numero total de tokens de entrenamiento ni si hubo RLHF o DPO (no aplica en un clasificador).

## Capacidades

- Deteccion binaria de texto generado por IA frente a texto humano en ingles.
- Robustez declarada frente a humanizadores adversariales de segunda pasada (reescritura de texto IA para evadir deteccion).
- Baja tasa de falsos positivos sobre textos de hablantes no nativos (ESL), incluidos ensayos IELTS.
- Clasificacion de fragmentos de hasta 2.048 tokens con truncado; ventana nativa de 8.192 por RoPE.
- Probabilidades calibradas (temperatura 1,0378) para umbralizacion en produccion.
- Exportacion ONNX para CPU y borde, y Transformers.js para navegador via WebAssembly.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un clasificador puro.
- Multilingue: no, solo ingles.

## Casos de uso

- Moderacion de contenido generado por usuarios: clasificar envios en foros, comentarios o resenas para marcar posibles textos generados por IA antes de su publicacion, usando el umbral de probabilidad calibrada.
- Guardrail en pipelines de observabilidad: integrar el modelo como filtro previo en sistemas que registran respuestas de LLM y necesitan etiquetar procedencia (humano frente a IA) de forma barata.
- Deteccion de fraude academico: puntuar ensayos y trabajos en ingles, con especial cuidado en estudiantes ESL gracias al FPR reducido sobre ensayos IELTS.
- Filtrado de datos para entrenamiento: descartar muestras sinteticas de un corpus antes de usarlo para entrenar otros modelos, mediante clasificacion por lotes.
- Deteccion de evasion con humanizadores: monitorizar si un texto que ya fue marcado como IA ha sido reescrito para evadir el detector, aprovechando la robustez declarada frente a humanizadores de segunda pasada.
- Despliegue en navegador o borde: usar la exportacion Transformers.js/ONNX para clasificar texto localmente en el cliente sin enviar datos a un servidor, util en herramientas de privacidad.
- Analisis forense de contenido: etiquetar grandes volumenes de texto en ingles para auditorias de procedencia en medios o plataformas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Evaluacion | Metrica | Valor |
|---|---|---|
| IA humanizada (Phi-4-mini) frente a ensayos ESL IELTS (OOD) | ROC-AUC | 0,9896 |
| IA humanizada (Phi-4-mini) frente a ensayos ESL IELTS (OOD) | TPR@5%FPR | 0,96 |
| IA humanizada (Phi-4-mini) frente a ensayos ESL IELTS (OOD) | Macro-F1 | 0,9142 |
| Auditoria de falsos positivos sobre ensayos humanos ESL (IELTS, OOD) | FPR@0,50 | 0,07 |
| Forense sobre LLM de 2025-2026 no vistos (DeepSeek-R1-Distill-Llama-8B, limpio y adversarial, OOD) | ROC-AUC | 0,9975 |
| Forense sobre LLM de 2025-2026 no vistos (DeepSeek-R1-Distill-Llama-8B, limpio y adversarial, OOD) | TPR@5%FPR | 0,9901 |

El autor compara ademas el Macro-F1 en la prueba cruzada humanizado frente a ESL con desklib (0,587), fakespot (0,759) y RADAR-Vicuna-7B (0,682), frente al 0,914 de este modelo.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 (32 M de parametros); en fp16 aproximadamente 64 MB de pesos mas activaciones.
- Cabe en cualquier GPU de consumo, incluida una GTX 1650 o una iGPU; tambien funciona en CPU.
- GPU recomendadas: no requiere GPU dedicada; en servidores, cualquier A100, H100 o RTX 4090 ofrece latencia muy baja, aunque el modelo esta optimizado para CPU y borde.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (CPU/borde), Transformers.js (navegador via WebAssembly), text-embeddings-inference y endpoints compatibles segun los tags del repositorio.
- Latencia y throughput: no disponibles de forma numerica en la informacion proporcionada; el autor lo califica como "ultra-fast edge tier".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (humanizado vs ESL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ai-text-forensics-guard-tiny-en | 32,0 M | 2.048 (8.192 RoPE) | 0,914 | Apache-2.0 | Hugging Face, ONNX, navegador |
| desklib/ai-text-detector-v1.01 | 434,0 M | no disponible | 0,587 | no disponible en la informacion | Hugging Face |
| fakespot (detector) | no disponible | no disponible | 0,759 | no disponible en la informacion | Hugging Face |
| RADAR-Vicuna-7B | 7 B | no disponible | 0,682 | no disponible en la informacion | Hugging Face |

Este modelo es 13,6 veces mas pequeno que desklib segun el autor. Los datos de comparacion provienen de la model card y no han sido verificados de forma independiente.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado.
- Es un clasificador de procedencia, no un verificador de hechos: puede producir falsos positivos y falsos negativos, y no debe usarse como prueba definitiva en contextos academicos o legales sin revision humana.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false).
- El FPR del 7 % sobre ensayos ESL sigue siendo relevante; en entornos con muchos hablantes no nativos conviene ajustar el umbral.
- La robustez frente a humanizadores se evalua con un conjunto concreto (Phi-4-mini, DeepSeek-R1-Distill-Llama-8B); no hay garantia frente a humanizadores no vistos.
- Contexto de 2.048 tokens entrenados: textos mas largos se truncan o requieren segmentacion.
- Licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye sin garantias.
- No es un modelo generativo: no responde preguntas ni mantiene conversaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-text-forensics-guard-tiny-en
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/ai-text-forensics-2026
- Demo interactiva en navegador: https://huggingface.co/spaces/Tamarillo/ai-text-forensics-guard-demo
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset liamdugan/raid: https://huggingface.co/datasets/liamdugan/raid
- Dataset yaful/MAGE: https://huggingface.co/datasets/yaful/MAGE
- Dataset ChristophSchuhmann/essays-with-instructions: https://huggingface.co/datasets/ChristophSchuhmann/essays-with-instructions
- Dataset chillies/ielts-writing-task2-essays: https://huggingface.co/datasets/chillies/ielts-writing-task2-essays
