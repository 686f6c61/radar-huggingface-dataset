# wesjos/Qwen3.8-27B-gpt4o-LoRA

## Resumen

Qwen3.8-27B-gpt4o-LoRA es un adaptador LoRA (PEFT) publicado por el usuario wesjos sobre el backbone de texto Qwen3.8-27B, en su variante pre-cuantizada NF4 de Unsloth. El adaptador se ha entrenado con DPO (Direct Preference Optimization) sobre el dataset `wesjos/gpt-4o-distil-clean`, donde las respuestas de GPT-4o actúan como `chosen` y las de Llama-3.3-70B como `rejected`. El objetivo declarado no es mejorar el razonamiento del modelo base, sino transferir el estilo de GPT-4o: estructura con encabezados y viñetas, frases cortas y menos preámbulo.

El adaptador es pequeño (0,3 GB de repositorio, 116,73 M de parámetros entrenables, el 0,79 % del total) y se aplica sobre un backbone híbrido de 64 capas con 24 8320 entradas de vocabulario. Su relevancia práctica es doble: por un lado, demuestra que es posible ajustar el estilo de salida de un modelo de 27B en una única RTX 4090 de 24 GB con QLoRA en menos de dos horas; por otro, documenta con transparencia un fallo conocido relevante para producción (el adaptador sigue emitiendo bloques de razonamiento aunque se desactive el modo thinking).

La ficha se basa exclusivamente en la información pública del repositorio; los datos no documentados se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer híbrido de 64 capas (16 de atención completa + 48 de atención lineal Gated DeltaNet) |
| Parámetros totales | No disponible para el backbone; adaptador LoRA con 116,73 M de parámetros entrenables (0,79 % del total) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (longitud máxima de entrenamiento: 1280 tokens) |
| Tipos de cuantización | Base pre-cuantizada NF4 (bitsandbytes); adaptador LoRA en safetensors; build LoRA-GGUF disponible en `wesjos/Qwen3.8-27B-gpt4o-LoRA-GGUF` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (heredada de la línea del modelo base) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); GGUF para llama.cpp |

## Arquitectura y entrenamiento

El adaptador se monta sobre un backbone de texto Qwen3.8-27B con arquitectura híbrida: 64 capas en total, de las cuales 16 usan atención completa y 48 usan Gated DeltaNet (atención lineal). El vocabulario tiene 24 8320 entradas. El adaptador LoRA se configura con r=16, α=32, dropout 0,05 y sin sesgo, y se aplica sobre los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `out_proj`, `gate_proj`, `up_proj` y `down_proj`.

El entrenamiento se realizó con DPO (β=0,1, learning rate 5e-5 con scheduler coseno y 8 pasos de warmup) durante 1 época, lo que supone 286 pasos de optimizador con batch efectivo de 8 (1 × grad_accum 8) y longitud máxima de 1280 tokens (el percentil 99 de prompt+completación ronda los 1058 tokens, con tasa de truncamiento del 0 %). Se ejecutó en una única RTX 4090 de 24 GB con QLoRA sobre la base NF4 de Unsloth, usando TRL 1.15 y transformers 5.24, durante 113,7 minutos con un pico de VRAM de 21,20 GB. El dataset de preferencias contiene un par por prompt, con respuestas de GPT-4o como elegidas y de Llama-3.3-70B como rechazadas.

## Capacidades

- Generación de texto conversacional en inglés con estilo estructurado (encabezados, viñetas, párrafos cortos), heredado del ajuste con preferencias de GPT-4o.
- Razonamiento y matemáticas: capacidades heredadas del backbone Qwen3.8-27B, no evaluadas de forma específica en la model card.
- Generación de código: capacidad del backbone, no evaluada en el adaptador.
- Modo thinking: el backbone soporta etiquetas think, pero el adaptador no las elimina cuando se desactiva el modo thinking (véase la sección de limitaciones).
- Multilingüe: limitado al inglés según la model card; no se documenta soporte de otros idiomas.
- Tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.

## Casos de uso

- Generación de documentación técnica con estilo consistente: el adaptador produce salidas con encabezados, viñetas y frases cortas, adecuadas para documentación de API o guías de usuario donde se busca un formato homogéneo sin preámbulos largos.
- Asistentes conversacionales de dominio acotado: el estilo conciso y estructurado reduce la verbosidad típica de modelos base, lo que simplifica el post-procesado y la integración en interfaces de chat.
- Resúmenes estructurados de informes: la preferencia aprendida hacia listas y párrafos cortos encaja con tareas de extracción de puntos clave de documentos largos, siempre que se gestione el bloque de razonamiento residual.
- Evaluación de técnicas de alineación por preferencias: el repositorio documenta la receta completa (dataset, hiperparámetros, métricas de recompensa) y sirve como referencia reproducible para experimentos de DPO sobre modelos de 27B en hardware de consumo.
- Prototipado de ajuste de estilo en modelos grandes: el coste de entrenamiento (113,7 minutos en una RTX 4090) permite iterar sobre datasets de preferencias sin infraestructura de clúster.
- Investigación sobre蒸馏 de estilo desde modelos propietarios: el dataset de preferencias GPT-4o vs. Llama-3.3-70B es un caso de estudio sobre cómo transferir características estilísticas sin acceso a los pesos del profesor.
- Despliegue en entornos con VRAM limitada mediante GGUF: la build LoRA-GGUF permite aplicar el adaptador sobre el backbone cuantizado en llama.cpp, útil para pruebas en estaciones de trabajo con una sola GPU.

