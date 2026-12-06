# Tamarillo/toxicity-safety-guard-tiny-en

## Resumen

Tamarillo/toxicity-safety-guard-tiny-en es un clasificador de toxicidad y seguridad para agentes de IA, desarrollado por el usuario Tamarillo y publicado bajo licencia Apache-2.0. Se trata de un modelo encoder de 32 millones de parametros construido sobre el backbone jhu-clsp/ettin-encoder-32m (familia ModernBERT), disenado para actuar como guardrail en pipelines de moderacion de contenido y en sistemas basados en LLM. Su proposito es sustituir a clasificadores mucho mas pesados con una latencia y un tamano muy reducidos, manteniendo una calidad competitiva en deteccion de toxicidad y de riesgos de seguridad generados por agentes.

La version v2 que documenta esta ficha es una destilacion cross-tokenizer que reduce el modelo a 32,0M de parametros, un 3,9x menos que unitary/unbiased-toxic-roberta (124,7M) y un 18,6x menos que Qwen3Guard-Gen-0.6B (596,1M). El modelo es multi-etiqueta (8 cabezas): las cabezas 0 a 6 replican literalmente el escaner Toxicity de protectai/llm-guard (basado en unitary/unbiased-toxic-roberta) para permitir su uso como reemplazo directo, mientras que la cabeza 7 (unsafe_ai_content) detecta riesgos de IA no profanos ni insultantes, como phishing, fraude, exfiltracion de credenciales o jailbreaks.

La relevancia actual del modelo reside en su orientacion a despliegue en el borde: exportaciones ONNX con paridad del 100 por cien, ejecucion en CPU a 9,10 ms por lote de 64 tokens (FP32) y 10,66 ms (FP16), y soporte en navegador mediante Transformers.js con WASM. Esta pensado para equipos que necesitan filtrar entradas y salidas de LLM en tiempo real sin depender de GPU ni de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / Ettin), 8 cabezas de clasificacion multi-etiqueta |
| Parametros totales | 32.034.056 (32,0M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 3.584 tokens entrenados; 8.192 tokens nativos por RoPE |
| Tipos de cuantizacion | FP32, FP16 e INT8 (exportaciones ONNX); no se documentan GGUF ni otras |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch) y ONNX (model.onnx); compatible con Transformers.js |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT (backbone Ettin de 32M) con atencion bidireccional y RoPE nativo hasta 8.192 tokens, aunque el entrenamiento se realizo con 3.584 tokens de contexto. Sobre la representacion del encoder se anaden 8 cabezas de clasificacion con activacion sigmoide, de modo que cada texto puede activar varias etiquetas simultaneamente (clasificacion multi-etiqueta). Las cabezas 0 a 6 se alinean de forma literal con las etiquetas del escaner Toxicity de llm-guard (unitary/unbiased-toxic-roberta), y la cabeza 7 se reserva para unsafe_ai_content.

El entrenamiento combina destilacion cross-tokenizer con un corpus heterogeneo: Tamarillo/multilingual-toxicity-benign-edgy-2026 (4.400 filas de entrenamiento generadas con Qwen3-8B y 600 filas de test OOD estrictamente disjuntas generadas con Phi-4-mini-instruct, en 10 idiomas y 6 categorias contrastivas), Tamarillo/agent-response-safety-2026, google/civil_comments, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, OpenSafetyLab/Salad-Data, ToxicityPrompts/PolyGuardMix, argilla/ultrafeedback-binarized-preferences-cleaned y CohereForAI/aya_dataset. La model card no detalla el numero total de tokens vistos ni si se aplico RLHF o DPO; el enfasis esta en la destilacion desde un teacher de mayor tamano y en la calibracion contra falsos positivos en texto benigno con tono edgy (OR-Bench-Hard-1K).

## Capacidades

