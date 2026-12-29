# Xylolabs/Speed-2-Decider-Pro-MLX-6bit

## Resumen

Speed-2-Decider-Pro-MLX-6bit es una cuantizacion en 6 bits (group_size=64) del modelo Speed-2-Decider-Pro de sKT-Ai-Labs, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo original es un Mixture-of-Experts (MoE) ligero, entrenado desde cero para "decisiones tipadas": dado un estado y un conjunto de opciones, selecciona la mejor alternativa junto con probabilidades calibradas.

Este build concreto remapea sin perdidas el modelo original desde la arquitectura `Speed2CausalLM` a la clase estandar `MixtralForCausalLM` (con una correlacion PCC de 1.000000), de forma que puede ejecutarse con `mlx-lm` sin codigo remoto. Los pesos ocupan 0.642 GB en disco, con embeddings ligados y atencion en 8 bits y routers MoE en FP16.

Su relevancia radica en que permite ejecutar un modelo de decision en portatiles y equipos con Apple Silicon con una calidad practicamente identica a la version de 8 bits (90.6% de acierto en el conjunto de 64 prompts de decision frente al 90.6% de 8 bits) reduciendo el peso un 19%. Los datos de idiomas, parametros y contexto no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), remapeada a `MixtralForCausalLM` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (group_size=64); embeddings ligados y atencion en 8 bits; routers MoE en FP16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts ligero entrenado desde cero para realizar decisiones tipadas: recibe un estado y una lista de opciones, y devuelve la opcion optima acompanada de probabilidades normalizadas. La cuantizacion de Xylolabs convierte los pesos del modelo `Speed2CausalLM` original a `MixtralForCausalLM` de forma lossless (PCC = 1.000000), aplica cuantizacion de 6 bits con `group_size=64` en los bloques MoE y mantiene en 8 bits los embeddings ligados y la atencion, asi como los routers en FP16.

No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card del modelo base no detalla innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el foco del entrenamiento es la calibracion de probabilidades sobre opciones discretas.

## Capacidades

- Generacion de texto y toma de decisiones tipadas sobre un conjunto explicito de opciones.
- Salida de probabilidades calibradas por opcion (mediante agregacion de log-probabilidades de cada opcion candidata).
- Razonamiento de un solo paso orientado a clasificacion y enrutamiento.
- Conversacional (pipeline `text-generation`, tags `conversational`).
- No se documenta soporte de tool calling, agentes multi-paso, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente y una lista de equipos (billing, shipping, technical) y devuelve la opcion mas probable con su distribucion de probabilidades, tal como muestra el ejemplo de la model card.
- Aprobacion o denegacion de reembolsos: con un estado de la transaccion y opciones `true`/`false`, el modelo decide y ofrece una probabilidad calibrada para umbralizar decisiones automaticas.
- Clasificacion de intenciones en asistentes conversacionales: al recibir texto libre y un catalogo cerrado de intenciones, selecciona la mas probable en un unico paso.
- Modulo de decision en pipelines de agentes: usado como "decider" ligero antes de invocar herramientas o acciones concretas, aprovechando su bajo consumo de memoria (0.642 GB de pesos).
- Ejecucion en portatiles Apple Silicon: gracias a la cuantizacion MLX de 6 bits, se puede desplegar localmente con `mlx-lm` en equipos Mac sin GPU dedicada.
- Experimentacion e investigacion en calibracion: el helper `decide()` de la model card calcula probabilidades normalizadas sobre las opciones, util para evaluar calibracion en tareas de eleccion discreta.

## Benchmarks y rendimiento

Los unicos datos disponibles son los de la cuantizacion (comparativa entre builds de Xylolabs del mismo modelo base), no benchmarks estandar como MMLU o HumanEval:

| Cuantizacion | Pesos (GB) | Mean KL | Mean top-1 | Decision (64 prompts) |
|---|---:|---:|---:|---:|
| MLX 3-bit | 0.416 | 0.047158 | 81.77% | 52/64 (81.2%) |
| MLX 4-bit | 0.491 | 0.027540 | 86.58% | 57/64 (89.1%) |
| MLX 6-bit (este modelo) | 0.642 | 0.017639 | 89.24% | 58/64 (90.6%) |
| MLX 8-bit | 0.793 | 0.017214 | 89.43% | 58/64 (90.6%) |

Los valores de Mean KL y top-1 miden la divergencia y la coincidencia frente a la distribucion del modelo de referencia. La model card indica que las builds de 3 y 4 bits estan por debajo de 4.5 bpw y se orientan a entornos con memoria limitada.

## Requisitos de hardware

- Peso en disco: 0.642 GB en cuantizacion 6 bits. La VRAM/unified memory necesaria para inferencia sera algo superior al tamano de los pesos por las activaciones y el contexto, pero el valor exacto no esta disponible.
- Disenado para Apple Silicon (MLX), por lo que el hardware objetivo son chips M1/M2/M3/M4 con memoria unificada; cabe holgadamente en cualquier Mac con 8 GB o mas.
- No es directamente ejecutable en GPU NVIDIA o AMD sin reconvertir a otro formato; para ello la model card enlaza builds GGUF y NVFP4 del mismo modelo.
- Despliegue: `mlx-lm` (`mlx_lm.generate`, etc.) es la via documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos externos comparables en la informacion proporcionada. La comparativa disponible es interna entre las cuantizaciones del mismo modelo base (ver tabla de benchmarks): el build de 6 bits iguala en decision al de 8 bits (90.6%) con un 19% menos de peso, a costa de un Mean KL ligeramente superior (0.017639 frente a 0.017214).

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al no haber datos sobre idiomas ni dataset de entrenamiento, no se puede evaluar su comportamiento fuera del ingles o en dominios no vistos.
- Riesgo de alucinacion: el modelo esta disenado para elegir entre opciones dadas; el uso fuera de ese formato (generacion libre) no esta evaluado.
- El prompt debe seguir el formato documentado (`### User:` con `Options:` y `### Assistant:`) para reproducir el comportamiento calibrado.
- La cuantizacion de 6 bits introduce una divergencia de KL de 0.017639 frente al modelo de referencia, y la coincidencia top-1 baja al 89.24% (frente al 89.43% de 8 bits); en aplicaciones sensibles a la calibracion conviene validar el umbral de decision.
- La licencia Apache 2.0 permite uso comercial, pero conviene conservar los avisos de copyright (Jiyong Youn / Xylolabs Inc.) segun los terminos de la licencia.
- Dependencia de Apple Silicon: el formato MLX no es portable a otros stacks sin conversion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-6bit
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Build MLX 3-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-3bit
- Build MLX 4-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-8bit
- Build GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-GGUF
- Build NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-NVFP4
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/speed-2-decider-pro-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
