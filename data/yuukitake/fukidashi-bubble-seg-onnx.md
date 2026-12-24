# Yuukitake/Fukidashi-Bubble-Seg-ONNX

## Resumen
Fukidashi-Bubble-Seg-ONNX es una exportación ONNX estática de 640×640 del modelo de segmentación de instancias mayocream/koharu-yolo26s, orientada a la detección y segmentación de globos de diálogo (fukidashi), viñetas, texto de diálogo y onomatopeyas en manga y cómic. Lo publica el usuario Yuukitake como espejo listo para consumo en ONNX Runtime dentro de las herramientas Fukidashi (fukidashi-desktop y fukidashi-mcp), que no dependen de Python ni de Ultralytics.

El modelo resuelve un problema muy concreto: obtener polígonos de silueta precisos a nivel de píxel para globos de diálogo en páginas de manga, algo necesario para tareas de localización, traducción o limpieza de páginas. La relevancia práctica está en el empaquetado: al ser un único fichero ONNX de 41.726.730 bytes (~39,8 MiB) con entrada y salidas fijas, se integra directamente en aplicaciones de escritorio o servidores sin el peso de un stack de entrenamiento.

La información disponible es escasa: no se publican métricas de rendimiento, idiomas soportados ni datos de entrenamiento propios de esta conversión. La ficha documenta exclusivamente lo verificable en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26-s (YOLO26 small) de segmentación de instancias, exportada a ONNX estático (opset 17) |
| Parametros totales | no disponible (el fichero ONNX pesa 41.726.730 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | exportación en float32; no se documentan variantes cuantizadas (int8/uint8) |
| Idiomas soportados | no disponibles (modelo de visión; las clases incluyen texto de diálogo y onomatopeyas, sin especificar idiomas) |
| Licencia | other (uso no comercial en código abierto según el aviso del autor; se heredan los términos y créditos de los modelos upstream) |
| Formato de pesos | ONNX (fichero único koharu-yolo26s-seg.onnx, SHA-256 072556d55083ed337966c3c6f821d64b1e57b3ba1efe4c60f0746858edba6305) |

Detalles de E/S del grafo ONNX:

| Elemento | Especificación |
|---|---|
| Entrada | images [1, 3, 640, 640] float32, RGB en rango 0..1, letterbox con gris 114/255 |
| Salida output0 | [1, 40, 8400] float32 (cx, cy, w, h, score de 4 clases, 32 coeficientes de máscara) |
| Salida output1 | [1, 32, 160, 160] float32 (prototipos de máscara) |
| Clases | 0: frame, 1: dialogue_text, 2: balloon, 3: onomatopoeia_text |
| Opset | 17 |

## Arquitectura y entrenamiento
Se trata de una red YOLO26-s de segmentación de instancias: un backbone y cuello convolucionales que predicen, para cada celda de la rejilla, cajas delimitadoras, puntuaciones de clase y coeficientes de máscara que se combinan con prototipos a 160×160 para producir máscaras por instancia. La salida [1, 40, 8400] corresponde a 8400 anclas para tres escalas de entrada a 640×640, con 4 clases más 32 coeficientes (4 + 32 + 4 = 40). La exportación es estática: tamaño de entrada fijo, batch 1, sin dimensiones dinámicas documentadas.

El entrenamiento heredado corresponde a la cadena upstream: ShadowB/Manga109-panel-balloon-text-yolov26-segmentation fue ajustado sobre el conjunto MS92/MangaSegmentation para el modelo mayocream/koharu-yolo26s, del que esta conversión es un espejo. No se documentan en la información disponible el número de tokens/imágenes de entrenamiento, la composición exacta del dataset, la resolución de entrenamiento original ni si se emplearon técnicas de ajuste adicionales. La única transformación propia del repositorio es el export a ONNX con opset 17 y la fijación de la forma de entrada.

## Capacidades
- Detección de instancias de cuatro clases sobre páginas de manga y cómic: frame (viñeta), dialogue_text, balloon y onomatopoeia_text.
- Segmentación a nivel de píxel: devuelve máscaras mediante coeficientes y prototipos, no solo cajas delimitadoras.
- Localización de globos de diálogo con forma de silueta, apto para recortar, enmascarar o reconstruir regiones de la página.
- Detección simultánea de texto de diálogo y onomatopeyas, útil para separar contenido traducible de texto decorativo.
- Ejecución en ONNX Runtime sin dependencias de Python/Ultralytics, con entrada y salidas de forma fija.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo de visión puro.
- Capacidades multilingües: no documentadas; el modelo no procesa ni produce texto, solo detecta regiones de texto.

## Casos de uso
- Limpieza de páginas en editores de manga: el modelo devuelve máscaras de globos y texto que se usan para borrar o rellenar regiones antes de redibujar, evitando trabajo manual de recorte en cada página.
- Traducción asistida de mangas: segmentar balloon y dialogue_text permite aislar los globos, aplicar OCR sobre el texto y sustituirlo por la traducción manteniendo la forma del globo.
- Pipeline de escritorio sin Python: al ser un ONNX estático, fukidashi-desktop puede embeber ONNX Runtime y ejecutar la segmentación localmente sin instalar Ultralytics ni CUDA, con un activo de ~40 MiB.
- Integración en servidor MCP (fukidashi-mcp): exponer la detección de globos como herramienta para agentes que necesiten localizar diálogos en una página antes de invocar OCR o un modelo de visión-lenguaje.
- Catalogación y búsqueda en archivos de cómic: extraer cajas y máscaras de globos para indexar páginas por densidad de diálogo, tipo de viñeta o presencia de onomatopeyas.
- Detección de onomatopeyas para efectos de sonido: la clase 3 permite localizar texto decorativo y aplicar tratamientos diferenciados (traducción opcional, conservación del arte original).
- Preetiquetado para anotación: usar las máscaras como etiquetas iniciales en herramientas de anotación y corregir manualmente, reduciendo el coste de crear nuevos datasets de globos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de segmentación (mAP, IoU de máscara) ni comparaciones con otros detectores.

## Requisitos de hardware
- VRAM estimada para inferencia: el fichero ONNX ocupa 41.726.730 bytes (~39,8 MiB); en float32 la huella en memoria es del orden de decenas de MiB más los búferes intermedios a 640×640, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT); no se requiere A100 ni H100. En CPU también es viable para lotes pequeños, aunque no hay datos de latencia publicados.
- Cabe en GPU consumer: sí, en cualquier RTX o iGPU moderna; el cuello de botella es el preprocesado de imagen, no el modelo.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Rust), ONNX Runtime Web, TensorRT tras conversión adicional; no se documentan ejecuciones en vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La forma fija batch 1 impide procesar lotes mayores sin reexportar.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fukidashi-Bubble-Seg-ONNX (esta ficha) | YOLO26-s seg, export ONNX | no disponible (~40 MiB en float32) | 640×640 fija | other (no comercial) | Hugging Face, fichero ONNX único |
| mayocream/koharu-yolo26s | YOLO26-s seg, PyTorch | no disponible | no disponible | no disponible en la información | Hugging Face, safetensors |
| ShadowB/Manga109-panel-balloon-text-yolov26-segmentation | YOLOv26 seg, PyTorch | no disponible | no disponible | no disponible en la información | Hugging Face |
| Modelos YOLO de segmentación genéricos (p. ej. familia YOLO11-seg) | CNN de segmentación de instancias | no disponible en la información | 640×640 configurable | depende del repo | Ultralytics y ecosistema ONNX |

