# PLEXVOICE/hyperplex_base_qwen35

## Resumen

Hyperplex base Qwen35 es un modelo derivado de Qwen/Qwen3.5-35B-A3B al que se le ha sustituido el tokenizador original por el del modelo fishaudio/drama-3. Lo publica el usuario PLEXVOICE en Hugging Face y su proposito principal es servir como base para flujos de trabajo que requieren el vocabulario y el esquema de tokenizacion de Drama 3 sobre la arquitectura y los pesos de un modelo Qwen 3.5 de tipo MoE. El repositorio contiene pesos en formato safetensors con 35.968.075.632 parametros totales y un tamano de 72 GB.

La relevancia de este modelo es acotada: no se trata de un modelo entrenado desde cero ni de un ajuste fino con datos propios, sino de una conversion de tokenizador documentada en la model card mediante argumentos de linea de comandos. La model card indica que la plantilla de chat efectiva es la de Qwen y que se parte del commit 2508b2437e382c605eb0fc52b83f5545960f6b4a de Qwen3.5-35B-A3B y del commit 78e5ab79e49aa9a25abe8799eff2c4d73a1c3216 de drama-3.

No se dispone de informacion publicada sobre licencia, idiomas soportados, pipeline de inferencia ni resultados de evaluacion. Cualquier uso en produccion deberia partir de la verificacion directa de los pesos y de la licencia del modelo base Qwen3.5-35B-A3B, ya que la ficha del repositorio no la declara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (tag de Hugging Face); detalles no disponibles |
| Parametros totales | 35.968.075.632 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El tag qwen3_5_moe indica que el modelo base Qwen3.5-35B-A3B emplea una arquitectura de mezcla de expertos (MoE). El repositorio no documenta el numero de expertos, el numero de parametros activos por token, la longitud de contexto nativa ni la composicion del dataset de entrenamiento. Tampoco se indica si el modelo base paso por fases de RLHF, DPO u otro tipo de alineamiento.

La unica intervencion documentada es la sustitucion del tokenizador: se toma el vocabulario de fishaudio/drama-3 y se aplica sobre los pesos de Qwen3.5-35B-A3B, manteniendo la plantilla de chat de Qwen (effective_chat_template: qwen). La model card registra los argumentos de la conversion, incluidos --qwen, --drama, --output y --chat-template, pero no detalla el proceso de remapeo de embeddings ni si se realizo algun ajuste posterior para realinear la capa de entrada con el nuevo vocabulario. Esta ausencia de informacion es un caveat tecnico importante: un cambio de tokenizador sin reentrenamiento de los embeddings puede degradar la calidad de generacion.

## Capacidades

- Generacion de texto: heredada del modelo base Qwen3.5-35B-A3B, sujeta a la calidad del remapeo de embeddings tras el cambio de tokenizador.
- Razonamiento y matematicas: no verificadas en este repositorio; dependen del modelo base.
- Generacion de codigo: no verificada en este repositorio; depende del modelo base.
- Tool calling y function calling: no documentado; la plantilla de chat es la de Qwen, lo que en principio permitiria el mismo esquema que el modelo base, pero no hay confirmacion.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.
- Tokenizacion Drama 3: capacidad diferencial del repositorio, orientada a pipelines que esperan el vocabulario de fishaudio/drama-3.

## Casos de uso

- Investigacion sobre tokenizadores alternativos: el modelo permite estudiar como afecta el vocabulario de Drama 3 al rendimiento de un MoE de 36.000 millones de parametros, comparando con el Qwen3.5-35B-A3B original en las mismas tareas.
- Experimentos de adaptacion de vocabulario: sirve como punto de partida para reentrenar la capa de embeddings y evaluar la recuperacion de calidad tras un cambio de tokenizador.
- Pipelines que requieren el tokenizador Drama 3: si un sistema ya esta construido alrededor de ese vocabulario (por ejemplo, para TTS o procesamiento de audio con fishaudio), este repositorio ofrece pesos compatibles con ese esquema.
- Evaluacion de robustez de modelos derivados: util para medir cuanto se degrada un modelo al sustituir su tokenizador sin ajuste adicional, con el modelo original como referencia.
- Prototipado interno de asistentes conversacionales: la plantilla de chat de Qwen permite montar un chat basico, siempre que se valide la calidad de las respuestas antes de usarlo.
- Base para ajuste fino supervisado: al ser un checkpoint base con pesos safetensors, puede servir de inicializacion para SFT o LoRA en dominios concretos, asumiendo el coste de realinear los embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 72 GB solo para pesos, mas overhead de activaciones y cache KV; se necesitan multiples GPU de 80 GB (por ejemplo, 2x A100 80GB o 2x H100 80GB) o una configuracion con offloading.
- Cuantizacion a 8 bits: en torno a 36-40 GB de pesos, viable en una A100 80GB o H100 80GB con margen para contexto.
- Cuantizacion a 4 bits: en torno a 18-22 GB de pesos, potencialmente ejecutable en una RTX 4090 de 24 GB o en una RTX 3090 de 24 GB, con contexto limitado.
- GPU recomendadas: A100 80GB, H100 80GB, H200 para despliegue en produccion; RTX 4090 o RTX 3090 solo en cuantizacion agresiva y con contexto reducido.
- Opciones de despliegue: al ser un MoE con pesos safetensors, los candidatos naturales son vLLM, TGI y SGLang; llama.cpp y Ollama requeririan conversion a GGUF, que no se distribuye en el repositorio.
- Latencia y throughput: no disponibles; dependen del numero de parametros activos, que no se ha publicado.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PLEXVOICE/hyperplex_base_qwen35 | 35.968.075.632 | no disponible | no disponible | Hugging Face, safetensors |
| Qwen/Qwen3.5-35B-A3B (modelo base) | no disponible en esta informacion | no disponible | no disponible | Hugging Face |
| fishaudio/drama-3 (origen del tokenizador) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de parametros activos para establecer una comparacion cuantitativa con alternativas de la misma categoria. La comparacion mas directa es con el propio Qwen3.5-35B-A3B, del que este repositorio solo difiere en el tokenizador.

## Limitaciones y advertencias

- Cambio de tokenizador sin evidencia de reentrenamiento de embeddings: la sustitucion del vocabulario puede degradar la calidad de generacion si la capa de entrada no se ha realineado; el repositorio no documenta este paso.
- Licencia no declarada: no se puede confirmar el uso comercial; debe verificarse la licencia de Qwen/Qwen3.5-35B-A3B y de fishaudio/drama-3 antes de cualquier despliegue.
- Idiomas no declarados: no hay garantia de cobertura multilingue en este checkpoint concreto.
- Riesgo de alucinacion: inherente a los modelos generativos de esta escala; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos: no documentados; se heredan del modelo base y de los datos de entrenamiento originales.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validacion por parte de la comunidad.
- Sin pipeline declarado: la integracion con librerias de inferencia no esta garantizada y puede requerir configuracion manual.
- Fecha de creacion futura (2026-12-11): conviene verificar la integridad y procedencia de los pesos antes de usarlos en produccion.
- Contexto maximo desconocido: no se puede planificar el uso con documentos largos sin consultar la configuracion del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PLEXVOICE/hyperplex_base_qwen35
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Tokenizador de origen: https://huggingface.co/fishaudio/drama-3
