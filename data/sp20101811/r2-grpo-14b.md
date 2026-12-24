# sp20101811/r2-grpo-14b

## Resumen

r2-grpo-14b es un adaptador QLoRA de 4 bits entrenado sobre el modelo base `unsloth/DeepSeek-R1-Distill-Qwen-14B-unsloth-bnb-4bit`, una destilacion de DeepSeek-R1 sobre Qwen2 de 14.000 millones de parametros. Lo desarrolla el usuario de Hugging Face `sp20101811` como segunda etapa de un pipeline de razonamiento matematico que combina SFT (supervised fine-tuning) y GRPO (Group Relative Policy Optimization) mediante las librerias TRL y PEFT.

El modelo resuelve un problema concreto: mejorar el razonamiento matematico paso a paso de un modelo destilado de 14B en un entorno de recursos muy limitados (dos NVIDIA T4 de 16 GB en Kaggle). La relevancia radica en que demuestra que es posible aplicar RL con verificacion simbolica (`math-verify`) sobre un modelo cuantizado en 4 bits, aunque con limitaciones evidentes por truncamiento de las rollouts.

Se trata de un adaptador LoRA, no de un modelo completo: requiere cargar el base de 14B en 4 bits y superponer el adaptador. El contexto y los idiomas no estan declarados explicitamente en la model card, aunque el modelo base Qwen2 soporta contexto largo y multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA/QLoRA 4-bit sobre DeepSeek-R1-Distill-Qwen-14B |
| Parametros totales | 14B en el modelo base; el adaptador LoRA anadido no se detalla (repo de 4,4 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base Qwen2) |
| Tipos de cuantizacion | Base en 4-bit (bnb-4bit); adaptador en safetensors |
| Idiomas soportados | ingles (declarado en la model card); el base Qwen2 es multilingue |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); base en formato transformers/bnb-4bit |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de 4 bits sobre `DeepSeek-R1-Distill-Qwen-14B-unsloth-bnb-4bit`, un transformer decoder-only de la familia Qwen2 destilado por DeepSeek a partir de R1. El entrenamiento se realizo en dos etapas sobre dos NVIDIA T4 de 16 GB en Kaggle: primero SFT (`sp20101811/r1-sft-14b`, mejor checkpoint con 68,0% en MATH-500) y despues GRPO durante 150 pasos con 4 rollouts por prompt, verificacion con `math-verify` y `max_new_tokens=768` durante las actualizaciones de RL.

La innovacion tecnica principal es el uso de GRPO con recompensa verificable simbolica sobre un modelo cuantizado en 4 bits, algo poco habitual por las restricciones de memoria. La limitacion clave es que las rollouts de GRPO se truncaron a 768 tokens, lo que provoco truncamiento masivo durante las actualizaciones y explica la caida de rendimiento frente a la etapa SFT. El autor planea para v2 ampliar a 2048-4096 tokens, activar `mask_truncated_completions=True` o `dr_grpo` y prefiltrar prompts de varianza cero.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso con etiquetas think.
- Resolucion de problemas de competicion (MATH-500) con respuesta final en `\boxed{}`.
- Razonamiento multi-paso guiado por prompt de sistema especifico.
- Capacidad conversacional (pipeline `text-generation`, tag `conversational`).
- Soporte de plantilla de chat via `apply_chat_template`.
- Capacidades multilingues heredadas del base Qwen2 (no verificadas en la model card).
- No se declara soporte de tool calling, function calling, vision ni audio.

## Casos de uso

- Evaluacion de tecnicas de RL con recompensa verificable: el modelo sirve como referencia reproducible para comparar SFT frente a GRPO sobre un base de 14B cuantizado en 4 bits, usando MATH-500 como banco de pruebas.
- Investigacion academica en entornos con recursos limitados: permite reproducir un pipeline SFT+GRPO completo en dos T4 gratuitas de Kaggle, algo relevante para grupos sin acceso a GPUs de datacenter.
- Generacion de soluciones matematicas con traza de razonamiento: util para construir datasets sinteticos de problemas resueltos paso a paso (con etiquetas think y respuesta en `\boxed{}`) que alimenten otros modelos o verificadores.
- Tutoria matematica automatizada en ingles: el modelo puede explicar el proceso de resolucion de problemas de nivel competicion, aunque con precision limitada (62% en el subconjunto evaluado).
- Base para experimentos de destilacion: al ser un adaptador ligero sobre un base conocido, facilita comparar el efecto de distintas fases de RL sobre el mismo modelo de referencia.
- Prototipado de evaluadores simbolicos: integrable con `math-verify` para construir pipelines de evaluacion automatica de modelos matematicos en entornos de investigacion.
- Fine-tuning posterior: el adaptador puede servir como punto de partida (warm start) para nuevas iteraciones con rollouts mas largos y `mask_truncated_completions=True`.

