# patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.1000.5234

## Resumen

Este repositorio contiene un checkpoint intermedio de un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. No se trata de un modelo nuevo entrenado desde cero, sino de pesos parciales extraidos en el paso 1.000 de un calendario de entrenamiento de 5.234 pasos, dentro de una ejecucion experimental identificada como NR_RUN=srralfabnomem, con la rama "repro/srreal" del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un experimento relacionado con ALFWorld (entorno de tareas de agente en texto) y con tecnicas de "imagined experience" o world models.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct: un transformer decoder-only de 3.606.752.256 parametros, con licencia Llama 3.2 y pesos en formato safetensors. El repositorio ocupa 7,2 GB e incluye unicamente los pesos, no el estado del optimizador (que permanece en la maquina de entrenamiento). La carpeta `resume/` contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git.

Por su naturaleza de checkpoint intermedio de investigacion, no es un modelo destinado a produccion ni a uso general: es material reproducible para estudiar el efecto de un esquema de entrenamiento concreto sobre un modelo base ya instruido. No se han publicado resultados de benchmarks, idiomas soportados ni detalles del dataset en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (se hereda la del modelo base, no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct, un transformer decoder-only denso con 3.606.752.256 parametros. No se ha modificado la topologia del modelo base; el ajuste fino se aplica sobre los pesos preentrenados e instruidos de Meta. Al ser un modelo denso, no hay parametros activos que reportar ni enrutamiento tipo MoE.

El entrenamiento corresponde a un paso intermedio (paso 1.000 de 5.234) de una ejecucion experimental. El identificador "IWMnomem" y el nombre "imagined-experience" apuntan a un esquema de aprendizaje basado en experiencia imaginada o world models, probablemente en el contexto del benchmark ALFWorld. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO adicionales. El autor indica que los pesos son "weights only" y que el estado del optimizador no se publica, lo que impide reanudar el entrenamiento exactamente desde este checkpoint sin acceso a la maquina original. La carpeta `resume/` contiene la configuracion, hashes de dataset y commit de git, lo que facilita la reproducibilidad del setup.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Llama 3.2 3B Instruct, aunque el ajuste fino parcial puede haber alterado su comportamiento respecto al original.
- Codigo y matematicas: capacidades propias del modelo base, no verificadas en este checkpoint.
- Tool calling / function calling: no confirmado en la informacion disponible; el modelo base lo soporta de forma nativa, pero el ajuste fino puede haberlo modificado.
- Razonamiento multi-paso y agentes: el nombre del experimento (ALFWorld, imagined experience) sugiere un entrenamiento orientado a tareas de agente, pero no se documenta el resultado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles; el modelo base es solo texto.

## Casos de uso

- Reproduccion de experimentos de investigacion: cargar el checkpoint en el paso 1.000 junto con la configuracion de `resume/` para replicar el esquema de entrenamiento y comparar curvas de aprendizaje frente a otros pasos del mismo run.
- Estudio de "imagined experience" en agentes: evaluar como un ajuste fino parcial sobre Llama 3.2 3B afecta al comportamiento en tareas tipo ALFWorld, comparando con el modelo base sin ajustar.
- Analisis de divergencia respecto al modelo base: medir diferencias de perplexity, estilo y adherencia a instrucciones entre este checkpoint y meta-llama/Llama-3.2-3B-Instruct para caracterizar el efecto del entrenamiento.
- Baseline para ablaciones: usar este checkpoint como punto de partida en experimentos que comparen variantes de memoria ("nomem") frente a variantes con memoria en el mismo entorno de agente.
- Docencia y formacion: ilustrar en un curso de aprendizaje por refuerzo o ajuste fino como se publica un checkpoint intermedio con metadatos de reproducibilidad (hashes, commit, configuracion).
- Pruebas de infraestructura de inferencia: validar pipelines de carga de safetensors y despliegue con vLLM o TGI usando un modelo de 3,6B parametros como banco de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV (tipicamente 9-11 GB en total para contexto moderado). En cuantizacion de 8 bits, alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB.
- GPU recomendadas: A100 40GB o H100 para entrenamiento o inferencia en FP16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en FP16.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 (16 GB) e incluso en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversion a GGUF, no incluida en el repo), Ollama (previa conversion), transformers con `AutoModelForCausalLM`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (patrickamadeus) | 3,6B | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigacion |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (segun model card oficial) | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial de Meta |
| Qwen2.5-3B-Instruct | 3,1B | 32K (128K con YaRN) | Apache 2.0 | Hugging Face | Alternativa permisiva de tamano similar |
| Phi-3.5-mini-instruct | 3,8B | 128K | MIT | Hugging Face | Alternativa permisiva con contexto largo |

La comparacion con el modelo base es la mas directa: este checkpoint es una modificacion parcial de Llama-3.2-3B-Instruct y no debe esperarse que iguale su rendimiento general, al estar entrenado solo 1.000 pasos de un calendario especifico y orientado a una tarea concreta.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.000 de 5.234): no representa el modelo final del experimento y su calidad puede ser inferior a la del modelo base en tareas generales.
- No se publican datos de evaluacion, por lo que no hay garantia de comportamiento en ninguna tarea concreta.
- Riesgo de alucinacion: inherente a los modelos de 3B parametros; el ajuste fino parcial no lo mitiga y podria acentuarlo si el dataset de entrenamiento es estrecho.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base Llama 3.2, que no se detallan aqui.
- Limitaciones de contexto e idioma: no disponibles; no se confirma que el ajuste fino preserve la ventana de contexto o el multilingusimo del modelo base.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso (incluida la politica de uso aceptable de Meta) y requisitos de atribucion; revisar antes de cualquier uso comercial.
- No apto para produccion sin evaluacion previa: es material de investigacion con 0 descargas y 0 likes, sin validacion externa.
- El estado del optimizador no esta incluido, por lo que no se puede reanudar el entrenamiento exactamente desde este punto sin acceso a la maquina original.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.1000.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Rama de reproduccion: https://github.com/patrickamadeus/imagined-experience/tree/repro/srreal
- ALFWorld (benchmark de referencia): https://alfworld.github.io/
