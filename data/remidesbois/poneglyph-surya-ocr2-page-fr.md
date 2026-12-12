# Remidesbois/poneglyph-surya-ocr2-page-fr

## Resumen

Poneglyph · Surya OCR 2 es un modelo de visión-lenguaje especializado en OCR de páginas completas de manga, concretamente del manga One Piece en francés. Lo desarrolla Remidesbois como parte del proyecto Poneglyph y se distribuye como un fine-tune del modelo base `datalab-to/surya-ocr-2`, que emplea la arquitectura Qwen3.5 de tipo image-text-to-text. El modelo lee una página entera de manga y emite una línea por cada bocadillo de diálogo con el texto en francés seguido de su bounding box normalizada, resolviendo el problema de extraer texto y localización simultáneamente en una sola pasada.

La relevancia del modelo reside en su enfoque: en lugar de depender de detectores auxiliares como `surya_detect` o `surya_layout`, las cajas delimitadoras se generan como texto plano dentro del flujo de salida del propio modelo, siguiendo un contrato de formato estricto. Esto simplifica enormemente el pipeline de OCR de manga, que tradicionalmente requiere varias etapas encadenadas (detección de globos, recorte, OCR por recorte y reconstrucción del orden de lectura).

Con 665.701.440 parámetros (aproximadamente 0,67 mil millones) y un tamaño de repositorio de 2,7 GB, es un modelo compacto que puede ejecutarse en hardware de consumo. Su entrenamiento se realizó mediante LoRA/DoRA sobre un dataset propio de 772 páginas de entrenamiento, 166 de validación y 166 de test, con anotaciones validadas de bocadillos y orden de lectura japonés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 image-text-to-text (base: datalab-to/surya-ocr-2), fine-tune con LoRA/DoRA |
| Parámetros totales | 665.701.440 (≈0,67 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; se puede cuantizar con herramientas estándar de transformers) |
| Idiomas soportados | francés (fr) |
| Licencia | openrail |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Surya OCR 2 / Qwen3.5 de tipo image-text-to-text, cargable con `AutoModelForImageTextToText`. Se trata de un transformer multimodal que procesa la imagen de la página completa y genera una secuencia de texto donde cada línea contiene el texto del bocadillo seguido de su bounding box normalizada en el rango [0, 1000]. El fine-tune se realizó con LoRA/DoRA sobre el modelo base `datalab-to/surya-ocr-2`, enseñando al flujo de texto generado a seguir el contrato de formato bbox del proyecto Poneglyph.

El dataset de entrenamiento proviene de la tabla `bulles` de Supabase del proyecto Poneglyph, filtrado a anotaciones validadas y agrupado por página con split por `id_page` para evitar fuga de datos entre conjuntos. La distribución es de 772 páginas y 6.935 bocadillos en entrenamiento, 166 páginas y 1.431 bocadillos en validación, y 166 páginas y 1.501 bocadillos en test. El preprocesamiento incluye redimensionado de la página completa a 1.540 px en el lado más largo con calidad JPEG 95, normalización de las cajas a [0, 1000] y ordenación de los objetivos según el orden de lectura del manga almacenado. No se documentan la tasa de aprendizaje, las épocas ni el hardware de entrenamiento.

## Capacidades

- OCR de páginas completas de manga en francés: lee una página entera y extrae el texto de todos los bocadillos visibles.
- Detección de bounding boxes: genera las coordenadas de cada bocadillo como texto normalizado en [0, 1000], sin necesidad de detectores externos.
- Orden de lectura japonés: respeta el orden de lectura de arriba a la derecha hacia abajo a la izquierda, y dentro de cada viñeta de derecha a izquierda.
- Salida estructurada estricta: una línea por bocadillo con el formato `Texto exacto [x1,y1,x2,y2]`, sin JSON, Markdown ni comentarios adicionales.
- Corrección de errores OCR evidentes: restablece una casación natural y corrige errores de puntuación y mayúsculas sin traducir el texto.
- Filtrado de zonas vacías o ilegibles: ignora regiones sin contenido textual.
- Procesamiento de imagen completa: no requiere recortes previos de bocadillos para la variante de página (existe una variante específica para bocadillos recortados).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: limitadas al francés.
- Capacidades especiales: modo thinking no disponible; visión integrada para OCR.

