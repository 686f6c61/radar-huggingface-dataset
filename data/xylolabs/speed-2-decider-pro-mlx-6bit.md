# Xylolabs/Speed-2-Decider-Pro-MLX-6bit

## Resumen

Speed-2-Decider-Pro-MLX-6bit es una cuantizacion en 6 bits (group_size=64) para Apple Silicon con el framework MLX del modelo Speed-2-Decider-Pro de sKT-Ai-Labs. El modelo base es un Mixture-of-Experts ligero entrenado desde cero para decisiones tipadas: recibe un estado y un conjunto de opciones etiquetadas y devuelve la opcion optima junto con probabilidades calibradas. Xylolabs publica esta version empaquetada, mapeada sin perdida de pesos desde la arquitectura original Speed2CausalLM a la clase estandar MixtralForCausalLM (PCC = 1.000000).

La relevancia de esta ficha radica en que permite ejecutar un modelo de toma de decisiones estructurada en equipos con chip Apple Silicon, sin CUDA, con un peso en disco de 0,7 GB. El repo ocupa 0,7 GB y el fichero de pesos declarado en la tabla de precisiones es de 0,642 GB. La ventana de contexto, el numero exacto de parametros y los idiomas soportados no estan publicados en la informacion disponible.

Licencia Apache 2.0, lo que facilita su integracion en productos comerciales, siempre que se respeten las obligaciones de atribucion y avisos de la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), mapeada a MixtralForCausalLM |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits con group_size=64 (embeddings atados y atencion en 8 bits, routers MoE en FP16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

Speed-2-Decider-Pro se presenta como un Mixture-of-Experts ligero entrenado desde cero especificamente para decisiones tipadas. La model card original describe una tarea concreta: ante un estado y una lista de opciones, el modelo elige la mejor opcion y produce probabilidades calibradas sobre todas las alternativas. La arquitectura se ha remapeado desde Speed2CausalLM a MixtralForCausalLM, lo que permite ejecutarlo con bibliotecas y herramientas compatibles con Mixtral sin cambios en el pensamiento de inferencia.

La cuantizacion aplicada por Xylolabs mantiene los embeddings atados y las capas de atencion en 8 bits, mientras que los routers del MoE permanecen en FP16 para no degradar la seleccion de expertos. Los pesos se reducen a 6 bits con tamano de grupo 64. La model card publica curvas de divergencia KL media y de acuerdo top-1 frente al tamano del fichero. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Generacion de texto orientada a decisiones: selecciona una opcion entre un conjunto explicito con probabilidades normalizadas.
- Decisiones tipadas con probabilidades calibradas, calculadas por el procedimiento documentado en la model card (log-softmax por opcion y softmax posterior entre candidatos).
- Salida de texto estructurado apta para enrutamiento, clasificacion y seleccion de acciones.
- Conversacion y ejecucion via pipeline text-generation y mlx-lm.
- Soporte de tool calling y agentes multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas.
- Capacidades de vision, audio o modo de razonamiento extendido: no documentadas.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente como estado y una lista cerrada de equipos como opciones; devuelve la opcion seleccionada y probabilidades normalizadas, lo que permite automatizar la triaje con umbrales de confianza.
- Clasificacion binaria de politicas (por ejemplo, reembolsar o no): ante un estado concreto y las opciones true/false, el modelo emite una probabilidad calibrada que puede compararse con un umbral de negocio.
- Decisiones secuenciales en agentes: integrado en un bucle de agente donde cada paso aporta un estado y las acciones disponibles, el modelo elige la siguiente accion. Es adecuado porque su tarea nativa es exactamente seleccionar entre opciones con probabilidades.
- Moderacion y triaje de contenido: se pueden codificar categorias de accion como opciones etiquetadas y registrar las probabilidades como señal de auditoria, gracias a la calibracion documentada en los benchmarks de decision.
- Prototipado en portatiles con Apple Silicon: con un fichero de pesos de 0,642 GB y soporte mlx-lm, se puede ejecutar localmente para validar flujos de decision antes de moverlos a produccion.
- Sistemas de recomendacion de accion en backoffice: en tareas como asignar una prioridad o un canal, el modelo produce una distribucion sobre opciones discretas, util para automatizacion con revision humana cuando la confianza es baja.
- Evaluacion comparativa de cuantizaciones: el proyecto publica versiones 3-bit, 4-bit, 6-bit, 8-bit, GGUF y NVFP4, por lo que este modelo sirve para estudios de precision frente a coste en entornos Apple.

## Benchmarks y rendimiento

La model card de la cuantizacion publica las siguientes metricas de fidelidad frente a la referencia:

| Build | Peso (GB) | KL media | Top-1 medio | Decision 64 prompts |
|---|---:|---:|---:|---:|
| MLX-3bit | 0.416 | 0.047158 | 81.77% | 52/64 (81.2%) |
| MLX-4bit | 0.491 | 0.027540 | 86.58% | 57/64 (89.1%) |
| MLX-6bit | 0.642 | 0.017639 | 89.24% | 58/64 (90.6%) |
| MLX-8bit | 0.793 | 0.017214 | 89.43% | 58/64 (90.6%) |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Almacenamiento: fichero de pesos de 0,642 GB; repo completo de 0,7 GB.
- Memoria: la model card no indica VRAM ni memoria unificada minima. Con un peso de 0,642 GB en 6 bits, el modelo es ejecutable en Apple Silicon; no se confirma el umbral exacto de memoria unificada.
- Plataforma objetivo: Apple Silicon con MLX (mlx-lm). No hay soporte documentado para CUDA en esta build concreta.
- Opciones de despliegue: mlx-lm para esta build; existen alternativas del mismo autor en GGUF (llama.cpp) y NVFP4.
- Latencia y throughput: no disponibles.
- GPU recomendadas: no disponibles para esta build. Las builds GGUF y NVFP4 son las indicadas para entornos CUDA o llama.cpp, segun la model card.

## Comparativa con modelos similares

| Modelo | Arquitectura | Peso (GB) | Contexto | Licencia | Formatos |
|---|---|---:|---|---|---|
| Xylolabs/Speed-2-Decider-Pro-MLX-6bit | MoE, 6-bit MLX | 0.642 | no disponible | apache-2.0 | safetensors MLX |
| Xylolabs/Speed-2-Decider-Pro-MLX-4bit | MoE, 4-bit MLX | 0.491 | no disponible | apache-2.0 | safetensors MLX |
| Xylolabs/Speed-2-Decider-Pro-MLX-8bit | MoE, 8-bit MLX | 0.793 | no disponible | apache-2.0 | safetensors MLX |
| Xylolabs/Speed-2-Decider-Pro-GGUF | MoE cuantizado GGUF | no disponible | no disponible | apache-2.0 | GGUF |
| sKT-Ai-Labs/Speed-2-Decider-Pro | MoE original | no disponible | no disponible | no disponible | safetensors |

La comparativa con modelos de terceros de la misma categoria no esta cubierta por la informacion disponible. Dentro de la familia, la build de 6 bits ofrece un equilibrio entre tamano y fidelidad: iguala en decision a la de 8 bits (58/64) con un 20 % menos de peso, y mejora en KL media y top-1 a la de 4 bits.

## Limitaciones y advertencias

- El modelo esta disenado para decisiones con opciones explicitas; no se documenta su rendimiento como modelo generativo generalista, y el uso fuera de su tarea nativa no esta respaldado por metricas publicadas.
- Las probabilidades calibradas dependen del procedimiento exacto documentado (log-softmax por opcion y softmax entre candidatos); aplicar otro protocolo puede distorsionar la calibracion.
- La cuantizacion introduce degradacion medible: KL media 0,017639 y 58/64 decisiones correctas frente a la referencia, levemente por debajo de la build de 8 bits en KL.
- Los routers MoE se mantienen en FP16 y los embeddings y la atencion en 8 bits, por lo que el consumo real puede superar el estimado solo a partir de los bits nominales de los pesos.
- No hay datos publicados sobre sesgos, alucinaciones, idiomas soportados ni longitud de contexto, lo que impide garantizar el comportamiento en entornos de produccion sin evaluacion previa.
- La licencia es Apache 2.0: el uso comercial esta permitido con atribucion, pero conviene incorporar los avisos de licencia y copyright del proyecto Xylolabs.
- Esta build es especifica de Apple Silicon con MLX; para entornos CUDA o servidores Linux conviene usar las builds GGUF o NVFP4 publicadas.
- El repo muestra 398 descargas y 0 likes en el momento de la consulta; la adopcion es baja, por lo que conviene probar la estabilidad antes de integrarla.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-6bit
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Build MLX 3-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-3bit
- Build MLX 4-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-8bit
- Build GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-GGUF
- Build NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-NVFP4
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/speed-2-decider-pro-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
