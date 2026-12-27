# Xylolabs/Ling-3.0-flash-Sante-MLX-6bit

## Resumen

Ling-3.0-flash-Sante-MLX-6bit es una cuantización en 6 bits para MLX del modelo inclusionAI/Ling-3.0-flash-Sante, un modelo de lenguaje especializado en salud derivado de Ling-3.0-flash y desarrollado por inclusionAI. El repositorio lo publica Xylolabs (Jiyong Youn / Xylolabs Inc.) con licencia MIT y pesos en safetensors para la librería MLX de Apple.

El modelo base es un MoE híbrido de 124.000 millones de parámetros totales con 5,1 mil millones activos por token, que combina Kimi Delta Attention (KDA), MLA con puertas y capas MoE dispersas, con un contexto de entrenamiento de hasta 256K tokens. Está orientado a razonamiento médico, investigación sanitaria, deep research y flujos asistidos por herramientas, manteniendo supuestamente las capacidades generales de Ling-3.0-flash.

Esta variante concreta es relevante para desarrolladores en Apple Silicon que necesitan ejecutar localmente un modelo de 124B en 192 GB de memoria unificada: los pesos ocupan 102,04 GB (95,03 GiB) y la cuantización 6-bit con group_size=64 conserva los expertos enrutados en 6 bits, el tronco en Q8 con MLA absorbida y las normas y routers en BF16/F32, con una pérdida media de KL de 0,0168 frente al checkpoint BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido (bailing_hybrid) con Kimi Delta Attention (KDA), MLA con puertas y capas MoE dispersas |
| Parametros totales | 124B |
| Parametros activos | 5,1B por token |
| Longitud de contexto | Hasta 256K tokens (entrenamiento) |
| Tipos de cuantizacion | 6 bits MLX con group_size=64; expertos enrutados en 6 bits, tronco Q8, normas y routers en BF16/F32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (MLX); 102,04 GB / 95,03 GiB |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-flash-Sante emplea una arquitectura bailing_hybrid de tipo MoE que combina Kimi Delta Attention (KDA), atención MLA con puertas (gated MLA) y capas MoE dispersas. Activa 5,1B de 124B parámetros por token, lo que separa la huella de memoria del coste de cómputo por token. El entrenamiento se extiende hasta 256K tokens de contexto, pensado para análisis de documentos largos, síntesis de evidencia e investigación multi-paso.

La cuantización de Xylolabs, según la model card, aplica 6 bits a los expertos enrutados (capas 2 a 41) con group_size=64, deja el tronco en Q8 con MLA absorbida (`embed_q`/`unembed_out`), mantiene normas y routers en BF16/F32 y omite la capa MTP 42 (`num_nextn_predict_layers=0`). No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el material proporcionado.

## Capacidades

- Generación de texto y razonamiento médico: tareas profesionales de salud, razonamiento clínico complejo y conocimiento médico, según la model card.
- Modo de razonamiento nativo: el "thinking mode" está activado por defecto (la model card usa etiquetas think).
- Uso de herramientas (tool calling) mediante frameworks de serving compatibles.
- Flujos de deep research, síntesis de evidencia y análisis de documentos largos gracias al contexto de hasta 256K tokens.
- Colaboración multi-agente y workflows asistidos por herramientas, más allá de la respuesta a preguntas.
- Capacidades generales heredadas de Ling-3.0-flash (el autor indica que se retienen).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Resumen de literatura médica: procesar abstracts y artículos completos dentro de la ventana de 256K tokens para extraer hallazgos, comparar cohortes y resumir evidencia; el modelo está entrenado y orientado a tareas de salud.
- Soporte a revisión clínica documental: asistir a profesionales con borradores de historia clínica o informes a partir de notas estructuradas, siempre con revisión humana cualificada, dado que el modelo no es un dispositivo médico.
- Deep research asistido: encadenar búsquedas y consultas mediante tool calling para sintetizar evidencia en informes con citas, aprovechando el soporte de agentes y razonamiento multi-paso.
- Pipelines de extracción de datos en Apple Silicon: ejecutar cuantización MLX 6-bit en un Mac Studio de 192 GB para prototipar extracción de entidades y clasificación de documentos sanitarios sin infraestructura GPU dedicada.
- Evaluación comparativa de cuantizaciones: usar las métricas KL y Top-1 del autor (KL media 0,0168) para decidir entre las variantes 3-bit, 4-bit, 6-bit y 8-bit según memoria disponible y tolerancia a degradación.
- Sistemas multi-agente de investigación: integrar el modelo como agente especialista en salud dentro de un orquestador, con tool calling para consultar bases de conocimiento o APIs internas.
- Generación de código y scripting de apoyo: aprovechar las capacidades generales heredadas de Ling-3.0-flash para tareas de automatización menores, aunque el foco del modelo es sanitario.

