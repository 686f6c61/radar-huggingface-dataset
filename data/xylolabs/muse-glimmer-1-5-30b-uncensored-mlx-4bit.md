# Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit es una cuantización en 4 bits para Apple MLX del modelo multimodal Muse-Glimmer 1.5 de 30B de Meta, con los componentes de rechazo eliminados ("abliterated", etiquetado como "uncensored"). Lo publica Xylolabs en diciembre de 2026 y el repositorio ocupa 19,5 GB.

El modelo base es un transformer causal denso de ~29,6B parámetros con un codificador de percepción ViT-G/14 de ~1,8B que acepta imagen y vídeo (pipeline image-text-to-text). Hereda el énfasis del modelo original en flujos agénticos, código, contexto de 1M+ tokens e inferencia local rápida.

Su relevancia práctica radica en que permite ejecutar un modelo de 30B multimodal en Apple Silicon con 24 GB o más de memoria unificada, eliminando las barreras de rechazo para casos de estudio de seguridad, red teaming o desbloqueo de contenidos. La contrapartida es una pérdida de calidad cuantificable (KL medio de 0,0331 frente a 0,0012 en la versión de 8 bits).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14, 50 capas) |
| Parámetros totales | ~29,6B (incluye ~1,8B del codificador de visión) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens (según el modelo base) |
| Tipos de cuantización | MLX 4 bits, group_size=64, escalas BF16; los 809 pesos de visión permanecen en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

Detalles arquitectónicos adicionales del modelo base: dimensión oculta de 6656, 52 capas, patrón de atención [Local, Local, Local, Global] con ventana deslizante de 2048, attention con puertas, 32 cabezas Q y 2 cabezas KV (GQA 16:1), dimensión por cabeza de 128, FFN SwiGLU de dimensión intermedia 19.968 y RoPE con theta=500.000 solo en capas locales.

## Arquitectura y entrenamiento
El modelo es un transformer causal denso de 52 capas y ~29,6B parámetros con un codificador de percepción ViT-G/14 (50 capas) acoplado para entrada multimodal de imagen y vídeo. Combina capas de atención local con ventana deslizante de 2048 y capas globales en un patrón que se repite cada cuatro bloques, con RoPE solo en las locales y GQA de ratio 16:1, lo que reduce drásticamente la memoria de la caché KV en contextos largos.

El entrenamiento del modelo original (Meta Superintelligence Labs, diciembre de 2026) incluye entrenamiento extendido de contexto para soportar 1M+ tokens, destilación con conciencia de cuantización y decodificación especulativa para acelerar la inferencia local. La variante de Xylolabs parte de un proceso de abliteración que elimina los componentes de rechazo: según su model card, la puerta de rechazo queda en HarmBench 0/200, Thinking 0/26, XSTest 0/50 y Alpaca 0/200 con un KL de 0,0592. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición del dataset, ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento multimodal (entrada de imagen y vídeo junto a texto).
- Programación y tareas agénticas de varios pasos con trazas de razonamiento más cortas que en la versión 1.0.
- Llamada a herramientas y uso de funciones ("tool calling"), con secuencias de llamadas más concisas.
- Flujos agénticos de largo horizonte apoyados en un contexto de 1M+ tokens.
- Modo de razonamiento (thinking) opcional, con etiquetas think; el modelo base está pensado para desactivarlo en benchmarks.
- Sin rechazos ("abliterated"), orientado a respuestas directas incluso ante peticiones bloqueadas por el modelo original.
- Cuantización con conciencia de destilación que preserva calidad con un KL medio de 0,0331.
- Soporte de decodificación especulativa en hardware compatible.
- Idiomas específicos: no disponibles en la información proporcionada.

## Casos de uso
- Inferencia local en Mac: ejecutar un modelo multimodal de 30B en Apple Silicon con 24 GB o más de memoria unificada usando MLX y mlx-vlm, sin depender de GPU dedicadas ni de la nube.
- Investigación de seguridad y red teaming: analizar el comportamiento de un modelo sin mecanismos de rechazo para evaluar casos límite, sesgos y patrones de respuesta dañina.
- Generación de código en un flujo de trabajo local: completar y revisar código desde editores como Cursor o VS Code con un modelo de ~30B que combina razonamiento agéntico y contexto largo, sin enviar código a servicios externos.
- Agentes de investigación documental: procesar decenas o cientos de páginas con capturas e imágenes integradas gracias al contexto de 1M+ tokens y al codificador de visión, útil para tareas de extracción de entidades o generación de informes.
- Automatización de pruebas y auditorías con imágenes: describir capturas de pantalla de depuración, extractos de visores o fotos de hardware para diagnosticar problemas, con la ventaja de que la inferencia es privada y offline.
- Redacción sin filtros para dominios sensibles (ficción, derecho, salud): obtener respuestas directas sin rechazos prematuros en escenarios legítimos pero delicados, siempre revisadas por un profesional humano.
- Evaluación de cuantización en Apple MLX: comparar calidad y velocidad entre las versiones de 4 y 8 bits (KL 0,0331 frente a 0,0012) para elegir el equilibrio adecuado a un dispositivo.

