# Xylolabs/Speed-2-Decider-Pro-MLX-8bit

## Resumen

Speed-2-Decider-Pro-MLX-8bit es una cuantizacion de 8 bits (con `group_size=64`) para Apple Silicon mediante MLX del modelo Speed-2-Decider-Pro, desarrollado por Xylolabs (a partir del modelo base de sKT-Ai-Labs). El modelo original es un Mixture-of-Experts (MoE) ligero entrenado desde cero para un proposito muy concreto: tomar decisiones tipadas. Dado un estado (por ejemplo, un mensaje de cliente) y un conjunto de opciones etiquetadas, el modelo selecciona la opcion optima y devuelve probabilidades calibradas sobre todas las alternativas.

La relevancia de esta variante concreta es practica: ofrece una build de 0,793 GB de pesos que cabe en equipos Apple Silicon con memoria unificada moderada, manteniendo una fidelidad muy alta respecto al modelo original. Segun la model card, el mapeo de `Speed2CausalLM` a `MixtralForCausalLM` es sin perdida (`PCC = 1.000000`), con embeddings atados y atencion en 8 bits mientras los routers MoE permanecen en FP16. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo Mixtral (`MixtralForCausalLM`), mapeada desde `Speed2CausalLM` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits MLX (`group_size=64`); existen builds de 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base Speed-2-Decider-Pro es un Mixture-of-Experts entrenado desde cero para "typed decisions": recibe un estado y una lista de opciones con etiquetas y devuelve la opcion elegida junto a probabilidades normalizadas. Esta build concreta es una cuantizacion MLX de 8 bits que preserva los embeddings atados y la atencion en 8 bits, mientras que los routers MoE se mantienen en FP16, lo que reduce la degradacion en la seleccion de expertos. El mapeo de la arquitectura original `Speed2CausalLM` a la clase estandar `MixtralForCausalLM` se realizo de forma sin perdida, con un coeficiente de correlacion de Pearson de 1.000000.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica la dimension del modelo ni el numero de expertos.

## Capacidades

- Toma de decisiones tipadas: selecciona una opcion entre un conjunto etiquetado dado un estado y unas instrucciones.
- Probabilidades calibradas: devuelve una distribucion normalizada sobre todas las opciones candidatas, util para umbrales y enrutamiento.
- Generacion de texto conversacional con formato de prompt `### User:` / `### Assistant:`.
- Compatible con la libreria `mlx-lm` para ejecucion en Apple Silicon.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Tool calling, agentes, vision, audio o modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar un mensaje de cliente entre equipos (facturacion, envios, tecnico) usando las probabilidades calibradas para derivar a humanos cuando la confianza es baja.
- Automatizacion de reembolsos: decidir `true`/`false` sobre solicitudes de devolucion con una probabilidad asociada, integrable en un flujo con umbral de confianza.
- Clasificacion de intenciones en chatbots: elegir la siguiente accion en un dialogo multi-turno entre opciones predefinidas.
- Triage de alertas en operaciones: seleccionar la accion recomendada ante un estado del sistema, con distribucion de probabilidades para priorizar.
- Sistemas de recomendacion discreta: elegir entre un conjunto cerrado de opciones (planes, categorias, acciones) con probabilidades interpretables.
- Validacion de decisiones en pipelines: usar el modelo como "decider" ligero en un pipeline mayor, donde un LLM grande genera opciones y Speed-2 elige entre ellas.
- Despliegue local en Mac: ejecucion en Apple Silicon con `mlx_lm.generate` para prototipos y entornos con memoria limitada.

## Benchmarks y rendimiento

La model card incluye metricas de fidelidad de la cuantizacion frente al modelo original, no benchmarks estandar de tareas (MMLU, HumanEval, etc.):

| Build | Pesos (GB) | KL medio | Top-1 medio | Decision 64 prompts |
|---|---:|---:|---:|---:|
| MLX-3bit | 0.416 | 0.047158 | 81.77% | 52/64 (81.2%) |
| MLX-4bit | 0.491 | 0.027540 | 86.58% | 57/64 (89.1%) |
| MLX-6bit | 0.642 | 0.017639 | 89.24% | 58/64 (90.6%) |
| MLX-8bit | 0.793 | 0.017214 | 89.43% | 58/64 (90.6%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos de esta build ocupan 0,793 GB; con overhead de ejecucion MLX, cabe holgadamente en equipos Apple Silicon con 8 GB o mas de memoria unificada.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4); no esta pensada para CUDA.
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon; no aplica a GPUs NVIDIA/AMD en este formato.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/Speed-2-Decider-Pro-MLX-8bit`); existen builds GGUF y NVFP4 para otros entornos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Speed-2-Decider-Pro-MLX-8bit | no disponible | no disponible | MLX 8-bit | Apache 2.0 | Hugging Face (13 descargas) |
| Speed-2-Decider-Pro-MLX-6bit | no disponible | no disponible | MLX 6-bit | Apache 2.0 | Hugging Face |
| Speed-2-Decider-Pro-GGUF | no disponible | no disponible | GGUF | Apache 2.0 | Hugging Face |
| Speed-2-Decider-Pro-NVFP4 | no disponible | no disponible | NVFP4 | Apache 2.0 | Hugging Face |
| sKT-Ai-Labs/Speed-2-Decider-Pro (base) | no disponible | no disponible | safetensors (bfloat16) | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en decisiones tipadas: no es un modelo de proposito general y su uso fuera de ese patron (estado + opciones) puede degradar la calidad.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo pequeno y especializado, conviene validar las salidas en produccion.
- Idiomas soportados no especificados: no hay garantia de comportamiento multilingue.
- Longitud de contexto no documentada: no se conoce la ventana maxima.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; revisar los terminos del modelo base si se redistribuye.
- Builds por debajo de 4,5 bpw (3 y 4 bits) estan pensadas para entornos con memoria muy limitada y muestran mayor divergencia (KL medio de 0,047 y 0,028 frente a 0,017 en 8 bits).
- Solo ejecutable en Apple Silicon mediante MLX; para otros entornos usar las builds GGUF o NVFP4.
- Popularidad muy baja (13 descargas, 0 likes): sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-8bit
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Build GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-GGUF
- Build NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-NVFP4
- Build MLX-3bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-3bit
- Build MLX-4bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-4bit
- Build MLX-6bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-6bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/speed-2-decider-pro-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
