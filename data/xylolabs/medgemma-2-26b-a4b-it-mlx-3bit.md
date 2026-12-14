# Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit

## Resumen

MedGemma 2 26B-A4B-it es un modelo multimodal de Google, parte de la colección MedGemma 2, construido sobre la arquitectura Gemma 4 sin modificaciones estructurales de la base. Se distribuye como un Mixture-of-Experts (MoE) de 26B parámetros totales con aproximadamente 4B parámetros activos por token, orientado a despliegues en servidores hospitalarios on-premise y nube privada. Está especializado en comprensión de texto médico e imagen clínica, y supone un salto desde el MedGemma 1/1.5 de respuesta pasiva hacia modelos con capacidad de razonamiento para flujos de trabajo clínicos reales.

La ficha que nos ocupa, sin embargo, no es el modelo original de Google sino una cuantización a 3 bits realizada por Xylolabs para el ecosistema MLX (Apple Silicon), publicada bajo el ID `Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit`. Emplea cuantización OBS (Optimal Brain Surgeon) con preservación de los pesos de visión SigLIP en BF16, y reduce el repositorio a 13,0 GB. Está pensada para ejecución local en Mac mediante `mlx-lm` y `mlx-vlm`.

Es relevante ahora porque permite ejecutar un modelo médico multimodal de 26B en hardware de consumo Apple con una pérdida de calidad medida y documentada (KL de 0,223 en held-out text, Top-1 del 82,44% frente al BF16), algo que hasta hace poco requería GPUs de datacenter. El modelo base soporta hasta 256K tokens de contexto y está publicado bajo la licencia Health AI Developer Foundations (HAI-DEF) de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), Mixture-of-Experts en la variante 26B |
| Parametros totales | 26B (según nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | Aproximadamente 4B por token (MoE A4B) |
| Longitud de contexto | Hasta 256K tokens (modelo base) |
| Tipos de cuantizacion | 3 bits (esta ficha), con variantes 4, 6 y 8 bits del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF), uso bajo términos de Google |
| Formato de pesos | MLX safetensors (repo de 13,0 GB); visión SigLIP en BF16 |
| Encoder de visión | SigLIP (pesos sin cuantizar en BF16) |
| Pipeline | image-text-to-text |
| Librería | mlx (mlx-lm, mlx-vlm) |
| Modelo base | google/medgemma-2-26B-A4B-it (commit 7b3cfd24a901) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Gemma 4 decoder-only sin modificaciones: la variante 26B emplea un diseño Mixture-of-Experts con aproximadamente 4B parámetros activos por token, mientras que la variante 4B (E4B) es densa. El componente LLM se post-entrena desde Gemma 4 con datos médicos desidentificados y licenciados: texto médico, pares pregunta-respuesta clínicos, datos EHR basados en FHIR, imágenes de radiología 2D y 3D, histopatología, oftalmología, dermatología, documentos médicos y, solo en la variante 4B, audio médico. A diferencia de MedGemma 1 y 1.5, que usaban un encoder de visión derivado de MedSigLIP, MedGemma 2 emplea los encoders de visión nativos de Gemma 4.

Esta ficha concreta aplica cuantización de 3 bits con el método OBS en dos pasadas más un reajuste de escalas y sesgos. Los encoders de visión y audio permanecen en BF16 sin cuantizar, de modo que la degradación se concentra en el decodificador de texto. El autor documenta la calibración con un enfoque de preservación multimodal BF16 y dos pasadas de OBS. No se detalla en la información disponible el volumen de tokens de entrenamiento del modelo base ni si hubo RLHF/DPO específico.

## Capacidades

- Generación de texto médico y respuesta a preguntas clínicas en modalidad imagen-texto.
- Comprensión de imágenes médicas: radiología 2D y 3D, histopatología, oftalmología y dermatología (según el modelo base).
- Razonamiento clínico multi-paso orientado a flujos de trabajo reales, no solo QA pasiva.
- Procesamiento de documentos médicos e ingesta de datos EHR basados en FHIR.
- Capacidad multimodal imagen-texto a texto mediante el pipeline `image-text-to-text`.
- Ejecución local en Apple Silicon mediante `mlx-vlm` y `mlx-lm`.
- Ventana de contexto larga (hasta 256K tokens en el modelo base) para historiales y series de imágenes.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles en esta variante 26B (el audio médico se menciona solo para la variante 4B).

## Casos de uso

