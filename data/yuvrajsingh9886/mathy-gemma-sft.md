# YuvrajSingh9886/mathy-gemma-sft

## Resumen

`mathy-gemma-sft` (identificador del repositorio `YuvrajSingh9886/mathy-gemma-sft`, denominado `mathy-gemma-sft-k0` en la model card) es un ajuste fino completo de `google/gemma-3-270m-it` publicado por el usuario YuvrajSingh9886 dentro del proyecto Mathy. El objetivo es enseñar a un modelo instructivo muy pequeno a resolver problemas aritmeticos de primaria del conjunto GSM8K emitiendo una respuesta estructurada con etiquetas `reasoning` y `answer`.

El modelo tiene 268.098.176 parametros y se ha entrenado con `SFTTrainer` de TRL en modo de ajuste completo (no LoRA) sobre las 7.473 muestras de entrenamiento de `openai/gsm8k`, sin demostraciones few-shot (`k=0`), durante 4 epocas, con `max_length=512` y empaquetado activado. El entrenamiento y la evaluacion se realizaron en Apple Silicon (MPS) en `bfloat16`, ya que el autor documenta que `fp16` produce logits NaN en Gemma-3.

Su relevancia es acotada pero clara: sirve como referencia reproducible de post-entrenamiento de bajo coste en hardware de consumo y como punto de comparacion frente a variantes LoRA y few-shot del mismo proyecto. Los resultados son modestos: 0,0660 de exactitud estricta en el test de GSM8K (n=1319), muy por debajo de los modelos de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Gemma 3 (`gemma3_text`), segun metadatos del Hub |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento uso `max_length=512` |
| Tipos de cuantizacion | no disponible (repositorio en safetensors; la model card solo documenta evaluacion en `bfloat16`) |
| Idiomas soportados | ingles (`en` en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3 con 268 millones de parametros. El ajuste es de parametros completos (full fine-tune) mediante `SFTTrainer` de TRL, no un adaptador LoRA, y el autor indica que solo se conserva el checkpoint final (`final/`), sin checkpoints intermedios.

La configuracion de entrenamiento documentada es: dataset `openai/gsm8k` (7.473 ejemplos de entrenamiento, 1.319 de test), `k=0` demostraciones few-shot en entrenamiento (semilla 7), tasa de aprendizaje 1.575e-4 seleccionada con Optuna, tamano de lote efectivo 2 (`bs=1`, `ga=2`), 4 epocas con seleccion del mejor checkpoint por `eval_loss`, `max_length=512` y `packing=true`. El formato de salida objetivo son etiquetas `reasoning` y `answer` cerradas, con el razonamiento paso a paso dentro de la primera y el resultado numerico dentro de la segunda. No se documenta uso de RLHF, DPO ni datos adicionales fuera de GSM8K.

## Capacidades

- Generacion de texto y razonamiento aritmetico elemental orientado a problemas verbales de primaria (estilo GSM8K).
- Emision de una estructura fija con etiquetas `reasoning` y `answer`, lo que facilita el parseo del resultado final.
- Capacidad instructiva heredada del modelo base `gemma-3-270m-it` (conversacion con plantilla de chat), aunque no se documenta su rendimiento fuera del dominio matematico.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso general: no disponible; el unico multi-paso documentado es el razonamiento dentro de las etiquetas `reasoning`.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Evaluacion reproducible de post-entrenamiento en hardware de consumo: el modelo permite reproducir un pipeline completo de SFT (TRL + MPS) sobre un modelo de 268M de parametros, util como banco de pruebas para comparar tecnicas de ajuste (full-FT frente a LoRA, `k=0/1/3`) antes de escalar a modelos mayores.
- Clasificacion y extraccion de la respuesta final en pipelines de evaluacion: al forzar etiquetas `answer` cerradas, un script puede extraer el numero final con una expresion regular sin heuristica adicional, lo que simplifica la integracion en arneses tipo `lm-eval`.
- Prototipado de asistentes de refuerzo escolar en ingles: para problemas aritmeticos de primaria, el modelo produce un razonamiento visible y una respuesta separada, formato adecuado para interfaces que muestran el paso a paso al estudiante.
- Generacion de datos sinteticos de razonamiento matematico: las trazas `reasoning`/`answer` pueden usarse como plantillas para construir datasets de destilacion o para aumentar ejemplos en un dominio acotado, siempre con filtrado posterior por exactitud.
- Investigacion sobre el efecto de demostraciones few-shot en modelos pequenos: el proyecto publica variantes `k=0`, `k=1` y `k=3` con el mismo pipeline, lo que permite aislar el impacto de las demostraciones en el entrenamiento sin cambiar el resto de hiperparametros.
- Despliegue en entornos con recursos muy limitados: con 268M de parametros, el modelo cabe en CPU y en GPU de gama baja para tareas de inferencia por lotes sin requisitos de baja latencia, por ejemplo clasificacion de problemas o generacion offline de respuestas.
- Comparacion entre familias de modelos pequenos: el proyecto incluye la misma receta aplicada a `SmolLM2-360M-Instruct`, lo que permite usar este modelo como referencia de la familia Gemma-3-270M en estudios comparativos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el test de GSM8K (n=1319, decodificacion greedy, 3 semillas {7, 42, 1234}, `bfloat16` en MPS, `max_gen_toks=1024`, `batch_size=32`):

| Metrica | Valor |
|---|---|
| Exactitud estricta (numero dentro de etiquetas `answer` cerradas) | 0,0660 ± 0,0000 |
| Exactitud flexible (cualquier numero en la salida) | 0,0667 ± 0,0000 |
| Etiquetas correctas (ambas etiquetas presentes y cerradas) | no disponible |
| `eval_loss` | no disponible |

Comparativa dentro de la misma familia Gemma-3-270m-it publicada por el autor:

| Modelo | Tipo | k | Estricta | Flexible | Etiquetas correctas |
|---|---|---:|---:|---:|---:|
| `mathy-gemma-sft-k0` (este modelo) | Full-FT | 0 | 0,0660 ± 0,0000 | 0,0667 ± 0,0000 | no disponible |
| `mathy-gemma-sft-k1` | Full-FT | 1 | 0,1064 ± 0,0063 | 0,1066 ± 0,0064 | no disponible |
| `mathy-gemma-sft-k3` | Full-FT | 3 | 0,0983 ± 0,0022 | 0,0983 ± 0,0022 | no disponible |
| `mathy-gemma-sft-lora-k0` | LoRA | 0 | 0,0462 ± 0,0000 | 0,0288 ± 0,0000 | 14,3 ± 0,0 % |
| `mathy-gemma-sft-lora-k1` | LoRA | 1 | 0,1112 ± 0,0022 | 0,0662 ± 0,0016 | no disponible |
| `mathy-gemma-sft-lora-k3` | LoRA | 3 | 0,1001 ± 0,0015 | 0,0200 ± 0,0024 | no disponible |

Referencia de otra familia publicada en la misma model card (SmolLM2-360M-Instruct):

| Modelo | Tipo | k | Estricta | Flexible | Etiquetas correctas |
|---|---|---:|---:|---:|---:|
| `mathy-smollm2-sft-k0` | Full-FT | 0 | 0,1653 ± 0,0000 | 0,1653 ± 0,0000 | 97,4 ± 0,0 % |
| `mathy-smollm2-sft-k1` | Full-FT | 1 | 0,1825 ± 0,0031 | 0,1825 ± 0,0031 | 99,2 ± 0,2 % |
| `mathy-smollm2-sft-lora-k0` | LoRA | 0 | 0,1835 ± 0,0000 | 0,1835 ± 0,0000 | 96,6 ± 0,0 % |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks fuera de GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 268M de parametros, en `bfloat16` los pesos ocupan aproximadamente 0,54 GB; en cuantizacion de 8 bits, unos 0,27 GB, y en 4 bits, unos 0,14 GB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: el autor entreno y evaluo en Apple Silicon mediante MPS; no se documentan GPUs NVIDIA concretas.
- Compatibilidad con GPU de consumo: por tamano, cabe en cualquier GPU de consumo moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y en CPU, aunque no hay mediciones publicadas.
- Opciones de despliegue: la model card solo documenta `transformers` con `AutoModelForCausalLM` y `device_map="auto"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el repositorio contiene pesos en safetensors, por lo que seria necesaria una conversion a GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.
- Nota de precision: el autor advierte que `fp16` produce logits NaN en Gemma-3 y que la evaluacion debe hacerse en `bfloat16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (estricta) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mathy-gemma-sft-k0` (este modelo) | 268.098.176 | no disponible | 0,0660 | apache-2.0 | Hugging Face, 32 descargas |
| `mathy-gemma-sft-k1` | misma base (268M) | no disponible | 0,1064 | apache-2.0 | Hugging Face |
| `mathy-gemma-sft-lora-k1` | misma base (268M) | no disponible | 0,1112 | apache-2.0 | Hugging Face |
| `mathy-smollm2-sft-lora-k0` | base SmolLM2-360M | no disponible | 0,1835 | no disponible | Hugging Face |
| `google/gemma-3-270m-it` (base) | 268M | no disponible | no disponible | no disponible en esta ficha | Hugging Face |

Dentro de la misma base Gemma-3-270M, las variantes con una o tres demostraciones few-shot (`k=1`, `k=3`) superan a este modelo `k=0` en exactitud estricta (0,1064 y 0,0983 frente a 0,0660). La familia SmolLM2-360M del mismo proyecto obtiene valores superiores (hasta 0,1835), aunque con un modelo base distinto y mayor.

## Limitaciones y advertencias

- Rendimiento muy bajo en GSM8K: 0,0660 de exactitud estricta implica que aproximadamente 93 de cada 100 problemas del test se resuelven incorrectamente. No es adecuado para uso en produccion como solucionador matematico.
- Riesgo alto de alucinacion aritmetica y de razonamiento: al tratarse de un modelo de 268M ajustado solo con SFT sobre GSM8K, no hay garantia de correccion de los pasos intermedios.
- Dominio muy restringido: el ajuste se limita a problemas verbales de primaria en ingles; no hay evidencia de generalizacion a otras tareas matematicas ni a otros idiomas.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta documentado y previsiblemente sera pobre.
- Formato de salida fragil: en la variante LoRA `k=0` del mismo proyecto, solo el 14,3 % de las salidas contenian ambas etiquetas correctamente cerradas, lo que indica que el cumplimiento del formato no esta garantizado en todas las variantes; para este modelo el dato de etiquetas correctas no esta disponible.
- Contexto de entrenamiento limitado a 512 tokens: problemas o razonamientos mas largos pueden truncarse.
- Caveat de precision: `fp16` produce logits NaN en Gemma-3 segun el autor; debe usarse `bfloat16` o una cuantizacion verificada.
- Licencia: apache-2.0 declarada en el repositorio, pero el modelo base es `google/gemma-3-270m-it`, cuyos terminos de uso deben verificarse por separado antes de un uso comercial.
- Senales de adopcion muy bajas: 32 descargas y 0 likes en el momento de la consulta; no hay pipeline declarado ni resultados de evaluacion fuera de GSM8K.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset con logs y evaluaciones del proyecto: https://huggingface.co/datasets/YuvrajSingh9886/Mathy
- Charts y base de datos de Trackio: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/trackio/mathy-gemma-sft
- Coleccion Mathy: https://huggingface.co/collections/YuvrajSingh9886/mathy-6b1ffb436ee1c7bb16e4cfb1
- Codigo y WORKLOG en GitHub: https://github.com/YuvrajSingh-mist/Paper-Replications-and-Experiments/tree/smollm-gsm8k/Post-Training/math/posttrain
- Variante `mathy-gemma-sft-k1`: https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-k1
- Variante `mathy-gemma-sft-k3`: https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-k3
- Variante `mathy-gemma-sft-lora-k0`: https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-lora-k0
- Variante `mathy-gemma-sft-lora-k1`: https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-lora-k1
- Variante `mathy-gemma-sft-lora-k3`: https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-lora-k3
- Variante `mathy-smollm2-sft-k0`: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k0
- Variante `mathy-smollm2-sft-k1`: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k1
- Variante `mathy-smollm2-sft-k3`: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k3
- Variante `mathy-smollm2-sft-lora-k0`: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k0
- Variante `mathy-smollm2-sft-lora-k1`: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k1
- Variante `mathy-smollm2-sft-lora-k3`: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k3
