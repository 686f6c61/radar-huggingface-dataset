# rbourgeat/medgemma-2-26B-A4B-it-oQ8e-mtp

## Resumen

MedGemma 2 26B-A4B-it-oQ8e-mtp es una cuantización de precisión mixta de 8 bits del modelo médico multimodal MedGemma 2 26B MoE (A4B) de Google, publicada por el usuario rbourgeat. No se trata de un lanzamiento oficial de Google: es un derivado convertido con la herramienta oMLX v0.8.5 al formato MLX, pensado para ejecutarse en hardware Apple Silicon. El modelo base es un transformer decoder-only de tipo Mixture-of-Experts construido sobre la arquitectura Gemma 4, sin modificaciones estructurales respecto a esta.

El modelo resuelve tareas de comprensión de texto e imagen en el ámbito sanitario: razonamiento clínico, interpretación de imágenes radiológicas 2D y 3D, histopatología, oftalmología, dermatología y documentos médicos. Con 26.225 millones de parámetros totales y aproximadamente 3.800 millones activos por token, ofrece un equilibrio entre capacidad y coste computacional que lo hace apto para servidores on-premise hospitalarios y despliegues en nube privada.

Es relevante ahora porque la familia MedGemma 2 supone un salto desde la respuesta pasiva a preguntas multimodales hacia modelos con capacidad de razonamiento orientados a flujos clínicos reales. Esta variante cuantizada concreta reduce el peso del repositorio a 28,8 GB y añade una cabeza de borrador MTP (multi-token prediction) para decodificación especulativa, lo que acelera la inferencia en equipos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), Mixture-of-Experts |
| Parametros totales | 26.225.647.442 (25,2B segun model card del base) |
| Parametros activos | ~3,8B por token |
| Longitud de contexto | Validada hasta 128K tokens (la variante 26B admite hasta 256K) |
| Tipos de cuantizacion | oQ8e (precisión mixta de 8 bits) con cabeza MTP |
| Idiomas soportados | No disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | safetensors (MLX) |
| Capas | 30 |
| Ventana deslizante | 1.024 tokens |
| Expertos | 8 activos / 128 totales + 1 compartido |
| Vocabulario | 262K tokens |
| Encoder de vision | ~550M parametros |
| Modalidades de entrada | Texto y vision (imagenes, volumenes, video) |
| Modalidad de salida | Solo texto |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4 sin modificaciones: transformer decoder-only con atención local y global en proporción 5 a 1. La codificación posicional usa p-RoPE con p = 0,25 en las capas de atención global y RoPE estándar en las locales, con frecuencias de 1M y 10k respectivamente. La variante 26B es Mixture-of-Experts con 8 expertos activos de 128 totales más uno compartido, lo que da unos 3,8B de parámetros activos por token.

El post-entrenamiento parte de Gemma 4 y utiliza datos médicos desidentificados y con licencia: texto médico, pares pregunta-respuesta clínicos, datos EHR basados en FHIR, imágenes de radiología 2D y 3D, histopatología, oftalmología, dermatología y documentos médicos. A diferencia de MedGemma 1 y 1.5, que empleaban un encoder de visión derivado de MedSigLIP, MedGemma 2 usa los encoders de visión nativos de Gemma 4 sin preentrenamiento médico adicional del encoder. Esta variante cuantizada añade una cabeza de borrador MTP para decodificación especulativa, que permite generar varios tokens candidatos por paso y validarlos en paralelo.

## Capacidades

