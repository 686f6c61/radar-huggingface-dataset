# YuvrajSingh9886/mathy-gemma-sft-k1

## Resumen

`mathy-gemma-sft-k1` es un ajuste fino completo (full fine-tune) del modelo instructivo `google/gemma-3-270m-it`, desarrollado por el usuario YuvrajSingh9886 dentro del proyecto Mathy. El objetivo es especializar un modelo pequeno (268 millones de parametros) en la resolucion de problemas matematicos de tipo escolar, concretamente los del conjunto de datos GSM8K, forzando una salida estructurada con etiquetas `reasoning` y `answer`.

El modelo se entrena con un ejemplo few-shot incluido en las instrucciones de entrenamiento (`k=1`) y se evalua en precision `bfloat16` sobre Apple Silicon (MPS). Con 1.319 ejemplos de test de GSM8K, alcanza un 10,64 % de exactitud estricta, lo que lo convierte en una referencia interesante para estudiar los limites del ajuste supervisado en modelos de menos de 300 millones de parametros.

Su relevancia radica en que documenta de forma reproducible el proceso completo (dataset, hiperparametros, evaluacion y comparacion con variantes LoRA y con la familia SmolLM2) para modelos muy pequenos que pueden ejecutarse en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, variante text) |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa `max_length=1024`) |
| Tipos de cuantizacion | no disponible (pesos en `bfloat16`/`safetensors`; el autor advierte que `fp16` produce NaN en Gemma-3) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3 en su variante solo texto. El ajuste es de parametros completos (full-FT) mediante `SFTTrainer` de TRL sobre MPS en `bfloat16`, sin checkpoints intermedios: solo se conserva el estado final de la ejecucion.

Los datos de entrenamiento son los 7.473 ejemplos de `train` de `openai/gsm8k`, con un ejemplo few-shot (semilla 7) incrustado en cada prompt. La configuracion usa una tasa de aprendizaje de 2,051e-5 (seleccionada con Optuna), tamano de lote efectivo de 2 (`bs=1, ga=2`), 4 epocas y seleccion del mejor checkpoint por `eval_loss`. No se aplica packing y la longitud maxima es de 1024 tokens. El formato de salida impuesto durante el entrenamiento es `<reasoning>...</reasoning>` seguido de `<answer>...</answer>`.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos de aritmetica escolar (GSM8K).
- Razonamiento paso a paso en ingles dentro de etiquetas `reasoning`.
- Salida estructurada con numero final dentro de etiquetas `answer`.
- Aprendizaje con un ejemplo few-shot incrustado en el prompt (protocolo `k=1`).
- Soporte de chat mediante `apply_chat_template` de la familia Gemma 3.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Tool calling, agentes, vision y audio: no disponible.

## Casos de uso

- Investigacion sobre ajuste supervisado en modelos pequenos: el modelo sirve como punto de comparacion reproducible para medir el efecto de `k=0/1/3` y full-FT frente a LoRA sobre GSM8K.
- Evaluacion de formatos estructurados: permite estudiar hasta que punto un modelo de 270 M aprende a emitir etiquetas `reasoning` y `answer` cerradas correctamente.
- Prototipado educativo de tutoria matematica en ingles: puede integrarse en un cuaderno o demo local para mostrar cadenas de razonamiento sobre problemas aritmeticos sencillos.
- Pruebas de inferencia en Apple Silicon: su tamano reducido permite validar pipelines en MPS con `bfloat16` sin GPU dedicada.
- Generacion de datos sinteticos de razonamiento matematico: util para filtrar y ampliar conjuntos de entrenamiento con soluciones etiquetadas.
- Benchmarking de cuantizacion y despliegue ligero: sirve para medir latencia y calidad de modelos de menos de 300 M en entornos de consumo.
- Docencia sobre post-entrenamiento: el repositorio incluye logs y curvas de Trackio, utiles para explicar el flujo completo de SFT.

