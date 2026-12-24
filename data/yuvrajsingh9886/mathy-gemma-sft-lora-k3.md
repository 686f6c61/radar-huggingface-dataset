# YuvrajSingh9886/mathy-gemma-sft-lora-k3

## Resumen

mathy-gemma-sft-lora-k3 es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo google/gemma-3-270m-it, publicado por YuvrajSingh9886 dentro del proyecto Mathy. Su objetivo es enseñar a un modelo instructivo muy pequeno a resolver problemas aritmeticos de GSM8K emitiendo una respuesta estructurada con etiquetas `reasoning` y `answer`.

El adaptador se entreno con LoRA (r=16, alpha=128, dropout=0.05) usando TRL SFTTrainer sobre el conjunto de entrenamiento de openai/gsm8k (7.473 ejemplos) y 3 demostraciones few-shot por ejemplo. El modelo base Gemma-3-270m-it es un transformer instructivo de 270 millones de parametros; el adaptador anade un numero reducido de parametros entrenables que deben cargarse con PEFT.

Es relevante como experimento reproducible de post-entrenamiento en Apple Silicon (MPS) con busqueda de hiperparametros via Optuna, y porque documenta una configuracion concreta que alcanza un 10,01 % de exactitud estricta en el test de GSM8K (n=1319), comparable al mejor brazo LoRA del mismo proyecto (11,12 % con k=1). No obstante, su rendimiento es bajo en terminos absolutos para tareas matematicas y la evaluacion flexible cae al 2,00 %, lo que indica una dependencia muy fuerte del formato de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Gemma-3-270m-it) con adaptador LoRA |
| Parametros totales | 270M en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 2048) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El componente entrenado es un adaptador LoRA sobre el transformer decoder-only de Gemma-3-270m-it. La configuracion LoRA es r=16, alpha=128 y dropout=0.05 aplicado a todas las capas lineales. El entrenamiento se realizo con TRL SFTTrainer en precision `bfloat16` sobre Apple Silicon (MPS); la model card advierte que `fp16` produce logits NaN en Gemma-3, por lo que la evaluacion debe hacerse en `bfloat16`.

Los datos son openai/gsm8k (7.473 ejemplos de entrenamiento, 1.319 de test), con 3 demostraciones few-shot insertadas en los prompts de entrenamiento (semilla 7). El learning rate fue 2,607e-4 (optimo de Optuna), batch efectivo 2 (batch size 1, gradient accumulation 2), 4 epochs, `max_length` 2048 y `packing` desactivado. Se selecciono el mejor checkpoint por `eval_loss` (0,2721), sin checkpoints intermedios. El formato objetivo de salida es un bloque `reasoning` con el razonamiento paso a paso seguido de un bloque `answer` con el numero final.

## Capacidades

- Generacion de texto en ingles dentro del formato de chat de Gemma.
- Resolucion de problemas aritmeticos de estilo GSM8K con formato estructurado (`reasoning` / `answer`).
- Razonamiento paso a paso inducido mediante few-shot y SFT.
- Salida determinista en modo greedy (do_sample=false).
- No consta soporte de tool calling, function calling, agentes, vision, audio ni modos de pensamiento adicionales.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Evaluacion reproducible de tecnicas LoRA sobre modelos de 270M: sirve como punto de referencia para medir el efecto de few-shot (k=0, 1, 3) en el rendimiento matematico en un entorno MPS.
- Prototipado de formatos de salida estructurada: el adaptador demuestra como forzar respuestas con etiquetas `reasoning` y `answer`, util como plantilla para otros dominios con modelos pequenos.
- Investigacion en entrenamiento en Apple Silicon: permite reproducir el pipeline TRL + MPS + Optuna documentado en el proyecto Mathy para modelos ligeros.
- Filtrado previo en pipelines academicos de datos: con un exact match estricto del 10 % no es apto como resolutor autonomo, pero puede usarse como generador de candidatos y ejemplos positivos con coste minimo.
- Docencia y demostracion de limites de los modelos pequenos: ilustra cuantitativamente por que 270M de parametros no bastan para GSM8K sin tecnicas adicionales.
- Base para ablaciones controladas: comparar este adaptador con los brazos full-FT (mathy-gemma-sft-k3) o con la familia SmolLM2-360M-Instruct del mismo proyecto.

## Benchmarks y rendimiento

Resultados en GSM8K test (n=1319, greedy, media de 3 semillas {7, 42, 1234}, `bfloat16` en MPS):

| Metrica | Valor |
|---|---|
| strict (`exact_match,strict-match`) | 0,1001 ± 0,0015 |
| flex (`exact_match,flexible-extract`) | 0,0200 ± 0,0024 |
| Proper tags (ambos bloques presentes y cerrados) | No disponible |
| `eval_loss` | 0,2721 |

Comparativa dentro del proyecto Mathy (Gemma-3-270m-it):

