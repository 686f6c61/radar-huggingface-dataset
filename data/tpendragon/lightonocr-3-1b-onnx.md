# tpendragon/LightOnOCR-3-1B-ONNX

## Resumen

LightOnOCR-3-1B-ONNX es una conversión a ONNX de 4 bits del modelo LightOnOCR-3-1B de LightOn, empaquetada para ejecutarse en el navegador mediante transformers.js y WebGPU. No es una versión oficial de los autores originales: la ha publicado el usuario tpendragon para un proyecto voluntario de digitalización de colecciones bibliotecarias, en el que los lectores procesan páginas escaneadas directamente en su propio navegador sin enviar imágenes a un servidor.

El modelo base es un sistema de reconocimiento óptico de caracteres (OCR) de tipo image-text-to-text con unos 1.000 millones de parámetros, pensado para transcribir imágenes de documentos a texto. Esta variante mantiene la arquitectura del original pero sustituye el marco de ejecución: los pesos se han trasladado a los grafos ONNX de LightOnOCR-2-1B-ONNX (misma arquitectura) y se han cuantizado a 4 bits con MatMulNBits asimétrico de bloque 32, dejando las embeddings como GatherBlockQuantized.

La relevancia de esta ficha está en su perfil de despliegue: ~730 MB de descarga y ~3,3 GB de memoria pico en Chrome con WebGPU para una página de 1540 px. Eso permite OCR local en el cliente, sin backend GPU, algo poco habitual en modelos de esta categoría y especialmente útil para proyectos de digitalización distribuida o para aplicaciones web con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer image-text-to-text (OCR), basada en los grafos ONNX de LightOnOCR-2-1B-ONNX |
| Parametros totales | ~1B (heredado de lightonai/LightOnOCR-3-1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MatMulNBits asimetrico, bloque 32; embeddings en GatherBlockQuantized); variante q4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (q4), para transformers.js |
| Tamano del repo | 0,8 GB (~730 MB de descarga) |
| Memoria pico en navegador | ~3,3 GB en Chrome con WebGPU, pagina a 1540 px |
| Libreria | transformers.js 4.3.2 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de LightOnOCR-3-1B, un modelo de ~1.000 millones de parámetros para transcripción de imágenes a texto. Esta conversión no reentrena ni modifica los pesos: los sustituye dentro de los grafos ONNX publicados por onnx-community para LightOnOCR-2-1B-ONNX, que comparte arquitectura, y los cuantiza con el mismo esquema que los ficheros `*_q4` de ese repositorio (MatMulNBits de 4 bits asimétrico con bloque 32, embeddings en GatherBlockQuantized).

La innovación técnica destacable de esta build es una modificación del grafo del decodificador: se inserta una operación `Slice` delante de `lm_head` para que el modelo devuelva logits únicamente de la última posición (`[batch, 1, vocab]`) en lugar de los logits de todo el prompt. Como la generación greedy solo lee la última posición, la salida es idéntica, pero se evita mantener en memoria un búfer de longitud de prompt × vocabulario en fp32 durante el prefill. Según el autor, esto redujo el pico de memoria de ~10 GB a ~3,3 GB en el caso de una página de 1540 px. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO, ya que la model card no los detalla.

## Capacidades

- Reconocimiento óptico de caracteres (OCR): transcripción de imágenes de documentos y páginas escaneadas a texto.
- Procesamiento image-text-to-text: el modelo acepta una imagen y devuelve texto; la plantilla de chat no requiere prompt de texto, solo la imagen (orden de argumentos `(image, prompt)`).
- Generación greedy en el navegador: el grafo está optimizado para decodificación greedy sobre WebGPU.
- Ejecución en cliente: inferencia local en el navegador sin backend, gracias a transformers.js y WebGPU.
- Integración con la API de transformers.js: `AutoProcessor` y `AutoModelForImageTextToText`.
- Soporte de cuantización q4 para reducir huella de memoria en dispositivos de consumo.
- No hay información disponible sobre tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, visión general más allá de OCR, audio o capacidades multilingües específicas.

## Casos de uso

