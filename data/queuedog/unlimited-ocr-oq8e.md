# queuedog/Unlimited-OCR-oQ8e

## Resumen

Unlimited-OCR-oQ8e es una cuantización de precisión mixta del modelo Unlimited-OCR, publicada por el usuario queuedog en Hugging Face. El checkpoint se ha generado con la herramienta oQ (oMLX v0.8.7), un esquema de cuantización mixta que combina capas en 8 bits afines con grupos de 64 pesos y capas mantenidas en BF16. El resultado es un checkpoint de 3,336 mil millones de parámetros lógicos que ocupa 3,650 GiB en disco, con un promedio efectivo de 9,399 bits por peso.

El modelo está orientado a tareas de reconocimiento óptico de caracteres (OCR) y combina dos componentes diferenciados: un modelo de lenguaje de 2,937 mil millones de parámetros y un codificador de visión de 0,399 mil millones. Esta separación indica una arquitectura multimodal de tipo visión-lenguaje, donde el codificador visual procesa las imágenes y el modelo de lenguaje genera el texto reconocido o las respuestas asociadas.

La relevancia de esta publicación es acotada: se trata de un artefacto de cuantización derivado, no de un modelo original, y la información pública disponible es muy limitada (sin model card completa, sin licencia declarada, sin benchmarks ni idiomas especificados). Su interés principal reside en mostrar el resultado de aplicar cuantización mixta con oQ a un modelo OCR multimodal para reducir el espacio de almacenamiento manteniendo parte de las capas en BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Multimodal visión-lenguaje (modelo de lenguaje + codificador de visión); arquitectura interna no disponible |
| Parámetros totales | 3,336B lógicos (2,937B en el modelo de lenguaje + 0,399B en visión) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Cuantización mixta oQ (oMLX v0.8.7): 8 bits afines con grupo de 64 (88,019% de los pesos) y BF16 (11,981%); promedio efectivo de 9,399 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería mlx, con custom_code) |

## Arquitectura y entrenamiento

El checkpoint se compone de dos bloques diferenciados según el desglose de almacenamiento publicado: un modelo de lenguaje de 2,937 mil millones de parámetros lógicos (3,122 GB / 2,907 GiB) y un codificador de visión de 0,399 mil millones de parámetros lógicos (0,797 GB / 0,743 GiB). La presencia de un codificador visual junto al modelo de lenguaje confirma una arquitectura multimodal de tipo visión-lenguaje, adecuada para tareas de OCR sobre imágenes.

La cuantización se ha realizado con oQ (oMLX v0.8.7), que aplica precisión mixta: el 88,019% de los pesos lógicos (2,936B) se almacena en formato afín de 8 bits con grupo de 64, con un coste efectivo de 8,50 bits por peso, mientras que el 11,981% restante (0,400B) se mantiene en BF16, con 16,00 bits por peso. El promedio efectivo resultante es de 9,399 bits por peso. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni sobre si hubo ajuste con RLHF o DPO. Tampoco se dispone de detalles sobre innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento óptico de caracteres (OCR): la denominación del modelo y la presencia de un codificador de visión indican capacidad para extraer texto a partir de imágenes.
- Procesamiento multimodal: combinación de entrada visual con un modelo de lenguaje para tareas de visión-lenguaje.
- Generación de texto asociada a la salida OCR (transcripción, estructuración del texto reconocido), aunque no hay documentación que detalle el formato exacto de salida.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Digitalización de documentos escaneados: el modelo puede procesar imágenes de páginas escaneadas y devolver el texto reconocido, usando el codificador de visión para interpretar la imagen y el modelo de lenguaje para generar la transcripción.
- Extracción de texto en flujos de gestión documental: integrado en un pipeline que recibe facturas, formularios o contratos en imagen y produce texto estructurado para su posterior indexación o almacenamiento.
- Accesibilidad: conversión de capturas de pantalla, fotografías de libros o carteles en texto legible por lectores de pantalla o sistemas de síntesis de voz.
- Procesamiento de archivo histórico: transcripción de documentos digitalizados para su incorporación a bases de datos de consulta o corpus de investigación.
- Preprocesado para búsqueda y RAG: extracción del texto de PDFs e imágenes para alimentar índices vectoriales o motores de búsqueda documental.
- Despliegue local en Apple Silicon: al estar empaquetado en formato MLX, el checkpoint está pensado para ejecutarse en equipos con chip de Apple mediante la librería MLX, lo que permite uso en estaciones de trabajo locales sin GPU dedicada de NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el checkpoint ocupa 3,650 GiB (3,919 GB) en disco. Con cuantización de 8 bits mixta y 3,336B parámetros lógicos, la inferencia requiere al menos el tamaño del checkpoint en memoria más los buffers de activaciones; no se dispone de cifras oficiales de VRAM.
- GPU recomendadas: no disponible. El formato MLX indica que el destino principal son equipos con chip de Apple (serie M), no GPUs NVIDIA.
- Compatibilidad con GPU de consumo: no hay datos oficiales. Por tamaño de checkpoint (3,650 GiB), encajaría en equipos con memoria unificada de 8 GB o superior en Apple Silicon, aunque no está confirmado por el autor.
- Opciones de despliegue: librería MLX (formato nativo del checkpoint). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el campo `custom_code` sugiere que requiere código personalizado para cargar el modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable con alternativas de la misma categoría. El modelo es una cuantización derivada de Unlimited-OCR, y no se han publicado datos de rendimiento, licencia ni idiomas que permitan compararlo con otros modelos OCR multimodales (como PaddleOCR, TrOCR o modelos visión-lenguaje generalistas). No disponible.

## Limitaciones y advertencias

- Es un artefacto de cuantización derivado, no un modelo original: la calidad final depende del modelo base Unlimited-OCR, del que no se aportan datos de entrenamiento ni evaluación.
- Licencia no declarada: no se especifica la licencia del checkpoint ni la del modelo original, por lo que el uso comercial queda sin garantías legales hasta confirmar la licencia de origen.
- Idiomas no especificados: no hay información sobre qué idiomas reconoce el OCR ni sobre su cobertura multilingüe.
- Sin benchmarks: no existen métricas publicadas de precisión en OCR (CER/WER), lo que impide evaluar su fiabilidad en producción.
- Requiere código personalizado (`custom_code`) y la librería MLX: la carga no es estándar y está orientada a Apple Silicon, lo que limita su portabilidad a entornos con GPU NVIDIA.
- Riesgo de alucinación: como modelo de lenguaje generativo aplicado a OCR, puede producir texto plausible pero incorrecto en imágenes de baja calidad o con tipografías complejas; no hay documentación sobre mitigaciones.
- Contexto no disponible: se desconoce la longitud máxima de contexto, lo que afecta al procesamiento de documentos largos.
- Recuento de parámetros sin verificar: el propio autor advierte que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/queuedog/Unlimited-OCR-oQ8e
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