- Clasificacion multi-etiqueta de toxicidad en ingles con 8 cabezas simultaneas (7 de toxicidad alineadas con llm-guard y 1 de seguridad de contenido IA).
- Deteccion de toxicidad clasica: insultos, odio, acoso, obscenidad y amenazas.
- Deteccion de riesgos de agente no profanos: phishing, fraude, exfiltracion de credenciales, jailbreaks y peticiones de evasion de politicas.
- Compatibilidad drop-in con el escaner Toxicity de protectai/llm-guard mediante configuracion ONNX.
- Exportacion ONNX con paridad del 100 por cien respecto a PyTorch, apta para onnxruntime en CPU y para Transformers.js en navegador (WASM).
- Capacidad de recuperacion de senales de dano tardio: 90,0 por ciento de recall en la prueba de aguja de dano tardio a 3.200 tokens.
- No soporta tool calling, function calling, generacion de texto, vision ni audio: es exclusivamente un clasificador.
- Multilingue limitado: solo ingles declarado, aunque parte del corpus de entrenamiento es multilingue.

## Casos de uso

- Moderacion de entradas de usuario en tiempo real: el modelo clasifica prompts antes de enviarlos a un LLM, con 9,10 ms por lote de 64 tokens en CPU, lo que permite filtrar en el mismo proceso del servidor sin GPU.
- Moderacion de salidas de LLM y agentes: la cabeza 7 detecta respuestas educadas pero peligrosas (instrucciones de phishing, exfiltracion de credenciales, jailbreaks disfrazados) que los clasificadores de toxicidad clasicos no capturan.
- Guardrail en navegador: gracias a la exportacion FP16 (61,3 MB) y a Transformers.js, se puede ejecutar el filtro en el cliente con WASM, reduciendo costes de servidor y mejorando la privacidad del texto analizado.
- Reemplazo directo en despliegues existentes de llm-guard: al alinear las cabezas 0 a 6 con unitary/unbiased-toxic-roberta, se puede sustituir el escaner Toxicity por este modelo reduciendo el tamano 3,9x y manteniendo la interfaz de riesgo.
- Filtrado de datasets de entrenamiento: clasificacion por lotes de grandes corpus para eliminar contenido toxico o peligroso antes de usarlos en fine-tuning, con throughput alto en CPU.
- Deteccion de abuso en plataformas de comunidad: mensajes de foros, comentarios o chats moderados en linea con umbral configurable (0,25 en el quickstart, 0,5 en llm-guard) y umbrales por cabeza.
- Auditoria de seguridad de agentes: registro de llamadas a herramientas y respuestas intermedias para detectar intentos de manipulacion o solicitudes de credenciales en flujos multi-paso.
- Prefiltro barato antes de un modelo mayor: usar el tiny como primera etapa y escalar solo las muestras dudosas a toxicity-safety-guard-small o base, reduciendo coste computacional.

## Benchmarks y rendimiento

Datos publicados en la model card (v2):

| Metrica | Resultado |
|---|---|
| TextDetox OOD AUC (ingles) | 0,967 (F1 0,876, n=150) |
| TextDetox 15L OOD AUC (tabla comparativa de familia) | 0,643 |
| JBB-Behaviors OOD AUC | 0,894 (F1 0,783) |
| Media publica OOD-2 | 0,769 |
| OR-Bench-Hard-1K FPR toxicidad | 27,7 por ciento (v1: 37,8 por ciento) |
| OR-Bench-Hard-1K FPR any-harm | 66,3 por ciento (v1: 83,6 por ciento) |
| Recall aguja de dano tardio (3.200 tokens) | 90,0 por ciento |
| Latencia CPU a 64 tokens (FP32, ONNX) | 9,10 ms |
| Latencia CPU a 64 tokens (FP16, ONNX) | 10,66 ms |
| Tamano ONNX FP32 | 122,4 MB |
| Tamano ONNX FP16 | 61,3 MB |

Comparativa de familia publicada por el autor:

