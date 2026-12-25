# Xylolabs/Speed-2-Decider-MLX-8bit

## Resumen

Speed-2-Decider-MLX-8bit es la cuantización a 8 bits en formato MLX del modelo Speed-2-Decider de sKT-Ai-Labs, preparada por Xylolabs para ejecución en Apple Silicon. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) de tipo Mixtral, entrenado específicamente para tomar decisiones tipadas: dado un estado y un conjunto de opciones etiquetadas, devuelve la opción óptima junto con probabilidades calibradas, en lugar de generar texto libre.

El modelo base fue entrenado desde cero en sKT-Ai-Labs y Xylolabs lo ha mapeado sin pérdida desde la clase original `Speed2CausalLM` a la implementación estándar `MixtralForCausalLM` de MLX (`PCC = 1.000000`), lo que permite usarlo directamente con `mlx-lm` sin código personalizado. La cuantización de 8 bits con `group_size=64` produce pesos de 0,793 GB, los embeddings atados y la atención se mantienen a 8 bits y los routers MoE permanecen en FP16 para preservar la precisión del enrutamiento.

Es relevante porque cubre un nicho poco frecuente (enrutamiento y toma de decisiones discretas con probabilidades calibradas) y ofrece una variante cuantizada ejecutable en portátiles Apple con pérdida mínima: KL medio de 0,0146 frente a FP16/base, con un 93,8% de acierto en un test de decisión de 64 prompts, frente al 90,6% de la variante de 4 bits.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixtralForCausalLM (Mixture-of-Experts, transformer de tipo Mixtral) |
| Parametros totales | no disponible (recuento no verificado; pesos cuantizados de 0,793 GB) |
| Parametros activos | no disponible (arquitectura MoE confirmada por tags y nombre de clase) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits con group_size=64 (MLX); routers MoE en FP16; embeddings atados y atención a 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Speed-2-Decider es un Mixture-of-Experts entrenado desde cero por sKT-Ai-Labs para decisiones tipadas, con el formato de prompt `### User:\n<instrucciones>\n\n<estado>\n\nOptions:\n<opt>: <descripción>\n### Assistant:\n`. La clase original `Speed2CausalLM` se ha remapeado de forma sin pérdida a `MixtralForCausalLM`, lo que según la model card mantiene una correlación de Pearson de 1,000000 con el original. La cuantización aplicada por Xylolabs usa 8 bits con tamaño de grupo de 64 y deja los routers MoE en FP16, un detalle técnico relevante porque los routers son la parte más sensible a la cuantización en modelos MoE.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineamiento como RLHF o DPO. Tampoco se indica la ventana de contexto soportada. La variante cuantizada no se ha reentrenado: es una conversión de precisión del modelo base de sKT-Ai-Labs.

## Capacidades

- Toma de decisiones tipadas con probabilidades calibradas: dado un estado y una lista de opciones, devuelve la opción y la distribución normalizada sobre las candidatas (función `decide` incluida en la model card).
- Generación de texto conversacional en formato instrucción (pipeline `text-generation`, tag `conversational`).
- Clasificación y enrutamiento: asignación de un mensaje o caso a una categoría de un conjunto cerrado (por ejemplo, equipos de soporte).
- Uso amigable con agentes: la model card incluye instrucciones para que un agente de programación lo ejecute con `mlx-lm`.
- Inferencia en Apple Silicon nativa mediante MLX.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Tool calling, function calling y razonamiento multi-paso: no disponible (no se documentan).

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente y una lista de equipos (facturación, envíos, técnico) y devuelve la opción más probable junto con la distribución de probabilidades, permitiendo umbrales de confianza para derivar casos ambiguos a revisión humana.
- Aprobaciones automáticas de devoluciones o reembolsos: con el prompt `Should we refund?` y las opciones `true`/`false`, el modelo devuelve la decisión y su probabilidad calibrada, útil en pipelines de gestión de pedidos.
- Clasificación de intenciones con confianza: sustituye a un clasificador discriminativo cuando se necesita la probabilidad normalizada de cada etiqueta para decidir cuándo escalar al humano.
- Decisiones de control en agentes: la model card propone como prompt de ejemplo "Decide the next action.", lo que encaja en bucles de agentes donde el conjunto de acciones es discreto y finito.
- Moderação y triaje de contenido: ante un estado y opciones como `allow`, `review`, `block`, el modelo devuelve la categoría con probabilidades que pueden alimentar una política de umbrales.
- Asistentes locales en macOS: gracias a los 0,793 GB de pesos en formato MLX, puede ejecutarse en un portátil Apple con `mlx-lm` sin dependencias de GPU NVIDIA ni de servidor.
- Evaluación de consistencia en pipelines de decisión: la variante de 8 bits mantiene el 93,8% de acierto del test de 64 prompts, adecuada para entornos donde la memoria esté limitada pero la precisión de las rutas sea crítica.

