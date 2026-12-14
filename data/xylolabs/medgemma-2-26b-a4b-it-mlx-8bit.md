# Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit

## Resumen

MedGemma 2 26B-A4B-it es un modelo multimodal de Google, parte de la colección MedGemma 2, construido sobre la arquitectura Gemma 4 sin modificaciones estructurales de la base. Se distribuye como un checkpoint instruction-tuned de tipo Mixture-of-Experts con 26B parámetros totales y aproximadamente 4B activos por token, pensado para despliegues en servidores on-premises hospitalarios y nube privada. Esta ficha concreta describe la cuantización MLX de 8 bits publicada por Xylolabs para su uso con `mlx-lm` y `mlx-vlm` en hardware Apple Silicon.

El modelo base resuelve la comprensión de texto e imagen de dominio médico: razonamiento clínico, interpretación de radiología 2D y 3D, histopatología, oftalmología, dermatología y documentos médicos, además de datos EHR basados en FHIR. Frente a MedGemma 1 y 1.5, que empleaban un codificador visual derivado de MedSigLIP, MedGemma 2 usa los codificadores visuales nativos de Gemma 4 y añade capacidad de razonamiento explícito, orientada a flujos de trabajo clínicos reales.

La relevancia de esta variante concreta es práctica: permite ejecutar un modelo médico multimodal de 26B en Mac con memoria unificada, manteniendo el codificador visual SigLIP en BF16 sin cuantizar. El repo ocupa 28,0 GB y la cuantización 8-bit conserva una fidelidad alta respecto a BF16 según las métricas de divergencia KL publicadas por el autor de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), variante Mixture-of-Experts; codificador visual SigLIP nativo de Gemma 4 |
| Parametros totales | 26B (según nomenclatura del modelo base) |
| Parametros activos | Aproximadamente 4B por token (MoE, designación A4B) |
| Longitud de contexto | Hasta 256K tokens (modelo base 26B A4B) |
| Tipos de cuantizacion | 8-bit (esta variante); existen variantes MLX 3-bit, 4-bit y 6-bit del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | safetensors (MLX), vision encoder en BF16 |
| Libreria | mlx |
| Tamano del repo | 28,0 GB |
| Pipeline | image-text-to-text |
| Modelo base | google/medgemma-2-26B-A4B-it |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4 sin modificaciones en la base: un transformer decoder-only con diseño Mixture-of-Experts en la variante de 26B, con aproximadamente 4B parámetros activos por token. El componente visual emplea los codificadores nativos de Gemma 4 (SigLIP) en lugar del enfoque MedSigLIP de las generaciones anteriores. El post-entrenamiento del LLM parte de Gemma 4 y utiliza datos médicos diversos: texto médico, pares pregunta-respuesta clínicos, datos EHR basados en FHIR, imágenes de radiología 2D y 3D, histopatología, oftalmología, dermatología y documentos médicos. La variante de 4B añade además audio médico; esta variante de 26B no lo menciona.

La cuantización de Xylolabs aplica un método OBS (Optimal Brain Surgeon) en dos pasadas con refit de escalas y sesgos, manteniendo los codificadores visuales (y de audio, cuando existen) en BF16 sin cuantizar. Según las métricas del autor, la divergencia KL frente a BF16 en WikiText-2 es de 0,113084 con un 87,44% de coincidencia Top-1; en chat, 0,071283 con 92,26% Top-1; y en held-out, 0,097301 con 89,24% Top-1. No se detalla en la información disponible el número de tokens de entrenamiento ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento clínico en dominio médico, con modo de razonamiento explícito orientado a flujos de trabajo clínicos.
- Comprensión de imagen médica: radiología 2D y 3D, histopatología, oftalmología y dermatología.
- Procesamiento de documentos médicos y datos EHR estructurados basados en FHIR.
- Entrada image-text-to-text: acepta pares de imagen y texto en la misma conversación.
- Conversación multi-turno con ventana de contexto de hasta 256K tokens en el modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidad de audio: no incluida en la variante de 26B (solo en la de 4B).

## Casos de uso