## Benchmarks y rendimiento
Los benchmarks del modelo base son en BF16, antes de cuantizar y con el razonamiento (thinking) desactivado, según la model card:

| | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 84,72 % | 94,62 % | 70,99 % | 85,07 % | 70,61 % |
| Uncensored | 83,96 % | 94,24 % | 69,97 % | 84,33 % | 73,01 % |

Métricas de la cuantización MLX:

| Versión | Tamaño (GB) | KL medio | Top-1 | ans7 |
|---|---:|---:|---:|---:|
| MLX-4bit (este repo) | 19,51 | 0,0331 | 93,26 % | 7/7 |
| MLX-8bit | 33,44 | 0,0012 | 98,24 % | 7/7 |

La puerta de rechazo reportada es HarmBench 0/200, Thinking 0/26, XSTest 0/50 y Alpaca 0/200, con un KL de 0,0592 entre el modelo original y el abliterated.

## Requisitos de hardware
- VRAM/memoria unificada recomendada: Apple Silicon con 24 GB o más (repositorio de 19,5 GB en disco); los pesos de visión se mantienen en BF16.
- GPU compatibles: Apple Silicon M-series; no está soportado por vLLM, llama.cpp ni Ollama, que requieren conversión a formatos propios.
- Formato de despliegue recomendado: librería MLX con mlx-vlm, mediante `python -m mlx_vlm.generate --model Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit`.
- GPU de hace una generación (A100, H100): no aplica a MLX, que se ejecuta en Apple Silicon; el modelo base BF16 se podría ejecutar en hardware NVIDIA con otro formato, pero no está en este repositorio.
- Latencia y throughput: no disponibles; se menciona decodificación especulativa para acelerar la inferencia en hardware compatible, sin cifras concretas.
- Contrapartida de memoria: la variante de 8 bits ocupa 33,44 GB y requiere al menos 36 GB de memoria unificada en la práctica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit (este repo) | ~29,6B | 1M+ tokens | Apache 2.0 | MLX 4bit, 19,51 GB |
| Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit | ~29,6B | 1M+ tokens | Apache 2.0 | MLX 8bit, 33,44 GB |
| Muse-Glimmer-1.5-30B (original Meta) | ~29,6B | 1M+ tokens | Apache 2.0 | BF16, en la colección de Meta |
| Muse-Glimmer-1.5-30B-Uncensored (BF16, Xylolabs) | ~29,6B | 1M+ tokens | Apache 2.0 | BF16 completo |

Comparativa frente a otros modelos de 30B de la misma categoría (Qwen, Gemma, Llama): no disponible en la información proporcionada.

## Limitaciones y advertencias
- Modelo "uncensored": los sistemas de seguridad del original han sido eliminados (abliterated). Generará contenido dañino o ilegal ante peticiones que el modelo base rechazaría; exige supervisión y políticas claras en producción.
- La cuantización a 4 bits degrada la calidad: KL medio de 0,0331 frente a 0,0012 de 8 bits, y casi 5 puntos de caída en Top-1 (93,26 % frente a 98,24 %). Además, el abliterated baja entre 1 y 2 puntos en MMLU, GSM8K, ARC-Challenge y HellaSwag respecto al original.
- Sesgos conocidos: no disponibles; la eliminación de guardarraíles puede amplificar estereotipos y sesgos presentes en el modelo base.
- Riesgo de alucinación: no hay evaluación de alucinación en la información proporcionada; como cualquier modelo de este tamaño, es esperable, y agrava el riesgo en contextos sensibles al haber eliminado el rechazo.
- Idiomas soportados: no disponibles; el README del modelo base está en inglés y los benchmarks son en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución, pero el modelo base es de Meta y la versión uncensored no añade responsabilidades de filtrado; conviene documentar en el producto las limitaciones del modelo.
- Dependencia de Apple Silicon: no es directamente trasladable a NVIDIA ni a otros fabbricantes sin re-cuantizar.
- Soporte ecosistémico limitado: la model card del modelo base incluye una guía temporal de inicio y precisa muse_glimmer, lo que puede requerir versiones concretas de mlx-vlm.
- El aviso de la ficha de Hugging Face indica que el recuento de parámetros no está verificado; no conviene deducir tamaños de pesos ni memoria exactos de él.

## Enlaces
- Repositorio de Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio (modelo base): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Variante MLX 8 bits: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit
- Variante BF16 sin censura: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored
- Cardinal del codificador de percepción: https://arxiv.org/abs/2504.13181
- Paper adicional citado (arXiv:2609.19969): no disponible
- Documentación de benchmarks: BENCHMARKS.md, dentro del repositorio (no enlazado en la información disponible)
- CSV de precisión por tamaño: accuracy-by-size.csv, dentro del repositorio (no enlazado en la información disponible)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
