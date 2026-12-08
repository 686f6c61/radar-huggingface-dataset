# sowvard/nathan-le-fol-portfolio-1.5b

## Resumen

Nathan Le Fol Portfolio 1.5B es un ajuste fino mediante LoRA del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario sowvard en Hugging Face. El modelo está especializado en responder preguntas sobre la ficha de conocimientos del portfolio personal de Nathan Le Fol, en francés e inglés, y se presenta como el segundo agente de una comparación experimental frente a un agente RAG sobre el mismo conjunto de preguntas de evaluación.

El ajuste se realizó con rango LoRA 32 durante 4 épocas sobre 1142 pares pregunta-respuesta extraídos de la base de conocimientos del portfolio. El objetivo declarado no es un asistente generalista, sino un banco de pruebas para medir hasta qué punto un modelo pequeño fine-tuneado puede sustituir a una arquitectura RAG en tareas de recuperación de información factual acotada.

Por su tamaño (1.543.714.304 parámetros, aproximadamente 1,5 mil millones) y su licencia Apache 2.0, es un modelo ligero, desplegable en hardware de consumo, pero con un alcance funcional muy restringido al dominio del portfolio. No hay información publicada sobre benchmarks ni métricas de evaluación en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste LoRA sobre Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen2.5-1.5B-Instruct: 32.768 tokens según la documentación del modelo base) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite cuantización estándar a GGUF/AWQ/GPTQ al derivar del base) |
| Idiomas soportados | francés (fr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA fusionado o publicable como adapter; el repo ocupa 6,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención causal estándar, y se ajusta mediante LoRA de rango 32 durante 4 épocas. El conjunto de entrenamiento consta de 1142 pares pregunta-respuesta en francés e inglés, extraídos de la ficha de conocimientos del portfolio de Nathan Le Fol. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de alineación adicionales (RLHF, DPO) más allá del ajuste supervisado implícito en los pares QA.

La innovación técnica declarada es metodológica más que arquitectónica: el autor retiró del conjunto de entrenamiento las preguntas del conjunto de test, de modo que la comparación frente al agente RAG se realiza sobre preguntas no vistas. Esto convierte al modelo en un artefacto de evaluación controlada, no en un producto generalista.

## Capacidades

- Generación de texto conversacional en francés e inglés sobre el dominio del portfolio de Nathan Le Fol.
- Respuesta a preguntas factuales sobre la ficha de conocimientos del portfolio (experiencia, proyectos, formación, etc., según lo que publique dicha ficha).
- Capacidades heredadas del base Qwen2.5-1.5B-Instruct: generación de texto, razonamiento básico, código y matemáticas elementales, aunque no reforzadas por el ajuste.
- Soporte de tool calling y function calling: no confirmado en la model card; el base Qwen2.5-Instruct lo soporta, pero el ajuste LoRA no lo menciona.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas a fr y en según la model card.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Evaluación comparativa RAG vs fine-tuning: el modelo sirve como brazo de control en experimentos que miden si un ajuste LoRA pequeño supera a un pipeline de recuperación documental sobre un corpus factual acotado.
- Asistente de portfolio personal: responde preguntas de visitantes sobre la trayectoria y proyectos de Nathan Le Fol en francés e inglés, sin necesidad de infraestructura de recuperación.
- Demo educativa de LoRA: ejemplo reproducible de ajuste de rango 32 sobre 1142 pares QA para cursos o tutoriales sobre fine-tuning eficiente.
- Prototipado de chatbots de dominio cerrado: base para experimentar con asistentes que solo deben hablar de un tema concreto y comparar su tasa de alucinación frente a RAG.
- Benchmark de alucinación: al no tener búsqueda documental, permite medir empíricamente cuánto inventa un modelo pequeño cuando se le pregunta fuera de su distribución de entrenamiento.
- Despliegue en hardware de consumo: al tener ~1,5B parámetros, puede ejecutarse en GPU de gama media o incluso CPU para demos locales del portfolio.
- Generación de respuestas bilingües fr/en: útil para portfolios o webs personales con audiencia francófona y anglófona.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una comparación planificada frente a un agente RAG sobre un conjunto de preguntas de test, pero no incluye métricas, resultados ni metodología detallada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 4-6 GB en contexto corto).
- VRAM estimada en cuantización 8 bits: ~1,6 GB de pesos; en 4 bits: ~0,8-1 GB de pesos.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, A100 o H100 para despliegues de mayor throughput; cualquier GPU con 6-8 GB basta para fp16 en contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070 y superiores; también en GPUs integradas o CPU con cuantización GGUF.
- Opciones de despliegue: transformers + PEFT (si se carga como adaptador), vLLM, llama.cpp, Ollama y TGI tras convertir a GGUF o fusionar el adaptador.
- Latencia y throughput: no disponibles; al ser un modelo de 1,5B, se espera latencia baja (decenas de tokens por segundo en GPU de consumo), pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Nathan Le Fol Portfolio 1.5B | 1,54B | no disponible (base: 32.768) | Apache 2.0 | LoRA sobre dominio cerrado (portfolio) | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Asistente generalista | Hugging Face, ampliamente usado |
| Qwen2.5-0.5B-Instruct | 0,49B | 32.768 tokens | Apache 2.0 | Asistente generalista ligero | Hugging Face |
| Llama 3.2 1B Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | Asistente generalista | Hugging Face, requiere aceptar licencia |

La comparación relevante es con su propio modelo base: el ajuste LoRA no cambia el tamaño ni el contexto, solo especializa el comportamiento hacia el dominio del portfolio. Frente a alternativas generalistas del mismo orden de magnitud, pierde flexibilidad pero gana (presuntamente) precisión en el dominio acotado, extremo que la model card no cuantifica.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: solo cubre la información publicada en el portfolio de Nathan Le Fol; fuera de ese ámbito su utilidad es marginal.
- Riesgo de alucinación explícitamente reconocido por el autor: al no disponer de búsqueda documental, puede inventar respuestas, y esa es precisamente la variable que el experimento pretende medir.
- Sesgos: no documentados; al derivar de Qwen2.5-1.5B-Instruct, hereda los sesgos del base, no evaluados en esta ficha.
- Idiomas: solo francés e inglés; no se garantiza comportamiento correcto en castellano u otros idiomas.
- Contexto: la model card no especifica la longitud de contexto efectiva tras el ajuste; se asume la del base (32.768 tokens) pero no está confirmado.
- Licencia Apache 2.0: permite uso comercial, pero el contenido factual del portfolio puede estar sujeto a derechos del autor; conviene verificar antes de redistribuir.
- Sin métricas publicadas: no hay benchmarks, evaluación humana ni comparación cuantitativa con el agente RAG, por lo que no puede recomendarse para producción sin evaluación propia.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; el modelo es un artefacto experimental reciente.

## Enlaces

- Hugging Face: https://huggingface.co/sowvard/nathan-le-fol-portfolio-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Documentación de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio Qwen2.5 en GitHub: https://github.com/QwenLM/Qwen2.5
- Paper técnico de Qwen2.5: https://arxiv.org/abs/2412.15115
- PEFT (librería LoRA): https://github.com/huggingface/peft
