# Ramkan7/DeepSeek-OCR-2-Indic

## Resumen

DeepSeek-OCR-2-Indic es un adaptador LoRA (PEFT) publicado por el usuario Ramkan7 sobre el modelo base deepseek-ai/DeepSeek-OCR-2, orientado a tareas de reconocimiento óptico de caracteres (OCR) y reconocimiento de escritura manuscrita en lenguas índicas. El adaptador se distribuye como un conjunto de pesos safetensors de aproximadamente 0,2 GB, lo que corresponde al tamaño típico de un ajuste LoRA sobre un modelo multimodal de gran tamaño, y se integra en el pipeline image-text-to-text de Hugging Face.

El modelo aborda un problema concreto: los sistemas OCR multimodales entrenados predominantemente con datos en inglés y chino rinden de forma deficiente en escrituras brahmicas (devanagari, bengalí, gujarati, oriya, gurmukhi, tamil, telugu) y en árabe cuando se aplican a documentos reales con tipografías variadas o texto manuscrito. El adaptador busca especializar el modelo base en esos alfabetos sin necesidad de reentrenar el modelo completo.

Es relevante ahora porque la digitalización de archivos administrativos, judiciales y educativos en India y en comunidades diaspóricas requiere OCR multilingüe fiable, y las soluciones propietarias suelen tener costes por página elevados. La licencia, sin embargo, es de investigación y uso interno, y el acceso está restringido (gated), lo que condiciona su adopción en producción. La información pública disponible sobre el adaptador es muy limitada: no se detallan hiperparámetros de entrenamiento, composición del dataset ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base multimodal DeepSeek-OCR-2 (image-text-to-text) |
| Parametros totales | no disponible (el adaptador pesa ~0,2 GB; el modelo base no se especifica en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos del adaptador se distribuyen en safetensors; la cuantizacion aplicable depende del modelo base) |
| Idiomas soportados | en, hi, mr, bn, gu, or, pa, ta, te (ingles, hindi, marati, bengali, gujarati, oriya, punyabi, tamil, telugu) |
| Licencia | research-and-internal-use (licencia personalizada, uso de investigacion y uso interno) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, matrices de bajo rango inyectadas en las capas del transformer del modelo base deepseek-ai/DeepSeek-OCR-2. No se trata de un modelo completo: para su uso es necesario cargar el modelo base y aplicar el adaptador mediante la librería PEFT. El repositorio ocupa 0,2 GB, coherente con un conjunto de adaptadores de rango bajo sobre un modelo multimodal de varios miles de millones de parámetros, aunque el número exacto de parámetros del modelo base no figura en la información proporcionada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset (proporción de documentos escaneados frente a manuscritos, fuentes tipográficas, resolución de imagen), ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del adaptador más allá del ajuste supervisado estándar de tipo LoRA. El modelo base DeepSeek-OCR-2 es un sistema multimodal de OCR desarrollado por DeepSeek; los detalles de su arquitectura interna (encoder visual, proyector, decoder de lenguaje) deben consultarse en la model card del repositorio base.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos en inglés y en ocho lenguas índicas: hindi, marati, bengalí, gujarati, oriya, punyabi, tamil y telugu.
- Reconocimiento de escritura manuscrita (tag handwriting-recognition), presumiblemente en los mismos alfabetos.
- Conversión de imagen a texto (pipeline image-text-to-text): el modelo recibe una imagen y genera una secuencia de texto transcrito.
- Cobertura de escrituras brahmicas: devanagari (hindi, marati), bengalí, gujarati, oriya, gurmukhi (punyabi), tamil y telugu.
- Capacidad de procesar documentos con mezcla de inglés y lengua índica, dado que el inglés figura entre los idiomas declarados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades especiales adicionales (modo thinking, visión general, audio): no disponible.

## Casos de uso

