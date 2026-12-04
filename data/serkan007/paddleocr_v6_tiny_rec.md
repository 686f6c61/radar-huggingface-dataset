# Serkan007/PaddleOCR_v6_tiny_rec

## Resumen

PaddleOCR_v6_tiny_rec es el modelo de reconocimiento de texto (rec, de *recognition*) de la familia PP-OCRv6 publicada por PaddlePaddle, distribuido en Hugging Face por el usuario Serkan007. Se trata de un modelo especializado de visión-lenguaje de escala muy reducida (variante *tiny*) cuyo único cometido es transcribir líneas de texto contenidas en recortes de imagen a cadenas de caracteres. Forma parte de una familia que, según la model card, abarca desde 1,5 M hasta 34,5 M de parámetros y que sus autores presentan como capaz de superar a modelos de visión-lenguaje de escala de miles de millones de parámetros en tareas de OCR.

La relevancia de este modelo radica en su relación entre coste computacional y precisión: al tratarse de un reconocedor de líneas de texto de pocos millones de parámetros, puede ejecutarse en CPU o en GPU de gama baja con latencias muy reducidas, lo que lo hace adecuado para pipelines de digitalización documental a gran escala. No es un modelo generativo de propósito general ni un asistente conversacional, sino un componente especializado dentro de un sistema OCR completo (detección de cajas de texto + reconocimiento + ordenación).

La información disponible en la model card es muy limitada en cuanto a especificaciones numéricas (no se detallan parámetros exactos de esta variante concreta, ni longitud de contexto, ni composición del dataset de entrenamiento), por lo que varios campos de esta ficha se marcan como no disponibles. El repositorio tiene un tamaño declarado de 0,0 GB y apenas 6 descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto basada en PaddleOCR (PP-OCRv6); detalles internos de la variante tiny no disponibles |
| Parámetros totales | no disponible para la variante tiny (la familia PP-OCRv6 abarca de 1,5 M a 34,5 M) |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no generativo de secuencias largas) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (según los badges de la model card); también se referencia una versión ONNX |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la variante tiny más allá de identificarla como parte de PP-OCRv6, la sexta generación de la familia PaddleOCR. Por la naturaleza de la tarea (reconocimiento de líneas de texto sobre recortes de imagen) se trata de un modelo de visión-lenguaje compacto que combina un extractor de características visuales con un decodificador de secuencia de caracteres; los detalles concretos de capas, mecanismos de atención y resolución de entrada no se especifican en la información proporcionada.

Tampoco se documentan en la model card el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste fino supervisado o preferencias (RLHF/DPO). La única referencia técnica disponible es la mención a un artículo con identificador arXiv:2606.13108 en las etiquetas del repositorio, que presumiblemente contiene los detalles del entrenamiento y la evaluación de la familia PP-OCRv6, pero cuyo contenido no se ha proporcionado.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) a nivel de línea de texto: convierte un recorte de imagen que contiene una línea de texto en la cadena de caracteres correspondiente.
- Soporte de dos idiomas: inglés y chino.
- Integración con el ecosistema PaddleOCR y PaddlePaddle para construir pipelines completos de detección y reconocimiento.
- Exportación a safetensors y a ONNX, lo que facilita el despliegue en entornos sin PaddlePaddle.
- No dispone de tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- No se documentan capacidades de visión general (descripción de imágenes), audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalización masiva de documentos escaneados: el modelo reconoce líneas de texto en recortes previamente detectados por un módulo de detección de cajas, lo que permite procesar lotes de facturas, formularios y contratos con un coste por página muy bajo gracias a su reducido tamaño.
- Extracción de datos de tickets y recibos: integrado en un pipeline de OCR, transcribe las líneas de importes, fechas y nombres de comercio para su posterior parseo estructurado.
- Lectura de matrículas y señalización en imágenes: al ser un reconocedor de líneas compacto, puede emplearse en sistemas de visión embebidos que necesiten transcribir texto corto en tiempo real.
- Procesamiento de documentación bilingüe inglés-chino: adecuado para entornos con documentos en ambos idiomas, como expedientes de comercio internacional o manuales técnicos.
- Indexación y búsqueda full-text sobre archivos PDF escaneados: el texto reconocido se vuelca a un índice de búsqueda, habilitando consultas sobre corpus que originalmente no eran legibles por máquina.
- Preprocesado para pipelines de RAG sobre documentos físicos: la transcripción OCR alimenta la fase de chunking y embeddings de un sistema de recuperación aumentada.
- Automatización de archivo administrativo: clasificación y extracción de metadatos de expedientes en papel mediante OCR por líneas con validación posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona de forma cualitativa que la familia PP-OCRv6 supera a modelos de visión-lenguaje de escala de miles de millones de parámetros en tareas de OCR, pero no se proporcionan tablas con métricas concretas (precisión, recall, F1, tasas de error por carácter) para esta variante tiny.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el rango de parámetros de la familia (1,5 M a 34,5 M), la huella de memoria es del orden de decenas de megabytes en precisión completa, muy por debajo de 1 GB.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada para este modelo; una NVIDIA T4, RTX 3060 o incluso una GTX 1650 son suficientes. También es viable la inferencia en CPU.
- Cabe en cualquier GPU de consumo actual e incluso en dispositivos embebidos con recursos limitados.
- Opciones de despliegue: PaddleOCR (framework nativo), PaddlePaddle Inference, ONNX Runtime (hay una versión ONNX referenciada) y, potencialmente, TensorRT previa conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en CPU y muy alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PaddleOCR_v6_tiny_rec | no disponible (familia: 1,5 M–34,5 M) | en, zh | Apache 2.0 | safetensors, ONNX | Reconocedor de líneas especializado |
| PP-OCRv6 (otras variantes) | hasta 34,5 M | en, zh | Apache 2.0 | safetensors, ONNX | Misma familia, mayor capacidad |
| Tesseract | no aplica (motor clásico) | multilingüe | Apache 2.0 | modelos propios | OCR clásico sin redes profundas |
| TrOCR (Microsoft) | ~334 M (base) | en | MIT | PyTorch | Transformer visión-lenguaje de mayor tamaño |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no se ha validado para otros alfabetos (cirílico, árabe, devanagari, etc.).
- Al ser un modelo de reconocimiento de líneas, requiere un paso previo de detección de texto; no localiza por sí mismo las regiones de la imagen.
- Riesgo de errores en textos con baja resolución, ruido, inclinación pronunciada o tipografías poco habituales; no se documentan métricas de robustez.
- No se detallan sesgos conocidos ni el dominio de entrenamiento, lo que dificulta anticipar su comportamiento en documentos de nicho (manuscritos, formularios históricos).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los componentes del pipeline PaddleOCR que se utilicen junto al modelo.
- El repositorio tiene muy pocas descargas y ningún "like", y la model card es una copia de la ficha de la familia PP-OCRv6; no hay garantía de mantenimiento ni de soporte por parte del autor de esta réplica.
- No se especifican los requisitos exactos de preprocesado (resolución de entrada, normalización) en la información disponible, lo que puede provocar degradación si se usa fuera del pipeline PaddleOCR previsto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Serkan007/PaddleOCR_v6_tiny_rec
- Repositorio oficial de la familia en Hugging Face: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec
- Versión safetensors oficial: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec_safetensors
- Repositorio GitHub de PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Artículo referenciado en las etiquetas: arXiv:2606.13108 (no se ha podido verificar su contenido)
- Cuenta oficial en X: https://x.com/PaddlePaddle
