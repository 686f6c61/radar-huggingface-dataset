# Xylolabs/Ling-3.0-flash-Sante-MLX-4bit

## Resumen
Ling-3.0-flash-Sante-MLX-4bit es una cuantificación en 4 bits para Apple MLX de Ling-3.0-flash-Sante, un modelo de lenguaje especializado en salud desarrollado por inclusionAI (Ant Group) sobre Ling-3.0-flash. Emplea una arquitectura híbrida lineal-MoE que combina Kimi Delta Attention (KDA), MLA con compuertas y capas MoE dispersas, con 124.000 millones de parámetros totales y 5,1.000 millones activos por token. La ventana de contexto nativa de entrenamiento alcanza los 256.000 tokens.

El modelo original está orientado a razonamiento médico, investigación sanitaria, deep research y flujos con herramientas, manteniendo las capacidades generales de Ling-3.0-flash. Esta variante de Xylolabs cuantiza los expertos enrutados (capas 2 a 41) a 4 bits (group_size=64) mientras mantiene el tronco en Q8 y las normas y routers en BF16/F32. El resultado ocupa 71,84 GB (66,91 GiB) y requiere un Mac de 96 a 128 GB de memoria unificada, lo que permite ejecutar en local un MoE de 124B.

Es relevante porque demuestra que un modelo especializado de gran tamaño con capacidad de razonamiento y uso de herramientas puede desplegarse en hardware Apple Silicon, manteniendo alta fidelidad frente al checkpoint original BF16 (KL medio de 0,0296 y Top-1 del 96,74% en WikiText-2). No obstante, es un modelo de investigación, no un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido lineal-MoE (Kimi Delta Attention, MLA con compuertas, capas MoE dispersas) |
| Parametros totales | 124.000 millones |
| Parametros activos | 5.100 millones por token |
| Longitud de contexto | 256K tokens (entrenamiento) |
| Tipos de cuantizacion | 4 bits MLX (group_size=64); expertos enrutados 4 bits, tronco Q8, normas y routers BF16/F32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (repo de 71,9 GB; pesos de 71,84 GB) |

## Arquitectura y entrenamiento
La arquitectura combina Kimi Delta Attention (atención lineal), MLA con compuertas (atención multi-cabeza latente con "embed_q"/"unembed_out" absorbidos) y capas MoE dispersas. Esta mezcla permite activar únicamente 5,1B de los 124B parámetros por token, lo que reduce el coste computacional manteniendo la capacidad total del modelo. El entrenamiento de Ling-3.0-flash-Sante se extiende hasta 256K tokens de contexto, lo que habilita análisis de documentos largos y síntesis de evidencia.

El modelo base incorpora modo de razonamiento activado por defecto (etiquetas think) y soporte de tool calling a través de frameworks de servicio compatibles. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicaron etapas de RLHF o DPO. La cuantización de Xylolabs no altera la arquitectura: los expertos enrutados (capas 2 a 41) se comprimen a 4 bits y el resto del tronco se mantiene en Q8, con normas y routers en BF16/F32 para preservar estabilidad numérica. El drafter MTP no se incluye porque mlx-lm no lo carga.

## Capacidades
- Generación de texto conversacional y razonamiento complejo, con modo de razonamiento habilitado por defecto (etiquetas think).
- Conocimiento y razonamiento médico especializado: tareas profesionales sanitarias, razonamiento clínico y seguridad en salud.
- Análisis de documentos largos y síntesis de evidencia gracias a la ventana de 256K tokens.
- Deep research y flujos de trabajo asistidos por herramientas (tool calling / function calling mediante frameworks compatibles).
- Colaboración multiagente y razonamiento multi-paso.
- Capacidades generales heredadas de Ling-3.0-flash (generación de texto general, seguimiento de instrucciones).
- Capacidades multilingües: no disponible.

## Casos de uso
- Síntesis de evidencia clínica: el modelo puede procesar informes de ensayos clínicos y artículos extensos de hasta 256K tokens para resumir hallazgos y generar comparativas de evidencia, aprovechando su entrenamiento específico en razonamiento médico.
- Asistente de documentación clínica: transcripción o notas de consulta convertidas en resúmenes estructurados, con soporte de conversación multiturno y contexto largo para mantener el historial del paciente (siempre con revisión humana).
- Soporte a investigación sanitaria: revisión bibliográfica automatizada y extracción de datos de guías clínicas mediante tool calling para consultar bases de datos externas.
- Generación de borradores de respuestas para equipos médicos: el modelo redacta borradores de informes o comunicaciones técnicas que un profesional revisa y valida, reduciendo tiempo de redacción.
- Procesamiento de reclamaciones y codificación médica: extracción de códigos y entidades de registros largos con contexto de 256K tokens, integrado en pipelines de back-office con supervisión.
- Investigación en IA médica en Mac: investigadores que necesiten ejecutar inferencias locales de un MoE de 124B en Apple Silicon pueden usar esta cuantización MLX para experimentos de evaluación sin depender de GPU NVIDIA.
- Asistente en flujos multiagente sanitarios: integración en sistemas donde agentes delegan tareas de recuperación y síntesis de información médica mediante tool calling.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card del autor de la cuantización solo reporta métricas de fidelidad frente al checkpoint BF16 original, medidas en NVIDIA H200:

