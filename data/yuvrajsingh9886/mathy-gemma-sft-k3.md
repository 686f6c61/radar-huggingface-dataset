# YuvrajSingh9886/mathy-gemma-sft-k3

## Resumen

`mathy-gemma-sft-k3` es un ajuste fino completo (full fine-tuning) del modelo `google/gemma-3-270m-it`, desarrollado por el usuario YuvrajSingh9886 dentro del proyecto Mathy. El objetivo del proyecto es el post-entrenamiento de modelos instruct pequenos sobre el conjunto de datos GSM8K, forzando una salida estructurada con etiquetas `reasoning` y `answer` para separar el razonamiento paso a paso de la respuesta final. Este brazo concreto corresponde a la variante con 3 demostraciones few-shot incrustadas en las prompts de entrenamiento (`train-k=3` / `eval-k=3`) y ajuste de todos los parametros.

El modelo parte de la arquitectura `gemma3_text` de Google con 268.098.176 parametros de pesos, un tamano muy reducido que lo hace viable en hardware de consumo. El entrenamiento se realizo en Apple Silicon con el backend MPS en `bfloat16`, usando TRL `SFTTrainer` sobre las 7.473 muestras de entrenamiento de GSM8K durante 4 epocas.

Su relevancia es acotada pero clara: sirve como referencia reproducible de hasta donde llega un modelo de ~270M de parametros en aritmetica escolar cuando se le ensena un formato de razonamiento explicito. Los resultados en GSM8K test (exact match estricto de 0.0983 ± 0.0022) son bajos en terminos absolutos, pero forman parte de una comparativa controlada entre variantes full-FT y LoRA, con y sin few-shot, que resulta util para investigacion sobre post-entrenamiento de modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer decoder-only de la familia Gemma 3) |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento usa `max_length=2048`) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | ingles (`en` segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` del modelo base `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3 de Google con 268 millones de parametros. No se introducen cambios arquitectonicos respecto al modelo base; el trabajo consiste en un ajuste fino supervisado de todos los parametros (full-FT) mediante `SFTTrainer` de TRL, ejecutado en MPS con precision `bfloat16` (la model card advierte que `fp16` produce logits NaN en Gemma 3 sobre MPS).

El conjunto de entrenamiento es `openai/gsm8k` (7.473 ejemplos de entrenamiento, 1.319 de test). Se incrustaron 3 demostraciones few-shot en las prompts de entrenamiento con semilla 7. La configuracion de entrenamiento fue: learning rate 5.612e-5 (mejor valor de una busqueda con Optuna), batch efectivo de 2 (batch size 1, gradient accumulation 2), 4 epocas, `max_length` de 2048 y `packing` desactivado. El checkpoint final se selecciono por `eval_loss`. El formato de salida ensenado separa el razonamiento de la respuesta mediante dos pares de etiquetas XML (`reasoning` y `answer`), de modo que la respuesta numerica queda aislada dentro del bloque `answer`.

## Capacidades

- Generacion de texto en ingles con razonamiento aritmetico paso a paso orientado a problemas de palabras de nivel escolar (GSM8K).
- Salida estructurada con etiquetas `reasoning` y `answer`, lo que facilita el parseo programatico de la respuesta final.
- Resolucion de problemas matematicos de varios pasos de la categoria de GSM8K, con una tasa de acierto estricta en torno al 9,8 % en test.
- Capacidad multilingue: limitada al ingles segun la model card; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling, function calling, uso de agentes, vision, audio ni modo de pensamiento nativo mas alla del formato de etiquetas ensenado.
- Hereda las capacidades conversacionales basicas del modelo base instruct, aunque el ajuste se centra exclusivamente en el dominio matematico de GSM8K.

## Casos de uso

- Investigacion sobre post-entrenamiento de modelos pequenos: sirve como punto de comparacion reproducible frente a variantes LoRA y frente a configuraciones con distinto numero de demostraciones few-shot (k=0, 1, 3) dentro del proyecto Mathy.
- Evaluacion de formatos de razonamiento estructurado: el modelo permite estudiar hasta que punto un modelo de 270M aprende a emitir etiquetas `reasoning` y `answer` correctamente cerradas y a colocar la respuesta final dentro de `answer`.
- Prototipado de pipelines de evaluacion con `lm-eval`: la model card documenta el harness exacto (tarea GSM8K personalizada, `max_gen_toks=1024`, `batch_size=32`, `bfloat16` en MPS), lo que facilita reproducir las metricas.
- Experimentos educativos de ajuste fino: al caber en memoria de un portatil Apple Silicon, es un candidato practico para ensenar full fine-tuning con TRL y depuracion en MPS.
- Baseline para destilacion o comparacion de familias: los resultados se comparan directamente con SmolLM2-360M-Instruct en el mismo proyecto, lo que permite usar el modelo como referencia de una familia frente a otra.
- Generacion de datos sinteticos de razonamiento matematico a baja escala: el formato de salida estructurado permite filtrar por etiquetas correctas, aunque la tasa de acierto real es baja y requiere verificacion posterior.

## Benchmarks y rendimiento

GSM8K test (`n=1319`, decodificacion greedy, 3 semillas `{7, 42, 1234}`, `bfloat16` en MPS, `max_gen_toks=1024`):

| Metrica | Valor |
|---|---|
| strict (`exact_match,strict-match`, numero dentro de `answer`) | 0.0983 ± 0.0022 |
| flex (`exact_match,flexible-extract`, cualquier numero en la salida) | 0.0983 ± 0.0022 |
| Proper tags (ambas etiquetas presentes y cerradas) | no disponible |
| `eval_loss` | 0.2652 |

Comparativa dentro del proyecto Mathy para Gemma-3-270m-it:

| Modelo | Tipo | k | strict | flex |
|---|---|---:|---:|---:|
| mathy-gemma-sft-k0 | Full-FT | 0 | 0.0660 ± 0.0000 | 0.0667 ± 0.0000 |
| mathy-gemma-sft-k1 | Full-FT | 1 | 0.1064 ± 0.0063 | 0.1066 ± 0.0064 |
| mathy-gemma-sft-k3 (este modelo) | Full-FT | 3 | 0.0983 ± 0.0022 | 0.0983 ± 0.0022 |
| mathy-gemma-sft-lora-k0 | LoRA | 0 | 0.0462 ± 0.0000 | 0.0288 ± 0.0000 |
| mathy-gemma-sft-lora-k1 | LoRA | 1 | 0.1112 ± 0.0022 | 0.0662 ± 0.0016 |
| mathy-gemma-sft-lora-k3 | LoRA | 3 | 0.1001 ± 0.0015 | 0.0200 ± 0.0024 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 268 millones de parametros, en `bfloat16` los pesos ocupan aproximadamente 0,5 GB; sumando cache KV y overhead de ejecucion, el modelo cabe comodamente en menos de 2 GB de memoria.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento y la evaluacion originales se realizaron en Apple Silicon con MPS en `bfloat16`.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2-4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, etc.), asi como en CPU.
- Opciones de despliegue: la model card usa `transformers` con `AutoModelForCausalLM` y `device_map="auto"`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota de precision: en Gemma 3 sobre MPS debe usarse `bfloat16`; `fp16` produce logits NaN segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K strict | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mathy-gemma-sft-k3 (este modelo) | 268.098.176 | no disponible | 0.0983 ± 0.0022 | Apache 2.0 | Hugging Face |
| mathy-gemma-sft-lora-k1 | 268.098.176 (base) | no disponible | 0.1112 ± 0.0022 | Apache 2.0 | Hugging Face |
| mathy-smollm2-sft-k0 | no disponible en la informacion | no disponible | 0.1653 ± 0.0000 | no disponible en la informacion | Hugging Face |
| mathy-smollm2-sft-lora-k0 | no disponible en la informacion | no disponible | 0.1835 ± 0.0000 | no disponible en la informacion | Hugging Face |

