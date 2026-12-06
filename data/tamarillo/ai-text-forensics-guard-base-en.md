# Tamarillo/ai-text-forensics-guard-base-en

## Resumen

Tamarillo/ai-text-forensics-guard-base-en es un clasificador de texto en ingles disenado para detectar si un texto ha sido generado por una IA, incluyendo el caso adversarial de textos que han pasado por un "humanizador" de LLM para evadir deteccion. Lo desarrolla Tamarillo y se construye sobre answerdotai/ModernBERT-large, un transformer encoder de 395,8 millones de parametros, con una cabeza de clasificacion binaria estandar (0 = humano, 1 = generado por IA). La version v2 se centra en dos problemas practicos: reducir los falsos positivos sobre humanos no nativos (ESL) y resistir la reescritura adversarial.

El modelo resuelve un problema de gobernanza y observabilidad: integrar un guardrail de procedencia de texto en pipelines de moderacion, auditoria academica o monitorizacion de contenido generado. Su ventana de entrenamiento es de 2.048 tokens, con 8.192 nativos por RoPE, y se distribuye con pesos safetensors y exportaciones ONNX, lo que permite inferencia en CPU, edge y navegador via Transformers.js.

Es relevante ahora porque los detectores clasicos degradan rapidamente frente a reescrituras con LLM y porque penalizan en exceso a hablantes no nativos. Esta version declara una tasa de falsos positivos del 4,3 % sobre ensayos IELTS humanos (OOD) y un TPR@5%FPR de 0,99 sobre IA humanizada de Phi-4-mini, con licencia Apache-2.0 y sin trust_remote_code.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large) con cabeza de clasificacion de secuencias |
| Parametros totales | 395.833.346 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens entrenados; 8.192 nativos por RoPE |
| Tipos de cuantizacion | ONNX fp16 y ONNX fp32 publicados; cuantizaciones GGUF no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx, model_fp16.onnx) |

## Arquitectura y entrenamiento

El modelo es un ModernBERT-large adaptado a clasificacion binaria mediante `ModernBertForSequenceClassification`. ModernBERT sustituye la atencion cuadratica clasica por atencion con RoPE y alternancia de capas de atencion global y local, lo que permite contextos largos con menor coste. La cabeza de clasificacion produce dos logits (humano / IA). El modelo se entrega con calibracion de temperatura documentada (T = 0,9905) en `calibration.json`, y la model card indica paridad numerica entre la implementacion eager y las exportaciones ONNX.

El entrenamiento combina el corpus propio Tamarillo/ai-text-forensics-2026 (con pares limpios y humanizados), liamdugan/raid, yaful/MAGE y ChristophSchuhmann/essays-with-instructions (ensayos academicos humanos anteriores a 2022, Apache-2.0). La innovacion declarada es una perdida asimetrica de bajo FPR (fp_weight = 1,65) y una consistencia KL simetrica entre pares limpio-humanizado, orientada a mantener la deteccion tras una segunda pasada de reescritura con LLM. No se detalla el numero total de tokens de entrenamiento ni si hubo RLHF/DPO (no aplica a un clasificador).

## Capacidades

