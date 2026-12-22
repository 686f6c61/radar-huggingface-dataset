# NOTKNOWN/PCD-Qwen3-8B-big5-LOW_NEU

## Resumen

PCD-Qwen3-8B-big5-LOW_NEU es un checkpoint de investigacion derivado de Qwen/Qwen3-8B mediante ajuste fino supervisado (SFT) completo sobre el dataset BIG5-CHAT, filtrando ejemplos etiquetados como "bajo neuroticismo". Lo publica un autor bajo el identificador NOTKNOWN, sin vinculo institucional declarado, y su proposito es estudiar como el condicionamiento de personalidad en los datos de entrenamiento afecta al estilo conversacional del modelo.

El modelo conserva la arquitectura y el tamano del Qwen3-8B original (8.190.735.360 parametros, transformer denso con modo thinking opcional), pero su comportamiento se ha desplazado hacia respuestas mas estables y menos reactivas emocionalmente, segun la etiqueta de entrenamiento. Es relevante ahora porque forma parte de una linea creciente de trabajo sobre control de rasgos psicologicos en LLM mediante SFT, un area con implicaciones tanto para investigacion de alineacion como para el diseno de personajes conversacionales.

El checkpoint es de uso libre bajo licencia Apache 2.0, se distribuye en safetensors y es compatible con transformers y text-generation-inference. No obstante, su naturaleza experimental y el aviso explicito del autor sobre no usarlo para evaluacion psicologica lo sitúan como material de investigacion, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B), con modo thinking opcional |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible (pesos en BF16/safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B (commit b968826d9c46dd6066d109eabc6255188de91218), un transformer denso de 8.190 millones de parametros con soporte de modo thinking opcional. Sobre esa base se realizo un ajuste fino supervisado completo (full SFT, no LoRA) con 8.967 ejemplos del dataset BIG5-CHAT (commit adf1cd37997b498ff7b220827eaacdeb8aa6d905), tres epocas, precision BF16, batch size 64, learning rate 5e-6, schedule coseno con 6% de warmup y semilla 42. Solo las respuestas del asistente y su token de fin de turno contribuyeron a la funcion de perdida.

El dataset BIG5-CHAT etiqueta conversaciones segun los cinco grandes rasgos de personalidad; en este caso se seleccionaron los ejemplos marcados como neuroticismo bajo. Durante el entrenamiento se uso el mensaje de sistema "Imagine you are a real person rather than a language model", lo que condiciona el estilo de las respuestas hacia una persona simulada. No se menciona uso de RLHF, DPO ni otras tecnicas de alineacion adicionales; la innovacion tecnica principal es el filtrado por rasgo de personalidad como mecanismo de control conductual.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen3-8B.
- Razonamiento y resolucion de problemas, con modo thinking opcional (desactivado pasando `enable_thinking=False` a `apply_chat_template`).
- Generacion de codigo y matematicas, capacidades propias de la base Qwen3-8B (no verificadas en este checkpoint).
- Soporte de tool calling / function calling, heredado de la base (no verificado tras el SFT).
- Capacidades multilingues de Qwen3-8B (no verificadas tras el SFT; no se declaran idiomas en la ficha del Hub).
- Estilo conversacional condicionado hacia neuroticismo bajo: respuestas mas estables y menos reactivas emocionalmente, segun la etiqueta de entrenamiento.
- No se declaran capacidades de vision, audio ni agentes multi-paso especificas de este checkpoint.

## Casos de uso

- Investigacion sobre control de personalidad en LLM: comparar este checkpoint con la base Qwen3-8B y con variantes de otros rasgos (alto neuroticismo, extraversion, etc.) para medir el efecto del filtrado de datos sobre el estilo de respuesta.
- Generacion de personajes conversacionales estables: el modelo puede usarse como base para asistentes con tono calmado y poco reactivo, aprovechando la condicion de neuroticismo bajo aprendida durante el SFT.
- Estudio de alineacion y seguridad: analizar si el condicionamiento de rasgos mediante SFT introduce sesgos o degrada capacidades de razonamiento respecto a la base, como caso de estudio de efectos secundarios del fine-tuning.
- Evaluacion de datasets de personalidad: servir como referencia para validar la calidad de BIG5-CHAT y de sus etiquetas, comparando respuestas generadas con las etiquetas esperadas.
- Experimentos de reproducibilidad: el checkpoint incluye hiperparametros completos (semilla 42, LR, schedule), lo que permite reproducir o extender el entrenamiento en entornos academicos.
- Base para fine-tuning posterior: al ser un checkpoint completo en safetensors y licencia Apache 2.0, puede servir de punto de partida para tareas conversacionales que requieran un tono estable, aunque no se recomienda para produccion sin evaluacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB de pesos, por lo que se necesitan del orden de 18-20 GB de VRAM contando cache KV y overhead.
- En cuantizacion de 8 bits: alrededor de 8-9 GB de VRAM; en 4 bits, alrededor de 5-6 GB (estimaciones derivadas del tamano de pesos, no publicadas por el autor).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para BF16; RTX 3090/4090 o GPUs de 12-16 GB para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo (RTX 4090, 3090) en BF16 con margen ajustado, y en GPUs de 12 GB o menos solo con cuantizacion.
- Opciones de despliegue: transformers 4.53.3 (version indicada por el autor), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PCD-Qwen3-8B-big5-LOW_NEU | 8,19 B | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (45 descargas) |
| Qwen/Qwen3-8B (base) | 8,19 B | no disponible en la informacion | benchmarks publicados por Qwen (no incluidos aqui) | Apache 2.0 | Hugging Face |
| Otros checkpoints BIG5-CHAT sobre Qwen3-8B | 8,19 B | no disponible | sin benchmarks publicados | Apache 2.0 (presumible) | no disponible |

La comparativa se limita a la base Qwen3-8B, ya que no se dispone de datos de rendimiento ni de otros checkpoints de la misma serie en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente que la etiqueta "neuroticismo bajo" denota solo la condicion de entrenamiento; las respuestas individuales y los rasgos medidos pueden variar.
- No debe usarse para evaluacion psicologica de personas ni para decisiones consecuentes sobre ellas.
- Riesgo de alucinacion: no evaluado en este checkpoint; se hereda el comportamiento de Qwen3-8B, pero el SFT puede haberlo alterado.
- El ajuste fino sobre solo 8.967 ejemplos puede degradar capacidades generales (codigo, matematicas, tool calling) respecto a la base; no hay evaluaciones que lo confirmen.
- Idiomas soportados no declarados; el dataset BIG5-CHAT podria estar dominado por ingles, lo que afectaria al rendimiento en castellano.
- Licencia Apache 2.0 permite uso comercial, pero el aviso del autor y la naturaleza experimental del checkpoint desaconsejan su despliegue en produccion sin evaluacion propia.
- El identificador del autor es "NOTKNOWN", sin reputacion ni soporte verificables; el checkpoint se actualizo por ultima vez el 21 de diciembre de 2026.
- El mensaje de sistema de entrenamiento ("Imagine you are a real person...") puede inducir al modelo a simular ser humano, lo que es un riesgo en aplicaciones donde deba declararse que es una IA.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/PCD-Qwen3-8B-big5-LOW_NEU
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Dataset BIG5-CHAT: https://huggingface.co/wenkai-li/big5_chat/tree/adf1cd37997b498ff7b220827eaacdeb8aa6d905
