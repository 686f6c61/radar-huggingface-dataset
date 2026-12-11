# ProKope-AI/ProKope-4B-Eagle-Eye

## Resumen

ProKope-4B-Eagle-Eye es un modelo de lenguaje y visión (image-text-to-text) desarrollado por ProKope-AI, orientado específicamente a tareas de OCR, parsing de documentos y comprensión multimodal. Con 4.539 millones de parámetros totales (~4,5B), se posiciona en el segmento de modelos compactos que pueden desplegarse en infraestructura modesta manteniendo capacidades de lectura de documentos. La arquitectura declarada es `qwen3_5`, lo que sugiere una base derivada de la familia Qwen 3.5 adaptada por el autor para el dominio documental.

El modelo se distribuye bajo licencia Apache 2.0, pero el acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. Soporta nueve idiomas (inglés, francés, alemán, español, chino, japonés, coreano, ruso y árabe) y está etiquetado como compatible con endpoints de inferencia. Su relevancia actual radica en la combinación de tamaño reducido, licencia permisiva y especialización en parsing de documentos, un nicho donde los modelos grandes son costosos de servir.

La información pública disponible es escasa: el repositorio tiene pocas descargas y la model card no detalla la composición del dataset de entrenamiento ni los resultados completos de benchmarks, más allá de referencias a eval-results, olmocr-bench y parse-bench en las etiquetas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal, image-text-to-text) |
| Parámetros totales | 4.539.265.536 (~4,5B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | en, fr, de, es, zh, ja, ko, ru, ar |
| Licencia | Apache 2.0 (acceso gated) |
| Formato de pesos | safetensors (repositorio de 9,1 GB) |

## Arquitectura y entrenamiento

La etiqueta `qwen3_5` indica que el modelo parte de la arquitectura de la familia Qwen 3.5, un transformer multimodal con codificador visual y decoder de lenguaje, adaptado por ProKope-AI para tareas de OCR y parsing de documentos. El pipeline declarado es image-text-to-text, por lo que acepta imágenes y texto como entrada y genera texto.

No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado específico. Las etiquetas `eval-results`, `olmocr-bench` y `parse-bench` sugieren que el autor evaluó el modelo en benchmarks de OCR y parsing documental, pero los resultados numéricos no están disponibles en la información proporcionada. Tampoco se documentan innovaciones técnicas como decodificación especulativa o mecanismos de atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y extracción de texto (OCR) en documentos.
- Parsing estructurado de documentos (tablas, formularios, layouts).
- Procesamiento multilingüe en nueve idiomas: inglés, francés, alemán, español, chino, japonés, coreano, ruso y árabe.
- Integración con la librería `transformers` y compatibilidad con endpoints de inferencia.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Digitalización de facturas y albaranes: el modelo puede recibir la imagen de un documento y extraer campos estructurados (importes, fechas, emisores) gracias a su especialización en parsing documental, reduciendo la necesidad de pipelines OCR separados.
- Procesamiento de contratos multilingües: con soporte para nueve idiomas, permite extraer cláusulas y metadatos de documentos legales en español, francés, alemán o árabe sin cambiar de modelo.
- Extracción de tablas de informes financieros: adecuado para convertir tablas escaneadas en datos estructurados, un caso típico de olmocr-bench y parse-bench.
- Automatización de archivo y clasificación documental: al comprender el contenido de la imagen, puede etiquetar y enrutar documentos entrantes en un sistema de gestión documental.
- Asistencia a la accesibilidad: transcripción de documentos escaneados a texto legible para lectores de pantalla, con tamaño de 4,5B que permite despliegue en servidores modestos.
- Atención al cliente con adjuntos: un chatbot puede recibir capturas o PDFs de clientes (recibos, capturas de pantalla) y responder preguntas sobre su contenido, combinando OCR y conversación multi-turno.
- Preprocesamiento para RAG documental: usar el modelo para convertir documentos escaneados en texto limpio antes de indexarlos en un sistema de recuperación aumentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las etiquetas del repositorio mencionan `olmocr-bench`, `parse-bench` y `eval-results`, pero no se incluyen cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9-10 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda 16-24 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 5-6 GB de pesos.
- VRAM estimada en cuantización de 4 bits: en torno a 3-4 GB de pesos (si se generan cuantizaciones, no confirmadas oficialmente).
- GPU recomendadas: NVIDIA A100 40GB, H100, L40S o RTX 4090 para FP16; RTX 3090/4080 o superiores para cuantizaciones.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en FP16, y potencialmente en 8-12 GB con cuantización.
- Opciones de despliegue: `transformers` (soporte nativo declarado), endpoints de Hugging Face (etiqueta `endpoints_compatible`). Soporte de vLLM, llama.cpp, Ollama o TGI: no confirmado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Especialización |
|---|---|---|---|---|---|
| ProKope-4B-Eagle-Eye | ~4,5B | no disponible | Apache 2.0 | Gated | OCR y parsing documental |
| Qwen2.5-VL-3B | ~3,8B | 32K (aprox.) | Apache 2.0 | Abierto | Visión general |
| Qwen2.5-VL-7B | ~8B | 32K (aprox.) | Apache 2.0 | Abierto | Visión general |
| InternVL2.5-4B | ~4B | no disponible | MIT (según variante) | Abierto | Visión general |

Nota: los datos de los modelos comparables proceden de conocimiento general y pueden variar; no se dispone de comparación directa de rendimiento con ProKope-4B-Eagle-Eye.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar despliegues automatizados.
- Información de entrenamiento no documentada: se desconoce la composición del dataset, lo que dificulta evaluar sesgos y robustez.
- Riesgo de alucinación en OCR: los modelos multimodales pueden generar texto inventado en regiones de imagen de baja calidad o con layouts complejos.
- Contexto máximo no especificado: no se puede garantizar el manejo de documentos muy extensos o conversaciones largas.
- Idiomas: aunque declara nueve idiomas, el rendimiento relativo por idioma no está documentado; el español podría tener menos cobertura que el inglés.
- Sin benchmarks publicados: no es posible verificar afirmaciones de rendimiento frente a alternativas establecidas.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del acceso gated deben revisarse antes de producción.
- Repositorio con muy poca adopción (4 descargas, 1 like): ecosistema y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/ProKope-AI/ProKope-4B-Eagle-Eye
- Paper, blog, repositorio o demo: no disponibles en la información proporcionada.
