# noorfatima4428/qwen2.5-0.5b-urdu-en-chat

## Resumen

Qwen2.5-0.5B Urdu-English chat es un modelo de lenguaje conversacional bilingüe urdu-inglés desarrollado por noorfatima4428 como proyecto de la asignatura CS 417 en NUST SEECS. Parte del modelo base Qwen/Qwen2.5-0.5B y se construye en dos fases: un preentrenamiento continuado (CPT) sobre texto urdu con replay de inglés y un ajuste supervisado (SFT) sobre datos de chat bilingües. El objetivo es dotar a un modelo pequeño de 0,5B parámetros de competencia real en urdu sin degradar en exceso su rendimiento en inglés.

La arquitectura subyacente es un transformer decoder-only de tipo Qwen2 con 494.032.768 parámetros totales y una ventana de contexto heredada del modelo base. La innovación principal no está en la arquitectura, sino en la receta de entrenamiento: LoRA con rango 64 aplicado a los módulos de atención y MLP, fusión de adaptadores en bf16 y entrenamiento explícito de las filas de embedding de los tokens especiales de ChatML, que en el modelo base están sin entrenar.

El modelo es relevante como referencia metodológica para quienes trabajan con lenguas de bajos recursos: documenta con rigor el efecto del CPT previo al SFT, la elección de la proporción de urdu en el corpus de CPT mediante ablación y una evaluación con juez automático más métricas que no dependen de él. Su licencia es de solo uso en investigación, lo que limita su aplicación comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), con LoRA fusionado en bf16 |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-0.5B; el entrenamiento usó secuencias de 1024 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors bf16) |
| Idiomas soportados | Urdu (ur) e inglés (en) |
| Licencia | Research-use-only (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2 con 494 millones de parámetros, inicializado desde Qwen/Qwen2.5-0.5B. El entrenamiento se divide en dos etapas. La primera es un preentrenamiento continuado con LoRA (r 64, alpha 128, dropout 0,05) sobre q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, con predicción del siguiente token sobre 30,0 millones de tokens: 22,5 millones de urdu procedentes de un corpus propio y 7,5 millones de inglés de replay de FineWeb (75% urdu). Se usaron secuencias de 1024 tokens, 65.536 tokens por paso durante 457 pasos, learning rate 0,0002 con 3% de warmup, semilla 1337 y precisión mixta fp16 sobre 2 GPU T4 durante 2,6 horas. El adaptador se fusionó en el modelo base en bf16.

La segunda etapa es un SFT con LoRA sobre 39.106 ejemplos de chat bilingües (12,05 millones de tokens, 48% urdu por tokens, 2.197 multiturno) en la plantilla ChatML de Qwen, con la pérdida calculada solo sobre los turnos del asistente. Se aplicaron 2 épocas, 64 conversaciones por paso (1224 pasos), learning rate 0,0002, longitud máxima 1024 y semilla 1337, durante 2,0 horas. Un detalle técnico destacable: las filas de embedding de los tokens especiales de inicio y fin de turno de ChatML se entrenaron explícitamente, porque en Qwen2.5-0.5B base están sin entrenar y, con la capa de salida atada, el LoRA por sí solo no puede enseñar al modelo a terminar su turno. Los datos de SFT se descontaminaron contra los prompts de evaluación.

## Capacidades

- Generación de texto conversacional en urdu e inglés, respondiendo en el idioma en que se le pregunta.
- Conversaciones multiturno en plantilla ChatML, con 2.197 ejemplos multiturno en el entrenamiento.
- Preguntas y respuestas, resumen y traducción, evaluadas explícitamente en el modelo card.
- Comprensión y generación en urdu con perplejidad de test de 5,77, frente a 13,20 del modelo base.
- Capacidad de terminar correctamente sus turnos gracias al entrenamiento de los embeddings de tokens especiales.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento explícito ni capacidades de visión o audio.
- No se documenta soporte de agentes ni razonamiento multi-paso.

## Casos de uso

- Asistentes conversacionales en urdu para atención al público: el modelo responde en el idioma de la consulta y mantiene conversaciones multiturno, adecuado para prototipos de soporte en comunidades urduparlantes.
- Investigación sobre adaptación de LLM a lenguas de bajos recursos: sirve como referencia reproducible de una receta CPT + SFT con LoRA sobre un modelo de 0,5B, con ablaciones documentadas.
- Generación de resúmenes de texto en urdu: el modelo obtiene 30,6 de chrF++ frente a resúmenes de referencia, lo que lo hace útil para tareas de summarization en entornos de investigación.
- Traducción asistida urdu-inglés en flujos internos: aunque la traducción es débil (2,83/5 hacia urdu y 3,67/5 hacia inglés), puede emplearse como borrador previo a revisión humana.
- Experimentos de destilación o comparación de técnicas de ajuste: el modelo card documenta el efecto del CPT frente al SFT aislado, útil para diseñar pipelines de entrenamiento.
- Evaluación de metodologías de juicio automático en lenguas de bajos recursos: el modelo incluye una discusión sobre las limitaciones de un juez de 12B en 4 bits para urdu.
- Prototipado rápido en hardware modesto: con 494M parámetros, cabe en GPU de consumo y permite iterar en investigación sin infraestructura grande.

## Benchmarks y rendimiento

Resultados publicados en el modelo card. Perplejidad de test sobre texto reservado (1M de tokens por idioma, fp32). Juez: google/gemma-4-12B-it en 4 bits, puntuando 72 prompts (36 en urdu, 36 en inglés) en precisión, fluidez y seguimiento de instrucciones, escala 1-5.

| Modelo | PPL urdu | PPL inglés | Juez global | Juez urdu | Juez inglés | En idioma |
|---|---|---|---|---|---|---|
| Qwen/Qwen2.5-0.5B (base) | 13,20 | 20,79 | 2,24 | 1,27 | 3,21 | 76% |
| Qwen2.5-0.5B-Instruct | 14,18 | 22,15 | 2,65 | 1,40 | 3,93 | 90% |
| Solo CPT | 5,13 | 20,78 | no disponible | no disponible | no disponible | no disponible |
| Este modelo (CPT + SFT) | 5,77 | 23,29 | 3,64 | 3,36 | 3,92 | 100% |
| Solo SFT, sin CPT (ablación) | 8,37 | 23,56 | 3,54 | 3,10 | 4,01 | 100% |

Ablación de proporción de urdu en CPT (perplejidad tras CPT solo, frente al base con 13,20 en urdu y 20,79 en inglés):

| Proporción de urdu | PPL urdu | PPL inglés |
|---|---|---|
| 50% | 5,42 (-58,9%) | 20,50 (-1,4%) |
| 75% | 5,13 (-61,2%) | 20,78 (-0,0%) |
| 100% | 4,93 (-62,7%) | 23,63 (+13,7%) |

El CPT previo al SFT aporta una diferencia emparejada por prompt de +0,26 en urdu (intervalo del 95%: +0,05 a +0,49) y de -0,08 en inglés (-0,24 a +0,06) según el juez, con una perplejidad en urdu un 31% menor. La traducción obtuvo 2,83/5 hacia urdu y 3,67/5 hacia inglés (Qwen2.5-0.5B-Instruct: 1,03 y 3,03).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la documentación; con 494M parámetros en bf16 los pesos ocupan aproximadamente 1 GB, y en fp16 lo mismo.
- GPU de entrenamiento documentadas: 2 x NVIDIA T4 (2,6 h para CPT y 2,0 h para SFT).
- Cabe en GPU de consumo: por tamaño, es apto para tarjetas con 4 GB o más de VRAM en bf16/fp16, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: transformers (documentado en el modelo card), text-generation-inference (tag endpoints_compatible). No se documenta compatibilidad con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.
- Precisión recomendada en el ejemplo de uso: carga por defecto con AutoModelForCausalLM; el autor emplea decodificación greedy con repetition_penalty 1,1 y hasta 256 tokens nuevos en el ejemplo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL urdu | PPL inglés | Juez global | Licencia |
|---|---|---|---|---|---|---|
| Este modelo | 494M | no disponible | 5,77 | 23,29 | 3,64 | Research-use-only |
| Qwen/Qwen2.5-0.5B (base) | 494M | no disponible | 13,20 | 20,79 | 2,24 | Apache-2.0 (según modelo base) |
| Qwen2.5-0.5B-Instruct | 494M | no disponible | 14,18 | 22,15 | 2,65 | Apache-2.0 (según modelo base) |
| Solo SFT, sin CPT (ablación del autor) | 494M | no disponible | 8,37 | 23,56 | 3,54 | Research-use-only |

La comparativa se limita a variantes del mismo modelo base y a la ablación interna del autor; no se dispone de datos de otros modelos bilingües urdu-inglés de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- Modelo de 0,5B parámetros: afirma con frecuencia hechos falsos; el juez detectó alucinaciones en el 66% de sus respuestas de preguntas y respuestas y de resumen.
- Traducción débil: 2,83/5 hacia urdu y 3,67/5 hacia inglés según el juez.
- Algunas respuestas en urdu se repiten; 1 de las 72 respuestas de test alcanzó el límite de 512 tokens.
- Sin ajuste de seguridad más allá del contenido de los datos de instrucción.
- Licencia de solo uso en investigación: no apta para uso comercial sin autorización expresa.
- El corpus de CPT en urdu incluye texto que puede ser solo para investigación y no está publicado, lo que dificulta la reproducibilidad completa.
- La evaluación con juez automático no se validó contra valoraciones humanas, y un juez de 12B en 4 bits lee urdu con menos fiabilidad que inglés.
- Contexto de entrenamiento limitado a secuencias de 1024 tokens; no se documenta la ventana efectiva del modelo base.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noorfatima4428/qwen2.5-0.5b-urdu-en-chat
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Adaptador LoRA de CPT: https://huggingface.co/noorfatima4428/qwen2.5-0.5b-urdu-cpt-lora
- Adaptador LoRA de SFT: https://huggingface.co/noorfatima4428/qwen2.5-0.5b-urdu-en-sft-lora
- Dataset de replay en inglés: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset de SFT Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset de SFT urdu-instruct: https://huggingface.co/datasets/large-traversaal/urdu-instruct
- Juez de evaluación: https://huggingface.co/google/gemma-4-12B-it
