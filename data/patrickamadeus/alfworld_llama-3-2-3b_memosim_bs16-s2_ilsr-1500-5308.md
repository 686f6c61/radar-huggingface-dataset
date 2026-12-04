# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.1500.5308

## Resumen

`alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.1500.5308` es un checkpoint de ajuste fino (fine-tuning) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario de Hugging Face `patrickamadeus`. No se trata de un modelo nuevo ni de un lanzamiento oficial, sino de un punto intermedio de un entrenamiento mas largo: concretamente, los pesos correspondientes al paso 1.500 de una programación total de 5.308 pasos. El nombre del repositorio codifica el entorno de entrenamiento (ALFWorld), el brazo experimental (MemoSim), el tamano de batch (bs16-s2) y el paso de guardado.

El modelo base es un transformer decoder-only denso de 3.606.752.256 parametros, con la arquitectura y el tokenizador de la familia Llama 3.2. El ajuste se enmarca en un proyecto de investigacion sobre "experiencia imaginada" (imagined-experience), alojado en el repositorio `github.com/patrickamadeus/imagined-experience`, en la rama `repro/srreal`. El objetivo declarado por la nomenclatura es el entrenamiento de agentes para tareas de manipulacion y navegacion en entornos textuales (ALFWorld).

La relevancia de esta ficha es limitada desde el punto de vista de producto: no hay model card descriptiva, no se publican resultados de evaluacion, no consta pipeline declarado y el numero de descargas es cero. Debe tratarse como un artefacto de investigacion reproducible, no como un modelo listo para produccion. El repositorio ocupa 7,2 GB e incluye una carpeta `resume/` con la configuracion exacta de entrenamiento, hashes del dataset y el commit de git, lo que facilita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.2 3B Instruct, no confirmada) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se incluyen GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion por grupos (GQA) y normalizacion RMSNorm, en la variante de 3.606 millones de parametros publicada por Meta. Sobre esa base, el autor aplica un ajuste fino supervisado cuyo detalle exacto no se documenta en la model card. El nombre del checkpoint indica un batch efectivo de 16 con dos pasos de acumulacion (bs16-s2), un brazo experimental denominado MemoSim y una guarda en el paso 1.500 de 5.308.

El entrenamiento se asocia al entorno ALFWorld, un benchmark de agentes textuales que combina tareas de TextWorld con instrucciones en lenguaje natural para manipular objetos y navegar entre habitaciones. El repositorio de codigo referenciado (`imagined-experience`, rama `repro/srreal`) sugiere el uso de tecnicas de "experiencia imaginada", probablemente rollouts sinteticos o trayectorias generadas por el propio modelo para aumentar la senal de entrenamiento. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o alguna innovacion de decodificacion. La carpeta `resume/` contiene la configuracion exacta y los hashes del dataset, pero esos datos no se reproducen en la model card.

## Capacidades

- Generacion de texto y seguimiento de instrucciones: heredadas del modelo base Llama 3.2 3B Instruct.
- Razonamiento multi-paso en entornos textuales: el ajuste sobre ALFWorld apunta a tareas de planificacion y ejecucion de acciones secuenciales.
- Manipulacion de objetos y navegacion en mundos textuales: capacidad objetivo del ajuste, segun la nomenclatura del checkpoint.
- Tool calling / function calling: no confirmado en la informacion disponible; el modelo base lo soporta, pero el ajuste puede haber alterado ese comportamiento.
- Soporte de agentes: orientado a agentes, aunque sin evaluacion publicada que lo respalde.
- Capacidades multilingues: no disponibles; el modelo base es multilingue, pero el ajuste probablemente sesga hacia el ingles de ALFWorld.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el modelo base 3B Instruct no incluye vision.

## Casos de uso

- Reproduccion de experimentos de investigacion en agentes: el checkpoint permite reanudar o comparar el entrenamiento en el paso 1.500 frente a otros brazos experimentales, gracias a la carpeta `resume/` con configuracion, hashes y commit.
- Evaluacion de tecnicas de "experiencia imaginada": util para medir el efecto de rollouts sinteticos en el rendimiento de agentes sobre ALFWorld, comparando con el modelo base sin ajustar.
- Baseline para ajuste fino de agentes en entornos textuales: sirve como punto de partida para quien quiera replicar el pipeline con Llama 3.2 3B y un dataset propio de tareas tipo ALFWorld.
- Estudio de degradacion por sobreajuste a tareas: al ser un checkpoint intermedio, permite analizar como evoluciona la capacidad de instruccion general del modelo base a medida que avanza el entrenamiento especifico.
- Prototipado de agentes ligeros en local: con 3.606 millones de parametros, puede ejecutarse en una GPU de consumo para pruebas de planificacion en entornos simulados, siempre que se acepte la falta de evaluacion publicada.
- Docencia y divulgacion: ejemplo practico de como se nombra y versiona un checkpoint de investigacion (paso, batch, brazo experimental) y de que informacion minima deberia acompanar a un artefacto de este tipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB. No se distribuyen cuantizaciones oficiales, por lo que habria que generarlas a partir de los safetensors.
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- GPU de consumo: cabe en tarjetas con 8 GB o mas en FP16 y en tarjetas con 4-6 GB si se cuantiza, aunque no se han publicado pesos GGUF.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, convirtiendo previamente los safetensors a GGUF si se opta por las dos ultimas.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.1500.5308 | 3.606 M | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigacion, sin evaluacion publicada |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 M (aproximado, variante Instruct) | 128.000 tokens (segun model card de Meta) | llama3.2 | Hugging Face, ampliamente distribuido | Modelo base oficial, con evaluacion publicada |
| Qwen2.5-3B-Instruct | 3.090 M | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face | Alternativa de licencia permisiva y buen rendimiento multilingue |
| Phi-3.5-mini-instruct | 3.820 M | 128.000 tokens | MIT | Hugging Face | Alternativa de Microsoft con contexto largo y licencia permisiva |

## Limitaciones y advertencias

- Ausencia total de evaluacion: no hay benchmarks, ni resultados en ALFWorld, ni comparacion con el modelo base; no se puede afirmar que el ajuste mejore al original.
- Checkpoint intermedio: los pesos corresponden al paso 1.500 de 5.308, por lo que representan un estado no final del entrenamiento.
- Sesgo hacia el dominio de ALFWorld: el ajuste puede degradar el seguimiento de instrucciones general y el multilingueismo del modelo base.
- Riesgo de alucinacion: inherente a los modelos de 3B ajustados sobre tareas sinteticas; sin evaluacion no puede cuantificarse.
- Licencia Llama 3.2 Community License: permite uso comercial con condiciones (umbral de 700 millones de usuarios mensuales, atribucion "Built with Llama", restricciones de uso aceptable); debe revisarse antes de cualquier despliegue.
- Idiomas no documentados: se desconoce el comportamiento fuera del ingles.
- Sin pipeline declarado: la plataforma no identifica la tarea (text-generation u otra), lo que complica el uso directo mediante la Inference API.
- Repositorio de 7,2 GB: incluye pesos y carpeta `resume/`, pero no cuantizaciones ni artefactos ligeros.
- Cero descargas y cero likes: no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.1500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de codigo del proyecto: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Benchmark ALFWorld: https://alfworld.github.io/
