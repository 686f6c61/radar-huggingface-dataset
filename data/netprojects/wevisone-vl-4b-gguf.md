# netprojects/WeVisOne-VL-4B-GGUF

## Resumen

WeVisOne-VL-4B-GGUF es la conversión a formato GGUF del modelo multimodal WeVisOne-VL-4B desarrollado por Tencent. Se trata de un modelo de visión-lenguaje de aproximadamente 4.415 millones de parámetros (4,4B) especializado en tareas de percepción visual: reconocimiento óptico de caracteres (OCR), grounding visual mediante cajas delimitadoras y puntos, y descripción estructurada de imágenes. La conversión la mantiene el usuario netprojects y está publicada bajo licencia Apache 2.0.

El modelo base resuelve el problema de extraer información estructurada y localizable a partir de imágenes, algo crítico en pipelines de digitalización documental, automatización de interfaces y análisis de capturas. Frente a modelos de OCR tradicionales, WeVisOne-VL combina comprensión semántica con localización espacial, devolviendo texto, coordenadas de cajas y puntos en una sola pasada.

Esta variante GGUF es relevante porque permite ejecutar un modelo de visión-lenguaje de 4B en hardware de consumo mediante llama.cpp, con cuantizaciones que van de 2,72 GB (Q4_K_M) a 3,63 GB (Q6_K), más un proyector visual FP16 de 0,84 GB. La recomendación del autor es Q5_K_M. No se dispone de información sobre arquitectura interna detallada, idiomas soportados ni datos de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo vision-lenguaje multimodal, base tencent/WeVisOne-VL-4B) |
| Parametros totales | 4.415.233.536 (4,4B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M (2,72 GB), Q5_K_M (3,16 GB), Q6_K (3,63 GB); proyector visual FP16 de 0,84 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con atribuciones de Tencent y terceros en LICENSE) |
| Formato de pesos | GGUF (con archivo mmproj FP16 para el proyector visual) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la información proporcionada. Por la categoría (image-text-to-text con grounding visual) se trata de un modelo multimodal que combina un codificador visual con un modelo de lenguaje, pero no se confirman detalles como el tipo de transformer, el número de capas ni la estrategia de fusión multimodal.

Tampoco se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card de esta conversión se limita a describir el proceso de cuantización y las pruebas realizadas: tres cuantizaciones (Q4_K_M, Q5_K_M, Q6_K) probadas en llama.cpp build b12774 sobre seis casos de imagen real, con resultados consistentes con la referencia MLX BF16 (13 ítems OCR idénticos y rechazo correcto de dos objetivos ausentes). El autor advierte explícitamente que se trata de una comparación pequeña y no una afirmación general de precisión. Una innovación destacable de esta conversión es la separación del proyector visual en un archivo mmproj independiente, requisito para el soporte multimodal en llama.cpp.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes, devolviendo texto estructurado.
- Grounding visual: localización de elementos mediante cajas delimitadoras (bounding boxes) y puntos.
- Descripción estructurada de imágenes (percepción imagen-a-texto).
- Rechazo de objetivos ausentes: el modelo identifica cuando un elemento solicitado no está presente en la imagen.
- Conversación multimodal multi-turno (etiqueta conversational).
- Compatibilidad con endpoints (endpoints_compatible).
- No implementa máscaras de segmentación ni alpha matting; el decodificador de píxeles de Tencent no está incluido.
- Soporte de tool calling, agentes o modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de documentos: extracción de texto con coordenadas de cada palabra o línea mediante OCR y cajas delimitadoras, útil para reconstruir el layout de facturas, formularios y escaneos.
- Automatización de pruebas de interfaz: localización de elementos de UI (botones, campos) por coordenadas para generar selectores o validar posiciones en capturas de pantalla.
- Procesamiento de tickets y recibos: lectura de importes, fechas y conceptos con su posición espacial, permitiendo validar la estructura además del contenido.
- Accesibilidad: descripción estructurada de imágenes y localización de objetos para generar texto alternativo o guías espaciales.
- Análisis de imágenes técnicas o diagramas: detección de etiquetas y su ubicación para extraer relaciones entre componentes.
- Moderación y verificación visual: comprobación de presencia o ausencia de elementos concretos en una imagen (el modelo rechaza objetivos ausentes), útil en control de calidad.
- Despliegue en local o edge: al caber en 4-5 GB con cuantización Q5_K_M más proyector, se puede ejecutar en portátiles con GPU de consumo para pipelines de OCR sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una prueba cualitativa interna: tres cuantizaciones ejecutadas sobre seis casos de imagen real en llama.cpp b12774, con coincidencia de 13 ítems OCR respecto a la referencia MLX BF16 y rechazo correcto de dos objetivos ausentes. El autor indica que es una comparación pequeña y no una afirmación general de precisión.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,6 GB para Q4_K_M (2,72 GB de pesos + 0,84 GB de proyector), 4,0 GB para Q5_K_M (3,16 + 0,84) y 4,5 GB para Q6_K (3,63 + 0,84), más overhead de contexto y activaciones.
- Cabe en GPU de consumo con 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070) usando Q5_K_M o Q6_K.
- GPU profesionales (A100, H100) no son necesarias para este tamaño, aunque pueden usarse para mayor throughput.
- Despliegue mediante llama.cpp (llama-mtmd-cli), con soporte del archivo mmproj FP16 y la flag `--jinja`.
- Contexto de ejemplo: `-c 16384` con `--image-min-tokens 1024`, temperatura 0 y `-n 512`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A nivel de categoría, este modelo se sitúa entre los modelos de visión-lenguaje pequeños (4B) orientados a OCR y grounding, un segmento en el que compiten propuestas como Qwen2-VL-2B/7B, Florence-2 o PaliGemma, pero no se aportan cifras que permitan compararlos de forma rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| WeVisOne-VL-4B-GGUF | 4,4B | no disponible | Apache 2.0 | si |
| Alternativas de la categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No implementa máscaras de segmentación ni alpha matting; el decodificador de píxeles de Tencent no está incluido.
- Requiere obligatoriamente el proyector visual FP16 de 0,84 GB además de los pesos; sin él no funciona la entrada de imagen.
- La validación reportada por el autor es muy reducida (seis casos) y no constituye una garantía de precisión general.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Longitud de contexto máxima no especificada; el ejemplo usa 16384 tokens, pero no se confirma como límite.
- Riesgo de alucinación inherente a modelos generativos; en OCR conviene validar las salidas contra el original.
- Sesgos conocidos: no documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el archivo LICENSE incluye atribuciones de Tencent y terceros que deben revisarse antes de producción.
- Es una conversión de terceros (netprojects), no una publicación oficial de Tencent; para producción conviene contrastar con el modelo base original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/WeVisOne-VL-4B-GGUF
- Modelo base: https://huggingface.co/tencent/WeVisOne-VL-4B
- Revisión concreta del modelo base citada en la model card: https://huggingface.co/tencent/WeVisOne-VL-4B/tree/6b44a45873b4bbc7dca383922504430dc60eca23