- Interpretación de radiología en entorno hospitalario: el modelo puede recibir una imagen de tórax o una serie 3D y generar un resumen de hallazgos; su contexto de 256K permite adjuntar informes previos y metadatos del estudio en la misma consulta.
- Apoyo a la documentación clínica: a partir de notas, informes y datos FHIR, el modelo puede resumir historiales y estructurar la información para el expediente electrónico, aprovechando el post-entrenamiento sobre datos EHR.
- Triaje asistido en dermatología: clasificación y descripción de lesiones cutáneas con generación de texto explicativo, adecuado por el entrenamiento específico en imágenes dermatológicas.
- Análisis de histopatología: descripción de patrones tisulares en imágenes de microscopía y generación de borradores de informe, con la ventaja de ejecutarse on-premises para cumplir requisitos de privacidad.
- Despliegue local en Mac para investigación: con `mlx-vlm` y esta cuantización 8-bit, un investigador puede ejecutar el modelo en un equipo Apple Silicon sin enviar datos clínicos a la nube.
- Formación médica y simulación de casos: generación de preguntas y respuestas razonadas sobre casos clínicos con imagen asociada, útil para materiales docentes.
- Preprocesamiento de documentos médicos: extracción y resumen de información de informes escaneados combinando OCR externo con la comprensión image-text del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor de la cuantización publica métricas de fidelidad frente a BF16:

| Build | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 8-bit | 27,957 GB | 0,113084 (87,44%) | 0,071283 (92,26%) | 0,097301 (89,24%) |
| Xylolabs MLX 3-bit | 12,953 GB | 0,262191 (79,31%) | 0,318644 (82,16%) | 0,223417 (82,44%) |
| Xylolabs MLX 4-bit | 15,346 GB | 0,239316 (80,50%) | 0,286998 (83,30%) | 0,212312 (83,40%) |
| Xylolabs MLX 6-bit | 21,651 GB | 0,133846 (86,24%) | 0,101730 (90,50%) | 0,110569 (88,30%) |

Las métricas se midieron en NVIDIA H200 con PyTorch comparando contra BF16.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 28,0 GB; se necesita al menos esa cantidad de memoria unificada más overhead de ejecución (recomendable 36-48 GB o más en Apple Silicon).
- GPU Apple Silicon: Mac con chip M-series y memoria unificada suficiente; el formato MLX está optimizado para estos chips.
- GPU NVIDIA: no es el target de esta cuantización; para CUDA conviene usar los pesos originales en PyTorch o formatos GGUF/vLLM del modelo base.
- Cabría en Mac Studio con 64 GB o más; en MacBook Pro de 48 GB es ajustado pero viable con contexto reducido.
- Opciones de despliegue: `mlx-vlm` y `mlx-lm` (comando `python -m mlx_vlm.generate`); para otros entornos, usar el modelo base con vLLM, TGI o llama.cpp según formato disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| MedGemma 2 26B-A4B-it (MLX 8-bit) | 26B totales, ~4B activos | 256K | HAI-DEF | MLX safetensors |
| MedGemma 2 4B (E4B) | 4B efectivos | 128K | HAI-DEF | Original Google |
| MedGemma 1.5 | No disponible | No disponible | HAI-DEF | Original Google |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La diferencia principal entre la variante de 26B y la de 4B es el despliegue objetivo (servidor frente a edge) y el contexto (256K frente a 128K).

## Limitaciones y advertencias

- Licencia HAI-DEF: uso sujeto a los términos de Health AI Developer Foundations de Google; revisar restricciones para uso comercial y clínico antes de desplegar.
- Modelo de dominio médico: no debe usarse como sustituto del juicio clínico profesional; requiere validación y supervisión humana.
- Riesgo de alucinación inherente a los modelos generativos, especialmente crítico en contexto sanitario.
- Idiomas soportados no especificados: no se garantiza un rendimiento uniforme fuera del inglés.
- La cuantización 8-bit introduce una divergencia medible frente a BF16 (KL de 0,11 en WikiText-2); para aplicaciones de alta precisión puede ser preferible el modelo original.
- Solo disponible en formato MLX: no es directamente utilizable en CUDA sin conversión.
- Sin datos publicados de benchmarks clínicos estándar en la información disponible.
- El recuento de parámetros no está verificado por Hugging Face; no inferir tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Cuantización MLX 3-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Cuantización MLX 4-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- Cuantización MLX 6-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
