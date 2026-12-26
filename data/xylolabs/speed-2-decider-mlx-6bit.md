# Xylolabs/Speed-2-Decider-MLX-6bit

## Resumen

Speed-2-Decider-MLX-6bit es una cuantizacion en 6 bits (MLX, `group_size=64`) del modelo Speed-2-Decider desarrollado por sKT-Ai-Labs y redistribuido por Xylolabs. Speed-2 es un modelo de mezcla de expertos (MoE) entrenado desde cero para un proposito muy concreto: tomar decisiones tipadas. Dado un estado actual y un conjunto de opciones etiquetadas, el modelo selecciona la opcion optima y devuelve probabilidades calibradas sobre todas las alternativas.

Esta variante concreta esta pensada para Apple Silicon mediante la libreria `mlx-lm`. Los pesos se han mapeado sin perdida desde la arquitectura original `Speed2CausalLM` a la clase estandar `MixtralForCausalLM` (el autor reporta `PCC = 1.000000`), lo que permite cargarlo con el flujo habitual de Mixtral en MLX. Los embeddings atados y la atencion se mantienen en 8 bits y los routers del MoE permanecen en FP16.

El modelo es relevante porque ocupa un nicho poco cubierto: en lugar de generar texto libre, funciona como clasificador de decisiones con salida probabilistica, lo que lo hace adecuado para enrutamiento, politicas de negocio y agentes que deben elegir entre acciones discretas. El repositorio ocupa 0,7 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), mapeada a `MixtralForCausalLM` para MLX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits MLX (`group_size=64`); embeddings atados y atencion en 8 bits; routers MoE en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

Speed-2-Decider es un modelo MoE entrenado desde cero por sKT-Ai-Labs para decisiones tipadas. La model card del modelo base no detalla el numero de parametros, el numero de expertos, el volumen de tokens de entrenamiento ni la composicion del dataset, por lo que esos datos figuran como no disponibles. Tampoco se documenta si hubo RLHF, DPO u otra fase de alineamiento.

La innovacion destacable de esta variante es la conversion de formato: Xylolabs reasigna los pesos de `Speed2CausalLM` a la implementacion estandar de Mixtral en MLX sin perdida de fidelidad (`PCC = 1.000000`), lo que permite usar `mlx_lm.generate` y las utilidades de `ml-explore/mlx-lm` sin codigo personalizado. La cuantizacion aplica 6 bits al cuerpo del modelo con `group_size=64`, dejando en 8 bits las capas de embedding atadas y la atencion, y en FP16 los routers del MoE, un esquema que preserva la precision de las partes mas sensibles del modelo.

## Capacidades

- Decision tipada: dado un estado y una lista `Options:` con etiquetas, devuelve la opcion seleccionada.
- Probabilidades calibradas: la model card incluye una funcion `decide()` que calcula la probabilidad normalizada de cada opcion mediante log-probabilidades de sus tokens.
- Generacion de texto conversacional: pipeline `text-generation` con formato de prompt `### User:` / `### Assistant:`.
- Razonamiento de un solo paso orientado a eleccion entre alternativas discretas; no se documentan capacidades de multi-step reasoning ni de agentes.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Vision, audio o modo de razonamiento explicito: no disponibles.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente y una lista de equipos (`billing`, `shipping`, `technical`) y devuelve la opcion mas probable junto con la distribucion completa, lo que permite aplicar umbrales de confianza antes de escalar a un humano.
- Politicas de negocio automatizadas: decisiones binarias o multiclase como aprobar un reembolso, aceptar una devolucion o clasificar una incidencia, con probabilidades calibradas que se pueden auditar.
- Agentes que eligen acciones discretas: en un bucle de agente, el modelo actua como selector de la siguiente accion entre un conjunto predefinido, dejando la ejecucion a herramientas externas.
- Clasificacion de intenciones en pipelines de NLU: sustituye a un clasificador dedicado cuando las categorias cambian con frecuencia, ya que las opciones se definen en el propio prompt sin reentrenamiento.
- Triage en entornos con recursos limitados: al ocupar 0,7 GB en 6 bits y ejecutarse en Apple Silicon via MLX, es viable en portatiles para decisiones de baja latencia sin GPU dedicada.
- Evaluacion de alternativas con incertidumbre: cuando la probabilidad maxima es baja, el sistema puede marcar el caso para revision humana en lugar de forzar una decision, aprovechando la salida probabilistica.