- Digitalización distribuida de bibliotecas: voluntarios abren páginas escaneadas en su navegador y el modelo transcribe el texto localmente, sin subir imágenes a un servidor; encaja por su tamaño (~730 MB) y su ejecución en WebGPU.
- Aplicaciones web de OCR sin backend: un formulario o un visor de documentos puede transcribir imágenes en el cliente usando transformers.js, eliminando costes de infraestructura GPU y latencia de red.
- Procesamiento de documentos con requisitos de privacidad: al ejecutarse en el navegador, las imágenes no salen del dispositivo, lo que resulta adecuado para documentos sensibles o con restricciones de residencia de datos.
- Herramientas de accesibilidad: transcripción de imágenes de texto para lectores de pantalla o para generar versiones textuales de documentos escaneados en tiempo real en el navegador.
- Digitalización de archivos personales o históricos: usuarios que quieren convertir sus propios escaneos a texto sin depender de servicios en la nube, con un modelo de ~1B parámetros que cabe en memoria de consumo.
- Prototipado rápido de pipelines OCR: al estar en formato ONNX y transformers.js, se puede integrar en demos web o extensiones sin montar un stack de inferencia servidor.
- Extracción de texto en aplicaciones offline-first: una PWA puede cachear el modelo y realizar OCR sin conexión una vez descargado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de despliegue: ~730 MB de descarga y ~3,3 GB de memoria pico en Chrome con WebGPU para una página a 1540 px (frente a ~10 GB antes del cambio de última posición). No hay datos de latencia, throughput ni precisión de transcripción.

## Requisitos de hardware

- VRAM/memoria estimada: ~3,3 GB de memoria pico en Chrome con WebGPU para una página de 1540 px; ~730 MB de descarga del modelo.
- GPU recomendadas: no disponible de forma explícita; requiere un navegador con soporte WebGPU (Chrome es el entorno reportado por el autor).
- ¿Cabe en GPU de consumo? Sí, según el perfil de memoria reportado (~3,3 GB), aunque el autor no detalla modelos concretos de GPU.
- Opciones de despliegue: transformers.js 4.3.2 con `device: "webgpu"` y `dtype: "q4"`; el formato ONNX también podría ejecutarse con otros runtimes ONNX, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tpendragon/LightOnOCR-3-1B-ONNX | ~1B | no disponible | ONNX q4 (transformers.js) | Apache-2.0 | Hugging Face (38 descargas) |
| lightonai/LightOnOCR-3-1B | ~1B | no disponible | pesos originales | Apache-2.0 | Hugging Face (modelo base) |
| onnx-community/LightOnOCR-2-1B-ONNX | ~1B | no disponible | ONNX (incluye q4) | no disponible en la informacion | Hugging Face |

La comparación se limita a las variantes de la misma familia, ya que la información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de OCR. No hay datos de benchmarks que permitan comparar precisión o velocidad entre ellos.

## Limitaciones y advertencias

- No es una versión oficial: los problemas de esta conversión deben reportarse al autor de la conversión (tpendragon), no a LightOn. La calidad de la cuantización q4 puede diferir de los pesos originales.
- Ejecución limitada al navegador: depende de WebGPU y de transformers.js 4.3.2; el soporte de WebGPU varía entre navegadores y versiones.
- Consumo de memoria: ~3,3 GB de pico en una página de 1540 px; páginas de mayor resolución o lotes mayores pueden superar la memoria disponible en equipos modestos.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Riesgo de alucinación: no hay información específica sobre la fiabilidad de la transcripción ni sobre tasas de error; en OCR, los modelos generativos pueden producir texto plausible pero incorrecto.
- Sesgos: no disponibles en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero al ser una conversión no oficial conviene verificar los términos del modelo base y de los grafos ONNX de origen.
- Sin datos de benchmarks: no se puede evaluar la precisión de transcripción frente a alternativas sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tpendragon/LightOnOCR-3-1B-ONNX
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-1B
- Grafos ONNX de referencia: https://huggingface.co/onnx-community/LightOnOCR-2-1B-ONNX
- Librería transformers.js: https://www.npmjs.com/package/@huggingface/transformers
