# thelamapi/next-ocr

## Resumen

Next OCR 8B es un modelo multimodal de tipo image-text-to-text desarrollado por el usuario thelamapi (Lamapi) y publicado en Hugging Face bajo licencia Apache 2.0. Está construido sobre la arquitectura Qwen3-VL, según indican los tags del repositorio, y cuenta con 8.767.123.696 parámetros totales (8,77 mil millones) en formato safetensors. Su propósito principal es la extracción de texto mediante OCR (reconocimiento óptico de caracteres), con especial énfasis en contenido matemático, tabular y estructurado, además de soporte multilingüe.

El modelo se presenta como una alternativa compacta y eficiente frente a soluciones OCR tradicionales (Tesseract, EasyOCR, PaddleOCR) y servicios en la nube (Google Cloud Vision/DocAI, Amazon Textract, Azure Document Intelligence). Según la model card, está ajustado con instrucciones (SFT) para comprensión y análisis de documentos, e incluye capacidades de conversación y agente. El repositorio ocupa 27,4 GB e incluye pesos en safetensors y GGUF, lo que facilita su despliegue tanto en infraestructura GPU como en entornos de inferencia optimizados.

La relevancia actual del modelo radica en su tamaño contenido (8B) combinado con capacidades multimodales de OCR de alta precisión declarada, lo que lo sitúa en un punto intermedio entre los motores OCR ligeros y los modelos de visión-lenguaje de mayor escala. No obstante, conviene señalar que los datos de rendimiento provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal vision-lenguaje, según tags) |
| Parametros totales | 8.767.123.696 (8,77 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye GGUF, lo que permite cuantizaciones tipo GGUF; niveles concretos no especificados) |
| Idiomas soportados | 30+ idiomas según la model card (turco, inglés, alemán, español, francés, chino, japonés, coreano, ruso, etc.); los tags enumeran un conjunto extenso de códigos ISO |
| Licencia | Apache 2.0 (el badge de la model card menciona MIT; prevalece la licencia declarada en el repositorio: Apache 2.0) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la familia Qwen3-VL, una arquitectura transformer multimodal diseñada para procesar entradas de imagen y texto conjuntamente y generar texto (pipeline image-text-to-text). Los tags del repositorio indican el uso de las librerías transformers, TRL y Unsloth, lo que sugiere un proceso de ajuste supervisado (SFT) sobre una base preentrenada, orientado a tareas de OCR, comprensión de documentos y análisis estructurado. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

La model card menciona capacidades de instrucción para comprensión y análisis de documentos, así como soporte de contenido matemático y tabular. Los tags incluyen dominios variados (química, código, clima, arte, biología, finanzas, legal, música, medicina, agente), lo que apunta a un ajuste orientado a múltiples áreas de conocimiento. No se detallan innovaciones técnicas específicas como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Extracción de texto (OCR) de imágenes, documentos y capturas de pantalla con alta precisión declarada.
- Comprensión de contenido matemático y fórmulas dentro de documentos.
- Comprensión de tablas y estructuras de layout complejas (formularios, tablas anidadas).
- OCR multilingüe con soporte declarado de 30+ idiomas, incluidos turco, inglés, alemán, español, francés, chino, japonés, coreano y ruso.
- Reconocimiento de escritura manuscrita y texto en escenas (scene text) según los benchmarks de la model card.
- Comprensión y análisis de documentos guiado por instrucciones (document understanding).
- Capacidad conversacional multi-turno con entrada de imagen y texto combinados.
- Soporte de etiquetas think (modo de razonamiento) según los tags del modelo.
- Capacidades de agente y razonamiento multi-paso (tag "agent").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de facturas y formularios: el modelo puede extraer campos estructurados y tablas de documentos escaneados, aprovechando su comprensión de layout y tablas para convertir formularios en datos procesables.
- Procesamiento de documentación científica y técnica: extracción de fórmulas matemáticas y tablas de papers o manuales, gracias a su capacidad declarada de comprensión de contenido matemático y tabular.
- Atención al cliente con documentos adjuntos: integración en flujos conversacionales donde el usuario envía capturas o PDFs y el modelo extrae y resume la información relevante en múltiples idiomas.
- Automatización de back-office legal y financiero: lectura de contratos, extractos y registros multilingües para su clasificación y extracción de entidades, apoyándose en el soporte de 30+ idiomas.
- Accesibilidad y lectura asistida: conversión de texto en imágenes (carteles, etiquetas, menús) a texto legible y resúmenes para usuarios con discapacidad visual.
- Digitalización de archivos históricos y manuscritos: reconocimiento de escritura manuscrita (92 % declarado en la model card) para proyectos de preservación documental.
- Procesamiento de documentación médica: extracción de información de informes y recetas, dado el tag de dominio médico del modelo.
- Integración en pipelines RAG: uso del modelo como extractor de texto previo a la indexación vectorial de documentos escaneados, con salida en GGUF para despliegue en CPU o GPU modesta.

