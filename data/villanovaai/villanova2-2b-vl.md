# VillanovaAI/Villanova2-2B-VL

## Resumen

Villanova2-2B-VL es un modelo de lenguaje y visión (vision-language) de 2.826.553.344 parámetros (aproximadamente 2,8 mil millones) desarrollado por VillanovaAI. Se trata de un fine-tuning multimodal del modelo base VillanovaAI/Villanova2-2B-Base, orientado a tareas de comprensión de imagen y texto, con especial énfasis en comprensión de documentos y OCR. Su pipeline en Hugging Face es image-text-to-text y utiliza la arquitectura qwen3_vl, lo que lo sitúa en la familia de modelos multimodales derivados de Qwen3-VL.

El modelo está diseñado para un contexto europeo: soporta inglés, italiano, alemán, español y francés, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. Su tamaño compacto (2,8B parámetros) lo hace apto para despliegue en hardware de gama media, incluyendo GPUs de consumo, lo cual es relevante para equipos que necesitan procesar documentos e imágenes sin depender de infraestructura de gran escala.

La relevancia actual del modelo radica en la combinación de multimodalidad, soporte multilingüe europeo y un tamaño reducido, en un momento en el que la comprensión de documentos (facturas, formularios, capturas, PDFs escaneados) es una de las aplicaciones más demandadas en entornos empresariales. El acceso está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_vl (transformer multimodal vision-language) |
| Parametros totales | 2.826.553.344 (aproximadamente 2,8B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, it, de, es, fr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura qwen3_vl, una arquitectura transformer multimodal que combina un codificador visual con un modelo de lenguaje para tareas de image-text-to-text. Al estar etiquetado como fine-tuning del modelo VillanovaAI/Villanova2-2B-Base, se infiere que el entrenamiento parte de un modelo base de lenguaje al que se le incorpora la capacidad visual mediante ajuste fino supervisado sobre datos multimodal. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Las etiquetas del modelo incluyen referencias a dos artículos en arXiv (arxiv:2610.22086 y arxiv:2604.18347), que probablemente documentan la metodología de entrenamiento y evaluación, aunque su contenido no está disponible en la información proporcionada. Tampoco se detallan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto e imagen a texto (image-text-to-text) de forma conversacional.
- Comprensión de documentos: extracción de información de facturas, formularios, recibos y PDFs escaneados.
- OCR (reconocimiento óptico de caracteres) en imágenes y documentos.
- Capacidades multilingües en inglés, italiano, alemán, español y francés.
- Comprensión de imágenes genéricas (descripción, respuesta a preguntas visuales).
- Soporte de conversación multi-turno (etiqueta conversational).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión, audio u otras capacidades especiales: solo visión confirmada; el resto no disponible.

## Casos de uso

- Digitalización de facturas y recibos: el modelo puede recibir la imagen de una factura y extraer campos estructurados (importes, fechas, emisor) en varios idiomas europeos, lo que lo hace adecuado para pipelines de contabilidad automatizada.
- Procesamiento de formularios administrativos: en entornos públicos o bancarios, puede leer formularios escaneados en español, francés, italiano o alemán y devolver los datos en texto estructurado, reduciendo la introducción manual.
- OCR multilingüe en archivos históricos o corporativos: al soportar cinco idiomas, puede transcribir documentos escaneados con mezcla de idiomas europeos, útil en archivos y gestorías.
- Atención al cliente con soporte visual: un usuario puede enviar una captura de pantalla o una foto de un producto defectuoso y el modelo responde en su idioma, gestionando conversaciones multi-turno.
- Accesibilidad: descripción de imágenes y lectura de documentos para personas con discapacidad visual, generando descripciones en el idioma del usuario.
- Moderación de contenido visual en plataformas: clasificación y descripción de imágenes subidas por usuarios, con capacidad de responder en varios idiomas europeos.
- Extracción de datos de tickets de compra para programas de fidelización: el modelo lee la imagen del ticket y devuelve los ítems y precios, integrándose en un backend mediante la API de transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,8B parámetros en safetensors (aproximadamente 5,7 GB de repo), la inferencia en fp16 requiere alrededor de 6 GB de VRAM; en cuantización de 8 bits, aproximadamente 3-4 GB; en 4 bits, aproximadamente 2 GB (estimaciones orientativas, no confirmadas en la información disponible).
- GPU recomendadas: para fp16, una GPU con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090); para cuantización, GPUs de 4-8 GB.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060 Ti, RTX 4070 y superiores, así como en GPUs de 8 GB con cuantización.
- Opciones de despliegue: transformers (librería oficial); vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multilingue | Disponibilidad |
|---|---|---|---|---|---|
| Villanova2-2B-VL | 2,8B | no disponible | Apache 2.0 | en, it, de, es, fr | gated en Hugging Face |
| Qwen2-VL-2B | 2B | 32K (según documentación pública de Qwen) | Apache 2.0 | multilingüe amplio | abierto en Hugging Face |
| SmolVLM-2B | 2B | no disponible | Apache 2.0 | principalmente inglés | abierto en Hugging Face |
| InternVL2-2B | 2B | no disponible | MIT | multilingüe | abierto en Hugging Face |

Nota: los datos de los modelos comparativos provienen de documentación pública general y pueden variar; no se dispone de comparaciones de rendimiento directas con Villanova2-2B-VL.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede retrasar la integración en pipelines automatizados.
- No se dispone de información sobre sesgos conocidos; al entrenarse con datos multilingües europeos, es probable que herede sesgos de dichas fuentes, pero no está documentado.
- Riesgo de alucinación: como todo modelo generativo, puede inventar texto en tareas de OCR o extracción de datos, especialmente con imágenes de baja calidad; se recomienda validación posterior.
- Longitud de contexto no documentada: limita la planificación para documentos extensos o conversaciones largas.
- Idiomas limitados a cinco (en, it, de, es, fr): no se garantiza un rendimiento adecuado en otras lenguas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del acceso gated y las obligaciones de atribución.
- No se han publicado benchmarks en la información disponible, por lo que no es posible evaluar su rendimiento frente a alternativas sin pruebas propias.
- El modelo base es Villanova2-2B-Base, de menor tamaño que alternativas de 7B o superiores; puede tener menor capacidad de razonamiento complejo.

## Enlaces

- Hugging Face: https://huggingface.co/VillanovaAI/Villanova2-2B-VL
- Modelo base: https://huggingface.co/VillanovaAI/Villanova2-2B-Base
- Paper 1: https://arxiv.org/abs/2610.22086
- Paper 2: https://arxiv.org/abs/2604.18347
