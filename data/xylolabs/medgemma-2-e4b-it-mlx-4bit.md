# Xylolabs/medgemma-2-E4B-it-MLX-4bit

## Resumen

MedGemma 2 E4B IT es la variante compacta de la segunda generación de la familia MedGemma de Google, modelos construidos sobre la arquitectura Gemma 4 y especializados en comprensión de texto e imagen de carácter médico. Esta ficha concreta corresponde a la versión cuantizada a 4 bits en formato MLX publicada por Xylolabs, pensada para ejecución local en hardware Apple Silicon mediante `mlx-lm` y `mlx-vlm`. El modelo base es `google/medgemma-2-E4B-it`, un checkpoint instruido de 4B parámetros efectivos con ventana de contexto de hasta 128K tokens, orientado a despliegues en edge, móvil y estaciones de trabajo locales.

El problema que resuelve es doble: por un lado, ofrecer un modelo médico multimodal con capacidades de razonamiento (frente al enfoque de question answering pasivo de MedGemma 1 y 1.5); por otro, permitir su ejecución en equipos sin GPUs de datacenter mediante una cuantización agresiva pero calibrada. Xylolabs aplica cuantización OBS de dos pasadas con refit de escalas y sesgos, preservando los codificadores de visión y audio en BF16 para no degradar la percepción multimodal.

La relevancia actual radica en que la cuantización a 4 bits reduce el peso a 5,139 GB manteniendo un 84,60% de Top-1 frente a BF16 en el conjunto held-out, lo que hace viable el despliegue de un modelo médico multimodal en portátiles con memoria unificada. La licencia HAI-DEF impone restricciones específicas para uso clínico que conviene revisar antes de cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B denso), con codificadores de visión y audio nativos de Gemma 4 |
| Parametros totales | 4B efectivos (variante E4B) |
| Parametros activos | No aplica (variante densa; el 26B A4B es la MoE) |
| Longitud de contexto | Hasta 128K tokens |
| Tipos de cuantizacion | 4 bits (esta versión); el autor publica también 3, 6 y 8 bits en MLX |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | safetensors (MLX); repo de 5,2 GB; pesos cuantizados de 5,139 GB |
| Librería | mlx, mlx-vlm |
| Pipeline | image-text-to-text |
| Modalidades | Texto, imagen (2D y 3D radiología, histopatología, oftalmología, dermatología), audio médico (solo variante 4B) |
| Cuantización de codificadores | Visión y audio en BF16 sin cuantizar |

## Arquitectura y entrenamiento

MedGemma 2 se construye sobre Gemma 4 sin modificaciones en la arquitectura base: un transformer decoder-only. La variante E4B sigue el diseño denso de Gemma 4 E4B, con 4B parámetros efectivos, mientras que la variante 26B A4B emplea un esquema Mixture-of-Experts con aproximadamente 4B parámetros activos por token. A diferencia de MedGemma 1 y 1.5, que usaban un codificador visual derivado de MedSigLIP, MedGemma 2 utiliza los codificadores de visión nativos de Gemma 4, sin preentrenamiento médico adicional sobre ellos.

El post-entrenamiento del componente LLM parte de Gemma 4 y emplea un conjunto diverso de datos médicos desidentificados y con licencia: texto médico, pares pregunta-respuesta clínicos, datos EHR en formato FHIR, imágenes de radiología 2D y 3D, histopatología, oftalmología, dermatología, documentos médicos y, solo para la variante de 4B, audio médico. La model card no detalla el número exacto de tokens de entrenamiento ni si se aplicaron técnicas concretas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

La aportación técnica de esta ficha concreta es la cuantización: OBS de dos pasadas con refit de escalas y sesgos, preservando los codificadores multimodal en BF16. El resultado son pesos MLX listos para `mlx-vlm` y `mlx-lm`, con métricas de divergencia KL frente a BF16 publicadas por el autor.

## Capacidades

- Generación de texto médico y razonamiento clínico multi-paso, orientado a flujos de trabajo reales y no solo a question answering pasivo.
- Comprensión de imagen médica: radiología 2D y 3D, histopatología, oftalmología y dermatología.
- Procesamiento de audio médico en la variante 4B (incluida en el modelo base; la cuantización preserva el codificador en BF16).
- Respuesta a preguntas clínicas y resumen de hallazgos de imagen.
- Interpretación de documentos médicos y datos EHR en formato FHIR.
- Capacidad multimodal image-text-to-text con entrada conjunta de imagen y texto.
- Ventana de contexto de hasta 128K tokens, adecuada para historiales clínicos extensos o series de imágenes con informes asociados.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso explícito (thinking mode): no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Triaje radiológico asistido en estaciones locales: el modelo puede recibir una radiografía 2D junto con el informe clínico y generar un resumen estructurado de hallazgos, aprovechando sus 128K tokens de contexto para incorporar historial previo del paciente y comparativas con estudios anteriores.
- Documentación clínica automática en portátiles Apple Silicon: con 5,139 GB de pesos en 4 bits, un MacBook con memoria unificada puede ejecutar el modelo vía `mlx-vlm` para transcribir y estructurar notas de consulta a partir de audio médico y texto, sin enviar datos a la nube.
- Segunda lectura dermatológica en dispositivos de punto de atención: la preservación del codificador visual en BF16 permite clasificar y describir lesiones cutáneas en entornos con recursos limitados, con la salvedad de que la decisión final siempre debe recaer en un profesional.
- Procesamiento de series histopatológicas con contexto largo: la ventana de 128K tokens permite concatenar múltiples parches o informes de una misma muestra y solicitar una síntesis coherente, útil en laboratorios que necesitan preanalítica rápida.
- Extracción estructurada de datos EHR en formato FHIR: el modelo puede convertir notas clínicas y documentos médicos en representaciones FHIR normalizadas, integrándose en pipelines de interoperabilidad hospitalaria siempre que se validen las salidas.
- Asistente de formación médica offline: al ejecutarse localmente, permite a estudiantes resolver casos clínicos multimodales con imágenes y preguntas sin depender de conectividad ni exponer datos sensibles a servicios externos.
- Preprocesado de imágenes oftalmológicas en campañas de cribado: el modelo puede generar descripciones preliminares de retinografías para priorizar revisiones, reduciendo la carga de lectura en entornos con escasez de especialistas.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización (divergencia KL y Top-1 frente a BF16), no benchmarks clínicos estándar como MMLU o GSM8K.

