# noorfatima4428/qwen2.5-0.5b-urdu-en-sft-lora

## Resumen

El modelo `noorfatima4428/qwen2.5-0.5b-urdu-en-sft-lora` es un adaptador LoRA de ajuste supervisado (SFT) para generación de texto conversacional bilingüe urdu-inglés, construido sobre una versión preentrenada de forma continua del modelo base Qwen2.5-0.5B. Lo desarrolla la autora noorfatima4428 en el marco de un proyecto de semestre (CS 417) de la NUST SEECS. No se trata de un modelo completo, sino de un adaptador PEFT que debe aplicarse sobre el modelo CPT `noorfatima4428/qwen2.5-0.5b-urdu-cpt-lora`, el cual a su vez se monta sobre `Qwen/Qwen2.5-0.5B`.

El problema que aborda es el bajo rendimiento del modelo base Qwen2.5-0.5B en urdu: el ajuste continuo con LoRA sobre 30 millones de tokens (75% urdu, 25% inglés de replay) reduce la perplejidad en urdu de 13,20 a 5,13, y el posterior SFT sobre 39.106 ejemplos de chat bilingüe eleva la puntuación de un juez automático de 2,24 a 3,64 sobre 5. Es relevante como ejemplo reproducible de adaptación lingüística de bajo coste (2,6 h de CPT y 2,0 h de SFT en 2 x T4) para una lengua de bajos recursos como el urdu.

La arquitectura subyacente es un transformer decoder-only de Qwen2.5 con 0,5B parámetros y 32.768 tokens de contexto, aunque el entrenamiento se realizó con longitud de secuencia de 1024. La licencia es de solo uso para investigación, lo que restringe su explotación comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), adaptador LoRA sobre modelo CPT |
| Parametros totales | 0,5B (modelo base Qwen2.5-0.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base); entrenamiento con max length 1024 |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no publica cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | urdu (ur), ingles (en) |
| Licencia | research-use-only (other) |
| Formato de pesos | safetensors (PEFT/LoRA) + `token_rows.safetensors` con filas de embedding entrenadas |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B, un transformer decoder-only denso con atención causal estándar y capa de salida atada a los embeddings de entrada (tied embeddings). El proceso consta de dos fases. Primero, un preentrenamiento continuo (CPT) con LoRA de rango 64 y alpha 128, dropout 0,05, sobre los módulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, con predicción del siguiente token sobre 30,0M tokens (22,5M urdu del corpus del curso y 7,5M inglés de HuggingFaceFW/fineweb, un 75% urdu). Se usó longitud de secuencia 1024, 65.536 tokens por paso, 457 pasos, learning rate 0,0002 con 3% de warmup, semilla 1337 y precisión mixta fp16 en 2 x T4 durante 2,6 h. El adaptador CPT se fusionó en el modelo base en bf16.

Segundo, un SFT con LoRA (mismo rango, alpha y módulos) sobre 39.106 ejemplos de chat bilingüe (12,05M tokens, 48% urdu por tokens, 2.197 multiturno) en la plantilla ChatML de Qwen, con pérdida solo en los turnos del asistente. Se entrenaron 2 épocas, 64 conversaciones por paso (1.224 pasos), learning rate 0,0002, longitud máxima 1024 y semilla 1337, en 2,0 h. Una innovación técnica destacable es el entrenamiento explícito de las filas de embedding de los tokens especiales `<|im_start|>` y `<|im_end|>`: en Qwen2.5-0.5B base estas filas no están entrenadas y, con la capa de salida atada, el LoRA por sí solo no puede enseñar al modelo a terminar su turno. Estas filas se distribuyen en `token_rows.safetensors` y son imprescindibles para que el modelo se detenga. Los datos de SFT se descontaminaron contra los prompts de evaluación.

## Capacidades

- Generación de texto conversacional multiturno en urdu e inglés, con plantilla ChatML.
- Comprensión y generación en urdu tras el CPT, con reducción de perplejidad del 61% respecto al base.
- Respuesta a instrucciones (question answering, resumen, traducción) en ambos idiomas, aunque con calidad limitada.
- Terminación correcta de turno gracias a las filas de embedding entrenadas de `<|im_start|>` y `<|im_end|>`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada a urdu e inglés; no se reporta comportamiento en otras lenguas.

## Casos de uso

- Chatbot bilingüe de bajo coste para atención al cliente en urdu e inglés: el modelo mantiene conversaciones multiturno con la plantilla ChatML y puede desplegarse en hardware modesto, aunque su tasa de alucinación en QA (66% según el juez) exige supervisión humana o verificación posterior.
- Generación de respuestas en urdu para foros y comunidades: el CPT reduce la perplejidad en urdu a 5,77, lo que permite producir texto más fluido que el base en esa lengua, adecuado para borradores que un humano revise.
- Prototipado de asistentes educativos en contextos de bajos recursos: al entrenarse en 2 x T4 en menos de 5 h, sirve como base reproducible para experimentos académicos de adaptación lingüística.
- Investigación en adaptación de lenguas de bajos recursos: el modelo documenta ablaciones (75% urdu en CPT frente a 50% y 100%) y un estudio pareado del efecto del CPT, útil como referencia metodológica.
- Traducción asistida urdu-inglés como borrador: aunque el juez puntúa la traducción en 2,83 hacia urdu y 3,67 hacia inglés, puede emplearse como primera pasada en flujos con revisión humana.
- Generación de datos sintéticos de chat en urdu para aumentar corpus de entrenamiento: el modelo puede producir pares pregunta-respuesta que luego se filtran y validan.
- Demostraciones y docencia sobre PEFT y LoRA: el repositorio incluye el código de carga con `merge_and_unload` y la inyección de filas de embedding, útil para enseñar el flujo completo.

