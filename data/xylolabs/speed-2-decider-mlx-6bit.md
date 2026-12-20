# Xylolabs/Speed-2-Decider-MLX-6bit

## Resumen

Speed-2-Decider-MLX-6bit es una cuantizacion en 6 bits (group_size=64) para Apple Silicon via MLX del modelo Speed-2-Decider de sKT-Ai-Labs, un modelo Mixture-of-Experts (MoE) ligero entrenado desde cero para tomar decisiones tipadas: dado un estado y un conjunto de opciones etiquetadas, selecciona la opcion optima con probabilidades calibradas. Xylolabs publica esta build mapeando sin perdida la arquitectura original `Speed2CausalLM` a la clase estandar `MixtralForCausalLM` de Hugging Face (PCC = 1.000000), lo que permite ejecutarlo con herramientas compatibles con Mixtral sin codigo personalizado.

El interes practico de esta variante radica en su tamano reducido (0.642 GB de pesos en 6 bits) y su orientacion a tareas de enrutamiento y decision, no a generacion abierta de texto. La build mantiene los embeddings atados y la atencion en 8 bits, y los routers MoE en FP16 para preservar la fidelidad de la seleccion de expertos. El repo ocupa 0.7 GB y se distribuye bajo licencia Apache 2.0.

Al estar disenado especificamente para decisiones con probabilidades calibradas, resulta adecuado para pipelines de clasificacion, enrutamiento de tickets, control de agentes y sistemas de decision automatizada donde se requiere una salida discreta entre opciones predefinidas en lugar de texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo Mixtral, mapeada desde `Speed2CausalLM` a `MixtralForCausalLM` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit con `group_size=64` (embeddings atados y atencion en 8 bits, routers MoE en FP16); tambien disponibles builds MLX 3-bit, 4-bit y 8-bit, GGUF y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Speed-2-Decider es un Mixture-of-Experts entrenado desde cero por sKT-Ai-Labs para decisiones tipadas. La build de Xylolabs remapea la arquitectura original `Speed2CausalLM` a la implementacion estandar `MixtralForCausalLM`, con una correspondencia sin perdida (PCC = 1.000000) que permite usar el modelo con las herramientas estandar de MLX y de Hugging Face sin requerir `trust_remote_code`. Durante la cuantizacion se mantienen los embeddings atados y las capas de atencion en 8 bits, y los routers MoE en FP16, para no degradar la seleccion de expertos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card del modelo base indica que el entrenamiento se realizo desde cero, pero no detalla el procedimiento. El formato de prompt esperado sigue la estructura `### User:` / `Options:` / `### Assistant:`.

## Capacidades

- Toma de decisiones tipadas: dado un estado y una lista de opciones etiquetadas, selecciona la opcion optima.
- Salida con probabilidades calibradas: la funcion `decide` de la model card calcula probabilidades normalizadas sobre todas las opciones candidatas.
- Generacion de texto condicionada al formato de prompt del modelo (seccion `### User:` con opciones y `### Assistant:`).
- Enrutamiento y clasificacion entre opciones predefinidas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente y un conjunto de equipos (billing, shipping, technical) y devuelve la opcion mas probable con su distribucion de probabilidad, lo que permite umbralizar y escalar casos ambiguos.
- Decisiones de negocio con opciones discretas: por ejemplo, aprobar o rechazar un reembolso, donde el modelo devuelve `true`/`false` con probabilidad calibrada que puede usarse para automatizar o derivar a revision humana.
- Control de agentes: seleccionar la siguiente accion de un agente entre un conjunto finito de herramientas o comandos, usando la probabilidad como senal de confianza.
- Clasificacion de intenciones en asistentes conversacionales: mapear la entrada del usuario a una de varias intenciones predefinidas con probabilidades que alimentan logica de fallback.
- Filtrado y moderacion: decidir entre categorias de contenido (permitir, revisar, bloquear) con probabilidades que permiten ajustar el umbral segun la politica.
- Sistemas de recomendacion de accion: dado un estado del sistema y varias acciones candidatas, elegir la mas probable como siguiente paso en un pipeline automatizado.
- Ejecucion local en Apple Silicon: al ser una build MLX de 0.642 GB, puede integrarse en aplicaciones de escritorio o portatiles Mac para decisiones en tiempo real sin depender de la nube.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion respecto al modelo base, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.):

