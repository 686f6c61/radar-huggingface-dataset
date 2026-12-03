# Serkan007/PaddleOCR_v6_small_rec_safetensors

## Resumen

PaddleOCR_v6_small_rec_safetensors es la conversión a formato safetensors del modelo de reconocimiento de texto PP-OCRv6 en su variante small, componente del sistema OCR PP-OCRv6 desarrollado por PaddlePaddle (Baidu). El repositorio lo publica el usuario Serkan007 como espejo del modelo oficial, con el objetivo de facilitar su carga en entornos que prefieren safetensors frente a los pesos nativos de PaddlePaddle. Se trata de un modelo especializado exclusivamente en reconocimiento de texto sobre recortes de imagen, no de un modelo de lenguaje multimodal.

El modelo es deliberadamente compacto: 5.292.614 parámetros en total, lo que lo sitúa en la franja de los modelos de reconocimiento de texto de pocos millones de parámetros. La familia PP-OCRv6 se presenta en la model card como una propuesta que cubre desde 1,5M hasta 34,5M de parámetros y que, según el autor, supera a modelos visión-lenguaje de escala de miles de millones en tareas de OCR. Esa afirmación procede de la documentación del proyecto y no se ha verificado de forma independiente en la información disponible.

Su relevancia práctica está en el coste de despliegue: al ser un modelo de 5,3M de parámetros y licencia Apache 2.0, puede ejecutarse en CPU y en GPUs de gama baja con latencias muy reducidas, lo que lo hace adecuado para pipelines de digitalización documental a gran escala. La información disponible no detalla la arquitectura interna ni el proceso de entrenamiento, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento de texto de PP-OCRv6; detalles de la red no publicados en la información disponible) |
| Parámetros totales | 5.292.614 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a texto, no autoregresivo de contexto largo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | PaddleOCR |
| Pipeline | image-to-text |
| Tamaño del repositorio | 0.0 GB (según Hugging Face) |
| Descargas / likes | 40 / 0 |
| Fecha de creación | 2026-11-30 |

## Arquitectura y entrenamiento

La información proporcionada no incluye detalles sobre la arquitectura interna del modelo: no se especifica si emplea un backbone convolucional, un encoder tipo transformer ligero o una combinación, ni se documentan las capas, la resolución de entrada o el mecanismo de decodificación. Lo que sí se conoce es su función: forma parte del subsistema de reconocimiento de texto de PP-OCRv6, que en el pipeline completo de PaddleOCR se encarga de transcribir el contenido textual de los recortes de imagen detectados previamente por el módulo de detección.

Tampoco se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO (poco probable en un modelo OCR) ni innovaciones técnicas concretas. La model card menciona un paper con identificador arXiv 2606.13108, pero su contenido no se ha incluido en la información disponible, por lo que no es posible detallar los aspectos técnicos del entrenamiento.

## Capacidades

- Reconocimiento de texto (OCR) sobre imágenes de entrada, devolviendo la cadena de texto transcrita.
- Soporte de los idiomas inglés (en) y chino (zh) según los metadatos del repositorio.
- Integración con el ecosistema PaddleOCR y PaddlePaddle para pipelines de OCR completos (detección + reconocimiento).
- Carga mediante la librería PaddleOCR y pesos en formato safetensors.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento; se trata de un modelo especializado en una única tarea.
- No se documentan capacidades multilingües más allá de en y zh.

## Casos de uso

