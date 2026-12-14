# Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit

## Resumen

MedGemma 2 26B-A4B-it es la variante de gran escala de la segunda generación de la colección MedGemma de Google, una familia de modelos derivados de Gemma 4 especializados en comprensión de texto e imagen de ámbito médico. Se trata de un modelo Mixture-of-Experts (MoE) con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token, construido sobre la arquitectura decoder-only de Gemma 4 sin modificaciones estructurales de la base. Está pensado para despliegues en servidores on-premises hospitalarios y nubes privadas, con una ventana de contexto de hasta 256K tokens.

La ficha que nos ocupa, sin embargo, no es el checkpoint original de Google, sino una cuantización a 4 bits realizada por Xylolabs para el ecosistema MLX de Apple (mlx-lm y mlx-vlm), con los pesos de visión SigLIP preservados en BF16. El objetivo de esta conversión es permitir la ejecución del modelo en hardware Apple Silicon reduciendo el peso de 15,346 GB, sin degradar en exceso la fidelidad respecto al BF16 original.

Su relevancia actual radica en dos factores: por un lado, MedGemma 2 representa el salto de Google desde modelos de pregunta-respuesta multimodal pasiva hacia modelos con capacidad de razonamiento orientados a flujos clínicos reales; por otro, esta cuantización concreta demuestra que es viable llevar un MoE médico de 26B a estaciones de trabajo con memoria unificada, algo impensable hace unos años para modelos de esta categoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), Mixture-of-Experts en la variante 26B |
| Parametros totales | 26B (según denominación del modelo base) |
| Parametros activos | Aproximadamente 4B por token (MoE A4B) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | 4 bits (esta ficha); existen variantes 3-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | safetensors (MLX), vision encoder SigLIP en BF16 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4 sin modificaciones en la base: un transformer decoder-only con diseño Mixture-of-Experts en la variante 26B, donde cada token activa aproximadamente 4.000 millones de parámetros de los 26.000 millones totales. El componente de lenguaje se post-entrena desde Gemma 4 utilizando un conjunto diverso de datos médicos desidentificados y con licencia: texto médico, pares de pregunta-respuesta clínicos, datos EHR en formato FHIR, imágenes de radiología 2D y 3D, histopatología, oftalmología, dermatología y documentos médicos. A diferencia de MedGemma 1 y 1.5, que empleaban un encoder visual derivado de MedSigLIP, MedGemma 2 utiliza los encoders visuales nativos de Gemma 4.

La cuantización de Xylolabs emplea una técnica de optimización OBS (Optimal Brain Surgeon) en dos pasadas con reajuste de escalas y sesgos, manteniendo los encoders de visión (y audio, en su caso) en BF16 sin cuantizar. El resultado son pesos de 15,346 GB que, según las mediciones del autor sobre NVIDIA H200 comparando contra BF16, presentan una divergencia KL de 0,239 en WikiText-2 (80,50% Top-1), 0,287 en chat (83,30% Top-1) y 0,212 en datos held-out (83,40% Top-1). No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre si se aplicaron técnicas de RLHF o DPO en el post-entrenamiento.

## Capacidades

- Generación de texto médico y razonamiento clínico multi-paso, orientado a flujos de trabajo reales.
- Comprensión de imagen médica: radiología 2D y 3D, histopatología, oftalmología y dermatología.
- Procesamiento de documentos médicos y datos EHR en formato FHIR.
- Capacidad multimodal image-text-to-text (pipeline declarado en Hugging Face).
- Soporte de audio médico en la variante 4B (no confirmado para la variante 26B en la información disponible).
- Ventana de contexto de hasta 256K tokens, adecuada para historiales clínicos extensos.
- Modo de razonamiento (reasoning-capable), según la model card del modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- **Radiología asistida en servidores hospitalarios on-premises**: el modelo puede procesar imágenes de radiología 2D y 3D junto con texto clínico para generar informes preliminares o resúmenes de hallazgos, aprovechando su contexto de 256K tokens para incorporar historial del paciente completo. Su diseño MoE con 4B activos reduce el coste computacional por inferencia frente a un denso de 26B.

- **Análisis de histopatología y dermatología**: integración en pipelines de patología digital donde el modelo recibe imágenes de portaobjetos o lesiones cutáneas y genera descripciones estructuradas, con la ventaja de que los pesos del encoder visual permanecen en BF16 y preservan la fidelidad de la representación visual.

- **Procesamiento de historiales clínicos electrónicos (EHR/FHIR)**: dado su entrenamiento con datos FHIR, puede extraer, resumir y razonar sobre registros estructurados de pacientes, útil para sistemas de soporte a la decisión clínica que necesitan correlacionar múltiples episodios asistenciales.

- **Generación de resúmenes de documentos médicos largos**: con 256K tokens de contexto, puede ingerir informes completos, notas de evolución y resultados de laboratorio en una sola pasada para producir resúmenes coherentes, algo crítico en entornos donde fragmentar el historial degrada la calidad.