- Generación de texto y razonamiento clínico multi-paso sobre contenido médico.
- Comprensión de imágenes médicas: radiología 2D y 3D, volúmenes, histopatología, oftalmología y dermatología.
- Procesamiento de vídeo como entrada visual.
- Interpretación de documentos médicos e informes clínicos.
- Respuesta a preguntas médicas multimodales (image-text-to-text).
- Razonamiento con modo de pensamiento (etiquetas think) heredado del post-entrenamiento de Gemma 4.
- Soporte de conversación multi-turno con contexto largo (hasta 128K tokens validados).
- Decodificación especulativa mediante cabeza MTP para acelerar la generación.
- No dispone de entrada de audio en la variante 26B (solo la 4B lo soporta).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Triaje radiológico asistido: el modelo puede analizar imágenes de radiología 2D y 3D junto con el historial textual del paciente para generar borradores de informes que el radiólogo revisa, aprovechando el encoder de visión de ~550M parámetros y el contexto de 128K tokens para incluir series completas.
- Apoyo a la decisión clínica en servidor hospitalario on-premise: al tener solo ~3,8B parámetros activos, puede desplegarse en infraestructura privada con requisitos de VRAM moderados, manteniendo los datos de pacientes dentro del perímetro del hospital.
- Análisis de histopatología y dermatología: clasificación y descripción asistida de imágenes de tejidos y lesiones cutáneas, generando texto estructurado que se integra en el sistema de anatomía patológica.
- Procesamiento de documentación clínica: extracción y resumen de información de informes médicos e historiales EHR en formato FHIR, con ventanas de contexto largas para documentos extensos.
- Segunda lectura de oftalmología: interpretación asistida de imágenes de fondo de ojo y generación de hallazgos descriptivos para revisión por especialistas.
- Investigación clínica y anotación de datasets: generación automática de descripciones de imágenes médicas para etiquetado y curación de conjuntos de datos, acelerando la preparación de corpus anotados.
- Asistente de formación médica: entorno de preguntas y respuestas multimodales sobre casos clínicos con imágenes, útil para residentes, con la salvedad de que requiere supervisión experta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del modelo base menciona una evaluación en múltiples tareas médicas multimodales, pero los datos concretos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 28,8 GB en cuantización oQ8e de 8 bits, por lo que se necesitan al menos ~29 GB de memoria unificada o VRAM para cargar los pesos completos.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente (M2/M3/M4 Max o Ultra con 32 GB o más); el formato MLX no está pensado para GPU NVIDIA.
- En GPU NVIDIA: requeriría conversión a otro formato (GGUF, safetensors estándar) y al menos 32 GB de VRAM en 8 bits; una A100 de 40/80 GB o H100 son holgadas, una RTX 4090 de 24 GB no basta para los pesos completos en 8 bits.
- Despliegue: MLX (librería nativa de Apple), con la herramienta oMLX para la conversión; para otros entornos haría falta reconvertir el modelo.
- Latencia y throughput: no disponibles; la cabeza MTP debería mejorar la velocidad de decodificación respecto a una generación autorregresiva estándar, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedGemma 2 26B-A4B-it-oQ8e-mtp (esta ficha) | 26,2B totales / ~3,8B activos | 128K validados | HAI-DEF | MLX, comunidad |
| google/medgemma-2-26B-A4B-it (base) | 25,2B totales / ~3,8B activos | 128K validados | HAI-DEF | Oficial Google, safetensors |
| MedGemma 2 4B (E4B) | ~8B totales / 4,5B efectivos | 128K | HAI-DEF | Oficial Google, edge/móvil |
| MedGemma 1.5 | No disponible en la información | No disponible | HAI-DEF | Oficial Google |

La diferencia principal frente al modelo base es el formato (MLX frente a safetensors estándar), la cuantización de 8 bits y la cabeza MTP; el rendimiento cualitativo debería ser comparable al base con una ligera pérdida por cuantización. La variante 4B sacrifica capacidad por despliegue en dispositivos, mientras que esta 26B prioriza razonamiento en servidor.

## Limitaciones y advertencias

- No es un producto sanitario: la licencia HAI-DEF restringe el uso a investigación y desarrollo; no debe emplearse para diagnóstico o tratamiento sin validación regulatoria y supervisión clínica.
- Riesgo de alucinación: como todo LLM, puede generar hallazgos o referencias inexistentes; en contexto médico el impacto es crítico y exige revisión humana.
- La cuantización de 8 bits introduce pérdida de precisión respecto al modelo base; no se han publicado evaluaciones del impacto de esta cuantización concreta.
- El encoder de visión no recibió preentrenamiento médico adicional, lo que puede limitar el rendimiento en modalidades muy especializadas frente a MedGemma 1.5.
- Idiomas soportados no documentados; no se garantiza un rendimiento uniforme fuera del inglés.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: los términos HAI-DEF de Google condicionan el uso comercial y la redistribución; revisar antes de producción.
- Esta variante la mantiene un tercero (rbourgeat), no Google; sin garantías de soporte ni actualizaciones.
- El formato MLX limita el despliegue a hardware Apple; no es portable directamente a ecosistemas CUDA.
- Contexto validado a 128K aunque la arquitectura 26B admita 256K; usar más allá de 128K no está verificado.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/rbourgeat/medgemma-2-26B-A4B-it-oQ8e-mtp
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Colección MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- Google Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- GitHub de Google Health: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Herramienta oMLX: https://github.com/jundot/omlx
- Model card MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
- Arquitectura Gemma 4: https://gemma.ai/models/gemma-4/
- Model card Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Publicación: Sellergren, A., et al. "An open vision-language model for diverse medical applications." Nature Medicine (2026).
