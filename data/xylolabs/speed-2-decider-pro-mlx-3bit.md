# Xylolabs/Speed-2-Decider-Pro-MLX-3bit

## Resumen

Speed-2-Decider-Pro-MLX-3bit es una cuantizacion en 3 bits para Apple Silicon (libreria MLX) del modelo Speed-2-Decider-Pro, desarrollado por Xylolabs a partir del modelo base de sKT-Ai-Labs. El modelo original es un Mixture-of-Experts (MoE) ligero entrenado desde cero para un proposito muy concreto: tomar decisiones tipadas. Dado un estado actual y un conjunto de opciones etiquetadas, el modelo selecciona la opcion optima y devuelve probabilidades calibradas sobre cada alternativa.

Esta build concreta convierte el modelo a la arquitectura estandar `MixtralForCausalLM` (mapeo sin perdida de `Speed2CausalLM`, con PCC de 1.000000) y comprime los pesos a 3 bits con `group_size=64`. Las embeddings enlazadas y la atencion se mantienen en 8 bits y los routers MoE en FP16. Con un repositorio de 0,4 GB, esta pensado para entornos con memoria muy limitada, como portatiles Apple Silicon, a cambio de una perdida de precision medible frente a las variantes de 4, 6 y 8 bits.

Su relevancia ahora radica en que reduce un modelo de decision a un despliegue local de menos de medio gigabyte, manteniendo una tasa de acierto del 81,2% en el conjunto de evaluacion de 64 prompts. Es una alternativa practica para enrutamiento de decisiones, clasificacion de tickets o politicas ligeras ejecutadas en local sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo Mixtral, mapeada a `MixtralForCausalLM` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits MLX (`group_size=64`); embeddings y atencion en 8 bits; routers MoE en FP16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base Speed-2-Decider-Pro es un Mixture-of-Experts ligero entrenado desde cero por sKT-Ai-Labs. Esta build de Xylolabs reasigna la implementacion original `Speed2CausalLM` a la arquitectura estandar `MixtralForCausalLM`, un proceso sin perdida verificado con un coeficiente de correlacion de Pearson de 1.000000 respecto al modelo original (revision `e2be3b3df203`). La cuantizacion se aplica a 3 bits con tamano de grupo 64, mientras que las embeddings enlazadas y las capas de atencion permanecen en 8 bits y los routers MoE en FP16 para preservar la calidad del enrutamiento experto.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto condicionada a una instruccion y un estado dados.
- Toma de decisiones tipadas: selecciona una opcion de una lista etiquetada y devuelve probabilidades calibradas sobre cada alternativa.
- Salida acotada a tokens de opcion, util para clasificacion y enrutamiento.
- Uso mediante la libreria MLX de Apple, con soporte en `mlx_lm`.
- No se documentan capacidades de razonamiento general, codigo, matematicas, vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el mensaje de un cliente y un conjunto de equipos etiquetados (facturacion, envio, tecnico), el modelo devuelve la probabilidad de cada equipo y la decision. El prompt de ejemplo del autor ilustra exactamente este escenario con `decide()`.
- Motores de reglas con puntuacion probabilistica: sustituye condicionales rigidos por una decision ponderada que expone la confianza de cada opcion.
- Aprobacion o rechazo de reembolsos: con opciones `true`/`false`, clasifica solicitudes simples de atencion al cliente en local.
- Clasificacion binaria o multietiqueta de bajo coste: cualquier tarea donde las salidas se reduzcan a opciones predefinidas, desplegada en equipos Apple Silicon sin GPU dedicada.
- Filtrado previo en pipelines de agentes: usar el modelo como decididor de siguiente accion ("Decide the next action.") en un bucle controlado.
- Evaluacion offline y prototipado: el pequeno tamano (0,4 GB) permite probar politicas de decision en portatiles antes de integrarlas en sistemas mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se publican metricas de fidelidad frente al modelo original en el espacio de decisiones:

| Build | Pesos (GB) | Mean KL | Mean top-1 | Decision 64 prompts |
|---|---:|---:|---:|---:|
| MLX-3bit | 0.416 | 0.047158 | 81.77% | 52/64 (81.2%) |
| MLX-4bit | 0.491 | 0.027540 | 86.58% | 57/64 (89.1%) |
| MLX-6bit | 0.642 | 0.017639 | 89.24% | 58/64 (90.6%) |
| MLX-8bit | 0.793 | 0.017214 | 89.43% | 58/64 (90.6%) |

La build de 3 bits esta por debajo de 4,5 bpw y, segun el autor, esta destinada a entornos con memoria limitada; pierde aproximadamente 9,4 puntos porcentuales en la decision de 64 prompts respecto a 8 bits.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,416 GB de pesos en 3 bits, mas el overhead de ejecucion de MLX.
- GPU recomendadas: Apple Silicon (series M) mediante MLX; no es un formato para CUDA.
- Cabe en cualquier Mac con Apple Silicon, incluidos equipos con memoria unificada de 8 GB.
- Opciones de despliegue: `mlx_lm.generate` (MLX-LM). El autor ofrece otras formatos en GGUF y NVFP4 para otros entornos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Build | Cuantizacion | Pesos (GB) | Mean top-1 | Decision 64 prompts | Licencia |
|---|---|---:|---:|---:|---|
| Speed-2-Decider-Pro-MLX-3bit | 3 bits | 0.416 | 81.77% | 52/64 (81.2%) | apache-2.0 |
| Speed-2-Decider-Pro-MLX-4bit | 4 bits | 0.491 | 86.58% | 57/64 (89.1%) | apache-2.0 |
| Speed-2-Decider-Pro-MLX-6bit | 6 bits | 0.642 | 89.24% | 58/64 (90.6%) | apache-2.0 |
| Speed-2-Decider-Pro-MLX-8bit | 8 bits | 0.793 | 89.43% | 58/64 (90.6%) | apache-2.0 |

Otras variantes del mismo modelo: Speed-2-Decider-Pro-GGUF y Speed-2-Decider-Pro-NVFP4. No hay datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la fidelidad: Mean KL de 0,047158 frente a 0,017214 en 8 bits, y decision correcta en 52/64 frente a 58/64.
- El modelo esta disenado exclusivamente para decisiones tipadas; no es un modelo general de chat ni de razonamiento, y su comportamiento fuera de ese uso no esta documentado.
- Idiomas soportados no disponibles; no se garantiza calidad multilingue.
- Longitud de contexto no disponible, lo que limita la planificacion de entradas largas.
- Riesgo de alucinacion en la eleccion de opciones no documentado, aunque las probabilidades calibradas permiten fijar umbrales de confianza.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios.
- Dependencia de Apple Silicon y MLX: no se ejecuta directamente en GPU CUDA; para NVIDIA existen variantes GGUF y NVFP4.
- El mapeo de `Speed2CausalLM` a `MixtralForCausalLM` es exacto, pero el despliegue requiere MLX-LM y no el codigo remoto original de Transformers.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-3bit
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/speed-2-decider-pro-mlx-3bit/
- MLX-LM: https://github.com/ml-explore/mlx-lm
- Variante GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-NVFP4
- Variante MLX 4bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-4bit
- Variante MLX 6bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-6bit
- Variante MLX 8bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-8bit
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