## Casos de uso

- Digitalización de colecciones de manga en francés: el modelo procesa páginas completas y devuelve texto y coordenadas en una sola pasada, lo que permite construir archivos estructurados de diálogos para bibliotecas digitales o archivos de fansubs con 2,75 s por página de media.
- Traducción asistida de manga: al extraer texto y bounding boxes por separado, se puede alimentar el texto a un motor de traducción y reinyectar la traducción en las mismas coordenadas para generar versiones localizadas, aprovechando la precisión de localización (F1@IoU 0.5 del 98,36 %).
- Indexación y búsqueda de contenido: con el texto extraído y su posición, se pueden crear índices de búsqueda sobre diálogos de manga, permitiendo buscar frases y localizar la página y el bocadillo exacto donde aparecen.
- Análisis de personajes y diálogos: la estructura de salida por bocadillo y orden de lectura facilita el análisis de conversaciones, atribución de hablantes y estudios de narrativa gráfica a partir de las páginas procesadas.
- Accesibilidad: generación de transcripciones de páginas de manga para lectores con discapacidad visual, con la ventaja de que el orden de lectura japonés ya está codificado en la secuencia de salida.
- Pipeline de anotación asistida: el modelo puede preanotar páginas nuevas con texto y cajas, reduciendo el trabajo manual de anotadores humanos que luego validan y corrigen las predicciones en la tabla `bulles` del proyecto.
- Control de calidad de escaneos: la tasa de detección del 98,38 % y el CER del 1,49 % permiten usar el modelo para verificar que un escaneo contiene texto legible y detectar páginas defectuosas en un proceso de digitalización masiva.

## Benchmarks y rendimiento

Resultados del snapshot fine-tuneado sobre el split de test retenido (1.501 bocadillos, 166 páginas):

| Métrica | Puntuación |
|---|---|
| CER | 1,49 % |
| WER | 3,44 % |
| Mean IoU | 92,36 % |
| Median IoU | 94,11 % |
| F1 @ IoU=0,3 | 98,41 % |
| F1 @ IoU=0,5 | 98,36 % |
| F1 @ IoU=0,75 | 96,67 % |
| Detection Rate | 98,38 % |
| Combined Score | 0,972 |
| Inferencia media | 2,75 s/página |

Comparación con el baseline LightOn bbox (fine-tune de Poneglyph, no modelo base) sobre las mismas páginas:

| Métrica | Surya OCR 2 fine-tuned | LightOn bbox Poneglyph | Ganador |
|---|---|---|---|
| CER | 1,49 % | 0,42 % | LightOn |
| WER | 3,44 % | 1,73 % | LightOn |
| Mean IoU | 92,36 % | 72,98 % | Surya |
| Median IoU | 94,11 % | 73,43 % | Surya |
| F1 @ IoU=0,5 | 98,36 % | 77,74 % | Surya |
| Precision @ 0,5 | 98,58 % | 78,00 % | Surya |
| Recall @ 0,5 | 98,38 % | 77,54 % | Surya |
| Detection Rate | 98,38 % | 77,54 % | Surya |
| Combined Score | 0,972 | 0,855 | Surya |
| Inferencia media | 2,75 s/página | 5,61 s/página | Surya |