## Benchmarks y rendimiento

Los datos disponibles son metricas de fidelidad de la cuantizacion frente al modelo original, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K no aparecen en la informacion proporcionada).

| Build | Pesos (GB) | Mean KL | Mean top-1 | Decision en 64 prompts |
|---|---:|---:|---:|---:|
| MLX-3bit | 0,416 | 0,045838 | 81,67% | 53/64 (82,8%) |
| MLX-4bit | 0,491 | 0,024807 | 87,34% | 58/64 (90,6%) |
| MLX-6bit | 0,642 | 0,015532 | 90,19% | 59/64 (92,2%) |
| MLX-8bit | 0,793 | 0,014588 | 90,58% | 60/64 (93,8%) |

La variante de 6 bits pierde 0,39 puntos porcentuales de top-1 respecto a 8 bits y 1,6 puntos en la prueba de decision de 64 prompts, con un ahorro de 0,151 GB de pesos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,64 GB de pesos en 6 bits; el repositorio completo ocupa 0,7 GB. El consumo real de memoria anadira overhead del runtime MLX, no cuantificado en la informacion disponible.
- GPU recomendadas: Apple Silicon (chips M1/M2/M3/M4) mediante MLX, que es el backend objetivo de esta build. No se documentan requisitos para GPU NVIDIA en esta variante.
- Cabe en hardware consumer: si, en equipos Apple Silicon con memoria unificada; el modelo es lo bastante pequeno para ejecutarse en portatiles.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), con el flujo estandar de Mixtral. Existen otras builds del mismo modelo en GGUF y NVFP4 para otros backends.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Speed-2-Decider-MLX-6bit | no disponible | no disponible | Decision tipada con probabilidades calibradas | Apache 2.0 | Hugging Face (MLX) |
| Speed-2-Decider-MLX-8bit | no disponible | no disponible | Misma tarea, mayor fidelidad (90,58% top-1) | Apache 2.0 | Hugging Face (MLX) |
| Speed-2-Decider-MLX-4bit | no disponible | no disponible | Misma tarea, menor huella (0,491 GB, 87,34% top-1) | Apache 2.0 | Hugging Face (MLX) |
| Speed-2-Decider-GGUF | no disponible | no disponible | Misma tarea, formato GGUF para llama.cpp | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otras familias con la misma funcion de decision tipada en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo se entrena para un dominio de decisiones y no se documenta su comportamiento fuera de ese dominio.
- Riesgo de alucinacion: el modelo no genera texto libre por diseno, pero las probabilidades calibradas pueden ser erroneas ante estados fuera de distribucion; se recomienda umbral de confianza y revision humana.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados; no se garantiza soporte multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; se debe conservar el aviso de copyright de Jiyong Youn (hletrd) y Xylolabs Inc.
- Caveats para produccion: la build de 6 bits degrada ligeramente la fidelidad frente a 8 bits (90,19% frente a 90,58% de top-1); esta orientada a Apple Silicon via MLX y requiere `mlx-lm`; las builds por debajo de 4,5 bpw estan pensadas para entornos con memoria limitada; el recuento de parametros de Hugging Face no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-6bit
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- Build MLX-3bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-3bit
- Build MLX-4bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-4bit
- Build MLX-8bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-8bit
- Build GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-GGUF
- Build NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-NVFP4
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/speed-2-decider-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