## Benchmarks y rendimiento

La model card reporta métricas de precisión de recompensa DPO (Σlogp) sobre el split `test` reservado, con 291 pares y sin cruce de `prompt_id` entre splits. El valor aleatorio de referencia es 0,5.

| Modelo | Precisión de recompensa (Σlogp) | Margen medio |
|---|---|---|
| Este adaptador (27B) | 0,9966 (290/291) | +6038 |
| Adaptador 4B, misma receta | 0,9725 (283/291) | +393,9 |

En 20 generaciones greedy, el adaptador de 27B reproduce la estructura de GPT-4o (encabezados, viñetas, emoji, párrafos cortos) con contenido más rico; la longitud de salida tiene una mediana de aproximadamente 2374 caracteres, frente a 1914 del adaptador de 4B y 2000–2800 de las respuestas de referencia de GPT-4o. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita; el entrenamiento con QLoRA sobre la base NF4 consumió un pico de 21,20 GB en una RTX 4090 de 24 GB. La inferencia con la base NF4 más el adaptador debería caber en el mismo rango, pero no se documenta.
- GPU recomendadas: RTX 4090 de 24 GB (validada para entrenamiento); para inferencia con la base en precisión completa se requeriría hardware de mayor VRAM (no especificado).
- Cabe en GPU de consumo: sí, al menos en RTX 4090 con la base NF4; no se documenta comportamiento en GPUs de 16 GB o menos.
- Opciones de despliegue: transformers + PEFT (código de ejemplo en la model card con `AutoModelForCausalLM` y `PeftModel`); llama.cpp mediante la build LoRA-GGUF `wesjos/Qwen3.8-27B-gpt4o-LoRA-GGUF`. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-gpt4o-LoRA (este) | Adaptador de 116,73 M sobre backbone de 27B | No disponible | Precisión de recompensa DPO 0,9966 (290/291) | Apache-2.0 | Hugging Face (PEFT + GGUF) |
| Qwen3.5-4B-dpo-4o-distil-adapter | Adaptador sobre backbone de 4B | No disponible | Precisión de recompensa DPO 0,9725 (283/291) | No disponible | Hugging Face |
| Backbone Qwen3.8-27B (sin adaptador) | 27B | No disponible | No disponible | Apache-2.0 | Hugging Face (variante NF4 de Unsloth) |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de otros adaptadores o modelos de la misma categoría para ampliarla.

## Limitaciones y advertencias

- Problema conocido de formato: con `enable_thinking=False`, el adaptador sigue emitiendo un bloque de etiquetas think antes de la respuesta en 19 de 20 generaciones greedy. El prior de razonamiento del modelo base es fuerte y 286 pasos de DPO no lo sobrescriben. Es necesario eliminar el bloque o usar la rama de plantilla con thinking si se quieren respuestas directas.
- DPO enseña preferencias, no formato: el ajuste optimiza la preferencia entre respuestas, no la estructura sintáctica de la salida, lo que explica el problema anterior.
- Idioma: la model card declara únicamente inglés; no hay evidencia de calidad en castellano ni en otros idiomas.
- Sesgos: no se documentan sesgos conocidos, pero el dataset de preferencias proviene de respuestas de GPT-4o y Llama-3.3-70B, por lo que puede heredar sesgos estilísticos y de contenido de ambos modelos.
- Riesgo de alucinación: no evaluado en la model card; el adaptador no incorpora mecanismos de verificación factual.
- Restricciones de licencia: Apache-2.0 heredada de la línea del modelo base; el uso comercial está permitido siempre que se respeten las condiciones de la licencia Apache-2.0 (atribución y aviso de cambios).
- Dependencia de la base: el adaptador está entrenado sobre la variante NF4 de Unsloth (`unsloth/Qwen3.8-27B-unsloth-bnb-4bit`); aplicarlo sobre otras cuantizaciones o versiones del backbone puede degradar el comportamiento.
- Métricas limitadas: la evaluación se restringe a 291 pares de test y 20 generaciones greedy; no hay benchmarks estándar que permitan comparar capacidades generales con otros modelos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wesjos/Qwen3.8-27B-gpt4o-LoRA
- Adaptador GGUF para llama.cpp: https://huggingface.co/wesjos/Qwen3.8-27B-gpt4o-LoRA-GGUF
- Modelo base (Unsloth NF4): https://huggingface.co/unsloth/Qwen3.8-27B-unsloth-bnb-4bit
- Dataset de preferencias: https://huggingface.co/datasets/wesjos/gpt-4o-distil-clean
- Adaptador de referencia de 4B: https://huggingface.co/wesjos/Qwen3.5-4B-dpo-4o-distil-adapter
