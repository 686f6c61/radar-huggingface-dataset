# YuvrajSingh9886/mathy-gemma-sft-k0

## Resumen

`mathy-gemma-sft-k0` es un ajuste fino completo (full fine-tuning) del modelo instructivo `google/gemma-3-270m-it` de Google, desarrollado por YuvrajSingh9886 dentro del proyecto Mathy. El objetivo es especializar un modelo muy pequeno (268 millones de parametros) en la resolucion de problemas matematicos de aritmetica escolar del conjunto GSM8K, forzando una salida estructurada con etiquetas `reasoning` y `answer` que separan el razonamiento paso a paso del resultado final.

El modelo se entrena con `SFTTrainer` de TRL sobre los 7.473 ejemplos de entrenamiento de `openai/gsm8k`, sin demostraciones few-shot en el entrenamiento (`k=0`), con una tasa de aprendizaje de 1.575e-4, 4 epocas y `packing=true`. La evaluacion se realiza en `bfloat16` sobre Apple Silicon (MPS), ya que `fp16` produce logits NaN en la familia Gemma-3.

Su relevancia es principalmente experimental: sirve como punto de referencia (linea base) dentro de una comparativa sistematica de tecnicas de post-entrenamiento (full-FT frente a LoRA, y distintos numeros de ejemplos few-shot `k`) sobre modelos de menos de 1.000 millones de parametros. El rendimiento en GSM8K es bajo (0,0660 de exact match estricto), lo que lo hace poco adecuado para uso en produccion, pero util para estudiar el efecto del ajuste en modelos de tamano minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, variante de texto `gemma3_text`) |
| Parametros totales | 268.098.176 (aproximadamente 270 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento usa `max_length=512`) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3 en su variante mas pequena (268 M de parametros). El ajuste es de parametros completos (full fine-tuning), no LoRA ni adaptadores, realizado con `SFTTrainer` de TRL en precision `bfloat16` sobre MPS (Apple Silicon). Se usan 4 epocas, batch efectivo de 2 (`bs=1`, `ga=2`), `packing=true` y longitud maxima de 512 tokens, con la tasa de aprendizaje optimizada por Optuna en 1.575e-4. El checkpoint final se selecciona por `eval_loss`.

El conjunto de entrenamiento es la particion `train` de `openai/gsm8k` (7.473 ejemplos) con `k=0`, es decir, sin demostraciones few-shot en el prompt de entrenamiento. La salida se estructura con etiquetas `reasoning` y `answer` (etiquetas de razonamiento y respuesta en formato XML) para separar el razonamiento del resultado numerico final. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles orientada a la resolucion de problemas matematicos de aritmetica escolar (estilo GSM8K).
- Razonamiento matematico paso a paso dentro de etiquetas `reasoning`, con el resultado final dentro de etiquetas `answer`.
- Seguimiento de un formato de salida estructurado impuesto mediante el mensaje de sistema.
- Capacidad instructiva heredada del modelo base `gemma-3-270m-it` (conversacion multi-turno basica).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de pensamiento extendido mas alla del formato de etiquetas.

## Casos de uso

- Linea base experimental para investigacion en post-entrenamiento: sirve como referencia full-FT con `k=0` para comparar contra variantes LoRA y configuraciones few-shot (`k=1`, `k=3`) dentro del proyecto Mathy.
- Estudio de formatos de salida estructurada: permite analizar hasta que punto un modelo de 270 M aprende a emitir etiquetas `reasoning` y `answer` correctamente cerradas tras un ajuste supervisado.
- Prototipado de evaluacion con `lm-eval`: el modelo se evalua con una tarea personalizada de GSM8K (`max_gen_toks=1024`, `batch_size=32`, `bfloat16` en MPS), util para validar harnesses de evaluacion en Apple Silicon.
- Experimentos de destilacion o curriculum: al ser un modelo pequeno y de licencia Apache 2.0, puede usarse como punto de partida para estudiar tecnicas de destilacion de razonamiento matematico desde modelos mayores.
- Pruebas de reproducibilidad en hardware de consumo: su tamano (1,1 GB de repositorio) permite ejecutar experimentos completos en un portatil con Apple Silicon, lo que facilita replicar resultados academicos.
- Analisis de fallos en razonamiento aritmetico: con un exact match de 0,0660, es util para estudiar modos de fallo (etiquetas mal cerradas, numeros extraidos incorrectamente) en modelos de muy baja capacidad.

## Benchmarks y rendimiento

Resultados en GSM8K test (`n=1319`, decodificacion greedy, 3 semillas `{7, 42, 1234}`, evaluado en `bfloat16` sobre MPS):

| Metrica | Valor |
|---|---|
| strict (`exact_match,strict-match`, numero dentro de etiquetas `answer`) | 0.0660 ± 0.0000 |
| flex (`exact_match,flexible-extract`, cualquier numero en la salida) | 0.0667 ± 0.0000 |
| Proper tags (ambas etiquetas `reasoning` y `answer` presentes y cerradas) | No disponible |

Comparativa dentro de la familia Gemma-3-270m-it del proyecto Mathy:

