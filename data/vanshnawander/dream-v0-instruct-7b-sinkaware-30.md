# vanshnawander/Dream-v0-Instruct-7B-SinkAware-30

## Resumen

Dream-v0-Instruct-7B-SinkAware-30 es un checkpoint derivado de Dream-org/Dream-v0-Instruct-7B, un modelo de lenguaje de difusion (diffusion LM) de 7.615.616.512 parametros, al que se le ha aplicado una poda estructurada del 30 % con patron 3:10. El autor del checkpoint es vanshnawander y el modelo se publica en Hugging Face con codigo personalizado (custom_code) y pesos en formato safetensors.

El modelo base Dream-v0-Instruct-7B pertenece a la familia Dream, desarrollada por Dream-org, que emplea un paradigma de generacion por difusion discreta en lugar de la decodificacion autorregresiva clasica: el modelo parte de una secuencia enmascarada y la desenmascara iterativamente. Este checkpoint concreto anade una tecnica de "sink-aware pruning" (poda consciente de los token sink) que preserva los canales y cabezas de atencion asociados a los token sink durante la poda, con el objetivo de mantener la calidad tras reducir la densidad de pesos.

La relevancia de este checkpoint es experimental: demuestra que es posible podar un modelo de difusion de 7B con un patron semi-estructurado 3:10 sin reentrenamiento completo, calibrando con WikiText-2 (128 secuencias de 2048 tokens, semilla 42), y que los pesos resultantes se pueden recargar y ejecutar con un forward pass correcto. No obstante, se trata de un modelo con 0 descargas y 0 likes en el momento de la consulta, sin licencia ni idiomas declarados, y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion discreta (diffusion LM, familia Dream), con poda estructurada 3:10 y sink-aware |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors sin cuantizar en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (con custom_code, requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

El modelo base Dream-v0-Instruct-7B es un modelo de difusion para texto que genera secuencias mediante desenmascaramiento iterativo: en lugar de predecir el siguiente token de forma autorregresiva, predice tokens enmascarados en paralelo a lo largo de varios pasos de difusion. El checkpoint derivado mantiene esta arquitectura y aplica una poda estructurada del 30 % de los parametros con patron 3:10 (tres pesos conservados por cada diez, en grupos de diez), una poda semi-estructurada compatible con kernels dispersos en GPU.

La poda se realizo con la misma configuracion que los checkpoints LLaDA y Dream Base de la misma coleccion: calibracion con WikiText-2, 128 secuencias de 2048 tokens y semilla 42. La variante "SinkAware" indica que la seleccion de pesos a podar tiene en cuenta los token sink (tokens de atencion con activaciones de magnitud anomala que actuan como sumideros de atencion), de modo que se protegen las estructuras criticas asociadas a ellos. El autor indica que los pesos y el tokenizer se guardaron y verificaron con un forward pass tras la recarga, y que las metricas medidas estan en pruning_statistics.json. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto mediante difusion discreta con desenmascaramiento iterativo.
- Razonamiento y generacion de codigo heredados del modelo base Dream-v0-Instruct-7B (no verificados en este checkpoint podado).
- Seguimiento de instrucciones (variante Instruct del modelo base).
- Capacidad de ejecutar inferencia con transformers.AutoModel.from_pretrained usando trust_remote_code=True.
- No se ha documentado soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion sobre poda de modelos de difusion: el checkpoint sirve como punto de comparacion para estudiar el impacto de la poda 3:10 sink-aware frente a la poda uniforme en modelos de difusion de texto, usando WikiText-2 como conjunto de calibracion y evaluacion.
- Despliegue con menor huella de memoria: al reducir un 30 % los parametros respecto al modelo base de 7.6B, permite probar inferencia en GPUs consumer de 24 GB (por ejemplo, RTX 4090) con cuantizacion adicional, aunque no hay datos de latencia publicados.
- Experimentos de generacion no autorregresiva: util para comparar calidad y diversidad de la generacion por difusion frente a modelos autorregresivos del mismo tamano en tareas de generacion condicionada.
- Prototipado de pipelines de desenmascaramiento iterativo: permite ajustar el numero de pasos de difusion y la estrategia de desenmascaramiento en un modelo mas ligero que el original.
- Evaluacion de robustez de la atencion sink: al preservar explicitamente los token sink durante la poda, es un caso de estudio para medir si esa preservacion reduce la degradacion en tareas de contexto largo.
- Base para fine-tuning ligero: al ser un checkpoint podado y verificado con forward pass, puede servir como inicializacion para experimentos de recuperacion de calidad (distillation o LoRA) sobre el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona que las metricas medidas estan en pruning_statistics.json, pero no se incluyen valores en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 15-16 GB solo para pesos (7.615.616.512 parametros x 2 bytes), mas activaciones y cache de atencion; en la practica se recomienda al menos 24 GB para secuencias largas.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8 GB de pesos; en 4 bits: aproximadamente 4-5 GB de pesos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 con contexto moderado; GPUs consumer de 16 GB solo con cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en fp16 con contexto limitado, y en GPUs de 12-16 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers con trust_remote_code=True (metodo documentado por el autor). No se ha documentado compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de difusion con custom_code, el soporte en esos motores no esta garantizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-v0-Instruct-7B-SinkAware-30 (este) | 7.615.616.512 | no disponible | Diffusion LM podado 30 % (3:10) | no disponible | Hugging Face, 0 descargas |
| Dream-org/Dream-v0-Instruct-7B (base) | ~7.6B | no disponible | Diffusion LM | no disponible en esta ficha | Hugging Face (modelo base oficial) |
| LLaDA (checkpoint podado de la misma coleccion) | no disponible | no disponible | Diffusion LM podado | no disponible | Mencionado en la model card |
| Dream Base (checkpoint podado de la misma coleccion) | no disponible | no disponible | Diffusion LM podado | no disponible | Mencionado en la model card |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento ni de contexto para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Checkpoint experimental con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion por la comunidad.
- La poda del 30 % con patron 3:10 degrada la calidad respecto al modelo base; no se publican metricas que cuantifiquen esa degradacion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar la licencia del modelo base Dream-org/Dream-v0-Instruct-7B antes de cualquier uso.
- Idiomas no declarados: no hay garantia de soporte multilingue.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo personalizado del repositorio; riesgo de seguridad en entornos no confiables.
- Al ser un modelo de difusion, la generacion no es autorregresiva y puede presentar incoherencias locales o repeticiones segun el numero de pasos de desenmascaramiento.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones de fidelidad publicadas.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificar la configuracion del modelo base.
- Soporte limitado en motores de inferencia habituales (vLLM, llama.cpp, Ollama) no confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-SinkAware-30
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Instruct-7B
- Revision del modelo base citada en la model card: commit 05334cb9faaf763692dcf9d8737c642be2b2a6ae
