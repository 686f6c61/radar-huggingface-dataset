# Xylolabs/Speed-2-Decider-Pro-MLX-4bit

## Resumen

Speed-2-Decider-Pro-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo Speed-2-Decider-Pro, desarrollado por sKT-Ai-Labs y redistribuido por Xylolabs. El modelo base es un Mixture-of-Experts (MoE) ligero entrenado desde cero para tareas de decision tipificada: dado un estado y un conjunto de opciones etiquetadas, selecciona la opcion optima y devuelve probabilidades calibradas sobre todas las alternativas.

La relevancia de esta variante concreta reside en su empaquetado para hardware de memoria limitada: el build 4-bit (group_size=64) ocupa 0,491 GB en pesos, mapea sin perdida la clase original `Speed2CausalLM` a `MixtralForCausalLM` (PCC = 1,000000) y mantiene los embeddings atados y la atencion en 8 bits, con los routers MoE en FP16. Esto permite ejecutar el modelo en equipos Apple Silicon con recursos modestos mediante `mlx-lm`.

El repositorio tiene un tamano de 0,5 GB, licencia Apache 2.0 y pipeline de text-generation. El modelo base pertenece a la familia Speed 2, orientada a decisiones con probabilidades calibradas, no a generacion de texto abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) estilo Mixtral, mapeada a `MixtralForCausalLM` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (group_size=64); embeddings atados y atencion en 8-bit; routers MoE en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts ligero entrenado desde cero por sKT-Ai-Labs para decisiones tipificadas. La variante MLX-4bit de Xylolabs realiza un mapeo sin perdida desde la clase original `Speed2CausalLM` a la implementacion estandar `MixtralForCausalLM` de MLX, con una correlacion de coeficientes de Pearson (PCC) de 1,000000 respecto al modelo original. En este build, los embeddings atados y las capas de atencion se mantienen en 8 bits, mientras que los routers MoE permanecen en FP16 para preservar la fidelidad de la seleccion de expertos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card del build cuantizado incluye metricas de fidelidad frente al modelo base: divergencia KL media de 0,027540, top-1 medio de 86,58% y una tasa de acierto de 57/64 (89,1%) en un conjunto de 64 prompts de decision.

## Capacidades

- Decision tipificada: dado un estado y un conjunto de opciones etiquetadas, selecciona la opcion optima.
- Probabilidades calibradas: devuelve una distribucion normalizada sobre todas las opciones candidatas, util para umbrales y enrutamiento.
- Generacion de texto condicionada al formato de prompt `### User:` / `### Assistant:`.
- Soporte de instrucciones y estado separados en el prompt, con opciones renderizadas como pares `clave: descripcion`.
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente como estado y las areas disponibles como opciones (billing, shipping, technical) y devuelve la opcion con mayor probabilidad junto con la distribucion completa, lo que permite derivar a un humano cuando la confianza es baja.
- Clasificacion binaria de politicas: con opciones `true`/`false`, se aplica a decisiones como aprobar un reembolso o marcar una transaccion como sospechosa, usando la probabilidad calibrada como umbral configurable.
- Triage en pipelines de datos: asignar categorias a registros entrantes (por ejemplo, tipo de incidencia o prioridad) en lotes, aprovechando el bajo consumo de memoria del build 4-bit.
- Enrutamiento de consultas en sistemas RAG: decidir que indice o herramienta debe atender una consulta antes de invocar el recuperador, con la distribucion de probabilidades como senal de abstención.
- Automatizacion de flujos de aprobacion: seleccionar entre acciones predefinidas (escalar, cerrar, solicitar informacion) a partir del estado de un caso, integrable en un backend que consuma la opcion devuelta.
- Ejecucion local en Apple Silicon: prototipado y pruebas de decisiones en portatiles con memoria unificada limitada, usando `mlx_lm.generate` o la API de `mlx-lm` sin GPU dedicada.

## Benchmarks y rendimiento

La model card del build cuantizado incluye metricas de fidelidad frente al modelo base, no benchmarks academicos estandar:

| Build | Pesos (GB) | KL media | Top-1 medio | Decision en 64 prompts |
|---|---:|---:|---:|---:|
| MLX-3bit | 0,416 | 0,047158 | 81,77% | 52/64 (81,2%) |
| MLX-4bit | 0,491 | 0,027540 | 86,58% | 57/64 (89,1%) |
| MLX-6bit | 0,642 | 0,017639 | 89,24% | 58/64 (90,6%) |
| MLX-8bit | 0,793 | 0,017214 | 89,43% | 58/64 (90,6%) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 0,5 GB para los pesos en 4-bit, mas overhead de ejecucion; el repo completo ocupa 0,5 GB.
- Hardware objetivo: Apple Silicon (MLX). No se documenta soporte para GPU NVIDIA en este build; existen builds alternativos GGUF y NVFP4 publicados por el mismo autor.
- Cabe en cualquier Mac con Apple Silicon con memoria unificada, incluso en configuraciones de 8 GB.
- Despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/Speed-2-Decider-Pro-MLX-4bit`). No se documentan opciones vLLM, TGI, llama.cpp u Ollama para este build concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Speed-2-Decider-Pro-MLX-4bit | no disponible | no disponible | KL media 0,027540; top-1 86,58% (frente al base) | Apache 2.0 | MLX (safetensors) |
| Speed-2-Decider-Pro-MLX-3bit | no disponible | no disponible | KL media 0,047158; top-1 81,77% | Apache 2.0 | MLX (safetensors) |
| Speed-2-Decider-Pro-MLX-6bit | no disponible | no disponible | KL media 0,017639; top-1 89,24% | Apache 2.0 | MLX (safetensors) |
| Speed-2-Decider-Pro-MLX-8bit | no disponible | no disponible | KL media 0,017214; top-1 89,43% | Apache 2.0 | MLX (safetensors) |

No se dispone de datos de modelos comparables de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en decisiones tipificadas: no esta pensado para generacion de texto abierta ni para tareas generales de chat.
- El build 4-bit esta por debajo de 4,5 bits por peso y se indica explicitamente como destinado a entornos con memoria limitada; presenta mayor divergencia KL (0,027540) y menor top-1 (86,58%) que los builds de 6 y 8 bits.
- Las probabilidades calibradas dependen de usar el procedimiento de evaluacion documentado (calculo de log-probabilidades por opcion y softmax); usos distintos del prompt pueden degradar la calibracion.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion en la documentacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es de sKT-Ai-Labs y este build es una cuantizacion de terceros (Xylolabs); conviene verificar las condiciones del modelo base.
- Dependencia de MLX: la ejecucion requiere Apple Silicon; para otros entornos deben usarse los builds GGUF o NVFP4.
- El recuento de parametros no esta verificado y no debe inferirse el tamano del modelo a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-4bit
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Build GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-GGUF
- Build NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-NVFP4
- Build MLX-3bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-3bit
- Build MLX-6bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-6bit
- Build MLX-8bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/speed-2-decider-pro-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