## Benchmarks y rendimiento

La única evaluación publicada en la información disponible es la fidelidad de la cuantización frente al checkpoint BF16 de referencia, medida en NVIDIA H200 sobre WikiText-2, chat y texto reservado:

| Build | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Mean KL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-6bit | 102,04 GB | 0,0044 | 98,24% | 0,0412 | 96,68% | 0,0048 | 97,32% | 0,0168 |

No se han publicado en la información disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) para el modelo base ni para esta cuantización.

## Requisitos de hardware

- Los pesos ocupan 102,04 GB (95,03 GiB), por lo que la inferencia necesita al menos esa cantidad de memoria en Apple Silicon.
- Cabe en un Mac Studio de 192 GB o en un Mac de 128 GB configurando `sudo sysctl iogpu.wired_limit_mb=106496`.
- Otras variantes de la misma familia: MLX 3-bit para 96 GB, MLX 4-bit para 128 GB y MLX 8-bit para 192 GB de memoria.
- GPU consumer: no aplica directamente, ya que el formato MLX está destinado a Apple Silicon; las mediciones de precisión del autor se realizaron en NVIDIA H200.
- Despliegue con `mlx-lm` (`pip install -U mlx-lm`, `mlx_lm.generate`) para MLX; la model card enlaza variantes NVFP4 y GGUF para otros entornos.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-flash-Sante-MLX-6bit (Xylolabs) | 124B totales / 5,1B activos | 256K | MLX safetensors, 6 bits | MIT | Hugging Face (este repo) |
| Ling-3.0-flash-Sante (inclusionAI) | 124B totales / 5,1B activos | 256K | BF16 (upstream) | MIT | Hugging Face, ModelScope, Vercel AI Gateway |
| Ling-3.0-flash (inclusionAI) | No disponible | No disponible | Upstream | MIT (heredada, según model card) | Hugging Face |
| Variantes Xylolabs NVFP4, GGUF, MLX 3/4/8 bits | 124B / 5,1B activos (mismo base) | 256K | NVFP4, GGUF, MLX | MIT | Hugging Face |

## Limitaciones y advertencias

- El modelo base es un modelo de investigación, no un dispositivo médico; sus salidas pueden ser incompletas o incorrectas y no sustituyen el consejo, diagnóstico o tratamiento médico profesional.
- Los usos de alto riesgo exigen revisión humana cualificada, verificación independiente y cumplimiento de normativa de privacidad, seguridad y sanidad aplicable.
- Riesgo de alucinación en tareas clínicas; no se han publicado benchmarks de tareas para cuantificar el rendimiento.
- La cuantización introduce degradación respecto al BF16 (KL media 0,0168, Top-1 del 96,68% en chat), mayor en conversación que en texto genérico.
- Se omite la capa MTP 42 en esta build, de modo que las capacidades de decodificación especulativa nativa del modelo base no están disponibles aquí.
- Idiomas soportados no documentados en la información disponible.
- Restricciones de licencia: MIT, permitida para uso comercial, pero sujeta a las condiciones y avisos de NOTICE y a la licencia del modelo upstream.
- Requiere hardware Apple Silicon con al menos 96-128 GB de memoria unificada, fuera del alcance de equipos convencionales.
- El recuento de parámetros del repositorio no está verificado; las cifras de tamaño provienen de la model card del autor.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-6bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante
- Commit del base: https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante/tree/f74bd27bd26ffc71a50dd847805f8f7666ff0b43
- Ling-3.0-flash: https://huggingface.co/inclusionAI/Ling-3.0-flash
- Variante NVFP4: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-NVFP4
- Variante GGUF: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-GGUF
- Variante MLX-3bit: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-3bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-4bit
- Variante MLX-8bit: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-8bit
- ModelScope: https://www.modelscope.cn/models/inclusionAI/Ling-3.0-flash-Sante
- Vercel AI Gateway: https://vercel.com/ai-gateway/models/ling-3.0-flash-sante
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
