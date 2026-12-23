# Xylolabs/Speed-2-Decider-Pro-MLX-6bit

## Resumen

Speed-2-Decider-Pro-MLX-6bit es una cuantizacion en 6 bits (group_size=64) del modelo Speed-2-Decider-Pro de sKT-Ai-Labs, publicada por Xylolabs para ejecucion en Apple Silicon mediante la libreria MLX. El modelo original es un Mixture-of-Experts (MoE) entrenado desde cero para "decisiones tipadas": dado un estado y un conjunto de opciones etiquetadas, selecciona la opcion optima y devuelve probabilidades calibradas sobre cada alternativa.

La relevancia de esta version concreta radica en su eficiencia: ocupa 0,642 GB en disco y mantiene una fidelidad muy alta respecto al modelo base, con una divergencia KL media de 0,017639 y un 89,24 % de acuerdo top-1 en la evaluacion del autor. La cuantizacion mapea sin perdidas la arquitectura `Speed2CausalLM` a `MixtralForCausalLM` (PCC = 1,000000), lo que permite usar el modelo con herramientas estandar del ecosistema MLX como `mlx-lm`.

El modelo esta pensado para casos de uso de enrutamiento, clasificacion y toma de decisiones automatizada, no como un asistente conversacional generalista. Su licencia Apache 2.0 facilita la integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), mapeada a `MixtralForCausalLM` |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit con group_size=64 (embeddings y atencion en 8-bit, routers MoE en FP16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Speed-2-Decider-Pro es un Mixture-of-Experts entrenado desde cero especificamente para decisiones tipadas. La arquitectura original se denomina `Speed2CausalLM` y en esta build se mapea de forma sin perdidas a `MixtralForCausalLM`, con una correlacion de coeficientes de Pearson (PCC) de 1,000000 respecto al modelo original. Los embeddings y las capas de atencion se mantienen en 8 bits, mientras que los routers MoE permanecen en FP16 para preservar la precision en el enrutamiento.

La cuantizacion aplicada es de 6 bits con group_size=64, lo que produce un artefacto de 0,642 GB. El autor publica comparativas de fidelidad frente a las variantes de 3, 4 y 8 bits: la version de 6 bits alcanza una divergencia KL media de 0,017639 y un 89,24 % de acuerdo top-1, muy cerca de la version de 8 bits (0,017214 y 89,43 %). En la evaluacion de decision sobre 64 prompts, la version de 6 bits acierta 58 de 64 (90,6 %), igual que la de 8 bits. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Toma de decisiones tipadas: dado un estado y una lista de opciones etiquetadas, selecciona la mejor opcion y devuelve probabilidades normalizadas sobre cada alternativa.
- Generacion de texto conversacional en formato de prompt estructurado (`### User:` / `### Assistant:`).
- Clasificacion y enrutamiento con probabilidades calibradas, util para sistemas que requieren confianza explicita en la decision.
- Ejecucion en Apple Silicon mediante MLX y `mlx-lm`.
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente y una lista de equipos (facturacion, envios, tecnico) y devuelve la opcion mas probable junto con la distribucion de probabilidades, lo que permite derivar automaticamente y priorizar casos ambiguos.
- Clasificacion de decisiones binarias en flujos de negocio: con opciones `true`/`false` (por ejemplo, "Should we refund?"), el modelo emite una decision y su probabilidad asociada, integrable en pipelines de aprobacion automatica.
- Moderacion de contenido con umbral de confianza: al disponer de probabilidades calibradas por opcion, se pueden definir umbrales para escalar a revision humana cuando la confianza sea baja.
- Sistemas de recomendacion discreta: seleccion de la siguiente accion en un flujo de usuario (por ejemplo, mostrar un formulario, enviar un recordatorio o cerrar el caso) a partir del estado actual.
- Clasificacion de intenciones en asistentes conversacionales: el modelo elige entre un conjunto cerrado de intenciones predefinidas, actuando como capa de enrutamiento previa a un modelo generativo mayor.
- Despliegue en portatiles Apple Silicon: al ocupar 0,642 GB en disco y ejecutarse con MLX, es adecuado para aplicaciones locales en Mac con memoria limitada, sin necesidad de GPU dedicada.
- Evaluacion de politicas y simulacion de decisiones: dado un estado y opciones de politica, el modelo puede usarse para comparar alternativas en entornos controlados con probabilidades interpretables.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (fidelidad de la cuantizacion respecto al modelo base):

| Build | Pesos (GB) | KL media | Top-1 medio | Decision sobre 64 prompts |
|---|---:|---:|---:|---:|
| MLX-3bit | 0,416 | 0,047158 | 81,77 % | 52/64 (81,2 %) |
| MLX-4bit | 0,491 | 0,027540 | 86,58 % | 57/64 (89,1 %) |
| MLX-6bit | 0,642 | 0,017639 | 89,24 % | 58/64 (90,6 %) |
| MLX-8bit | 0,793 | 0,017214 | 89,43 % | 58/64 (90,6 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,65 GB para los pesos en 6 bits, mas el overhead de activaciones y del runtime MLX.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no esta pensado para GPU NVIDIA en este formato (existen builds GGUF y NVFP4 del mismo modelo para otros entornos).
- Cabe holgadamente en cualquier Mac con Apple Silicon, incluso en configuraciones con 8 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/Speed-2-Decider-Pro-MLX-6bit`), y variantes GGUF para llama.cpp/Ollama y NVFP4 para entornos NVIDIA.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Speed-2-Decider-Pro-MLX-6bit | no disponible | no disponible | Apache 2.0 | MLX safetensors | Cuantizacion 6-bit, 0,642 GB, decision 90,6 % |
| Speed-2-Decider-Pro-MLX-8bit | no disponible | no disponible | Apache 2.0 | MLX safetensors | 0,793 GB, decision 90,6 % |
| Speed-2-Decider-Pro-MLX-4bit | no disponible | no disponible | Apache 2.0 | MLX safetensors | 0,491 GB, decision 89,1 % |
| Speed-2-Decider-Pro-GGUF | no disponible | no disponible | Apache 2.0 | GGUF | Variante para llama.cpp/Ollama |
| Speed-2-Decider-Pro-NVFP4 | no disponible | no disponible | Apache 2.0 | NVFP4 | Variante para GPU NVIDIA |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en decisiones tipadas; no es un asistente conversacional generalista y su rendimiento en tareas abiertas de generacion de texto no esta documentado.
- Los datos de parametros totales, parametros activos, longitud de contexto e idiomas soportados no estan disponibles, lo que dificulta dimensionar su uso en produccion.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Las probabilidades calibradas dependen del formato exacto del prompt (`### User:` / `### Assistant:` y bloque `Options:`); desviarse de ese formato puede degradar la calidad de la decision.
- La cuantizacion de 6 bits introduce una divergencia KL media de 0,017639 respecto al modelo base; para aplicaciones sensibles a la calibracion exacta, la version de 8 bits ofrece una fidelidad ligeramente superior.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base sKT-Ai-Labs/Speed-2-Decider-Pro.
- El modelo esta empaquetado para MLX (Apple Silicon); en otros entornos debe usarse una de las variantes GGUF o NVFP4.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-6bit
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Variante GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-NVFP4
- Variante MLX-3bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-3bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-4bit
- Variante MLX-8bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/speed-2-decider-pro-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