- Clasificacion binaria de procedencia de texto en ingles: humano frente a generado por IA.
- Deteccion robusta frente a humanizadores de segunda pasada (reescritura con LLM).
- Baja tasa de falsos positivos sobre hablantes no nativos de ingles (ensayos ESL).
- Inferencia en CPU, edge y navegador mediante exportaciones ONNX y Transformers.js.
- Integracion estandar con `transformers` (AutoModelForSequenceClassification) sin trust_remote_code.
- Soporte de contexto largo de hasta 2.048 tokens entrenados y 8.192 nativos.
- No soporta tool calling, agentes, vision ni audio: es un clasificador, no un modelo generativo.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Moderacion de contenido en plataformas: clasificar envios de texto y marcar posibles contenidos generados por IA antes de revision humana, aprovechando el bajo FPR sobre textos legitimos.
- Auditoria academica: detectar ensayos generados por IA y, especialmente, reescritos con humanizadores, con una ventana de 2.048 tokens adecuada para redacciones largas.
- Observabilidad de pipelines generativos: registrar la proporcion de texto de salida que un LLM produce frente a contenido humano en sistemas de atencion o documentacion.
- Guardrail en productos de escritura asistida: alertar al usuario o al revisor cuando un texto enviado parece generado integramente por IA, con umbrales calibrados.
- Deteccion en navegador: usar la exportacion ONNX/WASM para clasificar texto localmente en una extension o web sin enviar datos a un servidor.
- Filtrado de datasets: limpiar corpus de entrenamiento eliminando muestras generadas por IA o humanizadas antes de usarlas en otros modelos.
- Investigacion en forense de texto: servir como linea base reproducible (Apache-2.0) para estudios sobre deteccion adversarial.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Evaluacion | Metrica | Valor |
|---|---|---|
| IA humanizada (Phi-4-mini) vs. ensayos humanos IELTS ESL (OOD) | ROC-AUC | 0,9951 |
| IA humanizada (Phi-4-mini) vs. ensayos humanos IELTS ESL (OOD) | TPR@5%FPR | 0,9933 |
| IA humanizada (Phi-4-mini) vs. ensayos humanos IELTS ESL (OOD) | Macro-F1 | 0,947 |
| Auditoria de falsos positivos en humanos ESL (IELTS, OOD) | FPR @ 0,50 | 0,0433 |
| Forense sobre DeepSeek-R1-Distill-Llama-8B limpio y adversarial (OOD) | ROC-AUC | 0,9976 |
| Forense sobre DeepSeek-R1-Distill-Llama-8B limpio y adversarial (OOD) | TPR@5%FPR | 0,996 |

## Requisitos de hardware

- Inferencia en CPU viable: 395,8 M de parametros, con ONNX fp32 o fp16, sin necesidad de GPU.
- VRAM estimada: aproximadamente 1,6 GB en fp16 y 3,2 GB en fp32 para pesos; con overhead de activaciones, menos de 4 GB en fp16.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090) y en hardware de edge.
- Despliegue: transformers, ONNX Runtime, Transformers.js (WASM) y Text Embeddings Inference (el tag indica compatibilidad con TEI).
- Throughput y latencia: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia |
|---|---|---|---|---|
| Tamarillo/ai-text-forensics-guard-base-en | 395,8 M | 2.048 entrenados / 8.192 nativos | Macro-F1 0,947 en humanizado vs. ESL; FPR ESL 4,3 % | Apache-2.0 |
| desklib/ai-text-detector-v1.01 | 434,0 M | no disponible | Macro-F1 0,587 en la misma prueba; FPR ESL 49,5 % | no disponible |
| fakespot (detector) | no disponible | no disponible | Macro-F1 0,759 en la misma prueba | no disponible |
| RADAR-Vicuna-7B | 7 B | no disponible | Macro-F1 0,682 en la misma prueba | no disponible |

Los datos de comparacion provienen de la model card del autor; conviene tratarlos como declaraciones no verificadas de forma independiente.

## Limitaciones y advertencias

- Solo ingles: el rendimiento en otros idiomas no esta garantizado ni documentado.
- Riesgo de falsos positivos sobre hablantes no nativos, aunque reducido al 4,3 % en la prueba IELTS; no es cero.
- Riesgo de falsos negativos ante humanizadores no vistos o tecnicas adversariales nuevas.
- El modelo clasifica procedencia, no calidad ni veracidad; no debe usarse como prueba definitiva de autoria.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- La ventana de entrenamiento es de 2.048 tokens; textos mas largos se truncan salvo que se gestione el contexto extendido.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias; validar con datos propios antes de produccion.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-text-forensics-guard-base-en
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/ai-text-forensics-2026
- Demo interactiva (WebAssembly ONNX): https://huggingface.co/spaces/Tamarillo/ai-text-forensics-guard-demo
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Dataset RAID: https://huggingface.co/datasets/liamdugan/raid
- Dataset MAGE: https://huggingface.co/datasets/yaful/MAGE
- Dataset essays-with-instructions: https://huggingface.co/datasets/ChristophSchuhmann/essays-with-instructions