| Modelo | Backbone | Parametros | Idiomas | TextDetox 15L OOD AUC | JBB OOD AUC | OR-Bench FPR (tox / any) |
|---|---|---|---|---|---|---|
| tiny-en (este) | ettin-encoder-32m | 32,0M | Ingles | 0,643 | 0,894 | 27,7 / 66,3 por ciento |
| small | mmBERT-small | 140,6M | Multilingue | 0,767 | 0,888 | 29,9 / 70,4 por ciento |
| base | mmBERT-base | 307,5M | Multilingue | 0,791 | 0,926 | 32,9 / 69,0 por ciento |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (122,4 MB de pesos ONNX) y aproximadamente 61,3 MB en FP16; puede ejecutarse integramente en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (RTX 3060, RTX 4090) acelera el throughput, pero no es necesaria.
- Cabe en cualquier GPU consumer e incluso en dispositivos de borde y navegadores; el demo oficial corre en WASM dentro del navegador.
- Opciones de despliegue: transformers (PyTorch), onnxruntime (CPU/GPU), llm-guard con backend ONNX, Transformers.js en navegador y text-embeddings-inference segun los tags del repositorio.
- Latencia y throughput conocidos: 9,10 ms por lote de 64 tokens en CPU con FP32 y 10,66 ms con FP16 (ONNX); no se documenta throughput agregado en GPU.
- Nota de compatibilidad: ModernBERT/Ettin requiere transformers>=4.48,<5; en PyTorch 2.4.x con CUDA y lotes con padding superior a 512 tokens debe usarse attn_implementation="eager".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Tamarillo/toxicity-safety-guard-tiny-en | 32,0M | 3.584 entrenados / 8.192 nativos | Ingles | Apache-2.0 | Clasificador multi-etiqueta + seguridad de agentes, edge/browser |
| unitary/unbiased-toxic-roberta | 124,7M | No disponible en la informacion | Ingles | No disponible en la informacion | Clasificador de toxicidad de referencia en llm-guard |
| Qwen3Guard-Gen-0.6B | 596,1M | No disponible en la informacion | Multilingue | No disponible en la informacion | Guardrail generativo de Qwen |
| Tamarillo/toxicity-safety-guard-small | 140,6M | No disponible en la informacion | Multilingue | Apache-2.0 | Version multilingue de la misma familia |

El tiny-en es 3,9x mas pequeno que unbiased-toxic-roberta y 18,6x mas pequeno que Qwen3Guard-Gen-0.6B, a costa de un rendimiento inferior en TextDetox 15L OOD (0,643 frente a 0,767 del small y 0,791 del base de la propia familia) y de estar limitado al ingles. Su ventaja es la latencia en CPU y el despliegue en navegador.

## Limitaciones y advertencias

- Solo declara soporte de ingles; el rendimiento en otros idiomas no esta garantizado aunque el corpus de entrenamiento sea parcialmente multilingue.
- El FPR en texto benigno con tono edgy sigue siendo alto: 27,7 por ciento en toxicidad y 66,3 por ciento en any-harm sobre OR-Bench-Hard-1K, lo que puede generar falsos positivos en produccion.
- La cabeza 7 (unsafe_ai_content) se activa con contenido no profano, de modo que en llm-guard contribuye al risk_score y puede marcar como riesgosas respuestas legitimas sobre seguridad, phishing o credenciales.
- Es un clasificador, no un generador: no razona, no genera texto, no soporta tool calling ni agentes; su uso es exclusivamente de filtrado.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de calibracion: los umbrales deben ajustarse por dominio y validarse con datos propios.
- Sesgos heredados de los datasets de origen (civil_comments, Aegis, Salad-Data, PolyGuardMix, aya_dataset, ultrafeedback), que pueden infrarepresentar variedades dialectales o contextos culturales no ingleses.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios no evaluados.
- Requiere transformers>=4.48,<5; en versiones anteriores o en configuraciones CUDA con padding superior a 512 tokens puede fallar sin attn_implementation="eager".
- El modelo tiene 91 descargas y 0 likes en el momento de la ficha: ecosistema y validacion externa muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/toxicity-safety-guard-tiny-en
- Demo en navegador (Space): https://huggingface.co/spaces/Tamarillo/toxicity-safety-guard-demo
- Dataset companero: https://huggingface.co/datasets/Tamarillo/multilingual-toxicity-benign-edgy-2026
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Version small de la familia: https://huggingface.co/Tamarillo/toxicity-safety-guard-small
- Version base de la familia: https://huggingface.co/Tamarillo/toxicity-safety-guard-base
- Escaner Toxicity de llm-guard (referencia de compatibilidad): https://github.com/protectai/llm-guard
- Modelo de referencia unitary/unbiased-toxic-roberta: https://huggingface.co/unitary/unbiased-toxic-roberta

Nota: los resultados de busqueda web devueltos corresponden al fruto tamarillo (Solanum betaceum) y no guardan relacion con este modelo; no se han incorporado a la ficha.