| Build | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 4bit | 5,139 GB | 0,161905 (84,03%) | 0,122656 (88,15%) | 0,160928 (84,60%) |
| Xylolabs MLX 3bit | 4,568 GB | 0,342485 (76,84%) | 0,341373 (79,71%) | 0,334280 (77,44%) |
| Xylolabs MLX 6bit | 7,021 GB | 0,034923 (93,37%) | 0,013198 (96,60%) | 0,023754 (94,56%) |
| Xylolabs MLX 8bit | 8,887 GB | 0,015266 (95,88%) | 0,005897 (98,12%) | 0,012237 (96,51%) |

No se han publicado resultados de benchmarks clínicos estándar (MMLU, HumanEval, GSM8K, MedQA, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 5,2 GB solo para pesos; con overhead de MLX y contexto largo, prever 8-10 GB de memoria unificada como mínimo razonable.
- GPU recomendadas: no aplica en el sentido tradicional; MLX está diseñado para Apple Silicon (series M1, M2, M3, M4 y superiores). El autor midió la fidelidad de cuantización en NVIDIA H200 con PyTorch, pero los pesos publicados son para MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada de 16 GB o superior; en GPUs NVIDIA consumer no es el formato nativo y requeriría conversión.
- Opciones de despliegue: `mlx-vlm` y `mlx-lm` (soporte oficial del autor); para otros runtimes sería necesaria conversión desde MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/medgemma-2-E4B-it-MLX-4bit | 4B efectivos | 128K | MLX 4 bits | HAI-DEF | Hugging Face (337 descargas) |
| Xylolabs/medgemma-2-E4B-it-MLX-3bit | 4B efectivos | 128K | MLX 3 bits | HAI-DEF | Hugging Face |
| Xylolabs/medgemma-2-E4B-it-MLX-6bit | 4B efectivos | 128K | MLX 6 bits | HAI-DEF | Hugging Face |
| Xylolabs/medgemma-2-E4B-it-MLX-8bit | 4B efectivos | 128K | MLX 8 bits | HAI-DEF | Hugging Face |
| google/medgemma-2-E4B-it (base) | 4B efectivos | 128K | BF16 (formato original) | HAI-DEF | Hugging Face |

La comparativa natural es con las otras cuantizaciones del mismo autor y con el modelo base en BF16. Frente al 3 bits, esta versión gana aproximadamente 7 puntos de Top-1 en held-out a costa de 0,57 GB adicionales; frente al 6 bits, pierde unos 10 puntos de Top-1 pero ahorra 1,88 GB. Modelos comparables de otros autores en el ámbito médico multimodal: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia HAI-DEF: no es una licencia open source estándar; impone términos específicos para uso clínico y comercial. Es imprescindible revisar los términos antes de cualquier despliegue en producción sanitaria.
- El modelo no es un dispositivo médico: no debe usarse como sustituto del juicio clínico ni para decisiones diagnósticas o terapéuticas autónomas.
- Riesgo de alucinación: como todo LLM, puede generar hallazgos o referencias plausibles pero incorrectas; la validación por profesionales es obligatoria.
- La cuantización a 4 bits introduce una degradación medible: 84,60% de Top-1 en held-out frente a BF16, con divergencia KL de 0,16. En tareas médicas sensibles conviene evaluar 6 u 8 bits.
- Idiomas soportados no especificados en la información disponible; el rendimiento en castellano no está documentado.
- Capacidades de tool calling, agentes y modo de razonamiento explícito no confirmadas para esta variante cuantizada.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente utilizable en GPUs NVIDIA sin conversión.
- Los codificadores de visión y audio se mantienen en BF16, lo que incrementa ligeramente el uso de memoria respecto a una cuantización completa.
- Sin datos publicados de latencia, throughput ni benchmarks clínicos estándar; las decisiones de despliegue deben basarse en pruebas propias.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Versión 3 bits: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit
- Versión 6 bits: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-6bit
- Versión 8 bits: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-8bit
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub de Google Health: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