## Benchmarks y rendimiento

Resultados declarados por el autor en MATH-500 (subconjunto estratificado de 50 problemas, 10 por nivel de dificultad L1-L5, `seed=42`, `temperature=0.6`, `top_p=0.95`, `max_new_tokens=1536`, evaluacion con `math-verify`):

| Modelo | Overall | L1 | L2 | L3 | L4 | L5 | Boxed % | Clipped % | Avg Tokens |
|---|---|---|---|---|---|---|---|---|---|
| Base (14B 4-bit) | 33/50 (66,0%) | 9/10 | 10/10 | 6/10 | 4/10 | 4/10 | 58,0% | 58,0% | 1.326 |
| R1-SFT (`sp20101811/r1-sft-14b`) | 34/50 (68,0%) | 9/10 | 9/10 | 8/10 | 6/10 | 2/10 | 54,0% | 68,0% | 1.393 |
| R2-GRPO (`sp20101811/r2-grpo-14b`) | 31/50 (62,0%) | 7/10 | 9/10 | 6/10 | 4/10 | 5/10 | 54,0% | 64,0% | 1.385 |

Hallazgos del autor: la etapa SFT mejora +2,0% sobre el base, con ganancias en L3 y L4. La etapa GRPO logra el mejor resultado en L5 (5/10) pero cae en L1 (7/10), bajando el overall a 62,0% por el truncamiento de las rollouts a 768 tokens durante el RL.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-10 GB para el base de 14B en 4 bits (bnb-4bit) con `device_map="auto"` y fp16, mas el pequeno overhead del adaptador LoRA.
- GPU recomendadas: NVIDIA T4 (16 GB) es la referencia usada por el autor; tambien cabe en RTX 3090/4090 (24 GB) y A100/H100 con holgura.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) y en GPUs de 16 GB como T4 o RTX 4060 Ti 16 GB, siempre que el base se cargue en 4 bits.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card); vLLM y TGI requeririan fusionar el adaptador con el base; llama.cpp/Ollama no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (50 problemas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| r2-grpo-14b (este) | 14B + adaptador LoRA | no disponible | 62,0% | no disponible | HF (adaptador) |
| r1-sft-14b (misma familia) | 14B + adaptador LoRA | no disponible | 68,0% | no disponible | HF (adaptador) |
| Base DeepSeek-R1-Distill-Qwen-14B (4-bit) | 14B | heredado de Qwen2 | 66,0% | no disponible en la ficha | HF |
| DeepSeek-R1-Distill-Qwen-14B (completo) | 14B | heredado de Qwen2 | no disponible en la informacion | MIT (segun el modelo original, no verificado aqui) | HF |

La comparativa se limita a la propia familia porque la informacion proporcionada no incluye evaluaciones de terceros bajo el mismo protocolo.

## Limitaciones y advertencias

- El adaptador GRPO rinde peor que la etapa SFT (62,0% frente a 68,0%) y que el propio base (66,0%), por el truncamiento de rollouts a 768 tokens.
- Evaluacion sobre solo 50 problemas, lo que implica alta varianza estadistica; un cambio de 1-2 problemas altera varios puntos porcentuales.
- El modelo esta especializado en matematicas en ingles; no se declara soporte multilingue verificado.
- Licencia no disponible: no se puede asumir uso comercial sin consultar con el autor y con la licencia del modelo base.
- Riesgo de alucinacion y de respuestas incorrectas en problemas de nivel alto (L4-L5), donde acierta menos de la mitad.
- Requiere prompt de sistema especifico (etiquetas think y `\boxed{}`) para funcionar segun el protocolo evaluado.
- El porcentaje de respuestas truncadas (`Clipped %`) es del 64%, lo que indica que muchas generaciones no terminan dentro del limite de 1536 tokens.
- Es un adaptador, no un modelo autonomo: cualquier despliegue debe cargar el base de 14B en 4 bits y superponer el LoRA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sp20101811/r2-grpo-14b
- Etapa SFT previa: https://huggingface.co/sp20101811/r1-sft-14b
- Modelo base: https://huggingface.co/unsloth/DeepSeek-R1-Distill-Qwen-14B-unsloth-bnb-4bit
- Dataset de evaluacion: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