## Benchmarks y rendimiento

Los siguientes datos provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente en la información disponible.

| Modelo | OCR-Bench Accuracy (%) | Multilingual Accuracy (%) | Layout / Table Understanding (%) |
|---|---|---|---|
| Next OCR | 99,0 | 96,8 | 95,3 |
| PaddleOCR | 95,2 | 93,9 | 95,3 |
| Deepseek OCR | 90,6 | 87,4 | 86,1 |
| Tesseract | 92,0 | 88,4 | 72,0 |
| EasyOCR | 90,4 | 84,7 | 78,9 |
| Google Cloud Vision / DocAI | 98,7 | 95,5 | 93,6 |
| Amazon Textract | 94,7 | 86,2 | 86,1 |
| Azure Document Intelligence | 95,1 | 93,6 | 91,4 |

| Modelo | Handwriting (%) | Scene Text (%) | Complex Tables (%) |
|---|---|---|---|
| Next OCR | 92 | 96 | 91 |
| PaddleOCR | 88 | 92 | 90 |
| Deepseek OCR | 80 | 85 | 83 |
| Tesseract | 75 | 88 | 70 |
| EasyOCR | 78 | 86 | 75 |
| Google Cloud Vision / DocAI | 90 | 95 | 92 |
| Amazon Textract | 85 | 90 | 88 |
| Azure Document Intelligence | 87 | 91 | 89 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 8,77 B parámetros: en FP16 requiere aproximadamente 17-18 GB de VRAM; en cuantización de 8 bits, unos 9-10 GB; en 4 bits, unos 5-6 GB.
- GPU recomendadas: para FP16, GPU con 24 GB o más (RTX 4090, A100 40/80 GB, H100). Para cuantizaciones GGUF de 4-8 bits, GPU consumer con 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4060 Ti 16 GB).
- Cabe en GPU consumer: sí, en cuantizaciones GGUF reducidas (4-8 bits) en tarjetas de 8-12 GB.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag), llama.cpp/Ollama mediante los pesos GGUF incluidos; vLLM y TGI no confirmados explícitamente para esta arquitectura multimodal en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | OCR-Bench (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Next OCR 8B | 8,77 B | no disponible | 99,0 (según autor) | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Deepseek OCR | no disponible | no disponible | 90,6 (según autor) | no disponible | Hugging Face |
| PaddleOCR | no disponible (motor OCR) | no aplica | 95,2 (según autor) | Apache 2.0 | Repositorio PaddleOCR |
| Google Cloud Vision / DocAI | no disponible (servicio) | no aplica | 98,7 (según autor) | propietaria (servicio) | API en la nube |
| Tesseract | no disponible (motor OCR) | no aplica | 92,0 (según autor) | Apache 2.0 | Repositorio open source |

La comparativa se limita a los datos declarados por el autor del modelo; los parámetros y contextos de los competidores no están disponibles en la información proporcionada. Next OCR se posiciona como un modelo generativo multimodal de 8,77 B que compite tanto con motores OCR clásicos como con servicios en la nube, con la ventaja de ser desplegable localmente bajo licencia Apache 2.0.

## Limitaciones y advertencias

- Los benchmarks de la model card son autoinformados y no han sido verificados de forma independiente; deben tomarse con cautela.
- Existe una inconsistencia en la licencia: el repositorio declara Apache 2.0, mientras que el badge de la model card menciona MIT. Conviene confirmar la licencia aplicable antes de un uso comercial.
- Riesgo de alucinación inherente a los modelos generativos: puede inventar texto que no aparece en la imagen, especialmente en documentos de baja calidad o con ruido.
- La longitud de contexto no está documentada, lo que dificulta planificar el procesamiento de documentos muy extensos o de múltiples páginas.
- El soporte multilingüe de 30+ idiomas es una declaración del autor; la calidad real por idioma puede variar y no se aportan métricas desglosadas.
- El modelo está etiquetado con un conjunto muy amplio de idiomas en los tags (incluidos códigos ISO poco habituales), lo que no garantiza un rendimiento uniforme en todos ellos.
- No se documentan sesgos conocidos, datos de entrenamiento ni procesos de alineación (RLHF/DPO), lo que limita la evaluación de riesgos en producción.
- El tamaño del repositorio (27,4 GB) implica requisitos de almacenamiento considerables para el despliegue local.
- No se especifican limitaciones de uso comercial más allá de la licencia declarada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelamapi/next-ocr
- Repositorio alternativo mencionado en la model card: https://huggingface.co/Lamapi/next-ocr
- Discord del autor: https://discord.gg/XgH4EpyPD2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia MIT (mencionada en el badge): https://opensource.org/licenses/MIT
