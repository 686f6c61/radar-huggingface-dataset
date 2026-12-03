# zimplex/roboturn-pear-rl-task512-curriculum-lr1e6-b32-20261129

## Resumen

Roboturn PEAR-RL curriculum, checkpoint 70, es un export de pesos de un modelo multimodal image-text-to-text construido sobre la familia Qwen3.5 (tag `qwen3_5` en Hugging Face, referido como "Qwen3.8-27B" en la model card). Lo publica el usuario zimplex y no es un modelo final entrenado para uso general, sino un checkpoint intermedio guardado tras el paso de optimizador 70 de una ejecucion de curriculum de 100 pasos. El modelo resuelve una tarea de investigacion muy concreta: servir como instantanea reproducible de un proceso de aprendizaje por refuerzo (PEAR-RL) sobre tareas multi-turno con imagen y texto.

La relevancia de esta ficha es acotada y conviene subrayarla: se trata de un artefacto de entrenamiento, no de un modelo listo para produccion. El autor documenta exhaustivamente hashes, semillas, fingerprints de dataset y resultados de validacion parcial (17/99 y 21/124 exitos), lo que lo convierte en un objeto util para reproducibilidad de experimentos de RL, pero no para despliegues de inferencia general.

El modelo tiene 27.356.728.560 parametros totales (unos 27,36 mil millones), ventana de contexto de 122.880 tokens (8.192 de prompt mas 114.688 de respuesta) y licencia Apache 2.0. El repositorio ocupa 222,6 GB, coherente con pesos en bfloat16/fp16 mas tokenizer y ficheros de configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Qwen3.5, tag `qwen3_5`) |
| Parametros totales | 27.356.728.560 (aprox. 27,36 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 122.880 tokens (8.192 de prompt + 114.688 de respuesta) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards: model-00001-of-00002, model-00002-of-00002) |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repo | 222,6 GB |
| Descargas | 54 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal de la familia Qwen3.5, con entrada image-text-to-text, es decir, acepta imagenes y texto y genera texto. No se detalla en la informacion disponible si emplea atencion lineal, decodificacion especulativa u otras innovaciones; la model card se centra en el proceso de entrenamiento mas que en la arquitectura interna.

El entrenamiento es lo mas documentado: una ejecucion de PEAR-RL (aprendizaje por refuerzo) con curriculum, learning rate 1e-6, 32 grupos de prompt por batch, 8 rollouts por grupo y 30 turnos por episodio. El curriculum abarca 8.791 episodios ordenados tarea/semilla sobre 512 tareas, en tres etapas de 1.235, 1.484 y 6.072 episodios, con `data.shuffle=False` para preservar el orden de entrada. El checkpoint 70 se guardo tras 70 de 100 pasos de optimizador. La validacion nativa uso 223 casos solicitados sobre 157 tareas, temperatura 0,2 y N=1, con 17/99 exitos en held-out y 21/124 en el pool original. Se aportan hashes de fuente, overlay, paquete, fichero de entrenamiento, fingerprint de dataset y run-settings, lo que facilita la reproducibilidad. No se indica si hubo RLHF/DPO adicional ni la composicion exacta del dataset mas alla del recuento de episodios.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text): el pipeline declarado es multimodal.
- Razonamiento multi-turno: el entrenamiento usa 30 turnos por episodio, lo que sugiere capacidad para conversaciones largas y encadenadas.
- Contexto muy largo: ventana de 122.880 tokens, util para documentos extensos o dialogos prolongados.
- Conversacional: el tag `conversational` esta presente y el repo incluye `chat_template.jinja`.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no confirmado explicitamente; el formato de episodios multi-turno es compatible pero no se documenta como capacidad de agente.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (thinking mode, audio): no disponible.

Advertencia: al ser un checkpoint intermedio (paso 70 de 100) con validacion parcial, las capacidades reales pueden ser limitadas o inestables respecto a un modelo final.

## Casos de uso

- Reproduccion de experimentos de RL: el modelo sirve como instantanea verificable (hashes, fingerprints, run-settings) para replicar el entrenamiento PEAR-RL y comparar checkpoints intermedios.
- Investigacion en curriculum learning: permite estudiar el efecto de las tres etapas del curriculum (1.235/1.484/6.072 episodios) sobre el rendimiento en tareas multi-turno.
- Evaluacion de aprendizaje por refuerzo multimodal: util para medir como evoluciona un modelo image-text-to-text a lo largo de los pasos de optimizador, comparando el checkpoint 70 con el estado final.
- Analisis de estabilidad de entrenamiento: los resultados de validacion (17/99 y 21/124) permiten trazar curvas de exito y detectar sobreajuste o colapso en etapas tempranas.
- Base para fine-tuning posterior: al estar en safetensors y transformers, puede cargarse y ajustarse en pipelines de investigacion, aunque no se recomienda para produccion.
- Estudio de contexto largo en tareas visuales: la ventana de 122.880 tokens permite experimentar con documentos e imagenes de gran extension en entornos de laboratorio.

No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni agentes desplegados, dado su caracter de checkpoint intermedio y la ausencia de benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento es la validacion nativa del checkpoint 70: 17/99 exitos en held-out y 21/124 en el pool original, con temperatura 0,2 y N=1, sobre 223 casos solicitados en 157 tareas. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,36 mil millones de parametros en bfloat16/fp16, se requieren aproximadamente 55 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica, 64-80 GB por GPU o reparto multi-GPU.
- Cuantizacion: no se publican versiones GGUF/AWQ/GPTQ; habria que generarlas a partir de los safetensors. En 8 bits, unos 28-30 GB; en 4 bits, unos 15-16 GB, pero no estan disponibles en el repo.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (2x A100 40 GB, 2x RTX 4090 24 GB con tensor parallelism).
- Cabe en consumer GPU: no de forma directa con los pesos publicados; solo tras cuantizacion agresiva (4 bits) en GPUs de 24 GB, con perdida de calidad no evaluada.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI si el modelo es compatible con sus kernels (no confirmado), llama.cpp/Ollama solo tras conversion a GGUF (no disponible).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de la misma categoria ni datos de rendimiento que permitan una comparativa rigurosa. Como referencia de categoria, podria situarse junto a otros transformers multimodales de ~27B parametros, pero no se aportan cifras para contrastar.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 70 de 100), no un modelo final; su calidad puede ser inferior a la del modelo completado.
- Validacion parcial y con N=1: 17/99 y 21/124 exitos no permiten conclusiones robustas sobre capacidad general.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que el rendimiento real es desconocido.
- Idiomas soportados no documentados; riesgo de comportamiento deficiente fuera del idioma o dominio de entrenamiento.
- Riesgo de alucinacion no evaluado; al ser un modelo en entrenamiento, la fidelidad factual no esta garantizada.
- Sesgos conocidos: no documentados; al derivar de Qwen3.5, podria heredar sesgos de los datos base, sin cuantificar.
- Licencia Apache 2.0 permite uso comercial, pero el estado de checkpoint intermedio desaconseja produccion.
- No se ofrecen pesos cuantizados ni garantias de compatibilidad con vLLM, TGI u otros motores.
- El repositorio es grande (222,6 GB) y requiere almacenamiento y ancho de banda considerables.
- La model card incluye hashes y fingerprints, pero no una descripcion de la composicion del dataset ni de posibles filtros de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/zimplex/roboturn-pear-rl-task512-curriculum-lr1e6-b32-20261129
- Repositorio citado en la model card: https://huggingface.co/zimplex/roboturn-pear-rl-task512-curriculum-lr1e6-b32-20261129
- Paper, blog, repos o demos adicionales: no disponible en la informacion proporcionada.