| Build | Pesos (GB) | Mean KL | Mean top-1 | Decision en 64 prompts |
|---|---:|---:|---:|---:|
| MLX-3bit | 0.416 | 0.045838 | 81.67% | 53/64 (82.8%) |
| MLX-4bit | 0.491 | 0.024807 | 87.34% | 58/64 (90.6%) |
| MLX-6bit | 0.642 | 0.015532 | 90.19% | 59/64 (92.2%) |
| MLX-8bit | 0.793 | 0.014588 | 90.58% | 60/64 (93.8%) |

No se han publicado resultados de benchmarks de tareas estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0.7 GB y los pesos en 6 bits son 0.642 GB; el consumo en memoria deberia rondar 1-2 GB incluyendo overhead de runtime y cache KV, aunque no se proporciona una cifra oficial.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte MLX. No esta pensado para GPU NVIDIA en este formato; para ello existen builds GGUF y NVFP4.
- Cabe en cualquier Mac con Apple Silicon, incluidos modelos con 8 GB de memoria unificada.
- Opciones de despliegue: `mlx_lm.generate` y la libreria `mlx_lm`; para otros entornos, la build GGUF (llama.cpp, Ollama) o NVFP4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, las alternativas dentro de la misma familia publicadas por Xylolabs son:

| Modelo | Formato | Pesos (GB) | Mean KL | Mean top-1 | Licencia |
|---|---|---:|---:|---:|---|
| Speed-2-Decider-MLX-3bit | MLX 3-bit | 0.416 | 0.045838 | 81.67% | Apache 2.0 |
| Speed-2-Decider-MLX-4bit | MLX 4-bit | 0.491 | 0.024807 | 87.34% | Apache 2.0 |
| Speed-2-Decider-MLX-6bit | MLX 6-bit | 0.642 | 0.015532 | 90.19% | Apache 2.0 |
| Speed-2-Decider-MLX-8bit | MLX 8-bit | 0.793 | 0.014588 | 90.58% | Apache 2.0 |
| Speed-2-Decider-GGUF | GGUF | no disponible | no disponible | no disponible | Apache 2.0 |
| Speed-2-Decider-NVFP4 | NVFP4 | no disponible | no disponible | no disponible | Apache 2.0 |

Comparativas con modelos de otros autores: no disponibles.

## Limitaciones y advertencias

- El modelo esta especializado en decisiones tipadas con opciones predefinidas; no es un modelo de proposito general para generacion abierta de texto.
- Riesgo de alucinacion en la seleccion de opciones: aunque emite probabilidades calibradas, no hay garantia de que la opcion mas probable sea la correcta en dominios fuera de la distribucion de entrenamiento.
- No se documentan sesgos conocidos, pero al no haber informacion sobre el dataset de entrenamiento no es posible evaluar su comportamiento en dominios sensibles.
- Idiomas soportados: no disponibles; se recomienda validar el comportamiento en castellano antes de usarlo en produccion.
- Longitud de contexto: no disponible; conviene probar con prompts representativos del caso de uso.
- La build 6-bit introduce una degradacion medible respecto al modelo base (Mean top-1 del 90.19% frente a valores superiores en 8-bit); para tareas criticas conviene evaluar la build 8-bit.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero se recomienda revisar los terminos del modelo base sKT-Ai-Labs/Speed-2-Decider.
- Requiere Apple Silicon y la libreria MLX; para despliegue en otros entornos hay que usar las builds GGUF o NVFP4.
- La model card indica que la build esta mapeada a `MixtralForCausalLM`, pero el prompt debe respetar el formato `### User:` / `Options:` / `### Assistant:` para obtener resultados correctos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-6bit
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- Build GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-GGUF
- Build NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-NVFP4
- Build MLX-3bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-3bit
- Build MLX-4bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-4bit
- Build MLX-8bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-8bit
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
