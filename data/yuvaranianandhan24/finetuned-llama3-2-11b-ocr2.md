# yuvaranianandhan24/finetuned-llama3.2-11B-OCR2

## Resumen

El modelo `yuvaranianandhan24/finetuned-llama3.2-11B-OCR2` es un ajuste fino (fine-tuning) del modelo multimodal `meta-llama/Llama-3.2-11B-Vision-Instruct` de Meta, especializado en tareas de OCR (reconocimiento óptico de caracteres) y procesamiento de documentos. Lo desarrolla el usuario independiente yuvaranianandhan24 y se publica en Hugging Face bajo la licencia Llama 3.2 con acceso restringido (gated). El problema que aborda es la extracción de texto y la comprensión de documentos escaneados o fotografías de documentos mediante un modelo de visión-lenguaje conversacional.

Se trata de un modelo de arquitectura Mllama (multimodal Llama) con 10.670.220.835 parámetros totales (aproximadamente 11B), heredados íntegramente del modelo base. Al ser un fine-tuning, conserva la ventana de contexto de 128.000 tokens del Llama 3.2 Vision original y la capacidad de procesar imágenes junto con texto. El ajuste se realizó presumiblemente con la librería Unsloth, según indican las etiquetas del repositorio.

Es relevante porque demuestra el patrón habitual de especialización de modelos multimodales de código abierto para dominios concretos (document AI, OCR) sin necesidad de entrenar desde cero. No obstante, se trata de un modelo con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentación técnica detallada más allá de las etiquetas, por lo que su evaluación debe tomarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mllama (multimodal Llama 3.2 Vision), transformer con codificador de visión |
| Parametros totales | 10.670.220.835 (~11B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredado del modelo base Llama 3.2 Vision) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el modelo base admite cuantizaciones estándar de la comunidad: 4-bit, 8-bit, GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Mllama de Meta, introducida con Llama 3.2 Vision. Esta arquitectura combina un transformer de lenguaje con un codificador de visión que procesa imágenes en parches y las proyecta al espacio de embeddings del modelo de lenguaje, permitiendo la entrada intercalada de imágenes y texto en una conversación. El modelo base `Llama-3.2-11B-Vision-Instruct` fue entrenado por Meta con datos multimodales y ajustado con técnicas de alineación (SFT y RLHF) para seguir instrucciones.

Sobre el proceso de fine-tuning específico no se dispone de información detallada: no se documentan el número de tokens de entrenamiento, la composición del dataset de OCR, ni si se emplearon técnicas como LoRA, QLoRA o ajuste completo. La etiqueta `unsloth` sugiere que se utilizó la librería Unsloth para el entrenamiento eficiente, lo que habitualmente implica LoRA o QLoRA. No se especifican innovaciones técnicas adicionales más allá de las heredadas del modelo base (atención con RoPE, decodificación autorregresiva estándar).

## Capacidades

- Generación de texto e imagen-a-texto conversacional (pipeline `image-text-to-text`).
- OCR y extracción de texto de imágenes de documentos, escaneos y fotografías.
- Comprensión de documentos: interpretación de tablas, formularios y estructura de páginas (según la especialización declarada en las etiquetas `ocr` y `document-ai`).
- Razonamiento multimodal: responder preguntas sobre el contenido de una imagen.
- Conversación multi-turno con contexto largo (hasta 128.000 tokens en el modelo base).
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma declarada.
- Soporte de tool calling / function calling: no confirmado en la información disponible para este fine-tuning (el modelo base Llama 3.2 Instruct sí lo soporta).
- Modo thinking explícito: no disponible.

## Casos de uso

- Digitalización de facturas y recibos: el modelo recibe la imagen de un documento y devuelve el texto estructurado o los campos clave, aprovechando su especialización en OCR y su contexto largo para procesar documentos de varias páginas.
- Extracción de datos de formularios: en un pipeline de back-office, se envían imágenes de formularios escaneados y el modelo responde con los valores de cada campo, reduciendo la necesidad de motores OCR tradicionales con reglas.
- Procesamiento de documentos históricos o escaneos de baja calidad: al ser un modelo de visión-lenguaje, puede interpretar texto en imágenes con ruido o inclinaciones donde un OCR clásico falla, siempre que el idioma sea inglés.
- Asistencia en la revisión de contratos y documentos legales: el modelo puede responder preguntas sobre cláusulas presentes en una imagen de documento, útil para prototipos de análisis documental.
- Automatización de la entrada de datos en sistemas empresariales: integrado vía TGI o endpoints compatibles, el modelo puede servir como microservicio que transforma imágenes en JSON para bases de datos.
- Investigación y prototipado en document AI: sirve como punto de partida para experimentar con fine-tuning multimodal sobre OCR antes de invertir en modelos propietarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de evaluación propias ni comparaciones con el modelo base, y al contar con cero descargas no existen datos de uso de la comunidad.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 21-22 GB solo para los pesos, más memoria para el codificador de visión y el KV cache; se recomienda al menos 24 GB.
- En cuantización 8-bit: en torno a 11-12 GB de VRAM.
- En cuantización 4-bit: en torno a 6-7 GB de VRAM.
- GPU recomendadas: A100 (40/80 GB) o H100 para producción con contexto largo; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090 (24 GB) igualmente viable.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización 4-bit u 8-bit; en GPUs de 16 GB solo con cuantización agresiva y contexto reducido.
- Opciones de despliegue: transformers (nativo), Text Generation Inference (TGI, etiqueta `text-generation-inference`), endpoints compatibles; llama.cpp/Ollama requerirían conversión a GGUF del modelo base Mllama, no confirmada para este fine-tuning.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| finetuned-llama3.2-11B-OCR2 | ~11B | 128.000 (heredado) | llama3.2 | Gated, 0 descargas |
| meta-llama/Llama-3.2-11B-Vision-Instruct | ~11B | 128.000 | llama3.2 | Gated, ampliamente usado |
| Qwen2-VL-7B-Instruct | ~8B | 32.768 (extensible) | Apache 2.0 | Abierto |
| Pixtral-12B | ~12B | 128.000 | Apache 2.0 | Abierto |

El modelo se posiciona como una variante especializada del Llama 3.2 Vision, por lo que su principal referencia es el propio modelo base. Frente a alternativas como Qwen2-VL o Pixtral, ofrece la ventaja de la licencia Llama (uso comercial permitido con restricciones) y la familiaridad del ecosistema Meta, pero carece de benchmarks propios que demuestren una mejora real en OCR frente al base.

## Limitaciones y advertencias

- No hay benchmarks ni documentación del proceso de entrenamiento: no es posible verificar que el fine-tuning mejore el OCR respecto al modelo base.
- Idioma limitado al inglés según la etiqueta declarada; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente al transcribir texto de imágenes borrosas o de baja resolución.
- Acceso restringido (gated): requiere aceptar las condiciones de Hugging Face y de la licencia Llama 3.2 antes de descargar.
- Licencia Llama 3.2: permite uso comercial con condiciones (atribución, límite de 700 millones de usuarios mensuales, restricciones de uso aceptable); revisar el texto completo antes de producción.
- Modelo con cero descargas y sin mantenimiento comunitario conocido: riesgo de falta de soporte y de reproducibilidad.
- No se confirma soporte de tool calling ni de agentes multi-paso en este fine-tuning concreto.
- El tamaño del repositorio (21,4 GB) implica pesos en precisión completa; el despliegue en producción requiere cuantización para reducir costes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuvaranianandhan24/finetuned-llama3.2-11B-OCR2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-11B-Vision-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Librería Unsloth (mencionada en las etiquetas): https://github.com/unslothai/unsloth
