# Smiling17/qwen35-2b-ocr-wise-v1-a06

## Resumen

Smiling17/qwen35-2b-ocr-wise-v1-a06 es un ajuste fino (finetune) del modelo base unsloth/Qwen3.5-2B, publicado por el usuario Smiling17 en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, orientado a tareas que combinan imagen y texto, como el reconocimiento óptico de caracteres (OCR). El nombre del repositorio sugiere una especialización en OCR, aunque la model card no documenta explícitamente el proceso de entrenamiento ni el conjunto de datos utilizado.

El modelo tiene 2.274.069.824 parámetros según los pesos en safetensors y un tamaño de repositorio de 4,6 GB. La arquitectura subyacente es qwen3_5 (según las etiquetas), un transformer multimodal de la familia Qwen 3.5. El ajuste se realizó con Unsloth y la librería TRL de Hugging Face, lo que indica un entrenamiento optimizado en memoria y velocidad.

Es relevante por su tamaño compacto (2B parámetros), que lo hace desplegable en hardware de consumo, y por su orientación a OCR, una tarea con demanda creciente en digitalización de documentos. Sin embargo, la información publicada es mínima: no hay detalles sobre datos de entrenamiento, benchmarks ni evaluación de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal qwen3_5 (image-text-to-text) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, cuantización no documentada) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-2B, un transformer multimodal de la familia Qwen 3.5 que procesa entradas de imagen y texto. La etiqueta qwen3_5 y el pipeline image-text-to-text confirman que incorpora un codificador visual junto con el decodificador de lenguaje. El ajuste fino se realizó con Unsloth, una librería que optimiza el entrenamiento mediante kernels personalizados y reducción de memoria, junto con TRL de Hugging Face.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El nombre del repositorio (ocr-wise) sugiere un entrenamiento orientado a OCR, pero la model card no lo documenta. No se han publicado innovaciones técnicas específicas más allá del uso de Unsloth para acelerar el entrenamiento.

## Capacidades

- Generación de texto e inferencia multimodal imagen-texto, según el pipeline image-text-to-text.
- Orientación a OCR (reconocimiento de texto en imágenes) por el nombre del repositorio, aunque no documentada formalmente.
- Soporte de conversación (etiqueta conversational).
- Compatible con text-generation-inference y endpoints_compatible, lo que facilita su despliegue como servicio.
- Capacidades multilingües limitadas al inglés según la etiqueta language: en.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking.
- No se documentan capacidades de audio ni visión más allá del procesamiento imagen-texto.

## Casos de uso

- Digitalización de documentos: el modelo puede extraer texto de imágenes de documentos escaneados, facturas o formularios, aprovechando su orientación a OCR y su naturaleza image-text-to-text.
- Procesamiento de recibos y tickets: extracción de campos estructurados (importes, fechas, comercios) a partir de fotografías, adecuado por su tamaño compacto para despliegue en servidores modestos.
- Accesibilidad: conversión de texto en imágenes a voz o texto legible para personas con discapacidad visual, integrado en aplicaciones de asistencia.
- Extracción de datos de capturas de pantalla: en pipelines de automatización, el modelo puede leer texto de capturas para tareas de RPA (automatización robótica de procesos).
- Moderación de contenido visual: detección y transcripción de texto en imágenes subidas por usuarios para revisión de cumplimiento.
- Prototipado rápido de aplicaciones OCR: al ser un modelo de 2B parámetros con licencia Apache 2.0, permite experimentar y desplegar en GPU de consumo sin costes de licencia.
- Asistencia en entornos de investigación: como base para experimentos de ajuste fino adicional en tareas de visión-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB en FP16 (2,27B parámetros × 2 bytes), y alrededor de 2,5-3 GB en cuantización de 8 bits; en 4 bits, unos 1,5-2 GB.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB para FP16; A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores en FP16; en GPUs con 6-8 GB mediante cuantización.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM (si soporta la arquitectura qwen3_5), llama.cpp/Ollama si se generan pesos GGUF (no disponibles en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Smiling17/qwen35-2b-ocr-wise-v1-a06 | 2,27B | no disponible | Apache 2.0 | Hugging Face |
| Qwen2-VL-2B | 2,2B | 32K (según documentación pública de Qwen) | Apache 2.0 | Hugging Face |
| SmolVLM-2B | 2,25B | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo para el modelo evaluado, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Información muy escasa: la model card no documenta datos de entrenamiento, evaluación ni limitaciones, lo que dificulta validar su calidad en producción.
- Riesgo de alucinación: como todo modelo generativo, puede inventar texto que no aparece en la imagen, especialmente en OCR de documentos con baja calidad.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: no documentados; al derivar de Qwen3.5-2B, puede heredar sesgos del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Contexto: no se especifica la longitud de ventana, lo que limita la planificación de cargas con documentos largos.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación por la comunidad.
- Formato: solo safetensors; no hay GGUF ni cuantizaciones publicadas, lo que obliga a generarlas para despliegue en hardware limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Smiling17/qwen35-2b-ocr-wise-v1-a06
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Unsloth: https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
