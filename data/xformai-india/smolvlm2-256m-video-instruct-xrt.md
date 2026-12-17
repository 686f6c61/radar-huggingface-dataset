# XformAI-india/SmolVLM2-256M-Video-Instruct-xrt

## Resumen

SmolVLM2-256M-Video-Instruct-xrt es una conversión del modelo multimodal SmolVLM2-256M-Video-Instruct de Hugging Face al formato `.xrt`, el runtime de inferencia on-device de XformAI. El paquete, publicado por XformAI-india, integra en un único archivo el modelo de lenguaje, el codificador de imágenes y el tokenizador, con pesos cuantizados a distintos números de bits (de 16 a 3 bits por peso) para su despliegue en dispositivos móviles.

El modelo base es un VLM de 256 millones de parámetros que acepta texto, imágenes y vídeos cortos (frames) y produce texto. La relevancia de esta versión reside en su enfoque de ejecución local: no requiere GPU ni servicios en la nube, y en un MediaTek Dimensity 1200 con cuatro hilos alcanza entre 74 y 150 tokens por segundo según la cuantización. Los pesos son los originales de Hugging Face, sin reentrenamiento; solo cambia la precisión por peso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: SmolVLM2-256M-Video-Instruct) |
| Parámetros totales | 256M (según el nombre del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 16, 8, 6, 5, 4 y 3 bits por peso (formato .xrt) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | .xrt (single-file pack para el runtime XRT) |

Tamaños de archivo por cuantización:

| Archivo | Bits por peso | Tamaño |
|---|---|---|
| `SmolVLM2-256M-Video-Instruct-q16.xrt` | 16 | 515 MB |
| `SmolVLM2-256M-Video-Instruct-q8.xrt` | 8 | 261 MB |
| `SmolVLM2-256M-Video-Instruct-q6.xrt` | 6 | 240 MB |
| `SmolVLM2-256M-Video-Instruct-q5.xrt` | 5 | 219 MB |
| `SmolVLM2-256M-Video-Instruct-q4.xrt` | 4 | 199 MB |
| `SmolVLM2-256M-Video-Instruct-q3.xrt` | 3 | 186 MB |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base en la información proporcionada. El nombre indica que se trata de un modelo visión-lenguaje (VLM) de 256 millones de parámetros que procesa texto, imágenes y vídeos cortos. El paquete `.xrt` agrupa en un solo archivo el modelo de lenguaje, el codificador de imágenes y el tokenizador.

No hubo reentrenamiento: los pesos proceden directamente del checkpoint publicado por Hugging Face y solo se convirtieron al runtime XRT con distintas precisiones. Según la model card, la cuantización a 16 bits reproduce la elección de token de la librería `transformers` en 12 de 12 posiciones en tres tamaños de imagen y ofrece la misma respuesta para un vídeo de tres frames. La cuantización a 3 bits usa redondeo con calibración.

## Capacidades

- Generación de texto a partir de imágenes (descripción de fotografías).
- Procesamiento de vídeo corto mediante frames (entrada de varios frames secuenciales).
- Descripción de escenas y objetos en imágenes y vídeos.
- Inferencia on-device en CPU y GPU de móvil (MediaTek Dimensity 1200, Mali-G77).
- Ejecución mediante línea de comandos con el runtime `xrt` (modo `chat`).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de audio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Descripción de imágenes en dispositivos móviles sin conexión: el modelo puede analizar una fotografía de 512x512 píxeles en aproximadamente 1,2 segundos en CPU de móvil (2,6 s a 16 bits) y generar una descripción textual, útil para aplicaciones de accesibilidad o etiquetado automático en el dispositivo.
- Procesamiento de vídeo corto en el borde: con la cuantización de 4 bits o superior, el modelo lee cuatro frames de vídeo en unos 4,5 segundos (11 s a 16 bits) y produce una descripción, adecuado para resúmenes rápidos de clips en aplicaciones de cámara o vigilancia local.
- Asistentes de accesibilidad para personas con discapacidad visual: al ejecutarse localmente en el teléfono, el modelo puede narrar el contenido de una foto o secuencia de frames sin enviar datos a la nube, preservando la privacidad.
- Clasificación y verificación visual en campo: aplicaciones de inventario, agricultura o inspección que necesiten confirmar la presencia de objetos (por ejemplo, identificar una manzana en una superficie) en dispositivos sin conectividad.
- Prototipado de aplicaciones multimodales en móvil: desarrolladores que quieran integrar un VLM en una app Android o en un dispositivo embebido pueden usar los paquetes `.xrt` de 199-261 MB (4-8 bits) para pruebas de concepto con un consumo de almacenamiento reducido.
- Moderación de contenido visual en el dispositivo: el modelo puede generar descripciones de imágenes subidas por usuarios antes de decidir si se envían a un servidor, reduciendo el tráfico y la exposición de datos.
- Análisis de frames de cámara en tiempo casi real: con 150 tokens/s en el procesador del Dimensity 1200, el modelo puede generar descripciones continuas de secuencias de frames en aplicaciones de asistencia en directo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye mediciones de velocidad y calidad cualitativa:

| Cuantización | Velocidad (tokens/s, Dimensity 1200, 4 hilos) | Calidad en imagen y vídeo |
|---|---|---|
| 16 bits | 74 | Imagen y vídeo correctos |
| 8 bits | 150 | Imagen y vídeo correctos |
| 6 bits | 149 | Imagen correcta; vídeo correcto pero añade una hoja inexistente |
| 5 bits | 150 | Imagen y vídeo correctos |
| 4 bits | 150 | Imagen y vídeo correctos |
| 3 bits | 146 | Imagen correcta; vídeo poco fiable (respuestas inconsistentes según la formulación) |

Tiempos de lectura en el mismo dispositivo: una imagen de 512x512 tarda unos 1,2 s (2,6 s a 16 bits) y cuatro frames de vídeo unos 4,5 s (11 s a 16 bits).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 186 MB (3 bits) y 515 MB (16 bits) de pesos; el consumo total de memoria incluye además el estado de inferencia y los búferes de imagen, no cuantificados en la información disponible.
- GPU recomendadas: no se especifican GPU de escritorio; el runtime está orientado a dispositivos móviles.
- Cabe en GPU de consumo: sí, por tamaño (199-261 MB en 4-8 bits), aunque no se documenta soporte para GPUs de escritorio en la información proporcionada.
- Dispositivos probados: MediaTek Dimensity 1200 (CPU de cuatro hilos y GPU Mali-G77), con velocidades similares en ambos.
- Opciones de despliegue: runtime `xrt` de XformAI mediante línea de comandos (`xrt <archivo>.xrt chat ...`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 74-150 tokens/s en CPU del Dimensity 1200; lectura de imagen 512x512 en ~1,2 s (8 bits) y de cuatro frames en ~4,5 s (8 bits).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SmolVLM2-256M-Video-Instruct-xrt | 256M | no disponible | .xrt (cuantizado 3-16 bits) | Apache 2.0 | Runtime on-device XRT, 186-515 MB |
| SmolVLM2-256M-Video-Instruct (original) | 256M | no disponible | safetensors (transformers) | Apache 2.0 | Modelo base sin cuantizar; requiere librería transformers |
| Otros VLM pequeños (p. ej. familia SmolVLM) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Modelo muy pequeño (256M): las descripciones son correctas en lo principal pero pueden fallar en detalles como posición de objetos o elementos inexistentes (la model card cita una hoja añadida en una respuesta de vídeo a 6 bits).
- La prueba de vídeo se realizó con una única fotografía ampliada en cuatro frames, por lo que demuestra que se leen los frames, no que se comprenda el movimiento.
- La cuantización a 3 bits es poco fiable para vídeo: se recomienda usar 4 bits o más para entradas de vídeo.
- Riesgo de alucinación inherente a modelos de este tamaño; no se documentan sesgos específicos.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingüe.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución correspondientes.
- Dependencia del runtime propietario XRT de XformAI; no se documenta interoperabilidad con otros motores de inferencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un paquete recién publicado sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/SmolVLM2-256M-Video-Instruct-xrt
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-256M-Video-Instruct
- Resultados de búsqueda web no relevantes (generadores de vídeo de terceros: funy.ai, joypix.ai); no se encontraron papers, blogs ni repositorios adicionales sobre este paquete.