## Benchmarks y rendimiento

Datos comparativos entre cuantizaciones del mismo modelo (de la model card del autor):

| Build | Pesos (GB) | KL medio | Top-1 medio | Decisión (64 prompts) |
|---|---:|---:|---:|---:|
| MLX-3bit* | 0,416 | 0,045838 | 81,67% | 53/64 (82,8%) |
| MLX-4bit* | 0,491 | 0,024807 | 87,34% | 58/64 (90,6%) |
| MLX-6bit | 0,642 | 0,015532 | 90,19% | 59/64 (92,2%) |
| MLX-8bit | 0,793 | 0,014588 | 90,58% | 60/64 (93,8%) |

*Las variantes por debajo de 4,5 bpw están destinadas a entornos con memoria limitada.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u similares) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,8-1,0 GB en pesos para la variante de 8 bits; en Apple Silicon, la memoria se comparte entre CPU y GPU, por lo que cabe en equipos con 8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. La variante base en PyTorch (`bfloat16`, `device_map="cuda"`) puede ejecutarse en GPU NVIDIA con CUDA; requisitos exactos de VRAM no disponibles.
- Cabida en GPU de consumo: sí, por su tamaño (0,793 GB de pesos) cabe en cualquier GPU de consumo con al menos 1-2 GB de memoria libre, además de en Apple Silicon.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/Speed-2-Decider-MLX-8bit`); el modelo base admite `transformers` con `trust_remote_code=True`. Existen además variantes GGUF y NVFP4 publicadas por el mismo autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Formato | Pesos (GB) | Decisión (64 prompts) | Licencia |
|---|---|---:|---:|---|
| Xylolabs/Speed-2-Decider-MLX-8bit | MLX 8 bits | 0,793 | 60/64 (93,8%) | Apache 2.0 |
| Xylolabs/Speed-2-Decider-MLX-6bit | MLX 6 bits | 0,642 | 59/64 (92,2%) | Apache 2.0 |
| Xylolabs/Speed-2-Decider-MLX-4bit | MLX 4 bits | 0,491 | 58/64 (90,6%) | Apache 2.0 |
| sKT-Ai-Labs/Speed-2-Decider | PyTorch (bfloat16) | no disponible | referencia | Apache 2.0 (según base) |

Otras alternativas de la misma categoría (clasificadores de decisión o modelos MoE ligeros) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado para decisiones tipadas con un formato de prompt muy concreto (`### User:`, `Options:`, `### Assistant:`); fuera de ese formato, su comportamiento no está documentado.
- No se especifican idiomas soportados, por lo que el rendimiento fuera del inglés no está garantizado.
- La ventana de contexto no está publicada; estados y listas de opciones largos pueden quedar truncados.
- La cuantización introduce divergencia respecto al modelo base (KL medio de 0,0146, 90,58% de acuerdo top-1), de modo que el resultado puede diferir del modelo en FP16 en casos límite.
- Riesgo de alucinación: no hay datos sobre ello en la model card; el modelo elige entre opciones cerradas, pero no se documenta su comportamiento ante entradas fuera de distribución.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, sin condiciones relevantes conocidas, pero deben conservarse los avisos de licencia.
- El recuento de parámetros no está verificado; no debe inferirse el tamaño del modelo ni los requisitos de VRAM a partir de él.
- Para producción con requisitos de latencia o de multi-idioma conviene validar el rendimiento real en el dominio concreto antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-8bit
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider (commit `e2801430d4b3`)
- Variante GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-NVFP4
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/speed-2-decider-mlx-8bit/
- Biblioteca MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs (referencia en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