- Digitalización de archivos administrativos en India: el adaptador permite transcribir formularios, certificados y expedientes escaneados en hindi, bengalí o tamil, reduciendo la introducción manual de datos en oficinas públicas. Es adecuado porque cubre los alfabetos brahmicos que los OCR genéricos suelen confundir.
- Reconocimiento de manuscritos históricos y literarios: para bibliotecas y proyectos de humanidades digitales que conservan cartas o manuscritos en devanagari o gurmukhi, el adaptador puede generar transcripciones iniciales que luego revisa un paleógrafo.
- Extracción de datos de facturas y recibos multilingües: en comercios con clientela diaspórica, el modelo puede leer recibos con texto mixto inglés-hindi o inglés-gujarati y volcar los campos a un sistema contable.
- Procesamiento de documentación educativa: transcripción de exámenes, apuntes y libros de texto en lenguas regionales para plataformas de aprendizaje, aprovechando la cobertura de ocho idiomas con un único adaptador.
- Accesibilidad para personas con discapacidad visual: integración en aplicaciones móviles que lean en voz alta carteles, menús o documentos en lenguas índicas, usando el adaptador sobre el modelo base en un servidor con GPU.
- Investigación en OCR multilingüe: como punto de partida para experimentos de ajuste fino adicional o para comparar el rendimiento de LoRA frente a ajuste completo en tareas de OCR con escrituras de baja资源, dado que la licencia permite uso de investigación.
- Digitalización de prensa regional: transcripción de periódicos en tamil, telugu o marati para hemerotecas digitales, con revisión humana posterior dada la variabilidad tipográfica de la prensa antigua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del adaptador no incluye métricas como CER (character error rate), WER (word error rate), exact match ni comparaciones con otros sistemas OCR en los idiomas cubiertos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; depende enteramente del modelo base DeepSeek-OCR-2, cuyas dimensiones no se detallan en la información proporcionada. El adaptador en sí ocupa ~0,2 GB en disco y se suma a la memoria del modelo base.
- GPU recomendadas: no disponible. Para modelos multimodales de OCR de escala comparable se suelen emplear A100 (40/80 GB), H100 o L40S; para el modelo base concreto debe consultarse su model card.
- ¿Cabe en GPU de consumo? No disponible. Un adaptador LoRA de 0,2 GB no impone por sí mismo requisitos de VRAM, pero el modelo base multimodal sí puede exceder la memoria de tarjetas como la RTX 4090 (24 GB) según su tamaño y precisión.
- Opciones de despliegue: carga mediante la librería PEFT sobre el modelo base; el pipeline image-text-to-text de Transformers es el mecanismo documentado. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros adaptadores OCR para lenguas índicas ni con sistemas como Tesseract, PaddleOCR, Surya o modelos multimodales de OCR de otros proveedores, ni datos de rendimiento que permitan una comparación fundamentada.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia research-and-internal-use limita el uso comercial y de producción; es imprescindible revisar los términos completos antes de cualquier despliegue externo.
- Acceso restringido (gated): el repositorio exige aceptar condiciones en Hugging Face, lo que añade fricción a la reproducibilidad y a la integración automatizada.
- Ausencia de evaluación publicada: no hay métricas de CER/WER ni validación en conjuntos de test, por lo que se desconoce la calidad real frente a alternativas.
- Riesgo de alucinación: como modelo generativo multimodal, puede producir texto plausible pero inexistente en la imagen, especialmente en documentos degradados o con tipografías poco frecuentes; requiere verificación humana en contextos críticos.
- Sesgos y cobertura desigual: la calidad puede variar notablemente entre alfabetos; la información no detalla el volumen de datos por idioma, por lo que lenguas con menos recursos (oriya, punyabi) podrían rendir peor.
- Limitaciones de contexto e imagen: no se documentan la resolución máxima de entrada ni la longitud máxima de salida, lo que impide garantizar la transcripción de documentos de varias páginas en una sola pasada.
- Dependencia del modelo base: cualquier limitación del modelo base DeepSeek-OCR-2 (arquitectura, contexto, sesgos de entrenamiento) se hereda; el adaptador solo modifica el comportamiento en la tarea ajustada.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento ni issues, lo que indica un artefacto reciente y sin validación comunitaria.
- Idiomas no cubiertos: no incluye urdu, asamés, kannada ni malayalam, lenguas relevantes en el contexto índico.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/Ramkan7/DeepSeek-OCR-2-Indic
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-OCR-2
- Paper referenciado en los tags (arXiv:2205.06740): https://arxiv.org/abs/2205.06740
- Librería PEFT: https://github.com/huggingface/peft
