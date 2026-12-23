# YuvrajSingh9886/mathy-smollm2-sft-k3

## Resumen

`mathy-smollm2-sft-k3` es un ajuste fino completo (full fine-tuning) del modelo `HuggingFaceTB/SmolLM2-360M-Instruct`, desarrollado por YuvrajSingh9886 dentro del proyecto Mathy. El objetivo es especializar un modelo instruct pequeno (361,8 millones de parametros) en la resolucion de problemas matematicos de tipo GSM8K, forzando una salida estructurada con etiquetas `reasoning` y `answer`. El entrenamiento se realizo en Apple Silicon (MPS) con el `SFTTrainer` de TRL sobre el split de entrenamiento de `openai/gsm8k` (7.473 ejemplos).

La relevancia de este modelo es metodologica mas que de rendimiento: sirve como referencia reproducible para evaluar como el numero de demos few-shot (k) y el tipo de ajuste (full-FT frente a LoRA) afectan a la precision estricta en un modelo de menos de 400M de parametros. El modelo alcanza un 16,6% de exactitud estricta en el test de GSM8K (n=1319, greedy, 3 semillas), con un 99,6% de respuestas que respetan correctamente el formato de etiquetas exigido.

La arquitectura subyacente es un transformer decoder-only de SmolLM2 con 361,8M de parametros totales y una ventana de contexto de entrenamiento de 2048 tokens. La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base SmolLM2-360M-Instruct) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (max_length de entrenamiento); contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (solo se menciona float16 en evaluacion y bf16 en entrenamiento) |
| Idiomas soportados | Ingles (segun la model card: `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `SmolLM2-360M-Instruct`, un transformer decoder-only de 361,8M de parametros. El ajuste es full fine-tuning (todos los parametros actualizados) mediante el `SFTTrainer` de TRL en precision `bf16` sobre MPS (Apple Silicon). El dataset es `openai/gsm8k` (7.473 ejemplos de entrenamiento, 1.319 de test), con `packing=false` y `max_length=2048`. Se incorporaron 3 demos few-shot en los prompts de entrenamiento (`fewshot_seed=7`), de ahi el sufijo `k3`.

La configuracion de entrenamiento usa una tasa de aprendizaje seleccionada por Optuna (estudio `optuna/smollm2-sft-full-k3`), batch efectivo de 2 (`bs=1, ga=2`), 4 epocas y seleccion del mejor checkpoint por `eval_loss` (`load_best_model_at_end=false`). La innovacion principal no es arquitectonica sino de formato: el modelo aprende a emitir de forma consistente las etiquetas `reasoning` y `answer`, lo que permite extraer la respuesta final de forma determinista. No se menciona RLHF, DPO ni decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso, orientado a problemas aritmeticos de tipo GSM8K.
- Salida estructurada en etiquetas `reasoning` y `answer` (99,6% de respuestas con etiquetas correctamente cerradas en el test).
- Soporte de plantilla de chat via `apply_chat_template` con rol de sistema que instruye el formato de respuesta.
- Capacidades multilingues: solo ingles segun la model card.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el razonamiento se limita al paso a paso dentro de la etiqueta `reasoning`.
- Modo thinking: no disponible (el modelo usa etiquetas `reasoning`, no etiquetas think).
- Vision, audio: no disponible.

## Casos de uso

- Evaluacion de metodos de post-entrenamiento: el modelo sirve como punto de comparacion reproducible (junto a las variantes k0, k1 y LoRA del proyecto Mathy) para medir el efecto de las demos few-shot y del tipo de ajuste en la precision estricta de GSM8K.
- Clasificacion y extraccion de respuestas en pipelines de evaluacion: gracias al 99,6% de etiquetas correctamente cerradas, un parser puede extraer el numero final de la etiqueta `answer` sin heuristicas fragiles.
- Prototipado rapido en local: con 361,8M de parametros cabe en cualquier GPU consumer y en Apple Silicon, lo que permite iterar sobre prompts y formatos sin coste de infraestructura.
- Generacion de datos sinteticos de razonamiento matematico: el modelo puede producir trazas paso a paso etiquetadas para construir datasets de destilacion o para aumentar datos de entrenamiento de modelos mayores.
- Educacion y asistencia basica en aritmetica: en entornos con restricciones de privacidad o sin conexion, un modelo de este tamano puede desplegarse en portatil para resolver problemas escolares sencillos con explicacion intermedia.
- Filtrado de problemas mal formados: al forzar el formato de etiquetas, las salidas sin etiquetas cerradas o sin numero en `answer` identifican automaticamente casos problematicos en un corpus de ejercicios.
- Base para ajustes posteriores: al ser un full-FT sobre SmolLM2-360M-Instruct con licencia Apache 2.0, puede usarse como punto de partida para especializaciones adicionales en dominios matematicos mas concretos.

## Benchmarks y rendimiento

Resultados en GSM8K test (n=1319, greedy, 3 semillas {7, 42, 1234}, `max_gen_toks=1024`, `batch_size=32`, float16 en MPS):

| Metrica | Valor |
|---|---|
| strict (`exact_match,strict-match`, numero dentro de `answer`) | 0,166 ± 0,002 |
| flex (`exact_match,flexible-extract`) | no disponible para este modelo |
| Etiquetas correctas (`reasoning` y `answer` cerradas) | 99,6% |
| `eval_loss` | no disponible |

Comparativa dentro del proyecto Mathy (SmolLM2-360M-Instruct):

| Modelo | Tipo | k | strict | flex | Etiquetas correctas |
|---|---|---|---|---|---|
| mathy-smollm2-sft-k0 | Full-FT | 0 | 0,1653 ± 0,0000 | 0,1653 ± 0,0000 | 97,4 ± 0,0% |
| mathy-smollm2-sft-k1 | Full-FT | 1 | 0,1825 ± 0,0031 | 0,1825 ± 0,0031 | 99,2 ± 0,2% |
| mathy-smollm2-sft-k3 (este modelo) | Full-FT | 3 | 0,166 ± 0,002 | no disponible | 99,6% |
| mathy-smollm2-sft-lora-k0 | LoRA | 0 | 0,1835 ± 0,0000 | 0,1835 ± 0,0000 | 96,6 ± 0,0% |
| mathy-smollm2-sft-lora-k1 | LoRA | 1 | 0,1676 ± 0,0027 | 0,1676 ± 0,0027 | 99,0 ± 0,3% |
| mathy-smollm2-sft-lora-k3 | LoRA | 3 | 0,1706 ± 0,0023 | 0,1706 ± 0,0023 | 99,9 ± 0,1% |

Referencia del base `SmolLM2-360M-Instruct` sin ajuste: k=0 strict 0,0000 / flex 0,0819 (0,0% etiquetas); k=5 strict 0,0882 ± 0,0134 / flex 0,0917 ± 0,0157 (92,6 ± 0,4% etiquetas).

Familia Gemma-3-270m-it (mismo proyecto, para contexto):

| Modelo | Tipo | k | strict | flex | Etiquetas correctas |
|---|---|---|---|---|---|
| mathy-gemma-sft-k0 | Full-FT | 0 | 0,0660 ± 0,0000 | 0,0667 ± 0,0000 | no disponible |
| mathy-gemma-sft-k1 | Full-FT | 1 | 0,1064 ± 0,0063 | 0,1066 ± 0,0064 | no disponible |
| mathy-gemma-sft-k3 | Full-FT | 3 | 0,0983 ± 0,0022 | 0,0983 ± 0,0022 | no disponible |
| mathy-gemma-sft-lora-k0 | LoRA | 0 | 0,0462 ± 0,0000 | 0,0288 ± 0,0000 | 14,3 ± 0,0% |
| mathy-gemma-sft-lora-k1 | LoRA | 1 | 0,1112 ± 0,0022 | 0,0662 ± 0,0016 | no disponible |
| mathy-gemma-sft-lora-k3 | LoRA | 3 | 0,1001 ± 0,0015 | 0,0200 ± 0,0024 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: en float16/bf16, aproximadamente 0,72 GB solo de pesos (361,8M × 2 bytes), mas overhead de activaciones y KV cache; el repo ocupa 1,4 GB en disco, lo que sugiere pesos en al menos dos precisiones o ficheros adicionales.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; tambien funciona en Apple Silicon via MPS (fue el entorno de entrenamiento y evaluacion).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en portatiles con GPU integrada de gama media.
- Opciones de despliegue: `transformers` con `device_map="auto"` (documentado en la model card); vLLM, llama.cpp, Ollama y TGI no estan mencionados en la informacion disponible, aunque al ser un modelo de arquitectura Llama y pesos safetensors son candidatos razonables.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La evaluacion se realizo con `batch_size=32`, `max_gen_toks=1024` y float16 en MPS, sin reportar tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K strict | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mathy-smollm2-sft-k3 (este) | 361,8M | 2048 (entrenamiento) | 0,166 ± 0,002 | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct (base) | 361,8M | no disponible | 0,0000 (k=0) / 0,0882 (k=5) | Apache 2.0 | Hugging Face |
| mathy-smollm2-sft-k1 | 361,8M | 2048 (entrenamiento) | 0,1825 ± 0,0031 | Apache 2.0 | Hugging Face |
| mathy-smollm2-sft-lora-k0 | 361,8M | 2048 (entrenamiento) | 0,1835 ± 0,0000 | Apache 2.0 | Hugging Face |
| mathy-gemma-sft-k1 | ~270M | no disponible | 0,1064 ± 0,0063 | no disponible | Hugging Face |

Observacion: dentro de la misma familia SmolLM2, `mathy-smollm2-sft-k1` y `mathy-smollm2-sft-lora-k0` superan ligeramente a este modelo en strict, mientras que este modelo destaca en consistencia de formato (99,6% de etiquetas correctas). La comparativa con modelos de mayor tamano (por ejemplo, Llama-3.2-1B o Qwen2.5-0.5B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Precision muy baja en GSM8K: 16,6% strict. No es adecuado para resolver problemas matematicos en produccion sin supervision humana.
- Entrenado exclusivamente en ingles; no hay evidencia de capacidades multilingues.
- El modelo esta especializado en el formato `reasoning`/`answer`; fuera de ese formato o en tareas generales su comportamiento no esta documentado y probablemente degrade respecto al base.
- Riesgo de alucinacion en cadenas de razonamiento: al ser un modelo de 360M, los pasos intermedios pueden ser plausibles pero incorrectos aunque la etiqueta `answer` este bien formada.
- La metrica strict depende de un parser que extraiga el numero dentro de `answer`; el flex no se reporta para este modelo, lo que limita la comparacion con otras variantes.
- El entrenamiento se realizo en MPS con `bf16` y evaluacion en `float16`; puede haber diferencias de comportamiento en otros backends (CUDA, CPU) no documentadas.
- `load_best_model_at_end=false` y seleccion por `eval_loss` implican que el checkpoint publicado no es necesariamente el de mejor exactitud en GSM8K.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base SmolLM2-360M-Instruct tiene su propia model card y terminos que conviene revisar antes de desplegar.
- No hay informacion sobre sesgos, datos de seguridad ni evaluaciones de toxicidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k3
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset del proyecto Mathy (logs, evals, Optuna, Trackio): https://huggingface.co/datasets/YuvrajSingh9886/Mathy
- Estudio Optuna HPO: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/optuna/smollm2-sft-full-k3
- Charts y base de datos Trackio: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/trackio/mathy-smollm2-sft
- Coleccion Mathy: https://huggingface.co/collections/YuvrajSingh9886/mathy-6b1ffb436ee1c7bb16e4cfb1
- Codigo y WORKLOG: https://github.com/YuvrajSingh-mist/Paper-Replications-and-Experiments/tree/smollm-gsm8k/Post-Training/math/posttrain
- Variante k0: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k0
- Variante k1: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k1
- Variante LoRA k0: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k0
- Variante LoRA k1: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k1
- Variante LoRA k3: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k3
- Familia Gemma: https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-k0, https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-k1, https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-k3, https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-lora-k0, https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-lora-k1, https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-lora-k3
