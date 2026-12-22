# SandLogicTechnologies/medgemma-2-E4B-it-GGUF

## Resumen

MedGemma 2 E4B IT es un modelo multimodal de lenguaje orientado al ámbito sanitario, desarrollado por Google como derivado especializado de la familia Gemma 4. Está afinado por instrucciones para tareas clínicas: razonamiento médico, comprensión de imágenes médicas, procesamiento de documentos clínicos y llamada a herramientas. Esta ficha corresponde a la versión cuantizada en GGUF publicada por SandLogicTechnologies, pensada para inferencia local con llama.cpp.

El modelo parte de la arquitectura Gemma 4 E4B, un transformer decoder-only denso con unos 8.000 millones de parámetros totales y aproximadamente 4.500 millones efectivos, con una ventana de contexto de 128.000 tokens. Acepta entradas de texto, imagen, vídeo e imágenes volumétricas, y produce texto como única modalidad de salida. Su idioma principal es el inglés.

La relevancia de esta publicación radica en que ofrece variantes cuantizadas (IQ3_M, IQ4_NL, IQ4_XS y Q6_K) que reducen el peso de 14,02 GB en BF16 hasta 4,39-5,78 GB, lo que permite desplegar un modelo médico multimodal en hardware con memoria limitada, manteniendo la licencia HAI-DEF del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 E4B, transformer decoder-only denso |
| Parametros totales | ~8B (7.518.069.290 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso); ~4,5B efectivos segun la model card |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | GGUF: IQ3_M (~4,39 GB), IQ4_NL (~4,85 GB), IQ4_XS (~4,74 GB), Q6_K (~5,78 GB) |
| Idiomas soportados | Ingles (idioma principal) |
| Licencia | other (Health AI Developer Foundations, HAI-DEF, Terms of Use) |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal mmproj en BF16 (GGUF) |

## Arquitectura y entrenamiento

MedGemma 2 E4B IT hereda el modelo fundacional Gemma 4 E4B y conserva su arquitectura, incluidos los codificadores de visión nativos de Gemma 4. Se trata de un transformer decoder-only denso con unos 8.000 millones de parámetros totales y 4.500 millones efectivos, capaz de procesar texto, imagen, vídeo e imágenes volumétricas y de generar texto.

El ajuste por instrucciones se realizó sobre conjuntos de datos sanitarios licenciados y anonimizados que incluyen preguntas y respuestas médicas, registros clínicos, imágenes médicas y documentos sanitarios. Según la model card, el post-entrenamiento se orientó a razonamiento clínico, respuestas fundamentadas y llamada a herramientas nativa. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas concretas de RLHF o DPO.

## Capacidades

- Conocimiento médico y razonamiento clínico: responde preguntas médicas y analiza información clínica.
- Comprensión de imágenes médicas: interpretación orientada a investigación en radiología, histopatología, dermatología y otras modalidades.
- Comprensión de documentos médicos: extracción estructurada de información de informes de laboratorio, recetas y documentos clínicos.
- Procesamiento de contexto largo: análisis y resumen de historiales clínicos electrónicos longitudinales y documentos extensos gracias a la ventana de 128K tokens.
- Llamada a herramientas nativa (tool calling): genera consultas FHIR, consultas SQL y código Python para integrarse con aplicaciones sanitarias externas.
- Multimodalidad de entrada: texto, imagen, vídeo e imágenes volumétricas; salida únicamente textual.
- Capacidad multilingüe: limitada al inglés como idioma principal.
- Despliegue local eficiente: las variantes GGUF permiten inferencia en entornos con recursos restringidos mediante llama.cpp.

## Casos de uso

- Asistentes sanitarios conversacionales: el modelo puede gestionar diálogos multi-turno con contexto clínico extenso gracias a su ventana de 128K tokens, útil para aplicaciones de orientación y recuperación de información médica.
- Análisis de imágenes médicas en investigación: con el proyector multimodal mmproj y llama-mtmd-cli se pueden procesar radiografías, histopatologías o imágenes dermatológicas para describir hallazgos en entornos de estudio.
- Procesamiento de documentos clínicos: extracción estructurada de datos de informes de laboratorio, recetas y notas clínicas, aprovechando su capacidad de comprensión documental.
- Resumen de historiales clínicos longitudinales: condensar registros electrónicos extensos en resúmenes estructurados, escenario donde el contexto de 128K tokens es determinante.
- Integración con sistemas FHIR y bases de datos: mediante tool calling nativo, el modelo puede generar consultas FHIR o SQL para recuperar y cruzar información de sistemas sanitarios.
- Automatización de flujos con código Python: generación de scripts de análisis de datos clínicos o de preprocesado de imágenes médicas integrados en pipelines de investigación.
- Despliegue en entornos con recursos limitados: las variantes IQ3_M e IQ4_XS permiten ejecutar el modelo en equipos con GPU de consumo o incluso en CPU, facilitando prototipado local sin infraestructura de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~4,4 GB (IQ3_M) y ~5,8 GB (Q6_K) solo para los pesos; hay que añadir el proyector multimodal mmproj en BF16 y la memoria del contexto KV, que crece con la longitud de contexto (hasta 128K tokens).
- GPU recomendadas: para Q6_K y contexto largo, GPU con 16-24 GB de VRAM (RTX 4090, A10, L4); para IQ3_M/IQ4_XS con contexto moderado, GPU de 8-12 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con cuantizaciones IQ3_M, IQ4_NL o IQ4_XS y contextos reducidos; también es viable en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (llama-mtmd-cli para multimodal), Ollama y otros runners compatibles con GGUF; el tag endpoints_compatible indica compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| MedGemma 2 E4B IT (esta ficha, GGUF) | ~8B totales, ~4,5B efectivos | 128K | Texto, imagen, vídeo, volumétrico | HAI-DEF (other) | GGUF |
| google/medgemma-2-E4B-it (original) | ~8B totales, ~4,5B efectivos | 128K | Texto, imagen, vídeo, volumétrico | HAI-DEF (other) | BF16 (safetensors) |
| Gemma 4 E4B (base) | ~8B totales, ~4,5B efectivos | 128K | Texto, imagen, vídeo, volumétrico | Gemma Terms of Use | safetensors |

La comparativa con otros modelos médicos de terceros no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al estar entrenado con datos sanitarios anonimizados, puede heredar sesgos de dichas fuentes.
- Riesgo de alucinación: presente como en cualquier modelo generativo; la model card no reporta tasas específicas. En contextos clínicos, toda salida requiere validación profesional.
- Limitaciones de idioma: el idioma principal es el inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Limitaciones de cuantización: IQ3_M puede degradar el razonamiento clínico complejo, la interpretación de imágenes y la extracción detallada; IQ4_NL e IQ4_XS requieren validación frente al modelo BF16 original; Q6_K prioriza fidelidad numérica a costa de mayor memoria.
- Restricciones de licencia: la licencia HAI-DEF (Health AI Developer Foundations Terms of Use) impone condiciones específicas para uso comercial y sanitario; es necesario revisar los términos antes de desplegar en producción.
- Caveat para producción: el modelo está orientado a investigación y desarrollo de aplicaciones; no debe usarse como dispositivo médico ni para diagnóstico sin validación regulatoria y supervisión clínica.
- El repositorio tiene 36 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SandLogicTechnologies/medgemma-2-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Proyector multimodal (referenciado en la model card): SandLogicTechnologies/mmproj-medgemma-2-E4B-it-BF16.gguf
