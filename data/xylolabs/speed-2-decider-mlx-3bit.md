# Xylolabs/Speed-2-Decider-MLX-3bit

## Resumen

Speed-2-Decider-MLX-3bit es una distribucion cuantizada a 3 bits en formato MLX del modelo Speed-2-Decider, desarrollado por sKT-Ai-Labs y empaquetado por Xylolabs para ejecucion en Apple Silicon. No es un modelo de chat generico: Speed-2 esta entrenado desde cero para realizar decisiones tipadas, es decir, dado un estado y un conjunto de opciones etiquetadas, selecciona la mejor alternativa y devuelve probabilidades calibradas sobre cada opcion.

El modelo base emplea una arquitectura Mixture-of-Experts (MoE) de tipo Mixtral y ha sido remapeado de la clase `Speed2CausalLM` a `MixtralForCausalLM` con una correlacion de 1.000000 (mapeo sin perdida), lo que permite usarlo con herramientas estandar como `mlx-lm`. La cuantizacion de 3 bits con `group_size=64` reduce el repositorio a 0,4 GB, manteniendo los routers MoE en FP16 y las embeddings ligadas y la atencion en 8 bits.

Su relevancia practica radica en el bajo consumo de memoria: con 0,416 GB de pesos, puede ejecutarse en equipos Apple Silicon con recursos limitados para tareas de enrutamiento, clasificacion con incertidumbre y toma de decisiones dentro de agentes. Es la variante de menor precision de una familia que incluye builds de 4, 6 y 8 bits, ademas de GGUF y NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), mapeada a `MixtralForCausalLM` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits con `group_size=64`; routers MoE en FP16; embeddings ligadas y atencion en 8 bits |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 0,4 GB |

## Arquitectura y entrenamiento

Speed-2-Decider es un modelo MoE ligero entrenado desde cero por sKT-Ai-Labs para decisiones tipadas. La build de Xylolabs conserva la topologia MoE del original: los routers permanecen en FP16 de forma explicita, mientras que las capas de atencion y las embeddings ligadas se mantienen en 8 bits y el resto de los pesos se cuantiza a 3 bits con grupos de 64. El mapeo a `MixtralForCausalLM` mantiene una correlacion de Pearson de 1,000000 respecto al modelo original, de modo que la arquitectura expuesta al runtime es compatible con el ecosistema Mixtral.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de tecnicas de alineacion como RLHF o DPO. La model card describe el objetivo del entrenamiento (seleccion de opciones con probabilidades calibradas) pero no detalla el proceso. El autor incluye una funcion de referencia para obtener probabilidades normalizadas por opcion mediante suma de log-probabilidades por token, que reproduce la configuracion usada en la evaluacion.

## Capacidades

- Decision tipada: dado un estado y una lista de opciones etiquetadas (`Options:`), devuelve la opcion seleccionada.
- Probabilidades calibradas: permite calcular la distribucion de probabilidad sobre todas las opciones candidatas y comparar alternativas.
- Generacion de texto condicionada: soporta inferencia autoregresiva con el formato de prompt `### User:` / `### Assistant:`.
- Uso como cabecera de enrutamiento: adecuado para clasificar intenciones, categorias o acciones en pipelines.
- No soporta tool calling ni function calling de forma nativa segun la informacion disponible.
- No se documentan capacidades de razonamiento multi-paso, vision ni audio.
- Capacidades multilingues no documentadas.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar un mensaje de cliente en categorias como billing, shipping o technical y obtener la probabilidad asociada para escalar automaticamente o derivar a revision humana cuando la confianza sea baja.
- Toma de decisiones con incertidumbre en agentes: antes de ejecutar una accion, consultar al modelo entre un conjunto de herramientas o acciones posibles y usar la distribucion de probabilidades como criterio de seleccion o de abstencion.
- Clasificacion de texto con etiquetas cerradas: evaluar si un documento cumple una condicion (por ejemplo, `true`/`false`) dentro de un pipeline de moderacion o filtrado, aprovechando el formato de opciones tipadas.
- Despliegue en Apple Silicon: ejecutar el modelo con `mlx-lm` en portatiles y equipos de escritorio con memoria unificada limitada gracias a sus 0,416 GB de pesos.
- Componente de un sistema de bandas/ensembles: servirse como modelo de rapida ejecucion en un pipeline que combine varias decisiones antes de invocar un LLM mayor.
- Prototipado de politicas de decision: probar reglas y etiquetas candidatas iterando sobre el conjunto de opciones sin reentrenar el modelo.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion frente al modelo base, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K, etc.).

| Cuantizacion | Pesos (GB) | KL medio | Top-1 medio | Decision (64 prompts) |
|---|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 0,416 | 0,045838 | 81,67% | 53/64 (82,8%) |
| Xylolabs MLX 4-bit | 0,491 | 0,024807 | 87,34% | 58/64 (90,6%) |
| Xylolabs MLX 6-bit | 0,642 | 0,015532 | 90,19% | 59/64 (92,2%) |
| Xylolabs MLX 8-bit | 0,793 | 0,014588 | 90,58% | 60/64 (93,8%) |

No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 0,42 GB de pesos en 3 bits; con overhead de runtime, la huella total sera superior pero no se especifica.
- Hardware objetivo: Apple Silicon (chips M) mediante MLX; el runtime `mlx-lm` esta pensado para GPU integradas de Apple.
- En GPUs NVIDIA no es directamente ejecutable en formato MLX; para ese caso el autor ofrece builds GGUF y NVFP4.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`) y el Model Zoo de Xylolabs; vLLM, llama.cpp, Ollama y TGI no estan soportados para el formato MLX segun la informacion disponible.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Variante | Pesos (GB) | KL medio | Top-1 | Decision (64 prompts) |
|---|---:|---:|---:|---:|
| MLX 3-bit (esta) | 0,416 | 0,045838 | 81,67% | 53/64 (82,8%) |
| MLX 4-bit | 0,491 | 0,024807 | 87,34% | 58/64 (90,6%) |
| MLX 6-bit | 0,642 | 0,015532 | 90,19% | 59/64 (92,2%) |
| MLX 8-bit | 0,793 | 0,014588 | 90,58% | 60/64 (93,8%) |

Alternativas de otros formatos: GGUF y NVFP4 del mismo modelo base. No se dispone de comparativas con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada notablemente la fidelidad: KL medio de 0,045838 frente a 0,014588 en 8-bit, y 82,8% de acierto en decision frente a 93,8%.
- La model card advierte que esta build esta por debajo de 4,5 bits por peso y esta pensada para entornos con memoria limitada; si la precision es critica, se recomienda la variante de 4 bits o superior.
- El modelo no es un asistente conversacional general: su entrenamiento esta orientado a decisiones tipadas sobre opciones cerradas, por lo que puede comportarse mal en tareas abiertas.
- No hay datos sobre sesgos, composicion del dataset de entrenamiento ni idiomas soportados; el comportamiento multilingue no esta garantizado.
- Formato MLX restringe el despliegue a Apple Silicon; no es ejecutable en GPUs NVIDIA sin conversion a otro formato.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los pesos derivados deben cumplir igualmente la atribucion correspondiente.
- La seleccion de la opcion mas probable puede fallar cuando las probabilidades estan poco separadas; se recomienda umbral de confianza en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-3bit
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-GGUF
- NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-NVFP4
- Variante 4-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-8bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/speed-2-decider-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
