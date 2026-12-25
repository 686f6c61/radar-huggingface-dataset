# Xylolabs/Speed-2-Decider-Pro-MLX-4bit

## Resumen

Speed-2-Decider-Pro-MLX-4bit es una cuantizacion en 4 bits (grupo de 64) para Apple Silicon MLX de Speed-2-Decider-Pro, un modelo de tipo Mixture-of-Experts (MoE) entrenado desde cero por Xylolabs (originalmente sKT-Ai-Labs) para tomar decisiones tipadas: dado un estado en texto y una lista de opciones con etiquetas, selecciona la opcion optima y devuelve probabilidades calibradas sobre todas las alternativas. El build remapea sin perdida el modelo original (`Speed2CausalLM`) a la arquitectura estandar `MixtralForCausalLM` (PCC = 1.000000), lo que permite ejecutarlo con `mlx-lm` sin codigo remoto personalizado.

El modelo es relevante porque ocupa un nicho concreto: no es un asistente general, sino un "selector" de bajo coste (el repo cuantizado pesa 0.5 GB) que devuelve distribuciones de probabilidad interpretables sobre opciones predefinidas. Ademas del build MLX-4bit, el autor publica variantes GGUF, NVFP4 y builds MLX de 3, 6 y 8 bits.

El contexto de esta ficha se limita a la informacion publicada en la model card del repositorio y en la Hugging Face API; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Mixture-of-Experts (MoE), remapeado a `MixtralForCausalLM` |
| Parametros totales | no disponible (el recuento de parametros de la HF API no esta verificado; no se infiere tamano) |
| Parametros activos | no disponible (es un modelo MoE, pero no se publica el numero) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit con `group_size=64`; embeddings tied y atencion en 8-bit; routers MoE en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `mlx`) |

## Arquitectura y entrenamiento

Speed-2-Decider-Pro es un modelo Mixture-of-Experts entrenado desde cero por Xylolabs/sKT-Ai-Labs para decisiones tipadas. La entrada sigue un formato de prompt con secciones `### User:` y `### Assistant:` donde se describe el estado y una lista `Options:` con pares `etiqueta: descripcion`; la salida es una de las etiquetas, y el modelo permite calcular con `log_softmax` la probabilidad normalizada de cada opcion (la model card incluye una funcion `decide` de referencia que hace exactamente esto). El build MLX-4bit mapea de forma sin perdida el modelo original `Speed2CausalLM` a `MixtralForCausalLM`.

No se publican detalles sobre numero de tokens de entrenamiento, composicion del dataset ni si se empleo RLHF/DPO. La cuantizacion MLX-4bit mantiene embeddings tied y capas de atencion en 8 bits y los routers MoE en FP16, con un coste de 0.491 GB de pesos. El autor reporta fidelidad respecto al modelo en pleno respecto a KL medio y acuerdo top-1 (ver tabla de accuracy en la model card, replicada en la seccion de benchmarks).

## Capacidades

- Clasificacion y seleccion de opciones (decisiones tipadas) con probabilidades calibradas sobre todas las alternativas.
- Tareas de enrutamiento: asignar mensajes, tickets o solicitudes a un equipo o categoria predefinida.
- Generacion de texto conversacional acotada al formato de prompt con `### User:` y `### Assistant:`.
- Razonamiento basado en estado: dado un "estado" textual y opciones, elige la optima.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (el modelo esta pensado para decisiones de un paso).
- Capacidades multilingues: no disponible.
- Capacidades especiales: ninguna adicional declarada (sin vision, audio ni modo thinking).

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de un ticket y una lista de categorias (`billing`, `shipping`, `technical`), el modelo devuelve la categoria con una distribucion de probabilidad; la model card incluye un ejemplo real de este uso.
- Aprobacion o rechazo de reembolsos: con un estado de la transaccion y opciones `true`/`false`, devuelve una decision con probabilidad, util para pipelines de decision automatica con umbral.
- Clasificacion de intenciones en chatbots: en lugar de generar texto libre, el modelo selecciona la intencion entre opciones predefinidas, lo que simplifica el control de flujo aguas abajo.
- Filtros de moderacion y triaje: dado un mensaje y etiquetas de riesgo, obtener la etiqueta mas probable y su confianza para decidir si pasa a revision humana.
- Selector de herramienta en agentes: dado un estado y una lista de herramientas etiquetadas, elegir cual invocar a continuacion (siempre que el prompt se ajuste a la lista de opciones).
- Ejecucion local en Mac: gracias al build MLX-4bit de 0.491 GB, se puede desplegar en Apple Silicon sin GPU dedicada para tareas de decision en tiempo real.
- Evaluacion de modelos: la funcion `decide` permite comparar modelos y cuantizaciones mediante log-verosimilitud por opcion, como se hace en los benchmarks publicados por el autor.

