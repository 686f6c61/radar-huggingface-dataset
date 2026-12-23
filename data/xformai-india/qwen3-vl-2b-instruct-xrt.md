# XformAI-india/Qwen3-VL-2B-Instruct-xrt

## Resumen

Qwen3-VL-2B-Instruct-xrt es una conversión del modelo multimodal Qwen/Qwen3-VL-2B-Instruct de Qwen (Alibaba) al formato propietario `.xrt` del runtime de inferencia on-device de XformAI, una empresa india. El objetivo es ejecutar un modelo de visión y lenguaje de 2.000 millones de parámetros directamente en dispositivos, incluidos teléfonos móviles, mediante paquetes de un solo archivo que incluyen pesos, tokenizador y plantilla de chat.

El modelo original es un transformer multimodal que acepta texto e imágenes y genera texto. Esta versión no ha sido reentrenada: los pesos son los publicados por Qwen, convertidos directamente al formato XRT con distintas anchuras de cuantización (16, 8, 6, 5, 4 y 3 bits), donde el archivo de 3 bits incorpora calibración para el redondeo.

Su relevancia radica en que demuestra la viabilidad de ejecutar modelos de visión-lenguaje de 2B en hardware móvil de gama media (MediaTek Dimensity 1200), algo poco común con modelos multimodales, y bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en aplicaciones de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje); detalles internos del modelo base no disponibles en la información proporcionada |
| Parametros totales | 2B (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits; el de 3 bits usa calibración |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xrt` (paquete de un solo archivo con pesos, tokenizador y plantilla de chat) |

## Arquitectura y entrenamiento

El modelo base, Qwen3-VL-2B-Instruct, es un transformer multimodal de la familia Qwen3-VL que procesa entradas de texto e imagen y produce texto. Esta variante no ha sido reentrenada: los pesos se convierten directamente desde el checkpoint original de Qwen al formato `.xrt`, cambiando únicamente el número de bits por peso entre los distintos archivos (`qwen3-vl-2b-instruct-q<bits>.xrt`). La cuantización de 3 bits aplica calibración durante el redondeo.

No se dispone de información sobre la composición del dataset de entrenamiento, el número de tokens, ni si el modelo base empleó RLHF o DPO. La innovación técnica destacable de esta ficha es la propia conversión al formato XRT para ejecución on-device: cada archivo `.xrt` empaqueta el modelo completo junto con su tokenizador y plantilla de chat, lo que simplifica el despliegue en dispositivos sin dependencias externas.

## Capacidades

- Generación de texto a partir de entradas de texto e imagen (modelo visión-lenguaje).
- Descripción de imágenes: según la model card, todas las anchuras de cuantización describieron correctamente una imagen de prueba.
- Respuesta a preguntas de texto: todas las anchuras respondieron correctamente a una pregunta de texto en pruebas del autor.
- Ejecución on-device en portátil y en teléfono MediaTek Dimensity 1200 (todas las anchuras excepto la de 16 bits, por falta de espacio).
- Capacidades de razonamiento, código, matemáticas o tool calling del modelo base: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente visual en aplicaciones móviles: el modelo puede describir imágenes capturadas por la cámara del teléfono y responder preguntas sobre ellas, ejecutándose localmente en dispositivos como el MediaTek Dimensity 1200 sin conexión a la nube.
- Accesibilidad para personas con discapacidad visual: integrado en una app móvil, el modelo podría narrar el contenido de fotos o escenas en tiempo real usando la cuantización de 4 o 5 bits para ajustarse a la memoria del dispositivo.
- Clasificación y etiquetado de imágenes en el borde: en aplicaciones de inventario o control de calidad, el modelo puede generar descripciones textuales de productos fotografiados directamente en el dispositivo, evitando el envío de datos a servidores.
- Procesamiento de documentos escaneados en movilidad: el modelo puede extraer información de imágenes de recibos, formularios o etiquetas y devolver texto estructurado, con la ventaja de que los datos sensibles no salen del dispositivo.
- Prototipado rápido de aplicaciones multimodal: al ser un paquete único `.xrt` con tokenizador y plantilla de chat incluidos, un desarrollador puede integrar el modelo en una app de escritorio o móvil con una carga de archivo, sin gestionar dependencias de tokenización.
- Evaluación de cuantizaciones en hardware real: los seis archivos (16 a 3 bits) permiten comparar en un mismo dispositivo el equilibrio entre calidad de salida y consumo de memoria, útil para seleccionar la anchura óptima antes de publicar una aplicación.
- Investigación en modelos de borde: sirve como referencia para estudiar el impacto de la cuantización extrema (3 bits con calibración) en tareas de visión-lenguaje en dispositivos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona pruebas cualitativas: todas las anchuras respondieron correctamente a una pregunta de texto y describieron una imagen de prueba en un portátil, y todas excepto la de 16 bits lo hicieron en un teléfono MediaTek Dimensity 1200.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: no disponible de forma explícita. Como referencia orientativa, un modelo de 2B parámetros ocupa aproximadamente 4 GB en 16 bits, 2 GB en 8 bits, 1 GB en 4 bits y unos 0,75 GB en 3 bits, sin contar el overhead del runtime y del codificador de visión.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: el autor confirma ejecución en portátil y en un teléfono MediaTek Dimensity 1200; no se especifican modelos de GPU concretos.
- Opciones de despliegue: runtime XRT de XformAI (formato `.xrt`). No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Qwen3-VL-2B-Instruct-xrt | 2B | No disponible | Apache 2.0 | `.xrt` (runtime XRT on-device) |
| Qwen3-VL-2B-Instruct (original) | 2B | No disponible | Apache 2.0 | Safetensors / ecosistema estándar |
| Otros VLM de ~2B (p. ej. familia SmolVLM, PaliGemma) | ~2-3B | No disponible en esta ficha | Variable | Safetensors, GGUF en algunos casos |

La diferencia clave de esta variante frente al modelo base es el formato y el runtime: XRT está orientado a ejecución on-device con archivos únicos y cuantizaciones de hasta 3 bits, mientras que el original se distribuye en safetensors para frameworks estándar. No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas.

## Limitaciones y advertencias

- El modelo no ha sido reentrenado; hereda todos los sesgos y limitaciones del Qwen3-VL-2B-Instruct original, que no se detallan en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje y visión-lenguaje de 2B parámetros; no hay evaluaciones publicadas que lo cuantifiquen.
- La cuantización a 3 bits con calibración puede degradar la calidad de salida respecto a 8 o 16 bits; la model card solo reporta pruebas cualitativas.
- El archivo de 16 bits no pudo ejecutarse en el teléfono MediaTek Dimensity 1200 por falta de espacio, lo que indica que las anchuras altas requieren hardware con más memoria.
- El formato `.xrt` es propietario del runtime XRT de XformAI; no es portable a otros frameworks sin reconversión.
- No se especifican idiomas soportados ni longitud de contexto, lo que dificulta evaluar su idoneidad para casos de uso multilingües o con contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del runtime XRT, que no se detallan en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/Qwen3-VL-2B-Instruct-xrt
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
