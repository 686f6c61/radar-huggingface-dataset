# YuvrajSingh9886/mathy-sft-k3

## Resumen

mathy-sft-k3 es un ajuste fino completo (full fine-tuning) del modelo SmolLM2-360M-Instruct de HuggingFaceTB, desarrollado por YuvrajSingh9886 dentro del proyecto Mathy. El objetivo es especializar un modelo instruct pequeno (361,8 millones de parametros) en la resolucion de problemas matematicos de primaria del tipo GSM8K, forzando una salida estructurada con etiquetas de razonamiento y respuesta.

El modelo se entrena sobre el split de entrenamiento de openai/gsm8k (7.473 ejemplos) con 3 demostraciones few-shot incluidas en los prompts de entrenamiento (k=3, semilla 7), y se evalua sobre el split de test (1.319 ejemplos) con decodificacion greedy y tres semillas. La relevancia radica en que demuestra que un modelo de 360M puede aprender a emitir formato estructurado de forma casi perfecta (99,6% de etiquetas correctas) y mejorar sustancialmente el rendimiento estricto frente al modelo base sin ajuste, aunque la precision absoluta en GSM8K sigue siendo baja (alrededor del 16,6%).

La arquitectura subyacente es la de SmolLM2-360M-Instruct (transformer decoder-only), con un contexto de entrenamiento de 2.048 tokens. El modelo se distribuye en formato safetensors con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 361.821.120 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-360M-Instruct, un transformer decoder-only denso de 361,8 millones de parametros. El ajuste es de parametros completos (full fine-tuning), realizado con el SFTTrainer de TRL en precision bf16 sobre Apple Silicon (MPS). Se entreno durante 4 epocas con un tamano de batch efectivo de 2 (batch size 1, gradient accumulation 2), max_length de 2.048 tokens y packing desactivado. La tasa de aprendizaje se selecciono mediante un estudio de Optuna especifico para esta configuracion (smollm2-sft-full-k3).

Los datos de entrenamiento provienen exclusivamente de openai/gsm8k (7.473 ejemplos de entrenamiento), con 3 demostraciones few-shot incrustadas en los prompts (fewshot_seed=7). El formato de salida objetivo combina etiquetas de razonamiento y etiquetas de respuesta: el modelo debe emitir un bloque de razonamiento paso a paso y un bloque final con el numero de respuesta. El mejor checkpoint se selecciono por eval_loss. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles orientada a resolucion de problemas matematicos de tipo GSM8K.
- Razonamiento paso a paso dentro de etiquetas de razonamiento (etiquetas think) seguidas de una respuesta numerica en etiquetas de respuesta.
- Cumplimiento estricto del formato estructurado: 99,6% de generaciones con ambas etiquetas presentes y cerradas correctamente.
- Capacidad de seguir instrucciones conversacionales basicas (heredada de SmolLM2-360M-Instruct) mediante chat template.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni multilingueismo.
- No se documenta modo thinking nativo ni capacidades de codigo mas alla de las heredadas del modelo base.

## Casos de uso

- Evaluacion de tecnicas de post-entrenamiento: sirve como referencia reproducible para comparar full fine-tuning frente a LoRA y distintos valores de k (few-shot) en modelos pequenos, gracias a los artefactos de Optuna y Trackio publicados.
- Prototipado de tutores de matematicas basicas en local: el modelo cabe en cualquier portatil y puede desplegarse para generar explicaciones paso a paso de problemas aritmeticos de primaria en ingles, con el formato estructurado como contrato de salida.
- Extraccion automatizada de respuestas numericas: el formato con etiquetas de respuesta facilita el parseo programatico de resultados en pipelines de evaluacion o correccion automatica, evitando heuristicas de extraccion de numeros.
- Investigacion sobre formato estructurado en modelos diminutos: permite estudiar hasta que punto un modelo de 360M puede aprender a emitir etiquetas de razonamiento y respuesta con casi el 100% de cumplimiento, como caso de estudio de adherencia a formato.
- Generacion de datos sinteticos de razonamiento matematico: puede usarse para producir trazas de razonamiento etiquetadas que sirvan como datos de entrenamiento o aumentacion para modelos mayores o para destilacion.
- Banco de pruebas de despliegue en hardware modesto: util para validar pipelines de inferencia (transformers, llama.cpp, Ollama) en CPU, Apple Silicon o GPUs de gama baja antes de escalar a modelos mayores de la misma familia.
- Comparativa entre familias de modelos pequenos: el proyecto incluye resultados equivalentes para Gemma-3-270m-it, lo que permite usarlo como punto de comparacion controlado entre familias.

## Benchmarks y rendimiento

Resultados en GSM8K test (n=1.319, decodificacion greedy, 3 semillas {7, 42, 1234}):

| Metrica | Valor |
|---|---|
| strict (exact_match,strict-match) | 0,166 ± 0,002 |
| flex (exact_match,flexible-extract) | No disponible |
| Etiquetas correctas (proper tags) | 99,6% |
| eval_loss | No disponible |

Comparativa dentro de la familia Mathy (SmolLM2-360M-Instruct):

