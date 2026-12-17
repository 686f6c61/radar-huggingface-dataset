# UGREENDEV/RK182X-VLM-Janus-Pro-1B

## Resumen

UGREENDEV/RK182X-VLM-Janus-Pro-1B es una conversión a formato RKNN del modelo multimodal deepseek-ai/Janus-Pro-1B, publicada por UGREENDEV para su despliegue en el chip NPU RK1828 (familia RK182X). El modelo original Janus-Pro-1B es un transformer multimodal de aproximadamente 1.000 millones de parámetros que unifica comprensión de imagen y texto; esta versión cuantizada conserva las capacidades de entendimiento de imagen y generación de texto, pero elimina los componentes de generación de imágenes.

La relevancia de esta ficha radica en que permite ejecutar un VLM de 1B en hardware de borde (edge) con NPU dedicada, usando cuantización w4a16 (pesos de 4 bits, activaciones de 16 bits) y una ventana de contexto de 15.872 tokens con KVCache en fp16. El repositorio ocupa 1,5 GB e incluye una única configuración: resolución de visión 384x384, 8 núcleos NPU para visión y 8 para el LLM, y runtime RKNN v1.1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base deepseek-ai/Janus-Pro-1B) convertido a RKNN |
| Parametros totales | ~1B (modelo base Janus-Pro-1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 15.872 tokens (LLM) |
| Tipos de cuantizacion | w4a16 (visión y LLM); KVCache en fp16 |
| Idiomas soportados | No disponible |
| Licencia | DeepSeek Model License (etiquetada como "other" en Hugging Face) |
| Formato de pesos | RKNN (runtime v1.1.0), con config.json y SHA256SUMS |
| Resolucion de vision | 384x384 |
| Chips soportados | RK1828 (familia RK182X) |
| Nucleos NPU | 8 (visión) + 8 (LLM) |
| Tamano del repositorio | 1,5 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo deepseek-ai/Janus-Pro-1B, un transformer multimodal que combina un codificador de visión con un modelo de lenguaje para tareas de imagen-a-texto. Esta publicación no entrena un modelo nuevo: es una conversión cuantizada (w4a16) del modelo base a formato RKNN para ejecución en NPU RK1828, con el runtime RKNN v1.1.0. La configuración incluida fija la resolución de entrada de visión en 384x384 y asigna 8 núcleos NPU a la parte de visión y 8 al LLM.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas de esta conversión más allá de la cuantización w4a16 y el uso de KVCache en fp16. Los componentes de generación de imágenes del modelo original no están incluidos en este paquete.

## Capacidades

- Comprensión de imagen y generación de texto (pipeline image-text-to-text).
- Generación de texto condicionada por imagen de entrada.
- Despliegue en hardware de borde con NPU RK1828 mediante runtime RKNN v1.1.0.
- Ventana de contexto de 15.872 tokens para conversaciones o documentos extensos.
- No incluye generación de imágenes (componentes eliminados en la conversión).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inspección visual en dispositivos de borde: el modelo puede analizar imágenes capturadas por cámaras en equipos con NPU RK1828 y generar descripciones o respuestas en texto, aprovechando la cuantización w4a16 para reducir el consumo de memoria y energía.
- Asistencia a personas con discapacidad visual: integrado en dispositivos portátiles, permite describir escenas o leer texto en imágenes con una ventana de contexto de 15.872 tokens para mantener el hilo de la conversación.
- Control de calidad en línea de producción: el VLM puede clasificar y describir defectos en imágenes de cámaras industriales, ejecutándose localmente en el NPU sin depender de la nube.
- Digitalización de documentos y formularios: extracción de información de imágenes de documentos escaneados y generación de texto estructurado, con despliegue en equipos embebidos.
- Automatización de atención al cliente con soporte visual: el modelo puede procesar capturas o fotos enviadas por el usuario y responder en texto, manteniendo contexto multi-turno gracias a la ventana de 15.872 tokens.
- Robótica y vehículos autónomos ligeros: percepción visual básica y generación de descripciones de escena en tiempo real sobre hardware RK1828, donde el bajo consumo y la inferencia local son requisitos críticos.
- Análisis de imágenes médicas o de laboratorio en entornos con conectividad limitada: despliegue local en dispositivos con NPU para tareas de descripción y triaje preliminar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: chip NPU RK1828 (familia RK182X), con 8 núcleos NPU para visión y 8 para el LLM.
- Runtime: RKNN Runtime v1.1.0 y driver compatible; verificar la versión en el dispositivo con `rknn-smi -v`.
- Memoria: el repositorio ocupa 1,5 GB; la cuantización w4a16 reduce el peso de los pesos, y el KVCache se almacena en fp16.
- GPU consumer: no aplica; este paquete está diseñado para NPU RK1828, no para GPU NVIDIA/AMD.
- Opciones de despliegue: runtime RKNN v1.1.0 sobre RK1828; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UGREENDEV/RK182X-VLM-Janus-Pro-1B | ~1B | 15.872 tokens | RKNN (w4a16) | DeepSeek Model License | Hugging Face (112 descargas) |
| deepseek-ai/Janus-Pro-1B | ~1B | No disponible | Pesos originales (safetensors) | DeepSeek Model License | Hugging Face |
| Otros VLM de ~1B para borde | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa más relevante es con el modelo base deepseek-ai/Janus-Pro-1B: esta versión sacrifica la generación de imágenes y la portabilidad a GPU para ganar ejecución en NPU RK1828 con cuantización w4a16. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Restricción de hardware: solo funciona en chips RK1828 con RKNN Runtime v1.1.0 y driver compatible; no es portable a GPU ni a otros aceleradores sin reconversión.
- Licencia: DeepSeek Model License con restricciones de uso; los artefactos son derivados convertidos de los pesos originales y siguen sujetos a la licencia del modelo fuente. Revisar LICENSE y NOTICE antes de uso comercial.
- Sin generación de imágenes: los componentes de generación de imágenes del modelo original no están incluidos.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación: inherente a los modelos de lenguaje de ~1B; no se documentan evaluaciones de fidelidad.
- Sesgos conocidos: no disponible en la información proporcionada.
- Integridad de archivos: verificar con `sha256sum -c SHA256SUMS` antes del despliegue; usar todos los archivos de la configuración seleccionada conjuntamente.
- Runtime y librerías: las librerías del runtime RKNN no están incluidas en el paquete.
- Contexto: la ventana de 15.872 tokens es la del LLM; el comportamiento con entradas de imagen muy grandes a 384x384 no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK182X-VLM-Janus-Pro-1B
- Modelo base: https://huggingface.co/deepseek-ai/Janus-Pro-1B
- Descarga con CLI: `hf download UGREENDEV/VLM-Janus-Pro-1B-T20 --revision v1.1.0 --local-dir ./VLM-Janus-Pro-1B-T20`
- Documentación de configuración: subdirectorio `Janus-Pro-1B-384x384-w4a16-8-15872/README.md` (inglés) y `README_CN.md` (chino)
- Licencia y atribución: `LICENSE` y `NOTICE` en el repositorio