| Modelo | Tipo | k | strict | flex | Proper tags |
|---|---|---|---|---|---|
| mathy-gemma-sft-k0 | Full-FT | 0 | 0,0660±0,0000 | 0,0667±0,0000 | — |
| mathy-gemma-sft-k1 | Full-FT | 1 | 0,1064±0,0063 | 0,1066±0,0064 | — |
| mathy-gemma-sft-k3 | Full-FT | 3 | 0,0983±0,0022 | 0,0983±0,0022 | — |
| mathy-gemma-sft-lora-k0 | LoRA | 0 | 0,0462±0,0000 | 0,0288±0,0000 | 14,3±0,0 % |
| mathy-gemma-sft-lora-k1 | LoRA | 1 | 0,1112±0,0022 | 0,0662±0,0016 | — |
| mathy-gemma-sft-lora-k3 (este) | LoRA | 3 | 0,1001±0,0015 | 0,0200±0,0024 | — |

Familia alternativa SmolLM2-360M-Instruct del mismo proyecto (referencia, k=0 LoRA: strict 0,1835; k=1 Full-FT: 0,1825). No se han publicado otros resultados (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 270M de parametros en el modelo base y un adaptador LoRA pequeno, cabe sobradamente en cualquier GPU consumer y en CPU. El formato de pesos es safetensors y no se documentan GGUF ni cuantizaciones.
- GPU recomendadas: no hay requisitos indicados por el autor; cualquier GPU consumer moderna (por ejemplo RTX 3090/4090) o incluso iGPU es suficiente para 270M. El entrenamiento se realizo en Apple Silicon con MPS y `bfloat16`.
- Cabe en GPU consumer: si, dado el tamano del modelo base.
- Opciones de despliegue: Transformers + PEFT (`PeftModel.from_pretrained`) segun el snippet de la model card; vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador. La evaluacion se hizo con un harness personalizado de lm-eval en MPS.
- Latencia y throughput: no disponibles. Los parametros de evaluacion son `max_gen_toks=1024` y `batch_size=32`, sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K strict | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mathy-gemma-sft-lora-k3 (este) | 270M base + LoRA | No disponible (max 2048 en entrenamiento) | 0,1001 | Apache 2.0 | Adaptador PEFT en HF |
| mathy-gemma-sft-lora-k1 | 270M base + LoRA | No disponible | 0,1112 | Apache 2.0 | Adaptador PEFT en HF |
| mathy-gemma-sft-k3 (full-FT) | 270M | No disponible | 0,0983 | Apache 2.0 | Full-FT en HF |
| mathy-smollm2-sft-lora-k0 | 360M base (SmolLM2) + LoRA | No disponible | 0,1835 | No disponible | Adaptador PEFT en HF |

Comparativa de modelos base fuera del proyecto: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento matematico bajo en terminos absolutos: ~10 % de exact match estricto en GSM8K; la precision flexible es solo 2,00 %, lo que sugiere que el numero correcto raramente aparece fuera del bloque `answer`.
- Sensibilidad al formato: el desempeno depende de que el prompt de sistema fije exactamente el formato `reasoning`/`answer`; sin ese prompt el comportamiento esperado no esta garantizado.
- Idiomas: modelo documentado unicamente en ingles.
- Contexto: ventana real del modelo base no confirmada en la ficha; el entrenamiento uso `max_length` 2048.
- Precaucion tecnica de precision: evaluar en `bfloat16`; `fp16` genera logits NaN en Gemma-3 segun el autor.
- Licencia: Apache 2.0 declarada en el adaptador; el uso comercial tambien depende de la licencia del modelo base google/gemma-3-270m-it (revisar sus terminos).
- Sin garantias de calidad: descargas y likes a 0, repo de 0.0 GB (probablemente solo metadatos/adaptador); no hay documentacion de cuantizaciones ni de despliegue en produccion.
- Riesgo de alucinacion: inherente a un modelo de 270M en tareas aritmeticas; no debe usarse como fuente fiable de calculos.
- Sin checkpoints intermedios (`final/` solo) y con seleccion por `eval_loss`, lo que puede no coincidir con el mejor rendimiento en GSM8K.
- Uso recomendado: investigacion y prototipado, no produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-lora-k3
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset: https://huggingface.co/datasets/openai/gsm8k
- Dataset del proyecto (logs y evals): https://huggingface.co/datasets/YuvrajSingh9886/Mathy
- Logs y receta de este brazo: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/sft/gemma-lora-k3
- Estudio Optuna: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/optuna/gemma-sft-lora-k3
- Trackio charts y DB: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/trackio/mathy-gemma-sft-lora
- Coleccion Mathy: https://huggingface.co/collections/YuvrajSingh9886/mathy-6b1ffb436ee1c7bb16e4cfb1
- Codigo y WORKLOG: https://github.com/YuvrajSingh-mist/Paper-Replications-and-Experiments/tree/smollm-gsm8k/Post-Training/math/posttrain
- Brazos relacionados: https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-lora-k1, https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-k3, https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k0
