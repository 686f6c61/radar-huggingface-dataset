# Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit

## Resumen

MedGemma 2 26B-A4B-it es un modelo multimodal de Google especializado en texto e imagen médica, construido sobre la arquitectura Gemma 4 sin modificaciones estructurales de base. Se trata de la variante Mixture-of-Experts del modelo, con 26B de parámetros totales y aproximadamente 4B activos por token, orientada a despliegues en servidores hospitalarios on-premise y nubes privadas. Soporta una ventana de contexto de hasta 256K tokens y está post-entrenado con datos médicos desidentificados y licenciados (texto clínico, pares pregunta-respuesta, datos EHR basados en FHIR, radiología 2D y 3D, histopatología).

La ficha que nos ocupa no es el modelo original, sino una cuantización de 4 bits en formato MLX publicada por Xylolabs, pensada para ejecutarse con `mlx-lm` y `mlx-vlm` en hardware Apple Silicon. El repositorio ocupa 15,4 GB y conserva los pesos del codificador de visión (SigLIP) en BF16 sin cuantizar, mientras aplica cuantización OBS de dos pasadas con reajuste de escalas y sesgos al componente de lenguaje.

Su relevancia actual radica en que permite ejecutar un modelo médico multimodal de 26B (MoE) en equipos locales con memoria unificada, manteniendo una fidelidad frente al modelo BF16 medida en divergencia KL. Es una opción práctica para prototipado clínico y evaluación en entornos donde no se puede enviar datos de pacientes a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), Mixture-of-Experts en la variante 26B |
| Parametros totales | 26B (según model card upstream) |
| Parametros activos | Aproximadamente 4B por token (MoE, variante A4B) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | 4 bits (MLX); el codificador de visión SigLIP permanece en BF16 |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use (licencia "other") |
| Formato de pesos | MLX + safetensors (repo de 15,4 GB) |
| Modelo base | google/medgemma-2-26B-A4B-it |
| Pipeline | image-text-to-text |
| Librería | mlx, mlx-vlm |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4 sin cambios estructurales: un transformer decoder-only con diseño Mixture-of-Experts en la variante 26B, que activa aproximadamente 4B parámetros por token. La componente de lenguaje está post-entrenada a partir de Gemma 4 sobre un conjunto diverso de datos médicos desidentificados y licenciados, que incluye texto médico, pares de pregunta-respuesta clínicos, datos EHR basados en FHIR, imágenes de radiología 2D y 3D e imágenes de histopatología. La model card upstream indica que el objetivo del post-entrenamiento es pasar de "respuesta pasiva a preguntas multimodales" a modelos con capacidad de razonamiento para flujos clínicos reales.

La cuantización de Xylolabs aplica un método OBS (Optimal Brain Surgeon) de dos pasadas con reajuste posterior de escalas y sesgos. Un detalle técnico relevante es la preservación multimodal: los codificadores de visión (SigLIP) y audio permanecen en BF16 sin cuantizar, de modo que la pérdida de precisión se concentra en el componente de lenguaje. La model card menciona además etiquetas think en el modelo base (modo de razonamiento), aunque no se detalla su funcionamiento en esta cuantización.

## Capacidades

- Generación de texto y razonamiento clínico en dominios médicos.
- Comprensión de imagen médica (image-text-to-text): radiología 2D/3D e histopatología según los datos de entrenamiento descritos.
- Capacidad de razonamiento multi-paso orientada a flujos clínicos (la model card upstream describe el paso a modelos "reasoning-capable").
- Ventana de contexto muy amplia (hasta 256K tokens), adecuada para historiales clínicos extensos.
- Soporte multimodal con codificador SigLIP en BF16 (visión) y mención de codificador de audio en la metodología de cuantización.
- Etiquetas think mencionadas en la model card (modo de razonamiento del modelo base).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- **Asistencia en radiología on-premise**: el modelo puede recibir imágenes de radiología 2D/3D junto con el informe clínico y generar resúmenes de hallazgos. Su contexto de 256K permite incluir historial del paciente e informes previos en la misma consulta, y su despliegue local evita sacar datos de imagen fuera del hospital.
- **Análisis de histopatología en laboratorio**: integrado con un visor de imágenes, el modelo puede describir características morfológicas y sugerir diagnósticos diferenciales como apoyo al patólogo, con el codificador SigLIP en BF16 preservando la calidad de la representación visual.
- **Resumen de historiales clínicos basados en FHIR**: con 256K tokens de contexto, el modelo puede procesar registros EHR extensos y producir resúmenes estructurados para revisión médica, manteniendo los datos dentro del sistema del centro.
- **Soporte a la decisión clínica en consulta**: como asistente de razonamiento multi-paso, puede encadenar preguntas sobre síntomas, antecedentes y pruebas para proponer hipótesis diagnósticas que el clínico valida, aprovechando el modo de razonamiento del modelo base.
- **Prototipado en Apple Silicon**: gracias a la cuantización MLX 4-bit de 15,4 GB, un equipo con memoria unificada de 32 GB o superior puede ejecutar el modelo localmente con `mlx-vlm` para pruebas de concepto antes de desplegar la versión BF16 en servidor.
- **Generación de documentación médica**: redacción de notas de alta, resúmenes de evolución o explicaciones para pacientes a partir de datos estructurados y notas previas, con el contexto largo reduciendo la fragmentación de la información.
- **Evaluación comparativa de cuantizaciones**: el repositorio publica métricas KL frente a BF16 en WikiText-2, chat y datos held-out, lo que permite a un equipo decidir entre las variantes 3/4/6/8 bits según la memoria disponible y la tolerancia a pérdida de precisión.