El modelo base sin fine-tuneo (`datalab-to/surya-ocr-2`) no tiene puntuación publicada sobre este split. No se publican intervalos de confianza en la model card original. La puntuación combinada se calcula como `0.4 * (1 - CER) + 0.3 * F1@0.5 + 0.2 * MeanIoU + 0.1 * DetectionRate`.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 0,67 B de parámetros en safetensors (2,7 GB de repositorio), la inferencia en fp16 requiere del orden de 1,5-2 GB de VRAM para los pesos, más la memoria del procesador de imagen y las activaciones; una estimación práctica de 4-6 GB de VRAM en fp16 es razonable, aunque no está documentada oficialmente.
- GPU recomendadas: no documentadas. Por tamaño, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores; también puede ejecutarse en A100 o H100 para despliegues de mayor volumen.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 6 GB o más de VRAM en fp16.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `AutoProcessor` (documentado en la model card); al ser un modelo de visión-lenguaje, vLLM o TGI requerirían soporte específico para la arquitectura Qwen3.5 multimodal, no documentado. llama.cpp/Ollama no están documentados para esta arquitectura multimodal.
- Latencia y throughput estimados: 2,75 s por página de media según el benchmark del autor; el throughput exacto en tarjetas concretas no está documentado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poneglyph Surya OCR 2 page-fr | ≈0,67 B | no disponible | OCR de página completa + bbox en texto generado | openrail | Hugging Face (11 descargas) |
| Poneglyph LightOnOCR2 1B page-fr | ≈1 B | no disponible | OCR de página completa + bbox | no disponible | Hugging Face |
| datalab-to/surya-ocr-2 (base) | no disponible | no disponible | OCR multimodal con detectores y layout | no disponible | Hugging Face |

La comparación directa con LightOn muestra un intercambio claro: Surya localiza mucho mejor (F1@0,5 del 98,36 % frente al 77,74 %) y es aproximadamente el doble de rápido (2,75 s frente a 5,61 s por página), mientras que LightOn lee el texto con mayor precisión (CER del 0,42 % frente al 1,49 %). El modelo base Surya OCR 2 no tiene resultados publicados sobre este split, por lo que no es posible comparar directamente el efecto del fine-tuneo.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para manga de One Piece en francés; su generalización a otros mangas, otros idiomas u otros tipos de documentos no está evaluada.
- La precisión de lectura de texto es inferior a la del baseline LightOn (CER 1,49 % frente a 0,42 %), por lo que en aplicaciones donde la exactitud textual sea crítica conviene considerar ese modelo o una etapa de corrección posterior.
- Riesgo de alucinación inherente a los modelos generativos: al producir las cajas como texto generado, puede inventar coordenadas o textos en páginas con contenido atípico.
- El orden de lectura está codificado para el sentido japonés (derecha a izquierda); páginas con disposiciones no convencionales pueden producir ordenaciones incorrectas.
- La licencia openrail impone condiciones para uso comercial; es necesario revisar los términos concretos antes de desplegar en producción.
- No se documentan la tasa de aprendizaje, las épocas ni el hardware de entrenamiento, lo que dificulta la reproducibilidad.
- No se publican intervalos de confianza ni evaluación sobre el modelo base, lo que limita la interpretación estadística de las métricas.
- El modelo solo soporta francés; no se ha evaluado su comportamiento con texto en otros idiomas presentes en páginas de manga (onomatopeyas, rótulos).
- El uso de la arquitectura Qwen3.5 multimodal puede requerir versiones recientes de transformers; no hay soporte documentado en motores de inferencia alternativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remidesbois/poneglyph-surya-ocr2-page-fr
- Modelo base: https://huggingface.co/datalab-to/surya-ocr-2
- Variante para bocadillos recortados: https://huggingface.co/Remidesbois/poneglyph-surya-ocr2-bubble-fr
- Baseline LightOn: https://huggingface.co/Remidesbois/poneglyph-lightonocr2-1b-page-fr
- Configuración del modelo: https://huggingface.co/Remidesbois/poneglyph-surya-ocr2-page-fr/blob/main/config.json
- Configuración del procesador: https://huggingface.co/Remidesbois/poneglyph-surya-ocr2-page-fr/blob/main/processor_config.json
- Resultados de benchmark Surya: https://huggingface.co/Remidesbois/poneglyph-surya-ocr2-page-fr/blob/main/benchmark_surya_bbox.json
- Resultados de benchmark LightOn: https://huggingface.co/Remidesbois/poneglyph-surya-ocr2-page-fr/blob/main/benchmark_lighton_bbox.json
- Comparación LightOn: https://huggingface.co/Remidesbois/poneglyph-surya-ocr2-page-fr/blob/main/comparison_lighton_bbox.json