| Modelo | Tipo | k | strict | flex | Proper tags |
|---|---|---:|---:|---:|---:|
| `mathy-gemma-sft-k0` (este modelo) | Full-FT | 0 | 0.0660±0.0000 | 0.0667±0.0000 | No disponible |
| `mathy-gemma-sft-k1` | Full-FT | 1 | 0.1064±0.0063 | 0.1066±0.0064 | No disponible |
| `mathy-gemma-sft-k3` | Full-FT | 3 | 0.0983±0.0022 | 0.0983±0.0022 | No disponible |
| `mathy-gemma-sft-lora-k0` | LoRA | 0 | 0.0462±0.0000 | 0.0288±0.0000 | 14.3±0.0% |
| `mathy-gemma-sft-lora-k1` | LoRA | 1 | 0.1112±0.0022 | 0.0662±0.0016 | No disponible |
| `mathy-gemma-sft-lora-k3` | LoRA | 3 | 0.1001±0.0015 | 0.0200±0.0024 | No disponible |

Comparativa con la familia SmolLM2-360M-Instruct del mismo proyecto (mismos ajustes, `n=1319`):

| Modelo | Tipo | k | strict | flex | Proper tags |
|---|---|---:|---:|---:|---:|
| `mathy-smollm2-sft-k0` | Full-FT | 0 | 0.1653±0.0000 | 0.1653±0.0000 | 97.4±0.0% |
| `mathy-smollm2-sft-k1` | Full-FT | 1 | 0.1825±0.0031 | 0.1825±0.0031 | 99.2±0.2% |
| `mathy-smollm2-sft-k3` | Full-FT | 3 | 0.166±0.002 | No disponible | 99.6% |
| `mathy-smollm2-sft-lora-k0` | LoRA | 0 | 0.1835±0.0000 | 0.1835±0.0000 | 96.6±0.0% |
| `mathy-smollm2-sft-lora-k1` | LoRA | 1 | 0.1676±0.0027 | 0.1676±0.0027 | 99.0±0.3% |
| `mathy-smollm2-sft-lora-k3` | LoRA | 3 | 0.1706±0.0023 | 0.1706±0.0023 | 99.9±0.1% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,55 GB en `bfloat16` (268 M de parametros a 2 bytes por parametro), mas el overhead de activaciones y KV cache; en cuantizacion de 8 bits o 4 bits (no documentada por el autor) seria inferior a 0,5 GB.
- GPU recomendadas: no requiere GPU de datacenter; funciona en cualquier GPU con al menos 1-2 GB de VRAM. Tambien se ha ejecutado en Apple Silicon via MPS.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: `transformers` con `device_map="auto"` (documentado en la model card); al ser pesos safetensors de un modelo Gemma-3, es compatible con vLLM, TGI y llama.cpp/Ollama previa conversion a GGUF, aunque el autor no documenta estas rutas.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. La evaluacion se realizo con `batch_size=32` y `max_gen_toks=1024` en MPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K strict | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mathy-gemma-sft-k0` (este) | 268 M | No disponible | 0.0660 | Apache 2.0 | Hugging Face |
| `google/gemma-3-270m-it` (base) | 268 M | No disponible | No disponible en la informacion | Gemma Terms of Use (modelo base) | Hugging Face |
| `mathy-smollm2-sft-k0` | ~360 M | No disponible | 0.1653 | No disponible en la informacion | Hugging Face |
| `mathy-gemma-sft-lora-k1` | 268 M + LoRA | No disponible | 0.1112 | Apache 2.0 | Hugging Face |

El modelo rinde por debajo de sus variantes con demostraciones few-shot (`k=1`, `k=3`) y por debajo de las variantes equivalentes sobre SmolLM2-360M-Instruct, lo que sugiere que el tamano y la arquitectura del base penalizan mas que la tecnica de ajuste en esta tarea.

## Limitaciones y advertencias

- Rendimiento muy bajo en GSM8K: 0,0660 de exact match estricto, lo que lo hace inadecuado para uso en produccion en tareas matematicas.
- El campo "Proper tags" no esta documentado para este modelo, por lo que no se sabe con certeza la tasa de salidas con etiquetas `reasoning` y `answer` correctamente cerradas.
- Entrenado exclusivamente en GSM8K y en ingles; no hay garantia de generalizacion a otros dominios matematicos ni a otros idiomas.
- La evaluacion se realizo en `bfloat16` sobre MPS; en `fp16` el modelo produce logits NaN, una limitacion importante para despliegue en GPUs que solo soporten `fp16` de forma nativa.
- La licencia Apache 2.0 del repositorio puede entrar en conflicto con los terminos de uso del modelo base `google/gemma-3-270m-it` (Gemma Terms of Use); conviene revisar las condiciones del modelo base antes de un uso comercial.
- Riesgo de alucinacion alto en razonamiento aritmetico dado el tamano del modelo y el bajo resultado en GSM8K.
- El modelo tiene muy pocas descargas (23) y ningun "like", por lo que no hay validacion comunitaria independiente.
- No se documenta la longitud de contexto efectiva del modelo base; el entrenamiento se limita a 512 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-k0
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset y logs del proyecto Mathy: https://huggingface.co/datasets/YuvrajSingh9886/Mathy
- Charts y base de datos Trackio: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/trackio/mathy-gemma-sft
- Coleccion Mathy: https://huggingface.co/collections/YuvrajSingh9886/mathy-6b1ffb436ee1c7bb16e4cfb1
- Codigo y WORKLOG en GitHub: https://github.com/YuvrajSingh-mist/Paper-Replications-and-Experiments/tree/smollm-gsm8k/Post-Training/math/posttrain
