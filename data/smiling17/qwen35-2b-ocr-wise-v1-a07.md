# Smiling17/qwen35-2b-ocr-wise-v1-a07

## Resumen

Smiling17/qwen35-2b-ocr-wise-v1-a07 es un ajuste fino (fine-tuning) del modelo base unsloth/Qwen3.5-2B, publicado por el usuario Smiling17 en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, capaz de procesar entradas que combinan imagen y texto, orientado según su nombre a tareas de OCR (reconocimiento óptico de caracteres). El modelo conserva la arquitectura Qwen3.5 del modelo base y ha sido entrenado con Unsloth y la librería TRL de Hugging Face, lo que según la model card permite un entrenamiento "2x más rápido".

El modelo cuenta con 2.274.069.824 parámetros totales (aproximadamente 2,27 mil millones) según los pesos en safetensors, y el repositorio ocupa 4,6 GB. Está publicado bajo licencia Apache 2.0 y declara únicamente el idioma inglés. Es relevante como ejemplo de especialización de un modelo base pequeño y multimodal hacia una tarea concreta (OCR), aunque la documentación publicada por el autor es mínima y no incluye detalles sobre el dataset de entrenamiento, hiperparámetros ni evaluaciones.

La información disponible es escasa: la model card es una plantilla genérica de Unsloth sin detalles técnicos específicos del ajuste. Por tanto, muchos datos de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (image-text-to-text); detalles no disponibles |
| Parametros totales | 2.274.069.824 (~2,27 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no confirmadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en unsloth/Qwen3.5-2B, un modelo de la familia Qwen3.5 con capacidades multimodales (pipeline image-text-to-text). La arquitectura concreta (número de capas, dimensión oculta, mecanismo de atención, codificador visual) no se detalla en la información proporcionada. El ajuste fino se realizó con Unsloth y TRL, según indica la model card, lo que sugiere un entrenamiento supervisado (SFT) sobre el modelo base, aunque no se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO.

No se dispone de información sobre innovaciones técnicas específicas del ajuste (por ejemplo, decodificación especulativa, atención lineal o modos de razonamiento). El nombre del modelo ("ocr-wise") sugiere una especialización en tareas de OCR, pero no se documenta el procedimiento de curación de datos ni el volumen de ejemplos utilizados.

## Capacidades

- Procesamiento de entradas imagen-texto (image-text-to-text), adecuado para tareas que requieren interpretar imágenes junto con instrucciones textuales.
- Especialización declarada en OCR (reconocimiento de texto en imágenes), según el nombre del modelo; no verificada con evaluaciones publicadas.
- Generación de texto conversacional (tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible") y text-generation-inference.
- Capacidades multilingües: limitadas al inglés según la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento (thinking) o visión avanzada más allá del pipeline declarado: no disponible.

## Casos de uso

- Digitalización de documentos escaneados: el modelo puede recibir una imagen de un documento y devolver el texto extraído, aprovechando su especialización declarada en OCR.
- Extracción de datos de facturas y recibos: integrado en un pipeline de procesamiento documental para convertir imágenes en texto estructurado que luego se parsea con reglas o expresiones regulares.
- Lectura de capturas de pantalla en herramientas internas: transcripción de texto presente en imágenes para su indexación o búsqueda.
- Preprocesamiento para sistemas RAG sobre documentos físicos: convertir páginas escaneadas en texto antes de generar embeddings y almacenarlos en una base vectorial.
- Asistencia a la accesibilidad: describir o transcribir el contenido textual de imágenes para usuarios con discapacidad visual, en un entorno controlado y con revisión humana.
- Prototipado rápido en investigación: al ser un modelo pequeño (2,27 B) y con licencia Apache 2.0, sirve como base para experimentar con ajustes finos adicionales en tareas de visión-lenguaje sin restricciones de licencia.
- Moderación de contenido basada en imágenes con texto: detección de texto incrustado en imágenes para filtros automáticos, siempre con validación humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 4,5 GB solo para pesos (2,27 B × 2 bytes), más overhead de activaciones y del codificador visual; en la práctica se recomienda al menos 8 GB.
- En cuantización de 8 bits: en torno a 2,3 GB de pesos; en 4 bits: en torno a 1,2 GB, aunque no se confirman versiones GGUF publicadas.
- GPU recomendadas: tarjetas consumer como RTX 3060 (12 GB), RTX 4070, RTX 4090; para producción, A10G, L4, A100 o H100 según concurrencia.
- Cabe en GPU consumer: sí, previsiblemente en modelos con 8 GB o más de VRAM en fp16, y en GPUs de 6-8 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference; vLLM, llama.cpp u Ollama no están confirmados para esta arquitectura multimodal concreta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Smiling17/qwen35-2b-ocr-wise-v1-a07 | ~2,27 B | no disponible | Apache 2.0 | Ajuste fino multimodal para OCR |
| unsloth/Qwen3.5-2B (modelo base) | ~2 B (no confirmado) | no disponible | no disponible | Modelo base sin especializar |
| Alternativas OCR dedicadas (p. ej. Donut, TrOCR) | variable | variable | variable | No disponible en la información proporcionada |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Documentación mínima: la model card es una plantilla genérica de Unsloth sin detalles de entrenamiento, datos o evaluación.
- Riesgo de alucinación: al ser un modelo pequeño y sin evaluaciones publicadas, puede generar texto inexistente en la imagen o inventar contenido.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5 puede tener sus propias condiciones que conviene revisar.
- Sin verificación de calidad: no hay benchmarks ni ejemplos de salida publicados; no se recomienda su uso en producción sin evaluación propia.
- Contexto y arquitectura no documentados: dificulta planificar el despliegue y estimar límites de entrada.
- Fecha de creación futura (2026-12-10) en los metadatos: conviene verificar la integridad y procedencia del repositorio.
- Cero descargas y cero likes: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Smiling17/qwen35-2b-ocr-wise-v1-a07
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Unsloth (GitHub): https://github.com/unslothai/unsloth
- TRL (Hugging Face): no disponible en la información proporcionada.
