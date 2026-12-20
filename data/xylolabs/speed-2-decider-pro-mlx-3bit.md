# Xylolabs/Speed-2-Decider-Pro-MLX-3bit

## Resumen

Speed-2-Decider-Pro-MLX-3bit es una cuantizacion a 3 bits (MLX, `group_size=64`) del modelo Speed-2-Decider-Pro de sKT-Ai-Labs, publicada por Xylolabs para ejecucion en Apple Silicon. El modelo base es un Mixture-of-Experts (MoE) ligero entrenado desde cero para "decisiones tipadas": dado un estado y un conjunto de opciones etiquetadas, selecciona la opcion optima junto con probabilidades calibradas sobre todas las alternativas.

El build MLX-3bit remapea sin perdidas la arquitectura `Speed2CausalLM` a `MixtralForCausalLM` (`PCC = 1.000000`), manteniendo embeddings ligados y atencion en 8 bits y los routers MoE en FP16. El repositorio ocupa 0,4 GB, lo que lo hace apto para equipos con memoria muy limitada. La licencia es Apache 2.0.

Su relevancia practica radica en combinar un modelo de decision muy compacto con un formato de pesos optimizado para Mac, permitiendo clasificacion y enrutamiento de decisiones en local sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de tipo Mixtral (`MixtralForCausalLM`), remapeada desde `Speed2CausalLM` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (`group_size=64`); embeddings ligados y atencion en 8 bits; routers MoE en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts ligero entrenado desde cero para decisiones tipadas. La model card indica que el remapeo de `Speed2CausalLM` a `MixtralForCausalLM` es sin perdidas (`PCC = 1.000000`), lo que permite reutilizar el ecosistema Mixtral en MLX. En este build de 3 bits, los embeddings ligados y las capas de atencion permanecen en 8 bits mientras que los routers MoE se mantienen en FP16 para preservar la fidelidad de la seleccion de expertos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el modelo esta disenado para emitir decisiones con probabilidades calibradas, y que el benchmark de decision de 64 prompts se evalua normalizando la probabilidad de cada opcion candidata.

## Capacidades

- Generacion de texto orientada a decisiones tipadas: dado un estado y una lista de `Options:`, devuelve la opcion seleccionada.
- Calculo de probabilidades calibradas sobre todas las opciones candidatas mediante normalizacion de log-probabilidades.
- Clasificacion y enrutamiento: asignar mensajes, tickets o solicitudes a una categoria o equipo.
- Soporte de conversacion multi-turno en formato `### User:` / `### Assistant:`.
- Capacidad de seleccionar entre opciones booleanas (`true`/`false`), categoricas o etiquetadas.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente y una lista de equipos (`billing`, `shipping`, `technical`) y devuelve la opcion mas probable con su distribucion de probabilidades, util para triaje automatizado en local.
- Clasificacion de decisiones binarias en pipelines de negocio: preguntas como "Should we refund?" con opciones `true`/`false` se resuelven con una unica generacion corta (`max_new_tokens=12`).
- Moderacion y filtrado de contenido: seleccionar entre categorias de accion (`allow`, `flag`, `block`) con umbral de probabilidad calibrada.
- Asistente de decision en aplicaciones macOS/iOS: al ejecutarse en MLX sobre Apple Silicon, puede integrarse en apps nativas que necesitan clasificacion local sin conexion.
- Prototipado rapido de sistemas de decision: el modelo cabe en 0,4 GB, lo que permite iterar en portatiles con memoria limitada.
- Enrutamiento de consultas en sistemas RAG: decidir que indice o herramienta debe atender una consulta antes de invocar el recuperador.
- Evaluacion de fidelidad de cuantizacion: el build incluye metricas KL y top-1 frente al modelo base, util para comparar variantes de cuantizacion en produccion.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente al modelo base, no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K).

| Build | Pesos (GB) | KL media | Top-1 medio | Decision 64 prompts |
|---|---:|---:|---:|---:|
| MLX-3bit | 0,416 | 0,047158 | 81,77 % | 52/64 (81,2 %) |
| MLX-4bit | 0,491 | 0,027540 | 86,58 % | 57/64 (89,1 %) |
| MLX-6bit | 0,642 | 0,017639 | 89,24 % | 58/64 (90,6 %) |
| MLX-8bit | 0,793 | 0,017214 | 89,43 % | 58/64 (90,6 %) |

El build de 3 bits esta por debajo de 4,5 bpw y, segun el autor, esta pensado para entornos con memoria limitada.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0,4 GB en disco; la inferencia en MLX requiere cargar los pesos cuantizados, por lo que el consumo de memoria es del orden de cientos de MB.
- GPU recomendadas: Apple Silicon (serie M) con MLX; no se documenta soporte para CUDA en este build.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada; no se especifican modelos concretos.
- Opciones de despliegue: `mlx_lm.generate` (MLX); el modelo base y otras cuantizaciones estan disponibles en GGUF y NVFP4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Speed-2-Decider-Pro-MLX-3bit | no disponible | no disponible | KL 0,047; top-1 81,77 % | Apache 2.0 | MLX (safetensors) |
| Speed-2-Decider-Pro-MLX-4bit | no disponible | no disponible | KL 0,0275; top-1 86,58 % | Apache 2.0 | MLX |
| Speed-2-Decider-Pro-MLX-8bit | no disponible | no disponible | KL 0,0172; top-1 89,43 % | Apache 2.0 | MLX |
| Speed-2-Decider-Pro-GGUF | no disponible | no disponible | no disponible | Apache 2.0 | GGUF |
| Speed-2-Decider-Pro-NVFP4 | no disponible | no disponible | no disponible | Apache 2.0 | NVFP4 |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El build de 3 bits pierde fidelidad frente a 4, 6 y 8 bits: la KL media es casi el doble que en 4 bits y la tasa de acierto en el benchmark de decision cae de 89,1 % a 81,2 %.
- El autor lo etiqueta como "below 4.5 bpw" y destinado a entornos con memoria limitada; no es la cuantizacion recomendada si la precision es critica.
- No se documentan sesgos conocidos ni composicion del dataset de entrenamiento.
- Riesgo de alucinacion no evaluado en la informacion disponible; el modelo esta orientado a seleccion entre opciones, no a generacion abierta.
- No se especifican idiomas soportados; la model card esta en ingles y los ejemplos usan prompts en ingles.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base.
- La cuantizacion esta optimizada para MLX; para CUDA o despliegues en servidor existen builds GGUF y NVFP4.
- El recuento de parametros no esta verificado en el repositorio; no debe inferirse tamano a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-3bit
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Build GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-GGUF
- Build NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-NVFP4
- Build MLX-4bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-4bit
- Build MLX-6bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-6bit
- Build MLX-8bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-8bit
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
