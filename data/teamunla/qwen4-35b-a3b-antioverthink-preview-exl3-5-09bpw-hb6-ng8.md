# TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-5.09bpw-hb6-ng8

## Resumen
Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) desarrollado por el equipo Qwen, basado en la arquitectura Qwen4. Combina atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) en un diseño híbrido que reduce el coste de caché y acelera la inferencia en secuencias largas, con una ventana de contexto nativa de 1.048.576 tokens.

El modelo tiene 35.000 millones de parámetros totales con solo 3.000 millones activos por token (MoE con 256 expertos, 8 enrutados más 1 compartido), a los que se suman 20.000 millones de parámetros de embeddings de n-gramas y 2.000 millones de un módulo MTP (Multi-Token Prediction). Está orientado a cargas agénticas de largo horizonte, generación de código para entregables visuales y creativos, y uso profesional sostenido.

El repositorio concreto, `TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-5.09bpw-hb6-ng8`, es una cuantización EXL3 de 5.09 bits por peso (con parámetros hb6 y ng8) publicada por el usuario TeamUNLa, que permite desplegar el modelo en hardware con menos VRAM manteniendo el pipeline image-text-to-text.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con encoder de visión |
| Parámetros totales | 35B (más 20B de embeddings de n-gramas y 2B de MTP; 12.315.188.864 según metadatos del Hub para este repo cuantizado) |
| Parámetros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantización | EXL3 a 5.09 bpw (este repo); el modelo base está en safetensors, compatible con Transformers y frameworks de servicio |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo base); este repo con cuantización EXL3 |

## Arquitectura y entrenamiento
Qwen4-35B-A3B emplea un diseño de 40 capas con el siguiente esquema de bloques: 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)). La Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK con dimensión 128; la Qwen Sparse Attention usa 16 cabezas de Q y 2 de KV con dimensión 256, RoPE de 64 dimensiones, un indexador MQA con 4 cabezas de consulta y 1 de clave, y un presupuesto de atención de 512 bloques (2.048 tokens). El MoE tiene 256 expertos con 8 enrutados y 1 compartido, con dimensión intermedia de 512, complementado con un residual con puerta de 4 ramas y rango de cuello de botella 256.

El entrenamiento incluye preentrenamiento y postentrenamiento. La arquitectura incorpora embeddings de n-gramas (10 millones de bigramas/trigramas en la capa 2) que mejoran la calidad sin coste adicional de cómputo o memoria, y un MTP de 1 capa entrenado con múltiples pasos para acelerar la generación. No se detallan el número exacto de tokens de entrenamiento ni los métodos concretos de alineación (RLHF/DPO) en la información disponible.

## Capacidades
- Generación de texto multimodal: procesamiento conjunto de texto e imágenes (pipeline image-text-to-text).
- Razonamiento y resolución de problemas con niveles de "thinking" diferenciados y más concisos.
- Capacidades agénticas de largo horizonte y razonamiento multi-paso, optimizadas para flujos de trabajo de conocimiento y productividad.
- Generación de código, incluidos entregables de desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens: menos rondas de interacción y "thinking" más breve para reducir el coste total de la tarea.
- Soporte de despliegue mediante Qwen Cloud (nombre `qwen4-35b-a3b`), con herramientas nativas en el servicio gestionado.
- Compatibilidad con Transformers, vLLM, SGLang y TokenSpeed.
- No se confirman capacidades de audio ni de idiomas específicos.

## Casos de uso
- Atención al cliente automatizada: el modelo mantiene conversaciones multi-turno con hasta 1.048.576 tokens de contexto, lo que permite arrastrar historiales largos sin truncar y reducir interacciones repetidas.
- Generación de código en producción: puede integrarse en pipelines de CI/CD y agentes que editan código, generan parches o revisan repositorios, apoyándose en su capacidad de razonamiento agéntico multi-paso.
- Desarrollo frontend y diseño UI: procesa capturas de interfaz e imágenes de referencia para generar componentes web o ajustar visualmente el código, gracias a su encoder de visión.
- Asistentes de trabajo para profesionales: en tareas de conocimiento de largo horizonte (redacción de informes, análisis documental con imágenes), el contexto de 1M tokens y los niveles de esfuerzo permiten mantener coherencia a lo largo de proyectos extensos.
- Automatización de flujos con herramientas: el servicio gestionado ofrece herramientas nativas y el modelo base admite integración con frameworks de agentes, útil para workflows que encadenan múltiples pasos y llamadas.
- Modelado 3D y desarrollo de videojuegos: el entrenamiento cubre software profesional y entregables creativos visuales, permitiendo asistir en la creación de assets o scripts de engine.
- Despliegue local en entornos con VRAM limitada: esta versión EXL3 de 5.09 bpw reduce el requisito de memoria respecto al modelo completo, facilitando inferencia auto-hospedada.

## Benchmarks y rendimiento
La model card enlaza una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en el texto proporcionado. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- El repo cuantizado ocupa 45,5 GB en formato EXL3 a 5.09 bpw, lo que lo hace desplegable en GPUs de 48 GB o en configuraciones multi-GPU con menor VRAM.
- El modelo base (35B totales, 3B activos) en precisión completa requiere aproximadamente 70 GB de pesos; con cuantización de 4-8 bits se sitúa en un rango de 20-40 GB según esquema.
- GPU recomendadas: H100, A100 (80 GB) para producción; RTX 4090 (24 GB) puede ejecutar la versión EXL3 si el framework y el reparto de memoria lo permiten, aunque la ventana de 1M tokens exige caché adicional.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed (recomendados para alto rendimiento); para cuantizaciones EXL3, el framework debe soportar este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B | 3B (MoE) | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Modelo comparable 1 | No disponible | No disponible | No disponible | No disponible | No disponible |
| Modelo comparable 2 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: presente como en cualquier modelo generativo; conviene verificar afirmaciones factuales, especialmente en tareas de conocimiento largo.
- Limitaciones de contexto o idioma: no se especifican los idiomas soportados; el contexto de 1M tokens puede requerir recursos de memoria considerables en inferencia.
- Licencia Apache 2.0: permite uso comercial, pero la versión cuantizada EXL3 por TeamUNLa es una derivación comunitaria y no está respaldada oficialmente por el equipo Qwen.
- El repo tiene 0 descargas y 0 likes, y fue creado el 2026-12-29; su validación en producción es limitada.
- La versión "Preview" y el sufijo "AntiOverthink" indican una modificación comunitaria que puede alterar el comportamiento de razonamiento frente al modelo base; validar calidad antes de producción.

## Enlaces
- Hugging Face: https://huggingface.co/TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-5.09bpw-hb6-ng8
- Qwen Cloud: https://www.qwencloud.com
- Qwen4-35B-A3B Overview: https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen4-Max blog: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- SGLang Qwen4-35B-A3B Cookbook: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Mercor APEX-Agents leaderboard: https://www.mercor.com/apex/apex-agents-leaderboard/