## Benchmarks y rendimiento

La model card de la cuantización publica métricas de fidelidad (divergencia KL y acuerdo Top-1) frente al modelo BF16, medidas en NVIDIA H200 con PyTorch:

| Build | Tamaño | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 4bit | 15,346 GB | 0,239316 (80,50 %) | 0,286998 (83,30 %) | 0,212312 (83,40 %) |
| Xylolabs MLX 3-bit | 12,953 GB | 0,262191 (79,31 %) | 0,318644 (82,16 %) | 0,223417 (82,44 %) |
| Xylolabs MLX 6-bit | 21,651 GB | 0,133846 (86,24 %) | 0,101730 (90,50 %) | 0,110569 (88,30 %) |
| Xylolabs MLX 8-bit | 27,957 GB | 0,113084 (87,44 %) | 0,071283 (92,26 %) | 0,097301 (89,24 %) |

No se han publicado resultados de benchmarks de tareas médicas (MMLU, MedQA, HumanEval, GSM8K u otros) en la información disponible. Las métricas anteriores miden únicamente fidelidad de la cuantización respecto al BF16, no calidad clínica.

## Requisitos de hardware

- **VRAM/memoria estimada**: el repo pesa 15,4 GB; para inferencia en memoria unificada conviene reservar margen para KV cache (contextos largos de hasta 256K pueden consumir varios GB adicionales).
- **Plataforma**: la cuantización es MLX, específica de Apple Silicon (series M). No está pensada para CUDA.
- **GPU recomendadas (Apple)**: equipos con memoria unificada de 32 GB o más (M1/M2/M3/M4 Pro, Max o Ultra) para uso cómodo; 16 GB es ajustado para el modelo de 15,4 GB más overhead.
- **¿Cabe en GPU consumer?**: sí, en Apple Silicon con memoria unificada suficiente; no está orientada a GPUs NVIDIA consumer (para eso habría que usar el modelo base en otro formato).
- **Opciones de despliegue**: `mlx-lm` y `mlx-vlm` (comando de ejemplo en la model card: `python -m mlx_vlm.generate --model Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit --prompt "..."`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta cuantización.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-26B-A4B-it MLX 4bit (esta ficha) | 26B totales / ~4B activos | 256K | MLX, 15,4 GB | HAI-DEF | Hugging Face, 520 descargas |
| Xylolabs medgemma-2-26B-A4B-it MLX 3bit | 26B totales / ~4B activos | 256K | MLX, 12,95 GB | HAI-DEF | Hugging Face |
| Xylolabs medgemma-2-26B-A4B-it MLX 6bit | 26B totales / ~4B activos | 256K | MLX, 21,65 GB | HAI-DEF | Hugging Face |
| Xylolabs medgemma-2-26B-A4B-it MLX 8bit | 26B totales / ~4B activos | 256K | MLX, 27,96 GB | HAI-DEF | Hugging Face |
| google/medgemma-2-26B-A4B-it (base BF16) | 26B totales / ~4B activos | 256K | safetensors BF16 | HAI-DEF | Hugging Face (Google) |

La comparativa se limita a las variantes del mismo modelo porque la información proporcionada no incluye otros modelos médicos multimodales comparables. La elección entre variantes es un compromiso entre tamaño en disco/memoria y fidelidad KL: la 4-bit ofrece un acuerdo Top-1 del 80,5-83,4 % frente a BF16, mientras la 8-bit alcanza el 87,4-92,3 % a costa de casi duplicar el tamaño.

## Limitaciones y advertencias

- **Uso clínico**: es un modelo de apoyo; la model card upstream lo presenta para desarrolladores y flujos clínicos, pero no sustituye el juicio de un profesional sanitario. No se han publicado evaluaciones clínicas en la información disponible.
- **Riesgo de alucinación**: como todo LLM médico, puede generar hallazgos o diagnósticos plausibles pero incorrectos; en contexto clínico exige validación humana.
- **Pérdida por cuantización**: la variante 4-bit reduce el acuerdo Top-1 frente a BF16 a ~80,5-83,4 %, con mayor divergencia en chat (KL 0,287) que en texto held-out (KL 0,212). Para tareas sensibles conviene valorar 6-bit u 8-bit.
- **Licencia restrictiva**: HAI-DEF Terms of Use (licencia "other"), no es una licencia open source estándar; el uso comercial y clínico está sujeto a condiciones específicas que deben revisarse en el enlace de términos.
- **Idiomas**: no se especifican los idiomas soportados; no se puede asumir cobertura multilingüe más allá de lo que indique la documentación de Gemma 4.
- **Plataforma**: la cuantización MLX solo funciona en Apple Silicon; no es portable a CUDA sin reconvertir.
- **Contexto**: aunque el modelo soporta 256K tokens, la memoria necesaria para KV cache en contextos cercanos a ese límite puede exceder la de equipos de 32 GB.
- **Datos de audio**: la metodología de cuantización menciona un codificador de audio en BF16, pero la model card no detalla capacidades de audio del modelo; no asumir su disponibilidad.
- **Recuento de parámetros**: el tamaño del repo (15,4 GB) no debe usarse para inferir el número de parámetros; el dato de 26B proviene de la model card upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Variante 3-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentación MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Repositorio GitHub: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Gemma 4: https://gemma.ai/models/gemma-4/
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Model card de MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card de MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