- **Despliegue en estaciones de trabajo Apple Silicon para prototipado**: esta cuantización MLX 4-bit permite a equipos de investigación ejecutar el modelo en Mac con memoria unificada, facilitando el desarrollo y validación de aplicaciones clínicas antes de escalar a infraestructura de servidor.

- **Asistencia a la codificación clínica**: el modelo puede ayudar a mapear descripciones textuales de diagnósticos y procedimientos a códigos estandarizados (CIE-10, SNOMED), aprovechando su entrenamiento en texto médico y su capacidad de razonamiento multi-paso.

- **Triaje y priorización de casos**: en entornos de alta demanda, puede analizar texto e imagen para clasificar la urgencia de estudios radiológicos o dermatológicos, sirviendo como filtro previo a la revisión del especialista.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles en la información proporcionada son las métricas de fidelidad de cuantización del autor, medidas sobre NVIDIA H200 comparando contra BF16:

| Build | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 15,346 GB | 0,239316 (80,50%) | 0,286998 (83,30%) | 0,212312 (83,40%) |
| Xylolabs MLX 3-bit | 12,953 GB | 0,262191 (79,31%) | 0,318644 (82,16%) | 0,223417 (82,44%) |
| Xylolabs MLX 6-bit | 21,651 GB | 0,133846 (86,24%) | 0,101730 (90,50%) | 0,110569 (88,30%) |
| Xylolabs MLX 8-bit | 27,957 GB | 0,113084 (87,44%) | 0,071283 (92,26%) | 0,097301 (89,24%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MedQA, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM/memoria unificada estimada**: el repositorio ocupa 15,4 GB, por lo que se necesita al menos esa cantidad de memoria unificada disponible en Apple Silicon para cargar los pesos, más overhead de activaciones y contexto KV.
- **GPU recomendadas**: el formato MLX está diseñado para Apple Silicon (series M1, M2, M3, M4 y superiores). Para ejecución en CUDA sería necesario convertir o usar el checkpoint original de Google en PyTorch.
- **¿Cabe en consumer GPU?**: en el ecosistema Apple, sí en equipos con 24 GB o más de memoria unificada (MacBook Pro M-series con 32 GB o superior recomendado para margen de contexto). En GPUs NVIDIA consumer (RTX 4090 con 24 GB) el formato MLX no es directamente compatible.
- **Opciones de despliegue**: `mlx-vlm` y `mlx-lm` (comando `python -m mlx_vlm.generate`). Para el checkpoint original de Google se usarían vLLM, TGI u otras herramientas compatibles con PyTorch/safetensors.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 26B-A4B-it (original) | 26B MoE (4B activos) | 256K | HAI-DEF | safetensors (PyTorch) | Hugging Face (Google) |
| MedGemma 2 26B-A4B-it MLX 4-bit (esta ficha) | 26B MoE (4B activos) | 256K | HAI-DEF | safetensors (MLX) | Hugging Face (Xylolabs) |
| MedGemma 2 4B (E4B) | 4B efectivos | 128K | HAI-DEF | safetensors | Hugging Face (Google) |
| MedGemma 1.5 | No disponible | No disponible | HAI-DEF | safetensors | Hugging Face (Google) |

La comparación con modelos de otros fabricantes (por ejemplo, variantes médicas de Llama o Mistral) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- **Licencia restrictiva**: la licencia HAI-DEF Terms of Use no es de código abierto convencional; impone condiciones específicas para uso comercial y despliegue clínico que deben revisarse antes de cualquier aplicación en producción.
- **Riesgo de alucinación**: como todo modelo generativo, puede producir información médica plausible pero incorrecta; en contexto clínico esto es especialmente crítico y exige supervisión humana.
- **Sesgos conocidos**: no se documentan sesgos específicos en la información disponible, pero los datos médicos de entrenamiento pueden reflejar sesgos demográficos y geográficos de las poblaciones representadas.
- **Idiomas**: no se especifican los idiomas soportados; el rendimiento en castellano no está garantizado ni documentado.
- **Cuantización 4-bit**: aunque la fidelidad medida es razonable (80-83% Top-1), existe degradación respecto a BF16, especialmente en tareas sensibles a matices; para uso clínico real se recomendaría evaluar las variantes 6-bit u 8-bit.
- **Compatibilidad limitada**: el formato MLX solo funciona en Apple Silicon; no es desplegable directamente en infraestructura NVIDIA o AMD sin conversión.
- **Contexto de 256K**: aunque la ventana es amplia, el rendimiento efectivo en los extremos del contexto no está verificado en la información disponible.
- **Uso clínico**: el modelo no está certificado como dispositivo médico; su uso en diagnóstico o tratamiento requiere validación regulatoria independiente.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Variante 3-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