## Benchmarks y rendimiento

Datos publicados en la model card. Perplejidad de test sobre texto retenido (urdu: split de test del corpus; inglés: FineWeb retenido), 1M tokens cada uno, fp32. Juez: google/gemma-4-12B-it (4 bits) puntuando 72 prompts (36 urdu, 36 inglés) en precisión, fluidez y seguimiento de instrucciones, escala 1-5. Decodificación greedy, hasta 512 tokens nuevos.

| Modelo | PPL urdu | PPL inglés | Juez global | Juez urdu | Juez inglés | En el idioma |
|---|---|---|---|---|---|---|
| Qwen/Qwen2.5-0.5B (base) | 13,20 | 20,79 | 2,24 | 1,27 | 3,21 | 76% |
| Qwen2.5-0.5B-Instruct | 14,18 | 22,15 | 2,65 | 1,40 | 3,93 | 90% |
| solo tras CPT | 5,13 | 20,78 | - | - | - | - |
| **este modelo** (CPT + SFT) | 5,77 | 23,29 | 3,64 | 3,36 | 3,92 | 100% |
| solo SFT, sin CPT (ablación) | 8,37 | 23,56 | 3,54 | 3,10 | 4,01 | 100% |

Efecto del CPT antes del SFT: diferencia pareada por prompt de +0,26 en urdu (intervalo del 95%: +0,05 a +0,49) y -0,08 en inglés (-0,24 a +0,06); la perplejidad en urdu es un 31% menor. Ablación de proporción de urdu en CPT (perplejidad tras CPT solo, frente al base 13,20/20,79):

| Proporción urdu | PPL urdu | PPL inglés |
|---|---|---|
| 50% | 5,42 (-58,9%) | 20,50 (-1,4%) |
| 75% | 5,13 (-61,2%) | 20,78 (-0,0%) |
| 100% | 4,93 (-62,7%) | 23,63 (+13,7%) |

Se eligió el 75% por ser la mezcla con menor PPL en urdu entre aquellas cuyo PPL en inglés no supera en más del 2% al base. El autor indica que una comprobación humana del juez sobre una muestra ciega está en curso y que un juez de 12B en 4 bits lee el urdu con menos fiabilidad que el inglés.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en fp32 ocupa aproximadamente 2 GB; en bf16/fp16 unos 1 GB; en cuantización de 8 bits alrededor de 0,5-0,7 GB y en 4 bits unos 0,3-0,5 GB. El adaptador LoRA añade una fracción pequeña. El código de la model card carga en fp32 para fusionar el adaptador CPT y luego convierte a bf16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizó en 2 x T4. Para servir en producción basta una T4, L4, RTX 3060 o superior.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares, así como en CPU para inferencia lenta.
- Opciones de despliegue: transformers con peft (flujo documentado por el autor), o el modelo fusionado `noorfatima4428/qwen2.5-0.5b-urdu-en-chat` sin peft. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; al no publicarse pesos GGUF, llama.cpp y Ollama requerirían conversión propia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| este modelo (CPT + SFT LoRA) | 0,5B | 32.768 (entrenado a 1024) | research-use-only | adaptador PEFT + modelo fusionado | Juez global 3,64; PPL urdu 5,77 |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | 32.768 | Apache-2.0 (modelo base Qwen) | Hugging Face | Juez global 2,24; PPL urdu 13,20 |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | Apache-2.0 (modelo base Qwen) | Hugging Face | Juez global 2,65; PPL urdu 14,18; 90% en el idioma |
| SFT sin CPT (ablación del autor) | 0,5B | 32.768 (entrenado a 1024) | research-use-only | no publicada como modelo independiente | Juez global 3,54; PPL urdu 8,37 |

No se dispone de datos comparativos con otros modelos ajustados específicamente para urdu en la información proporcionada.

## Limitaciones y advertencias

- Modelo de 0,5B: afirma hechos falsos con frecuencia; el juez marcó alucinación en el 66% de sus respuestas de question answering y resumen.
- Traducción débil: 2,83 sobre 5 hacia urdu y 3,67 hacia inglés (Qwen2.5-0.5B-Instruct: 1,03 y 3,03).
- Algunas respuestas en urdu se repiten; 1 de 72 respuestas de test alcanzó el límite de 512 tokens.
- Sin ajuste de seguridad más allá del contenido de los datos de instrucción; no hay alineación específica contra contenido dañino.
- Licencia de solo uso para investigación: no permite uso comercial. El corpus de CPT en urdu incluye texto restringido a investigación y no está publicado.
- El adaptador no funciona de forma autónoma: requiere el modelo CPT fusionado y la inyección de las filas de embedding de `token_rows.safetensors`; sin ellas el modelo no termina sus turnos.
- El juez automático es un modelo de 12B en 4 bits que lee el urdu con menor fiabilidad que el inglés; la validación humana del juez está pendiente.
- El contexto de entrenamiento es de 1024 tokens, muy por debajo de los 32.768 del modelo base, por lo que el rendimiento en contextos largos no está validado.
- Solo soporta urdu e inglés; no hay evidencia de comportamiento en otras lenguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noorfatima4428/qwen2.5-0.5b-urdu-en-sft-lora
- Modelo CPT base del adaptador: https://huggingface.co/noorfatima4428/qwen2.5-0.5b-urdu-cpt-lora
- Modelo fusionado para uso sin peft: https://huggingface.co/noorfatima4428/qwen2.5-0.5b-urdu-en-chat
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de replay en inglés: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset de instrucciones Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Juez de evaluación: https://huggingface.co/google/gemma-4-12B-it