| Modelo | Tipo | k | strict | flex | Etiquetas correctas |
|---|---|---:|---:|---:|---:|
| mathy-smollm2-sft-k0 | Full-FT | 0 | 0,1653 ± 0,0000 | 0,1653 ± 0,0000 | 97,4 ± 0,0% |
| mathy-smollm2-sft-k1 | Full-FT | 1 | 0,1825 ± 0,0031 | 0,1825 ± 0,0031 | 99,2 ± 0,2% |
| mathy-smollm2-sft-k3 (este modelo) | Full-FT | 3 | 0,166 ± 0,002 | No disponible | 99,6% |
| mathy-smollm2-sft-lora-k0 | LoRA | 0 | 0,1835 ± 0,0000 | 0,1835 ± 0,0000 | 96,6 ± 0,0% |
| mathy-smollm2-sft-lora-k1 | LoRA | 1 | 0,1676 ± 0,0027 | 0,1676 ± 0,0027 | 99,0 ± 0,3% |
| mathy-smollm2-sft-lora-k3 | LoRA | 3 | 0,1706 ± 0,0023 | 0,1706 ± 0,0023 | 99,9 ± 0,1% |

Referencia del modelo base SmolLM2-360M-Instruct sin ajuste: k=0 strict 0,0000 / flex 0,0819 (0,0% etiquetas); k=5 strict 0,0882 ± 0,0134 / flex 0,0917 ± 0,0157 (92,6 ± 0,4% etiquetas).

Harness de evaluacion: tarea GSM8K personalizada de lm-eval con max_gen_toks=1024, batch_size=32 y float16 sobre MPS.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1,5 GB en float16/bf16 (361,8M parametros); menos de 1 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobradamente suficiente; tambien funciona en Apple Silicon via MPS, que fue el entorno de entrenamiento.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, y tambien en CPU.
- Opciones de despliegue: transformers (device_map="auto"), llama.cpp, Ollama y TGI son opciones razonables dado el formato y tamano; el autor documenta uso con transformers y chat template. No se documenta compatibilidad verificada con vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K strict | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mathy-sft-k3 (este modelo) | 361,8M | 2.048 | 0,166 ± 0,002 | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct (base) | 361,8M | No disponible en la ficha | 0,0000 (k=0) / 0,0882 (k=5) | Apache 2.0 | Hugging Face |
| mathy-smollm2-sft-k1 | 361,8M | 2.048 | 0,1825 ± 0,0031 | Apache 2.0 | Hugging Face |
| mathy-smollm2-sft-lora-k0 | 361,8M | 2.048 | 0,1835 ± 0,0000 | Apache 2.0 | Hugging Face |
| mathy-gemma-sft-k3 (Gemma-3-270m-it) | ~270M | No disponible | 0,0983 ± 0,0022 | No disponible en la ficha | Hugging Face |

Dentro de la misma familia, mathy-smollm2-sft-k1 y mathy-smollm2-sft-lora-k0 obtienen resultados strict ligeramente superiores a este modelo (0,1825 y 0,1835 frente a 0,166), mientras que este modelo destaca en adherencia al formato (99,6% de etiquetas correctas). Frente a la variante Gemma-3-270m-it del mismo proyecto, este modelo obtiene un strict notablemente superior (0,166 frente a 0,0983).

## Limitaciones y advertencias

- Precision absoluta baja: alrededor del 16,6% de acierto estricto en GSM8K; no es apto para uso en produccion donde se requiera fiabilidad matematica real.
- Entrenado exclusivamente en ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- Especializado en el formato y dominio de GSM8K; el rendimiento fuera de ese dominio (matematicas avanzadas, otros tipos de problema) no esta documentado y probablemente sea pobre.
- Riesgo de alucinacion alto en razonamientos y respuestas numericas, propio de un modelo de 360M.
- Sesgos conocidos: no documentados por el autor; hereda los sesgos del modelo base SmolLM2-360M-Instruct.
- La metrica flex no esta reportada para este modelo concreto (aparece como "—" en la tabla del autor).
- Contexto limitado a 2.048 tokens, insuficiente para problemas o conversaciones largas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no esta pensado para tareas criticas; se recomienda evaluacion propia antes de cualquier despliegue.
- El modelo se entreno con 4 epocas y batch efectivo de 2 sobre un dataset pequeno; riesgo de sobreajuste al formato de GSM8K.
- No se documentan verificaciones de seguridad, filtros de contenido ni evaluaciones de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-sft-k3
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset / logs / evals del proyecto Mathy: https://huggingface.co/datasets/YuvrajSingh9886/Mathy
- Estudio Optuna HPO: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/optuna/smollm2-sft-full-k3
- Trackio charts & DB: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/trackio/mathy-smollm2-sft
- Coleccion Mathy: https://huggingface.co/collections/YuvrajSingh9886/mathy-6b1ffb436ee1c7bb16e4cfb1
- Codigo y WORKLOG (GitHub): https://github.com/YuvrajSingh-mist/Paper-Replications-and-Experiments/tree/smollm-gsm8k/Post-Training/math/posttrain
- Variantes comparadas: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k0, https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k1, https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k0, https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k1, https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k3
- Variantes Gemma-3-270m-it del proyecto: https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-k0, https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-k1, https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-k3, https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-lora-k0, https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-lora-k1, https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-lora-k3
