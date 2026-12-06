# Tamarillo/ai-text-forensics-guard-small-en

## Resumen

Tamarillo/ai-text-forensics-guard-small-en es un clasificador binario de texto en ingles disenado para forensia de procedencia: distingue texto generado por IA (`1=ai_generated`) de texto escrito por humanos (`0=human`). Lo desarrolla el autor independiente Tamarillo y se publica bajo licencia Apache-2.0. Se construye sobre `answerdotai/ModernBERT-base` con la cabeza estandar `ModernBertForSequenceClassification`, sin `trust_remote_code`, lo que facilita su integracion en pipelines convencionales de `transformers`.

La version v2 (noviembre de 2026) se centra en dos problemas practicos de los detectores de IA: los falsos positivos sobre hablantes no nativos de ingles (ESL) y la evasion mediante "humanizadores" LLM de segunda pasada. El autor declara reducciones del FPR en IELTS del 18,6 % al 5,2 % y un aumento del TPR@5%FPR frente a texto humanizado de Phi-4-mini de 0,64 a 0,99.

Con 149,6 millones de parametros, contexto de entrenamiento de 2.048 tokens y ventana nativa RoPE de 8.192, es un modelo pequeno orientado a despliegue en CPU, edge y navegador (exporta ONNX y Transformers.js), pensado como guardrail de observabilidad en produccion mas que como detector de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), `ModernBertForSequenceClassification` |
| Parametros totales | 149.606.402 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens entrenados; 8.192 nativos via RoPE |
| Tipos de cuantizacion | ONNX fp16 y ONNX fp32 publicados; cuantizacion adicional no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (`onnx/model.onnx`, `onnx/model_fp16.onnx`) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT-base adaptado a clasificacion de secuencias con dos etiquetas. ModernBERT incorpora attention con RoPE, lo que le permite extender la ventana efectiva hasta 8.192 tokens aunque el entrenamiento se realizo con `max_length=2048`. La inferencia con `attn_implementation="eager"` garantiza paridad numerica con las exportaciones ONNX; en GPU puede activarse SDPA o FlashAttention para mayor throughput.

El entrenamiento combina varios corpus: `Tamarillo/ai-text-forensics-2026` (corpus propio Apache-2.0 con pares limpio/humanizado), `liamdugan/raid`, `yaful/MAGE` y `ChristophSchuhmann/essays-with-instructions` (ensayos academicos humanos anteriores a 2022, usados para reducir falsos positivos sobre ESL sin fuga de IELTS). El autor declara el uso de perdida asimetrica de bajo FPR (`fp_weight=1.65`) y consistencia KL simetrica entre pares limpio-humanizado para robustez frente a humanizadores de segunda pasada. No se especifica el numero total de tokens de entrenamiento ni si hubo RLHF/DPO (no aplica a un clasificador).

## Capacidades

- Clasificacion binaria de texto: humano frente a generado por IA, con probabilidad calibrada (temperatura T=1.0093 en `calibration.json`).
- Deteccion robusta frente a "humanizadores" LLM de segunda pasada (parafraseo adversarial).
- Baja tasa de falsos positivos sobre hablantes no nativos de ingles (auditoria ESL OOD).
- Generalizacion a LLM no vistos en entrenamiento (evaluado con DeepSeek-R1-Distill-Llama-8B OOD).
- Deteccion sobre textos de hasta 2.048 tokens en entrenamiento y hasta 8.192 nativos.
- Exportacion ONNX para CPU/edge y Transformers.js para navegador (WebAssembly).
- No soporta tool calling, agentes, vision ni audio; es exclusivamente un clasificador de texto.
- Solo ingles; sin capacidades multilingues declaradas.

## Casos de uso