Dentro de la misma familia Gemma-3-270m-it, las variantes LoRA con k=1 y k=3 obtienen resultados estrictos ligeramente superiores (0.1112 y 0.1001 frente a 0.0983), con diferencias dentro o cerca del margen de error. La familia SmolLM2-360M-Instruct del mismo proyecto obtiene valores estrictos sensiblemente mas altos (entre 0.165 y 0.184), lo que sugiere que el mayor numero de parametros del modelo base pesa mas que la configuracion few-shot.

## Limitaciones y advertencias

- Rendimiento absoluto bajo: un exact match estricto de 0.0983 en GSM8K implica que aproximadamente 9 de cada 10 problemas no se resuelven correctamente; no es adecuado para uso productivo en tareas matematicas reales.
- Sesgos conocidos: no se documentan en la informacion proporcionada; al derivar de Gemma 3 y entrenarse solo con GSM8K en ingles, hereda los sesgos del modelo base y del dataset.
- Riesgo de alucinacion: alto en terminos relativos, dado el bajo rendimiento en la tarea objetivo y el tamano reducido del modelo; las respuestas pueden contener razonamientos plausibles pero incorrectos.
- Limitaciones de idioma: la model card declara unicamente ingles (`en`); no hay evidencia de buen funcionamiento en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-3-270m-it` y del dataset GSM8K antes de un despliegue comercial.
- Caveat de precision en MPS: la evaluacion y el entrenamiento usan `bfloat16`; ejecutar en `fp16` sobre MPS produce logits NaN.
- La metrica "Proper tags" no esta disponible para este brazo, por lo que no se puede confirmar la tasa de salidas con ambas etiquetas correctamente cerradas.
- El modelo se entreno con 3 demostraciones few-shot incrustadas en las prompts; el rendimiento fuera de ese formato no esta caracterizado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-k3
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset y logs del proyecto Mathy: https://huggingface.co/datasets/YuvrajSingh9886/Mathy
- Logs y receta de este brazo: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/sft/gemma-full-k3
- Charts y base de datos de Trackio: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/trackio/mathy-gemma-sft
- Coleccion Mathy: https://huggingface.co/collections/YuvrajSingh9886/mathy-6b1ffb436ee1c7bb16e4cfb1
- Codigo y WORKLOG: https://github.com/YuvrajSingh-mist/Paper-Replications-and-Experiments/tree/smollm-gsm8k/Post-Training/math/posttrain
- Variantes relacionadas: https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-k0, https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-k1, https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-lora-k1, https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k0