- Resumen de hallazgos de imagen: el modelo puede recibir una radiografía o serie de imágenes y generar un resumen de hallazgos relevantes, aprovechando el encoder SigLIP en BF16 y el contexto largo para incluir informes previos del paciente.
- Asistencia a la documentación clínica: transcripción estructurada de notas y documentos médicos a formato FHIR, apoyándose en la ventana de 256K tokens para procesar historiales completos en una sola pasada.
- Triaje y priorización de casos: clasificación de estudios de imagen y texto asociado para señalar casos que requieren revisión urgente, con razonamiento multi-paso sobre el contexto del paciente.
- Segunda opinión en diagnóstico por imagen: generación de descripciones alternativas de hallazgos en histopatología u oftalmología para que el clínico contraste, manteniendo el modelo en servidor on-premise.
- Despliegue en Mac para prototipado e investigación: uso de la cuantización de 3 bits para iterar sobre prompts y pipelines en un portátil Apple antes de escalar a la versión BF16 en servidor.
- Formación y simulación clínica: generación de casos sintéticos y preguntas de razonamiento a partir de imágenes médicas de ejemplo, en entornos controlados y sin datos reales de pacientes.
- Búsqueda semántica sobre corpus médicos: indexación y recuperación de fragmentos de documentos clínicos con contexto largo, integrando el modelo como componente de un RAG médico.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente al modelo BF16, medidas en NVIDIA H200 (PyTorch) sobre WikiText-2, chat y texto held-out. No son benchmarks de tareas clínicas, sino de divergencia KL y Top-1.

| Build | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 3bit | 12,953 GB | 0,262191 (79,31%) | 0,318644 (82,16%) | 0,223417 (82,44%) |
| Xylolabs MLX 4bit | 15,346 GB | 0,239316 (80,50%) | 0,286998 (83,30%) | 0,212312 (83,40%) |
| Xylolabs MLX 6bit | 21,651 GB | 0,133846 (86,24%) | 0,101730 (90,50%) | 0,110569 (88,30%) |
| Xylolabs MLX 8bit | 27,957 GB | 0,113084 (87,44%) | 0,071283 (92,26%) | 0,097301 (89,24%) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia: el repo de 3 bits ocupa 13,0 GB; se recomienda al menos 16 GB de memoria unificada en Apple Silicon para cargar los pesos y el encoder SigLIP en BF16, y 24-32 GB para margen de contexto largo.
- GPU recomendadas: Apple Silicon (series M2 Pro/Max, M3 Pro/Max, M4 Pro/Max) con 16 GB o más de memoria unificada. En GPUs NVIDIA no es el formato nativo; para esas plataformas conviene usar las variantes PyTorch del modelo base.
- ¿Cabe en GPU de consumo? Sí, en Apple Silicon de gama alta; en GPUs NVIDIA consumer el formato MLX no es aplicable.
- Opciones de despliegue: `mlx-vlm` y `mlx-lm` (comando `python -m mlx_vlm.generate`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-26B-A4B-it MLX 3bit | 26B (≈4B activos) | 256K (base) | MLX safetensors | HAI-DEF | Hugging Face, 363 descargas |
| Xylolabs medgemma-2-26B-A4B-it MLX 4bit | 26B (≈4B activos) | 256K (base) | MLX safetensors | HAI-DEF | Hugging Face |
| Xylolabs medgemma-2-26B-A4B-it MLX 6bit | 26B (≈4B activos) | 256K (base) | MLX safetensors | HAI-DEF | Hugging Face |
| Xylolabs medgemma-2-26B-A4B-it MLX 8bit | 26B (≈4B activos) | 256K (base) | MLX safetensors | HAI-DEF | Hugging Face |

Las alternativas más directas son las otras cuantizaciones del mismo autor, que permiten elegir el equilibrio entre tamaño y fidelidad. No se dispone de datos para comparar con modelos médicos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce degradación medible: KL de 0,223 en held-out y Top-1 del 82,44%, frente al 89,24% de la variante de 8 bits. Para uso clínico real conviene evaluar 4, 6 u 8 bits.
- Es un modelo médico y no un dispositivo médico: no está validado para diagnóstico ni tratamiento, y requiere supervisión de profesionales sanitarios.
- Riesgo de alucinación inherente a los modelos generativos, especialmente crítico en contexto clínico; las respuestas deben verificarse contra fuentes primarias.
- Licencia HAI-DEF con términos específicos de Google; el uso comercial está sujeto a dichos términos y puede requerir condiciones adicionales.
- Idiomas soportados no documentados en esta ficha; el rendimiento en castellano no está garantizado.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a GPUs NVIDIA sin reconvertir.
- La información sobre tool calling, agentes y capacidades de audio en esta variante 26B no está disponible.
- El recuento de parámetros figura como no verificado en los metadatos de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Variante 4 bits: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- Repositorio de cuantización del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub de Google Health: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