## Benchmarks y rendimiento

Evaluacion en GSM8K test (`n=1319`, greedy, 3 semillas `{7, 42, 1234}`, `bfloat16` en MPS):

| Metrica | Resultado |
|---|---|
| Exact match estricto (dentro de `answer`) | 0,1064 ± 0,0063 |
| Exact match flexible (cualquier numero) | 0,1066 ± 0,0064 |
| Etiquetas correctas | no disponible |
| `eval_loss` | 0,3053 |

Comparativa dentro de la familia Gemma-3-270m-it del proyecto Mathy:

| Modelo | Metodo | k | Estricto | Flexible |
|---|---|---:|---:|---:|
| `mathy-gemma-sft-k0` | Full-FT | 0 | 0,0660 | 0,0667 |
| `mathy-gemma-sft-k1` (este) | Full-FT | 1 | 0,1064 | 0,1066 |
| `mathy-gemma-sft-k3` | Full-FT | 3 | 0,0983 | 0,0983 |
| `mathy-gemma-sft-lora-k0` | LoRA | 0 | 0,0462 | 0,0288 |
| `mathy-gemma-sft-lora-k1` | LoRA | 1 | 0,1112 | 0,0662 |
| `mathy-gemma-sft-lora-k3` | LoRA | 3 | 0,1001 | 0,0200 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,6 GB en `bfloat16` (268 M de parametros), y menos de 0,3 GB en cuantizacion de 8 bits o 4 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU y en Apple Silicon via MPS.
- Cabe en GPU de consumo: si, en practicamente cualquier RTX o tarjeta integrada moderna, y en Macs con chip Apple.
- Opciones de despliegue: `transformers` con `device_map="auto"`; no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible. El autor advierte que la evaluacion debe hacerse en `bfloat16` sobre MPS porque `fp16` genera logits NaN en Gemma-3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K estricto | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `mathy-gemma-sft-k1` | 268 M | no disponible | 0,1064 | Apache 2.0 | Hugging Face |
| `mathy-smollm2-sft-k1` | no disponible (familia SmolLM2-360M) | no disponible | 0,1825 | no disponible | Hugging Face |
| `mathy-gemma-sft-lora-k1` | 268 M | no disponible | 0,1112 | Apache 2.0 | Hugging Face |
| `google/gemma-3-270m-it` (base) | 268 M | no disponible | no disponible | Apache 2.0 | Hugging Face |

El modelo de la familia SmolLM2 obtiene mejores resultados en GSM8K que el ajuste sobre Gemma-3-270m-it, aunque la model card no detalla la configuracion completa de esa comparacion.

## Limitaciones y advertencias

- Exactitud muy baja en GSM8K (en torno al 10 %), insuficiente para uso en produccion como resolutor matematico.
- El modelo solo esta entrenado y evaluado en ingles; no hay evidencia de comportamiento en castellano.
- Riesgo alto de alucinacion en problemas fuera de la distribucion de GSM8K, dado el tamano reducido y el ajuste especifico.
- La evaluacion se realizo en MPS con `bfloat16`; usar `fp16` produce NaN en Gemma-3, lo que limita el despliegue en algunas GPUs.
- No se documentan resultados de etiquetas correctas ni de sesgos; la informacion disponible es escasa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 3 tiene sus propios terminos que conviene revisar antes de redistribuir.
- No se ofrecen pesos cuantizados ni integracion con motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-k1
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset y logs del proyecto Mathy: https://huggingface.co/datasets/YuvrajSingh9886/Mathy
- Graficas Trackio: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/trackio/mathy-gemma-sft
- Coleccion Mathy: https://huggingface.co/collections/YuvrajSingh9886/mathy-6b1ffb436ee1c7bb16e4cfb1
- Codigo y WORKLOG: https://github.com/YuvrajSingh-mist/Paper-Replications-and-Experiments/tree/smollm-gsm8k/Post-Training/math/posttrain
