# Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit

## Resumen
MedGemma 2 26B A4B IT MLX 8bit es una cuantización de 8 bits en formato MLX del modelo google/medgemma-2-26B-A4B-it, publicado por Xylolabs. El modelo original es un Mixture-of-Experts (MoE) de 26.000 millones de parámetros totales y aproximadamente 4.000 millones de parámetros activos por token, construido sobre la arquitectura Gemma 4 sin modificaciones estructurales y orientado a tareas médicas multimodales (texto e imagen).

La cuantización emplea el método OBS con preservación de los codificadores de visión y audio en BF16, y está pensada para ejecutarse con mlx-lm y mlx-vlm en hardware Apple Silicon. El objetivo es ofrecer a desarrolladores e investigadores una versión de menor huella de memoria (27,957 GB de pesos) que mantiene una fidelidad alta respecto al modelo BF16, medida mediante divergencia KL y acuerdo Top-1 sobre WikiText-2, chat y datos de retención.

Su relevancia actual radica en que permite desplegar un modelo médico multimodal de contexto largo (hasta 256K tokens en la variante de 26B) en estaciones de trabajo Mac, con una pérdida de precisión medible y documentada, lo que facilita la evaluación y el prototipado local en flujos clínicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Mixture-of-Experts (Gemma 4 26B A4B) |
| Parametros totales | 26B (según el modelo base google/medgemma-2-26B-A4B-it) |
| Parametros activos | Aproximadamente 4B por token (A4B) |
| Longitud de contexto | Hasta 256K tokens en la variante 26B (según model card upstream) |
| Tipos de cuantizacion | 8-bit MLX (OBS, dos pasadas con reajuste de escala y sesgo); codificadores de visión y audio en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF Terms of Use) |
| Formato de pesos | safetensors (MLX), 27,957 GB en el repositorio (28,0 GB reportados) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Gemma 4 en su diseño 26B Mixture-of-Experts: un transformer decoder-only con enrutamiento MoE que activa aproximadamente 4B parámetros por token. El componente de lenguaje de MedGemma 2 se somete a post-entrenamiento partiendo de Gemma 4, con datos médicos desidentificados (la model card upstream se corta en ese punto, por lo que no se detalla el número de tokens ni la composición completa del dataset). No se especifica en la información disponible si hubo RLHF o DPO.

La cuantización de Xylolabs aplica OBS en dos pasadas con reajuste de escala y sesgo, manteniendo los codificadores de visión (SigLIP) y audio en BF16 sin cuantizar, lo que preserva las capacidades multimodales. El resultado se distribuye como pesos MLX compatibles con mlx-lm y mlx-vlm.

## Capacidades
- Comprensión de imagen y texto (pipeline image-text-to-text), con codificador visual SigLIP.
- Generación de texto médico y respuesta a preguntas clínicas multimodales.
- Razonamiento en flujos clínicos, orientado a la transición de respuesta pasiva a razonamiento (según la model card upstream).
- Capacidad de contexto largo: hasta 256K tokens en la variante 26B.
- Soporte de audio mencionado en la descripción de la cuantización (codificador de audio en BF16), aunque la model card upstream disponible no detalla la tarea de audio.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso
- Resumen de hallazgos de imagen médica: el modelo recibe una imagen (por ejemplo, una radiografía) y un prompt textual, y genera un resumen de hallazgos; el codificador SigLIP en BF16 preserva la calidad de la representación visual.
- Asistencia a la codificación clínica: a partir de notas e informes extensos, el contexto de hasta 256K tokens permite procesar historiales completos y extraer códigos o entidades sin truncar.
- Triage y apoyo a la decisión en servidor hospitalario on-premise: la variante 26B está pensada para servidores privados, y la cuantización 8-bit reduce la huella de memoria a unos 28 GB.
- Prototipado local en Mac para investigadores: con mlx-vlm se ejecuta directamente en Apple Silicon, útil para evaluar respuestas médicas antes de pasar a producción.
- Generación de preguntas y respuestas educativas en salud: el modelo puede crear material formativo multimodal a partir de casos e imágenes.
- Evaluación comparativa de cuantizaciones: los datos de KL y Top-1 permiten a un equipo decidir entre 3, 4, 6 y 8 bits según su presupuesto de memoria y tolerancia a la pérdida de precisión.

## Benchmarks y rendimiento
Datos de precisión de la cuantización medidos en NVIDIA H200 (PyTorch) frente a BF16:

| Build | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 8bit | 27,957 GB | 0,113084 (87,44%) | 0,071283 (92,26%) | 0,097301 (89,24%) |
| Xylolabs MLX 3-bit | 12,953 GB | 0,262191 (79,31%) | 0,318644 (82,16%) | 0,223417 (82,44%) |
| Xylolabs MLX 4-bit | 15,346 GB | 0,239316 (80,50%) | 0,286998 (83,30%) | 0,212312 (83,40%) |
| Xylolabs MLX 6-bit | 21,651 GB | 0,133846 (86,24%) | 0,101730 (90,50%) | 0,110569 (88,30%) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM/memoria estimada para inferencia: los pesos ocupan 27,957 GB en 8 bits; en hardware Apple Silicon se comparte memoria unificada, por lo que se recomienda un equipo con al menos 32 GB de memoria unificada para dejar margen al contexto y a las activaciones.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (series M). Los datos de precisión se midieron en NVIDIA H200 con PyTorch, no con MLX.
- Cabe en GPU de consumo: no en GPUs NVIDIA de consumo con el formato MLX; para CUDA habría que usar el modelo base en otro formato.
- Opciones de despliegue: mlx-lm y mlx-vlm (comando `python -m mlx_vlm.generate`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-26B-A4B-it MLX 8bit | 26B MoE (~4B activos) | Hasta 256K | HAI-DEF | MLX safetensors (8-bit) | 27,957 GB, KL WikiText-2 0,113 |
| Xylolabs medgemma-2-26B-A4B-it MLX 4bit | 26B MoE (~4B activos) | Hasta 256K | HAI-DEF | MLX safetensors (4-bit) | 15,346 GB, KL WikiText-2 0,239 |
| Xylolabs medgemma-2-26B-A4B-it MLX 6bit | 26B MoE (~4B activos) | Hasta 256K | HAI-DEF | MLX safetensors (6-bit) | 21,651 GB, KL WikiText-2 0,134 |
| google/medgemma-2-26B-A4B-it (BF16) | 26B MoE (~4B activos) | Hasta 256K | HAI-DEF | safetensors BF16 | Modelo base de referencia |

## Limitaciones y advertencias
- Licencia HAI-DEF: restringe el uso; es necesario revisar los términos de Health AI Developer Foundations antes de cualquier despliegue comercial o clínico.
- Riesgo de alucinación inherente a modelos de lenguaje; en dominio médico requiere supervisión humana y validación clínica.
- La cuantización 8-bit introduce una pérdida medible (KL 0,113 en WikiText-2, acuerdo Top-1 del 87,44%), mayor que en la versión 6-bit en chat (0,071 frente a 0,102) pero con más memoria.
- Idiomas soportados no documentados en la información disponible; no se garantiza cobertura multilingüe.
- La model card upstream disponible está truncada, por lo que faltan detalles de entrenamiento, sesgos conocidos y evaluación clínica.
- El formato MLX limita el despliegue a hardware Apple Silicon; para CUDA o servidores x86 se necesitaría otra conversión.
- No se documentan capacidades de tool calling ni de agentes en la información proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/medgemma-2-26b-a4b-it-mlx-8bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Términos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentación MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- GitHub MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Colección MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Model card Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Benchmark completo: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit/blob/main/BENCHMARKS.md