La diferencia clave frente a los upstream es el formato y la fijación de entrada: esta versión sacrifica flexibilidad (batch y resolución fijos) a cambio de ejecución directa en ONNX Runtime sin dependencias de entrenamiento. No hay métricas comparativas publicadas que permitan afirmar superioridad o inferioridad de precisión.

## Limitaciones y advertencias
- Licencia "other" con aviso explícito de uso no comercial en código abierto para Fukidashi: revisar los términos de los modelos upstream antes de cualquier uso comercial o redistribución.
- Modelo de visión puro: no genera texto, no razona y no admite prompts; cualquier interpretación del contenido requiere OCR o un VLM adicional.
- Entrada estática de 640×640 con letterbox gris 114/255 y batch 1: páginas de alta resolución deben redimensionarse, lo que degrada globos pequeños o texto diminuto; procesar lotes exige reexportar.
- Solo cuatro clases (frame, dialogue_text, balloon, onomatopoeia_text): no cubre otros elementos de página como personajes, fondos o cartelas fuera de esas categorías.
- Riesgo de falsos positivos y negativos en globos solapados, diálogo sin globo, texto estilizado o páginas de color; no hay métricas publicadas que cuantifiquen el error.
- Sesgos del dataset de origen (Manga109 y MS92/MangaSegmentation): el rendimiento puede caer en estilos de cómic occidentales, webtoon o manga no representado en el entrenamiento.
- Repositorio recién creado con 0 descargas y 0 likes y tamaño reportado de 0.0 GB: conviene verificar la integridad del fichero con el SHA-256 indicado.
- Alucinación: no aplica en sentido generativo, pero la red puede producir máscaras espurias o incompletas que se propagarían a pipelines de borrado o traducción; se recomienda umbral de confianza y revisión humana.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Yuukitake/Fukidashi-Bubble-Seg-ONNX
- Modelo base: https://huggingface.co/mayocream/koharu-yolo26s
- Modelo de origen del base: https://huggingface.co/ShadowB/Manga109-panel-balloon-text-yolov26-segmentation
- Dataset citado: https://huggingface.co/datasets/MS92/MangaSegmentation
- Proyecto Fukidashi (fukidashi-desktop, fukidashi-mcp): no disponible (no se proporciona URL en la información)
- Paper o blog del modelo: no disponible
