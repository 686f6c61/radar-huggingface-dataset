# XformAI-india/llava-onevision-qwen2-0.5b-ov-xrt

## Resumen

LLaVA-OneVision qwen2-0.5b-ov en formato XRT es una conversión del modelo multimodal LLaVA-OneVision de 0,5 mil millones de parámetros (con backbone Qwen2) al runtime propietario XRT de XformAI, orientado a inferencia en dispositivo (on-device). El modelo original, publicado por llava-hf, acepta texto e imágenes como entrada y produce texto; esta conversión empaqueta en un único fichero `.xrt` el modelo de lenguaje, el codificador de imágenes y el tokenizador, sin reentrenamiento alguno de los pesos.

La relevancia de esta ficha radica en que ofrece variantes cuantizadas a 16, 8, 6, 5, 4 y 3 bits por peso, con tamaños que van de 1,79 GB a 671 MB, pensadas para ejecutarse en teléfonos móviles (probado en un MediaTek Dimensity 1200). El modelo base tiene una ventana de contexto y unos idiomas que no se detallan en la información proporcionada; la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-language (LLaVA-OneVision) con backbone Qwen2; codificador de imagen + modelo de lenguaje |
| Parametros totales | 0,5 mil millones (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits por peso (packs `.xrt`); el codificador de imagen es de 16 bits en el pack q16 y de 8 bits en el resto |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xrt` (single-file pack propietario de XRT); no se ofrece safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LLaVA-OneVision: un codificador de imagen que procesa la entrada visual y un modelo de lenguaje Qwen2 de 0,5B que genera la respuesta textual. En esta conversión concreta, la imagen se lee completa, se comprime en un tile de 384 píxeles y se procesa también en el layout de tiles más pequeño en el que encaje. No se ha realizado ningún reentrenamiento: los pesos son los publicados por llava-hf y solo cambia el número de bits retenidos por peso entre los distintos ficheros.

La innovación destacable de esta publicación es el empaquetado en un único fichero `.xrt` que contiene lenguaje, visión y tokenizador, junto con la validación de fidelidad frente a `transformers`: en cinco formas de imagen (de 384x384 a 1536x1152), los vectores de imagen del pack de 16 bits quedan dentro de 0,16 (valor máximo 16) y elige el mismo token en 12 de 12 posiciones en cada caso. No se detallan datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto a partir de texto e imágenes (entrada texto+imagen, salida texto).
- Descripción de imágenes y respuesta a preguntas visuales sencillas (por ejemplo, identificó correctamente una manzana roja sobre una mesa y respondió "París" a la pregunta por la capital de Francia en todas las cuantizaciones).
- Procesamiento de imágenes de distintos tamaños (probado de 384x384 a 1536x1152).
- Ejecución en dispositivo (on-device) en teléfonos móviles, con soporte de CPU (4 hilos) y GPU (Mali-G77 mediante `--gpu`).
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni video (el video no se ha probado con estos packs).
- Capacidades multilingües: no disponible.

## Casos de uso

- Descripción de imágenes en el móvil sin conexión: el pack q4 (716 MB) permite generar descripciones de fotos a 50 tokens/s en un Dimensity 1200, adecuado para apps de accesibilidad que narran imágenes al usuario sin enviar datos a la nube.
- Asistencia visual para personas con discapacidad visual: el modelo responde a preguntas sobre la escena capturada por la cámara del teléfono; la latencia de lectura de una imagen 512x512 (unos 9 s en CPU, más rápido en GPU) es aceptable para consultas puntuales.
- Clasificación y etiquetado de imágenes en el borde: integrado en una app de galería o inventario, el modelo genera descripciones cortas que se usan como etiquetas; el pack q8 (903 MB) mantiene la misma calidad de respuesta que q16 a 44 tokens/s.
- Moderación de contenido visual en dispositivo: para prefiltrar imágenes potencialmente inapropiadas antes de subirlas a un servidor, usando el pack q3 (671 MB) con calibración para reducir el sesgo de redondeo.
- Prototipado de pipelines VLM en entornos con recursos limitados: desarrolladores que quieran validar prompts y flujos multimodales en un portátil o móvil antes de escalar a un modelo mayor, usando el pack q5 o q6 (778-839 MB).
- Educación y demos interactivas: aplicaciones de aprendizaje de idiomas o ciencias que piden al usuario fotografiar un objeto y reciben una descripción o respuesta en texto, ejecutándose íntegramente en el dispositivo.
- Verificación de calidad de conversión: el pack q16 (1,79 GB) sirve como referencia para comparar la fidelidad de las cuantizaciones inferiores frente a `transformers`, dado que el autor reporta coincidencia de 12/12 tokens en las pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas de fidelidad y velocidad:

| Metrica | q16 | q8 | q6 | q5 | q4 | q3 |
|---|---|---|---|---|---|---|
| Bits por peso | 16 | 8 | 6 | 5 | 4 | 3 |
| Tamano | 1,79 GB | 903 MB | 839 MB | 778 MB | 716 MB | 671 MB |
| Velocidad (tokens/s, Dimensity 1200, CPU 4 hilos) | 11 | 44 | 44 | 44 | 50 | 49 |
| Respuesta a "manzana roja sobre mesa" | igual | igual | igual | igual | igual | igual (con calibración) |

Datos adicionales de rendimiento reportados: una imagen 512x512 se convierte en 1485 tokens de imagen; leerla tarda unos 9 s en CPU (17 s a 16 bits) y el prompt se procesa a unos 190 tokens/s en CPU y unos 245 tokens/s en GPU (Mali-G77), con la misma velocidad de escritura. Fidelidad del pack q16 frente a `transformers`: vectores de imagen dentro de 0,16 (máximo 16) y 12/12 tokens coincidentes en cinco formas de imagen.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 671 MB (q3) y 1,79 GB (q16) de pesos; el consumo total en dispositivo no se detalla, pero los packs están diseñados para ejecutarse en memoria de teléfono.
- GPU recomendadas: no se especifican GPU de escritorio; el autor prueba en MediaTek Dimensity 1200 (CPU de 4 hilos) y GPU Mali-G77.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM para el pack q16; los packs q3-q8 caben en menos de 1 GB.
- Opciones de despliegue: únicamente el runtime XRT de XformAI (comando `xrt llava-onevision-qwen2-0.5b-ov-q4.xrt chat ...`). No se ofrece soporte para vLLM, llama.cpp, Ollama ni TGI en esta conversión.
- Latencia y throughput: 11-50 tokens/s en Dimensity 1200 según cuantización; lectura de imagen 512x512 en ~9 s (CPU) y prompt a ~190-245 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| LLaVA-OneVision qwen2-0.5b-ov (XRT) | 0,5B | No disponible | Apache 2.0 | `.xrt` (runtime XRT) |
| llava-hf/llava-onevision-qwen2-0.5b-ov-hf (base) | 0,5B | No disponible | Apache 2.0 | safetensors (transformers) |
| Otros VLM de ~0,5B (p. ej. SmolVLM) | ~0,5B | No disponible | No disponible | safetensors, GGUF, ONNX |

La comparativa con alternativas concretas no está disponible en la información proporcionada; el único punto de comparación documentado es el propio modelo base en `transformers`, frente al cual el pack q16 mantiene alta fidelidad (12/12 tokens coincidentes).

## Limitaciones y advertencias

- El modelo base es de 0,5B parámetros: su capacidad de razonamiento y conocimiento factual es limitada; no debe usarse para tareas que requieran precisión factual alta sin verificación.
- Riesgo de alucinación inherente a modelos pequeños; el autor solo valida respuestas simples (capital de Francia, descripción de una manzana).
- Las cuantizaciones q3 y q4 muestran variaciones en las respuestas (el q3 requiere calibración para el redondeo), lo que indica pérdida de fidelidad frente a q16.
- El video no se ha probado con estos packs.
- La longitud de contexto y los idiomas soportados no están documentados; no se puede asumir multilingüismo.
- El formato `.xrt` es propietario y solo se ejecuta con el runtime XRT de XformAI; no hay interoperabilidad con ecosistemas estándar (transformers, llama.cpp, vLLM).
- La licencia Apache 2.0 permite uso comercial, pero el runtime XRT tiene sus propias condiciones que no se detallan en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni comunidad que lo respalde.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/llava-onevision-qwen2-0.5b-ov-xrt
- Modelo base: https://huggingface.co/llava-hf/llava-onevision-qwen2-0.5b-ov-hf
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