| Build | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Mean KL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-4bit | 71,84 GB | 0,0132 | 96,74% | 0,0683 | 94,64% | 0,0072 | 96,23% | 0,0296 |

Estos datos indican la fidelidad de la cuantización respecto al modelo original, no el rendimiento absoluto del modelo en tareas. No hay comparativas publicadas con modelos similares en la información disponible.

## Requisitos de hardware
- Memoria: los pesos ocupan 71,84 GB (66,91 GiB) y necesitan un Mac con 96 a 128 GB de memoria unificada.
- Tiers hermanos: MLX-3bit cabe en 96 GB, MLX-6bit en 128 a 192 GB y MLX-8bit en 192 GB. Existen también versiones NVFP4 y GGUF.
- GPU recomendadas: Apple Silicon de memoria unificada alta (M2 Ultra/M3 Ultra con 96-192 GB). Para la medición de fidelidad se usó NVIDIA H200, pero esta build MLX está pensada para Apple Silicon; no se indica compatibilidad con GPU NVIDIA para este formato concreto.
- Opciones de despliegue: mlx-lm (librería oficial para esta build), con comando `mlx_lm.generate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante; sí existen formatos alternativos (GGUF) para otros entornos.
- Latencia y throughput: no disponibles.
- El drafter MTP no está incluido, por lo que no se dispone de decodificación especulativa en esta build.

## Comparativa con modelos similares
No hay datos de benchmarks ni de modelos comparables publicados en la información disponible. La única referencia interna es la comparación de tamaño y fidelidad entre los distintos tiers de cuantización del propio proyecto:

| Variante | Tamaño | Memoria requerida (Mac) | Disponible |
|---|---|---|---|
| MLX-3bit | No disponible | 96 GB | Sí |
| MLX-4bit (esta) | 71,84 GB | 96-128 GB | Sí |
| MLX-6bit | No disponible | 128-192 GB | Sí |
| MLX-8bit | No disponible | 192 GB | Sí |
| NVFP4 | No disponible | No disponible | Sí |
| GGUF | No disponible | No disponible | Sí |

## Limitaciones y advertencias
- El modelo es de investigación, no un dispositivo médico: sus salidas pueden ser incompletas o incorrectas y no sustituyen el consejo, diagnóstico o tratamiento profesional. Todo uso de alto riesgo exige revisión humana cualificada, verificación independiente y cumplimiento de normativa sanitaria y de privacidad.
- Riesgo de alucinación inherente a un modelo de lenguaje; mayor gravedad en contexto sanitario.
- Sesgos conocidos: no disponibles (idiomas soportados no disponibles, lo que impide evaluar cobertura lingüística más allá de lo indicado).
- Licencia MIT: permite uso comercial, pero cualquier despliegue sanitario debe cumplir además la normativa aplicable (RGPD, normativa de dispositivos médicos), dado el aviso del autor.
- La cuantización 4 bits introduce degradación menor (Mean KL 0,0296 frente al original) y puede afectar a tareas sensibles; conviene validar en el caso de uso concreto.
- No incluye el drafter MTP, por lo que la decodificación especulativa del modelo original no está disponible en esta build.
- Requiere hardware Apple Silicon de gama alta (96-128 GB), lo que limita su despliegue en comparación con versiones GGUF o NVFP4.
- Recuento de descargas bajo (114) y sin likes: proyecto reciente (creado el 27-12-2026) con poca validación comunitaria.

## Enlaces
- Repo Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-4bit
- Repo Hugging Face del base (inclusionAI/Ling-3.0-flash-Sante): https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante
- Checkpoint upstream concreto: https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante/tree/f74bd27bd26ffc71a50dd847805f8f7666ff0b43
- Ling-3.0-flash (modelo base del upstream): https://huggingface.co/inclusionAI/Ling-3.0-flash
- ModelScope: https://www.modelscope.cn/models/inclusionAI/Ling-3.0-flash-Sante
- Vercel AI Gateway: https://vercel.com/ai-gateway/models/ling-3.0-flash-sante
- Guía de despliegue (Model Zoo): https://modelzoo.xylolabs.com/m/ling-3.0-flash-sante-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Build NVFP4: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-NVFP4
- Build GGUF: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-GGUF
- Build MLX-3bit: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-3bit
- Build MLX-6bit: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-6bit
- Build MLX-8bit: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-8bit
- Detalles de benchmarks: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-4bit/blob/main/BENCHMARKS.md
- CSV de precisión: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-4bit/blob/main/accuracy-by-size.csv
- MANIFEST: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-4bit/blob/main/MANIFEST
