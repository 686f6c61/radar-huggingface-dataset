# we-dream/posttrain-g1-latent-10kh

## Resumen

we-dream/posttrain-g1-latent-10kh es un modelo de tipo vision-language-action (VLA) orientado a robótica, desarrollado por el equipo we-dream. Se trata de un ajuste fino (post-training) del modelo base we-dream/pretrain-latent-10kh, especializado en control del robot humanoide Unitree G1 dentro del marco de trabajo "world-action-model" del proyecto Sonic. El modelo resuelve el problema de traducir instrucciones en lenguaje natural e información visual en acciones motrices de bajo nivel para un robot humanoide concreto, lo que lo sitúa en la intersección entre modelos fundacionales multimodales y políticas de control robótico.

Con aproximadamente 22.900 millones de parámetros en formato safetensors y un repositorio de 45,8 GB, el modelo se distribuye bajo licencia MIT pero con acceso restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de la descarga. La información pública disponible es limitada: no se detallan la arquitectura interna, la longitud de contexto, los datos de entrenamiento ni resultados de benchmarks. Esta ficha refleja exclusivamente lo que puede verificarse a partir de los metadatos publicados.

El interés actual del modelo radica en su carácter de política VLA post-entrenada para un hardware específico (Unitree G1), un nicho en el que escasean los pesos abiertos y en el que la mayoría de los sistemas son propietarios. Su licencia MIT facilita la experimentación académica, aunque la naturaleza gated del repositorio y la ausencia de documentación técnica pública limitan de momento su reproducibilidad.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo VLA / world-action-model; detalles internos no publicados) |
| Parametros totales | 22.924.447.619 (~22,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información técnica sobre la arquitectura interna del modelo. Por las etiquetas del repositorio (vla, robotics, world-action-model, unitree-g1, sonic) cabe inferir que se trata de un modelo vision-language-action que combina un codificador visual con un backbone de lenguaje y un cabezal de acciones, entrenado para producir comandos motrices del robot humanoide Unitree G1. No obstante, no se especifican el tipo de transformer, el número de capas, la dimensionalidad, el mecanismo de atención ni la resolución o frecuencia de las observaciones visuales.

Respecto al entrenamiento, el modelo es un post-training del checkpoint we-dream/pretrain-latent-10kh, y el repositorio referencia el dataset we-dream/g1-post-training-dataset. No se detallan el número de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o aprendizaje por imitación. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. Toda esta información debe considerarse no disponible.

## Capacidades

- Control de robot humanoide: genera acciones motrices para el Unitree G1 a partir de observaciones e instrucciones, según la etiqueta robotics y el pipeline declarado.
- Percepción visual integrada: el carácter VLA implica procesamiento conjunto de imágenes y lenguaje, aunque no se detallan modalidades exactas (RGB, profundidad, propriocepción).
- Seguimiento de instrucciones en lenguaje natural: el modelo está diseñado para traducir comandos textuales en comportamiento motor.
- Post-training específico de tarea: el ajuste sobre el modelo base sugiere especialización en las tareas del dataset g1-post-training-dataset.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (thinking mode, audio, etc.): no disponibles.

## Casos de uso

- Investigación en manipulación con humanoides: usar el modelo como política de referencia para el Unitree G1 en laboratorios que dispongan de este hardware, comparando el post-training frente al modelo base pretrain-latent-10kh.
- Evaluación de políticas VLA en entornos simulados: integrar los pesos en simuladores compatibles con Unitree G1 para medir transferencia sim-to-real antes de desplegar en el robot físico.
- Reproducción de experimentos del proyecto Sonic: el repositorio y el dataset asociado permiten reconstruir el pipeline de post-training y analizar el efecto del ajuste fino sobre el checkpoint base.
- Docencia y formación en robótica: emplear el modelo como ejemplo didáctico de arquitectura VLA y de flujo pretraining-post-training en un caso real de humanoide.
- Benchmarking interno de políticas de control: servir de baseline frente a políticas entrenadas por refuerzo o imitación en tareas del dataset g1-post-training-dataset.
- Prototipado de asistentes robóticos de laboratorio: experimentar con instrucciones en inglés para tareas acotadas del G1, siempre en entornos controlados y con supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~22,9 mil millones de parámetros, en FP16 se requieren aproximadamente 46 GB de VRAM solo para los pesos; en BF16, un valor similar. En cuantización de 8 bits, en torno a 23 GB; en 4 bits, alrededor de 12-13 GB, aunque no se documentan variantes cuantizadas oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs con 48 GB o más para FP16 sin offloading. Para cuantización de 8 bits, una RTX 4090 (24 GB) podría ser suficiente en teoría, pero no hay soporte documentado.
- ¿Cabe en GPU de consumo? En FP16 no cabe en ninguna GPU de consumo actual. En cuantizaciones agresivas (4 bits) podría caber en una RTX 4090 o RTX 3090, pero sin garantías de que el pipeline robótico lo soporte.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. Al ser un modelo de robótica con cabezal de acciones, el despliegue requeriría presumiblemente un runtime específico del proyecto Sonic, no disponible públicamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa. Los modelos VLA abiertos para humanoides son escasos y no se han proporcionado datos de benchmarks ni de arquitectura de este modelo que permitan confrontarlos con alternativas como OpenVLA o RT-2. Se indica, por tanto, no disponible.

| Modelo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| we-dream/posttrain-g1-latent-10kh | ~22,9 mil millones | no disponible | MIT | gated |
| Alternativas VLA abiertas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Documentación técnica ausente: no se publican arquitectura, contexto, datos de entrenamiento ni benchmarks, lo que impide evaluar su calidad de forma independiente.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que puede retrasar o impedir la descarga según el criterio del autor.
- Especificidad de hardware: el modelo está post-entrenado para el Unitree G1; su uso en otros robots o en tareas genéricas de visión-lenguaje no está garantizado.
- Idioma: solo se declara inglés, por lo que las instrucciones en castellano no están soportadas oficialmente.
- Riesgo de alucinación y acciones erráticas: en un modelo de control motor, los errores no se limitan a texto incorrecto, sino a movimientos potencialmente peligrosos; se requiere supervisión humana y protocolos de parada de emergencia.
- Sesgos: no disponibles, pero al entrenarse sobre un dataset específico de un robot concreto, probablemente herede los sesgos de distribución de dicho dataset.
- Licencia MIT: permite uso comercial, pero debe verificarse la licencia de los datos y del modelo base, así como las condiciones adicionales del acceso gated.
- Producción: sin información sobre latencia, robustez o seguridad, no se recomienda su uso en entornos reales sin una validación exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/we-dream/posttrain-g1-latent-10kh
- Modelo base: https://huggingface.co/we-dream/pretrain-latent-10kh
- Dataset de post-training: https://huggingface.co/datasets/we-dream/g1-post-training-dataset
- Paper, blog, repositorio o demo del proyecto Sonic: no disponible en la información proporcionada.