- Digitalización de documentos en inglés y chino: el modelo transcribe recortes de líneas de texto procedentes de escaneos y fotografías, adecuado para archivística y gestión documental por su reducido tamaño y su licencia permisiva.
- Procesamiento por lotes en CPU: con 5,3M de parámetros puede ejecutarse en servidores sin GPU, lo que permite digitalizar grandes volúmenes de imágenes con coste de infraestructura bajo.
- Extracción de texto en aplicaciones móviles o de borde: su tamaño permite empaquetarlo en dispositivos con recursos limitados para lectura de matrículas, tickets o etiquetas en inglés y chino.
- Preprocesado para pipelines de RAG sobre documentos escaneados: la transcripción alimenta un indexador de texto antes de la fase de recuperación, integrándose con el detector de PP-OCRv6 para el flujo completo.
- Automatización de la entrada de datos en formularios: reconocimiento de campos textuales en imágenes capturadas por cámara dentro de aplicaciones empresariales.
- Verificación y auditoría de contenido impreso: extracción de texto de facturas, albaranes o contratos para su cotejo automático, con la ventaja de que el modelo es pequeño y determinista en su salida.
- Filtrado y moderación de imágenes con texto: detección del contenido textual de capturas para clasificación posterior, aprovechando la baja latencia del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card afirma que la familia PP-OCRv6 supera a modelos visión-lenguaje de escala de miles de millones en tareas de OCR, pero no se aportan cifras concretas (accuracy, F1, velocidad) en los datos proporcionados, por lo que no se incluyen números.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 5,3M de parámetros en FP32 los pesos ocupan aproximadamente 21 MB, y en FP16 unos 11 MB. No se dispone de cifras oficiales de memoria de activaciones.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o una GPU de gama media-baja (por ejemplo, serie GTX 16xx o RTX 3050) cubren de sobra la carga.
- Cabe en GPU de consumo: sí, con amplio margen; también es viable en CPU.
- Opciones de despliegue: la librería PaddleOCR es la vía documentada; la información no confirma soporte de vLLM, llama.cpp, Ollama o TGI para este modelo. Existe una versión ONNX referenciada en la model card oficial.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | Contexto |
|---|---|---|---|---|---|
| PaddleOCR_v6_small_rec_safetensors | 5,3M | en, zh | Apache 2.0 | safetensors | no aplica |
| PP-OCRv6_small_rec (oficial) | no disponible en la información | en, zh | Apache 2.0 | pesos Paddle | no aplica |
| Modelos OCR de la familia PP-OCRv6 (otras variantes) | 1,5M a 34,5M según la model card | no disponible | Apache 2.0 | no disponible | no aplica |

No se dispone de datos de rendimiento comparado con alternativas como Tesseract, EasyOCR o TrOCR en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Modelo especializado en una única tarea: no genera texto libre, no razona y no responde a instrucciones; cualquier uso fuera del reconocimiento de texto no está soportado.
- Cobertura lingüística limitada a inglés y chino según los metadatos; no se documenta el comportamiento en otros idiomas.
- No se han publicado métricas de precisión ni de robustez frente a imágenes degradadas, rotadas o con ruido, por lo que el rendimiento real en producción debe validarse con datos propios.
- Riesgo de errores de transcripción en caracteres ambiguos, tipografías poco habituales o texto manuscrito; no se documenta el umbral de confianza ni la calibración.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del proyecto PaddleOCR y de los datos de entrenamiento originales, no detalladas en la información disponible.
- El repositorio es un espejo no oficial publicado por un usuario (Serkan007); para producción se recomienda contrastar con el repositorio oficial de PaddlePaddle y verificar la integridad de los pesos.
- El tamaño del repositorio aparece como 0.0 GB, lo que puede indicar que el peso real del artefacto no está reflejado correctamente en la información de Hugging Face.
- No se documentan sesgos específicos; al ser un modelo OCR, el riesgo principal es la tasa de error de transcripción, no la generación de contenido sesgado.

## Enlaces

- Hugging Face: https://huggingface.co/Serkan007/PaddleOCR_v6_small_rec_safetensors
- Modelo oficial en Hugging Face: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_safetensors
- Modelo oficial (pesos Paddle): https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec
- Repositorio GitHub de PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Paper referenciado (arXiv 2606.13108): https://arxiv.org/abs/2606.13108
- Cuenta de X de PaddlePaddle: https://x.com/PaddlePaddle