## Benchmarks y rendimiento

Los unicos datos publicados son la fidelidad frente al modelo original en plena precision, por build:

| Build | Pesos (GB) | KL medio | Top-1 medio | Decision en 64 prompts |
|---|---:|---:|---:|---:|
| MLX-3bit | 0.416 | 0.047158 | 81.77% | 52/64 (81.2%) |
| MLX-4bit (este) | 0.491 | 0.027540 | 86.58% | 57/64 (89.1%) |
| MLX-6bit | 0.642 | 0.017639 | 89.24% | 58/64 (90.6%) |
| MLX-8bit | 0.793 | 0.017214 | 89.43% | 58/64 (90.6%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: el build 4-bit pesa 0.491 GB, por lo que la huella de memoria de pesos es inferior a 1 GB; la memoria adicional dependera del contexto, no disponible.
- GPU recomendadas: el build esta pensado para Apple Silicon (libreria `mlx`); no se indican GPU CUDA concretas para esta variante.
- Dispensacion en consumer GPU: si, en Apple Silicon de gama consumer; el repo tambien publica NVFP4 y GGUF para otros entornos.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/Speed-2-Decider-Pro-MLX-4bit ...`); para CUDA/otros se recomiendan las variantes NVFP4 o GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Pesos (GB) | KL medio | Top-1 | Decision 64 prompts |
|---|---|---:|---:|---:|---:|
| MLX-3bit | MLX | 0.416 | 0.047158 | 81.77% | 52/64 (81.2%) |
| MLX-4bit | MLX | 0.491 | 0.027540 | 86.58% | 57/64 (89.1%) |
| MLX-6bit | MLX | 0.642 | 0.017639 | 89.24% | 58/64 (90.6%) |
| MLX-8bit | MLX | 0.793 | 0.017214 | 89.43% | 58/64 (90.6%) |

La comparativa con modelos de otras familias (por ejemplo, clasificadores o LLM generalistas para toma de decisiones) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado para decisiones tipadas con un formato de prompt concreto (`### User:` / `### Assistant:` y `Options:`); usarlo como generador de texto libre puede dar resultados pobres.
- El build MLX-4bit solo es ejecutable con MLX (Apple Silicon); para otros entornos hay que usar GGUF o NVFP4.
- El build 3-bit se marca como "below 4.5 bpw, intended for memory-limited setups"; el 4-bit presenta una perdida medible frente al 8-bit (KL medio 0.0275 vs 0.0172; top-1 86.58% vs 89.43%), relevante si se exige maxima fidelidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; al elegir solo entre opciones predefinidas, el riesgo se concentra en etiquetas mal calibradas, no en texto inventado.
- Idiomas: no disponibles; no se garantiza soporte multilingue.
- Licencia Apache-2.0: permite uso comercial con atribucion; copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.
- No se publican parametros totales ni activos, contexto o datos de entrenamiento, lo que dificulta evaluar su idoneidad para tareas fuera de la seleccion de opciones.
- El repositorio tiene 72 descargas y 0 likes: ecosistema y validacion externa muy limitadas.

## Enlaces

- Hugging Face (este build): https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-4bit
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Variante GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-NVFP4
- Variante MLX-3bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-3bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-6bit
- Variante MLX-8bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-8bit
- Model Zoo (guia de ejecucion): https://modelzoo.xylolabs.com/m/speed-2-decider-pro-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
