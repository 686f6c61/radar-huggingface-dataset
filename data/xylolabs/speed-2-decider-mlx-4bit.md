# Xylolabs/Speed-2-Decider-MLX-4bit

## Resumen

Speed-2-Decider es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) entrenado desde cero por sKT-Ai-Labs para una tarea muy concreta: la toma de decisiones tipadas. Dado un estado actual y un conjunto de opciones etiquetadas, el modelo selecciona la opcion optima y devuelve probabilidades calibradas sobre cada alternativa. La variante aqui descrita, Xylolabs/Speed-2-Decider-MLX-4bit, es una cuantizacion de 4 bits (group_size=64) preparada por Xylolabs para Apple Silicon usando el framework MLX.

La relevancia de esta version radica en su eficiencia: con 0,491 GB de pesos en 4 bits, permite ejecutar un modelo MoE de forma local en equipos con Apple Silicon y memoria limitada, manteniendo una tasa de acierto del 90,6% en un conjunto de 64 prompts de decision (frente al 93,8% de la version de 8 bits). La cuantizacion preserva los embeddings y la atencion en 8 bits y mantiene los routers MoE en FP16 para limitar la perdida de precision.

El modelo esta pensado para integrarse en pipelines de agentes y sistemas de enrutamiento donde se necesita una decision discreta con confianza medible, no generacion de texto libre. Su licencia Apache 2.0 facilita el uso comercial y la modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), mapeada a MixtralForCausalLM en MLX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el autor indica MoE pero no publica cifras) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (group_size=64); embeddings y atencion en 8 bits, routers MoE en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

Speed-2-Decider emplea una arquitectura Mixture-of-Experts entrenada desde cero por sKT-Ai-Labs. La implementacion original expone una clase `Speed2CausalLM`, que Xylolabs remapea de forma sin perdida a la clase estandar `MixtralForCausalLM` de MLX-LM con una correlacion de Pearson de 1,000000. En esta cuantizacion concreta, los pesos se almacenan en 4 bits con group_size=64, los embeddings atados y las capas de atencion permanecen en 8 bits y los routers MoE se mantienen en FP16 para preservar la precision en la seleccion de expertos.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron tecnicas de alineacion como RLHF o DPO. El objetivo declarado del modelo es la produccion de decisiones tipadas con probabilidades calibradas, lo que sugiere un entrenamiento orientado a tareas de clasificacion y enrutamiento mas que a generacion abierta.

## Capacidades

- Toma de decisiones tipadas: dado un estado y un conjunto de opciones, selecciona la mejor opcion.
- Devuelve probabilidades calibradas sobre cada opcion candidata, permitiendo umbrales de confianza.
- Generacion de texto condicionada a un formato de prompt especifico (`### User:` / `### Assistant:`).
- Pensado para integrarse en pipelines de agentes y sistemas de enrutamiento.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni multilingueismo.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar mensajes de cliente en categorias como facturacion, envio o tecnico usando las probabilidades calibradas para derivar a humanos cuando la confianza sea baja.
- Automatizacion de decisiones de negocio discretas: aprobar o rechazar reembolsos, escalados o envios aplicando un umbral sobre la probabilidad devuelta por el modelo.
- Agentes con seleccion de herramienta: usar el modelo como decider entre acciones candidatas en un bucle de agente, aprovechando la salida etiquetada para elegir la siguiente accion.
- Moderacion o clasificacion de contenido: definir opciones como permitir, revisar o bloquear y usar la distribucion de probabilidades como senal de priorizacion.
- Sugerencias de siguiente paso en interfaces de producto: mostrar al usuario la opcion mas probable junto a alternativas ordenadas por probabilidad.
- Investigacion sobre calibracion de decisiones: el modelo expone una funcion de utilidad documentada para calcular probabilidades normalizadas, util en experimentos de evaluacion de calibracion.
- Inferencia local en equipos Apple Silicon: al ocupar menos de 0,5 GB en 4 bits, permite pruebas y prototipado en portatiles sin GPU dedicada.

## Benchmarks y rendimiento

Los resultados publicados por Xylolabs corresponden a la propia cuantizacion frente a la version original, no a benchmarks estandar como MMLU, HumanEval o GSM8K:

| Cuantizacion | Pesos (GB) | Mean KL | Mean top-1 | Decision en 64 prompts |
|---|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 0,416 | 0,045838 | 81,67% | 53/64 (82,8%) |
| Xylolabs MLX 4-bit | 0,491 | 0,024807 | 87,34% | 58/64 (90,6%) |
| Xylolabs MLX 6-bit | 0,642 | 0,015532 | 90,19% | 59/64 (92,2%) |
| Xylolabs MLX 8-bit | 0,793 | 0,014588 | 90,58% | 60/64 (93,8%) |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 0,5 GB para los pesos en 4 bits, mas overhead de ejecucion y contexto.
- Compatible con Apple Silicon (MLX); no se distribuye build para CUDA en este repositorio (existen variantes GGUF y NVFP4 en otros repos de Xylolabs).
- Cabe en cualquier Mac con chip de la serie M con margen amplio, incluso en configuraciones base de memoria.
- Despliegue mediante `mlx-lm` (`pip install -U mlx-lm` y `mlx_lm.generate`).
- Latencia y throughput: no disponibles.
- Existen variantes de 3, 6 y 8 bits para ajustar el equilibrio entre memoria y precision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (decision 64 prompts) | Licencia | Formato |
|---|---|---|---|---|---|
| Speed-2-Decider MLX 4-bit (este) | no disponible | no disponible | 58/64 (90,6%) | Apache 2.0 | MLX safetensors |
| Speed-2-Decider MLX 8-bit | no disponible | no disponible | 60/64 (93,8%) | Apache 2.0 | MLX safetensors |
| Speed-2-Decider MLX 3-bit | no disponible | no disponible | 53/64 (82,8%) | Apache 2.0 | MLX safetensors |
| sKT-Ai-Labs/Speed-2-Decider (base) | no disponible | no disponible | referencia | Apache 2.0 | no disponible |

No se dispone de modelos comparables de la misma categoria con datos publicados en la informacion disponible.

## Limitaciones y advertencias

- Modelo muy especializado en decisiones tipadas; no es adecuado para generacion abierta, razonamiento general ni codigo.
- No se documentan sesgos conocidos ni el idioma de entrenamiento; la model card no declara idiomas soportados.
- Riesgo de alucinacion no evaluado en la informacion disponible; el uso previsto es de clasificacion, no de generacion factual.
- La calidad de las probabilidades calibradas depende del formato exacto del prompt (`### User:` / `Options:` / `### Assistant:`).
- La cuantizacion de 4 bits reduce la precision respecto a la version base (mean top-1 del 87,34% y 90,6% en decision).
- Requiere `trust_remote_code=True` en la version original; en la build MLX se usa a traves de `mlx-lm`.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base sKT-Ai-Labs/Speed-2-Decider.
- No apto para produccion sin evaluacion propia: no hay benchmarks estandar publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-4bit
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- Variante GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-NVFP4
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-3bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/speed-2-decider-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