- Moderacion de contenido generado por IA en plataformas: filtrar envios sospechosos de ser sinteticos antes de revision humana, usando el umbral de 0,5 con probabilidad calibrada.
- Guardrail en pipelines de observabilidad: etiquetar automaticamente respuestas de un LLM en produccion para auditar la proporcion de texto IA frente a texto humano en logs.
- Verificacion academica con cautela: senalar posibles ensayos generados por IA, con la advertencia de que el FPR sobre ESL es del 5,2 % y no debe usarse como prueba definitiva.
- Deteccion de reseñas falsas o spam: clasificar resenas de producto o comentarios de foros para priorizar la revision manual de los marcados como IA.
- Deteccion de evasion por humanizacion: identificar texto que ha pasado por herramientas de "humanizacion" gracias al entrenamiento con pares limpio-humanizado.
- Despliegue en navegador o edge: integrar el modelo ONNX en una extension o web app via Transformers.js para comprobaciones locales sin enviar texto a un servidor.
- Filtrado previo en datasets: limpiar corpus de entrenamiento eliminando muestras generadas por IA antes de usarlos en fine-tuning.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Evaluacion | Metrica | Valor |
|---|---|---|
| Humanized AI (Phi-4-mini) vs. IELTS ESL humano (OOD) | ROC-AUC | 0,9931 |
| Humanized AI (Phi-4-mini) vs. IELTS ESL humano (OOD) | TPR@5%FPR | 0,9933 |
| Humanized AI (Phi-4-mini) vs. IELTS ESL humano (OOD) | Macro-F1 | 0,9369 |
| Auditoria de falsos positivos ESL humano (IELTS, OOD) | FPR@0,50 | 0,0525 |
| DeepSeek-R1-Distill-Llama-8B limpio y adversarial (OOD) | ROC-AUC | 0,9979 |
| DeepSeek-R1-Distill-Llama-8B limpio y adversarial (OOD) | TPR@5%FPR | 0,994 |

El autor compara en la model card con `desklib/ai-text-detector-v1.01` (FPR ESL 49,5 %, F1 0,587), `fakespot` (F1 0,759) y `RADAR-Vicuna-7B` (F1 0,682), aunque estos valores no se reproducen aqui como benchmark independiente.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,6 GB en fp16 y 1,2 GB en fp32 para los pesos; con activaciones y batch pequeno, menos de 2 GB en fp32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060/4060, T4, L4, A10G, A100 y H100 son suficientes y sobredimensionadas para el modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna; tambien funciona en CPU.
- Despliegue: `transformers` (AutoModelForSequenceClassification), ONNX Runtime (CPU/edge), Transformers.js (navegador via WASM), Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- Latencia y throughput: no disponibles de forma oficial; por tamano (150 M de parametros) se espera inferencia en decenas de milisegundos por texto corto en CPU moderna y en pocos milisegundos en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia |
|---|---|---|---|---|
| Tamarillo/ai-text-forensics-guard-small-en | 149,6 M | 2.048 entrenados / 8.192 nativos | Deteccion IA robusta a humanizadores y ESL | Apache-2.0 |
| desklib/ai-text-detector-v1.01 | 434,0 M | no disponible | Deteccion IA general | no disponible |
| fakespot (detector) | no disponible | no disponible | Deteccion IA general | no disponible |
| RADAR-Vicuna-7B | 7 B | no disponible | Deteccion IA adversarial | no disponible |

Segun la model card, el modelo de Tamarillo supera a los tres en Macro-F1 sobre la prueba cruzada humanizado-IA frente a ESL, con un tamano 2,9 veces menor que desklib. No hay datos independientes que confirmen estas cifras.

## Limitaciones y advertencias

- Solo ingles: no debe aplicarse a texto en castellano u otros idiomas sin evaluacion previa.
- FPR del 5,2 % sobre ensayos ESL: sigue siendo un riesgo real de acusar falsamente a hablantes no nativos; no usar como prueba unica.
- Riesgo de alucinacion no aplica (es un clasificador), pero si de clasificacion erronea en dominios alejados del entrenamiento (texto muy corto, codigo, poesia, generos no vistos).
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`).
- La ventana de 8.192 tokens es nativa via RoPE pero el entrenamiento se hizo a 2.048; el rendimiento mas alla de 2.048 no esta garantizado.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias; conviene validar en el dominio propio antes de produccion.
- La deteccion de texto IA es inherentemente probabilistica y los humanizadores evolucionan; el modelo puede degradarse frente a tecnicas no cubiertas en el corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-text-forensics-guard-small-en
- Dataset propio: https://huggingface.co/datasets/Tamarillo/ai-text-forensics-2026
- Demo interactiva (Space): https://huggingface.co/spaces/Tamarillo/ai-text-forensics-guard-demo
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset RAID: https://huggingface.co/datasets/liamdugan/raid
- Dataset MAGE: https://huggingface.co/datasets/yaful/MAGE
- Dataset essays-with-instructions: https://huggingface.co/datasets/ChristophSchuhmann/essays-with-instructions
- Dataset IELTS ESL: https://huggingface.co/datasets/chillies/ielts-writing-task2-essays
