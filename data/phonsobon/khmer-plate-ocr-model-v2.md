# phonsobon/khmer-plate-ocr-model-v2

## Resumen

`phonsobon/khmer-plate-ocr-model-v2` es un modelo de reconocimiento óptico de caracteres (OCR) especializado en matrículas de vehículos de Camboya, desarrollado por el usuario phonsobon y distribuido en Hugging Face. El modelo resuelve la tarea de image-to-text aplicada a un dominio muy concreto: la lectura automática de placas khmer, un escenario con características propias (glifos del alfabeto khmer, disposición de caracteres y formatos de matrícula locales) que los OCR genéricos suelen resolver con baja precisión.

El artefacto se publica en formato ONNX, lo que facilita su despliegue en entornos de inferencia ligeros y en pipelines de visión por computador sin necesidad de frameworks de entrenamiento. El repositorio ocupa 3,3 GB, un tamaño considerable para un modelo de OCR, lo que sugiere la inclusión de pesos en varias precisiones o artefactos auxiliares, aunque la información disponible no detalla la composición interna del repo.

El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. El modelo declara soporte para khmer (`km`) e inglés (`en`), y se apoya en dos datasets publicados por el mismo autor: `phonsobon/khmer-plate-real-camera` y `phonsobon/khmer-plate-ocr`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto ONNX; no se detalla la topología interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo de visión image-to-text) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; no se especifican variantes) |
| Idiomas soportados | khmer (km), inglés (en) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Pipeline | image-to-text |
| Tamano del repositorio | 3,3 GB |
| Acceso | restringido (gated) |
| Datasets de entrenamiento | phonsobon/khmer-plate-real-camera, phonsobon/khmer-plate-ocr |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo: la model card pública se limita a etiquetas y metadatos (ONNX, OCR, license-plate, khmer, Cambodia, image-to-text). No se especifica si se trata de una CNN con cabeza de reconocimiento de secuencias (estilo CRNN), un detector-reconocedor en dos etapas, o un modelo transformer de visión con decodificador de texto. Tampoco se detallan el número de parámetros, la resolución de entrada ni el vocabulario de salida.

Sí se conocen los datasets asociados, ambos del mismo autor: `phonsobon/khmer-plate-real-camera`, que por su nombre apunta a imágenes capturadas con cámaras reales en condiciones de campo (iluminación variable, ángulos, movimiento), y `phonsobon/khmer-plate-ocr`, orientado a la tarea de OCR de matrículas. No se han publicado detalles sobre número de tokens, composición del dataset, técnicas de aumento de datos ni si hubo ajuste fino con RLHF o DPO (poco habitual en OCR). Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento de texto en imágenes de matrículas de vehículos de Camboya (image-to-text).
- Manejo del alfabeto khmer, con soporte declarado también para inglés en las etiquetas del modelo.
- Inferencia mediante ONNX Runtime, lo que permite ejecución en CPU y GPU sin dependencias de entrenamiento.
- Procesamiento de imágenes procedentes de cámaras reales, según el dataset asociado `khmer-plate-real-camera`.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no son capacidades propias de un modelo OCR).
- No se documentan capacidades de visión general, audio, modo thinking ni generación de texto libre.

## Casos de uso

- Control de acceso en parkings y recintos privados: el modelo lee la matrícula de vehículos que entran o salen y la compara con una lista de autorizados, usando ONNX Runtime para inferencia de baja latencia en el propio dispositivo.
- Peajes y vías de pago automático: integración en cámaras de carril para identificar la placa khmer y asociarla a un método de pago, aprovechando el entrenamiento con imágenes de cámara real.
- Gestión de flotas y logística: registro automático de entradas y salidas de vehículos en almacenes mediante cámaras fijas, con el modelo ejecutándose en un mini-PC o edge device.
- Seguridad y vigilancia urbana: extracción de matrículas en lecturas de cámaras de tráfico para búsqueda de vehículos, con revisión humana posterior dado el riesgo de error en OCR.
- Digitalización de registros de estacionamiento: conversión de fotografías de matrículas tomadas por operarios a texto estructurado para bases de datos.
- Validación en aplicaciones móviles de verificación de vehículos: el formato ONNX permite empaquetar el modelo en apps offline para comprobar placas en campo sin conexión.
- Automatización de inventario en concesionarios y talleres: lectura de placas en fotos de recepción de vehículos para abrir órdenes de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 3,3 GB, pero no se especifica cuánto de ese tamaño corresponde a pesos activos en inferencia ni si hay varias precisiones; como referencia, un artefacto ONNX de ese orden puede ejecutarse en CPU con varios GB de RAM, pero es una estimación no confirmada por el autor.
- GPU recomendadas: no disponible. Al ser un modelo OCR en ONNX, es plausible su ejecución en GPUs consumer (RTX 3060, RTX 4090) y en aceleradores de borde, pero no hay datos publicados de requisitos.
- Cabe en GPU consumer: no confirmado; el formato ONNX y la naturaleza de la tarea sugieren que sí, pero no hay cifras oficiales.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), y potencialmente TensorRT u OpenVINO si se convierte el artefacto; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo OCR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones internas del modelo, por lo que no es posible establecer una comparativa cuantitativa fiable. Como alternativas de la misma categoría (OCR de matrículas) cabría considerar soluciones genéricas como PaddleOCR o Tesseract, o modelos OCR de placas específicos por país, pero no se han encontrado en la información proporcionada datos que permitan comparar parámetros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phonsobon/khmer-plate-ocr-model-v2 | no disponible | no aplica | no disponible | no disponible | gated en Hugging Face |
| Alternativas OCR de matrículas | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible contactar con el autor o revisar los términos antes de usarlo en producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción a la descarga automatizada y a la integración en CI/CD.
- Dominio muy acotado: está entrenado para matrículas de Camboya; su precisión fuera de ese formato o de ese alfabeto no está garantizada.
- Riesgo de alucinación en OCR: como todo modelo de reconocimiento, puede producir caracteres plausibles pero incorrectos, especialmente con imágenes borrosas, mal iluminadas o con placas parcialmente ocultas; se recomienda confianza mínima y revisión humana en usos críticos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión (exact match, CER) que permita evaluar su idoneidad frente a alternativas.
- Documentación mínima: la model card no detalla arquitectura, preprocesado de imagen, resolución de entrada ni formato exacto de salida, lo que dificulta la integración.
- Tamaño del repo elevado (3,3 GB) para un modelo OCR, lo que puede complicar el despliegue en dispositivos con almacenamiento limitado.
- Sesgos conocidos: no disponibles; no se documenta la distribución geográfica ni la diversidad de condiciones de captura de los datasets.

## Enlaces

- Hugging Face: https://huggingface.co/phonsobon/khmer-plate-ocr-model-v2
- Dataset de cámara real: https://huggingface.co/datasets/phonsobon/khmer-plate-real-camera
- Dataset de OCR de matrículas: https://huggingface.co/datasets/phonsobon/khmer-plate-ocr
