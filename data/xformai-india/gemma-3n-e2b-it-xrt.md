# XformAI-india/gemma-3n-E2B-it-xrt

## Resumen

Gemma 3n E2B IT xrt es un empaquetado del modelo google/gemma-3n-E2B-it de Google, redistribuido por XformAI-india en el formato propietario `.xrt` para su runtime XformAI. El modelo base es un modelo multimodal de Google que acepta texto, imágenes y audio como entrada y produce texto como salida, con 2.000 millones de parámetros efectivos (E2B) y una ventana de contexto amplia. Esta variante concreta no modifica los pesos: el autor indica explícitamente que "the weights are the base model's, under the Gemma terms of use", y que los encoders de imagen y audio se almacenan como bytes dentro del paquete.

La relevancia de este paquete es práctica: ofrece una cuantización de 4 bits (3.794 MB) optimizada para ejecutarse en dispositivos de borde, incluyendo un teléfono MediaTek Dimensity 1200 con 4 hilos, donde reporta 13,3 tokens por segundo, codificación de una imagen de 512 x 512 en 4,7 segundos y transcripción de un audio de 11 segundos en 1,9 segundos. Sin embargo, el repositorio tiene 0 descargas y 0 likes, no incluye comparación de puntuaciones frente a la implementación de referencia y no documenta idiomas soportados ni resultados de benchmarks.

El modelo resuelve el caso de uso de inferencia multimodal local en hardware modesto (portátil o móvil), pero con severas limitaciones de ecosistema: el formato `.xrt` es propietario de XformAI, por lo que no es directamente utilizable con vLLM, llama.cpp, Ollama o TGI sin herramientas de conversión específicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Gemma 3n E2B; arquitectura multimodal texto-imagen-audio a texto) |
| Parametros totales | No disponible (el modelo base se denomina E2B, 2.000 millones de parametros efectivos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (archivo `gemma-3n-e2b-it-q4.xrt`, 3.794 MB) |
| Idiomas soportados | No disponible |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | `.xrt` (runtime propietario XformAI); el modelo base en Hugging Face usa safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor del paquete indica únicamente que se trata de un empaquetado del checkpoint original `google/gemma-3n-E2B-it`, generado el 25 de diciembre de 2026, donde los encoders de imagen y sonido se almacenan como bytes dentro del archivo `.xrt`. La model card menciona que el modelo acepta texto, imágenes y grabaciones de audio y produce texto, lo que confirma una arquitectura multimodal de entrada y salida textual.

La innovación técnica destacable de este paquete no está en el modelo sino en el formato de despliegue: una cuantización de 4 bits empaquetada para el runtime XformAI, con ejecución verificada en un MediaTek Dimensity 1200 usando 4 hilos de CPU. El autor señala que solicitar la GPU del teléfono produce las mismas respuestas "and no faster", lo que sugiere que el cuello de botella está en el runtime o en la memoria, no en el cómputo. No se publican detalles sobre decodificación especulativa, atención lineal u otras optimizaciones.

## Capacidades

- Generación de texto en inglés: la model card muestra la respuesta a "What is the capital of France?" como "The capital of France is **Paris**."
- Descripción de imágenes: ante una fotografía de una manzana, el modelo produce "A bright red apple sits on a rustic wooden surface, ...".
- Transcripción de audio: ante una grabación de un discurso, el modelo "writes it down word for word" según el autor.
- Entrada multimodal combinada: texto, imágenes y audio como entrada, con salida exclusivamente textual.
- Capacidades de razonamiento, código, matemáticas, tool calling, function calling y agentes multi-paso: no documentadas en la información disponible.
- Capacidades multilingües: no disponibles; la model card no lista idiomas y todos los ejemplos están en inglés.
- Modo de razonamiento extendido (thinking): no documentado.

## Casos de uso

- Descripción de imágenes en dispositivos móviles: el modelo codifica una imagen de 512 x 512 en 4,7 segundos en un Dimensity 1200, lo que permite aplicaciones de accesibilidad (lectura de escenas para personas con discapacidad visual) ejecutándose íntegramente en el teléfono sin enviar datos a la nube.
- Transcripción de audio local: con 1,9 segundos para procesar una grabación de 11 segundos, es viable la transcripción de notas de voz o reuniones cortas en el propio dispositivo, manteniendo la privacidad del contenido.
- Asistente de texto sin conexión en portátil: el paquete de 3.794 MB cabe en memoria de un portátil convencional y responde preguntas factuales simples, adecuado para aplicaciones de consulta offline.
- Prototipado de pipelines multimodales en borde: desarrolladores que necesiten validar flujos de imagen-a-texto o audio-a-texto en hardware restringido pueden usar este paquete como referencia de rendimiento en el runtime XformAI.
- Clasificación y etiquetado de contenido visual en campo: en escenarios sin conectividad (inspección agrícola, inventario en almacén), el modelo puede generar descripciones textuales de fotografías capturadas por el dispositivo.
- Evaluación comparativa de runtimes: dado que el autor reporta que la GPU del teléfono no acelera la inferencia, este paquete sirve como caso de estudio para medir la eficiencia de distintos backends de ejecución en el mismo hardware.
- Integración en aplicaciones Android con MediaTek: el rendimiento medido en Dimensity 1200 con 4 hilos proporciona una referencia concreta para dimensionar expectativas de latencia en apps que usen el runtime XformAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se realizó "a comparison of scores with the reference implementation on these weights" porque el checkpoint es mayor que la memoria de la máquina de pruebas.

Los únicos datos de rendimiento publicados son de inferencia en el Dimensity 1200 con 4 hilos:

| Metrica | Valor |
|---|---|
| Velocidad de generacion | 13,3 tokens por segundo |
| Codificacion de imagen 512 x 512 | 4,7 segundos |
| Procesamiento de audio de 11 segundos | 1,9 segundos |
| Aceleracion con GPU del telefono | Ninguna (mismas respuestas, sin mejora de velocidad) |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo cuantizado a 4 bits ocupa 3.794 MB, por lo que se necesita al menos ~4 GB de memoria disponible para cargar los pesos, más el espacio de trabajo para el contexto y los encoders.
- GPU recomendadas: no disponibles; el autor solo documenta ejecución en CPU (4 hilos de un Dimensity 1200) y en un portátil sin especificar modelo.
- Cabe en GPU de consumo: no confirmado. El tamaño de 3.794 MB es compatible con GPUs de 8 GB o más, pero no hay datos de ejecución en RTX 4090, RTX 3060 u otras.
- Opciones de despliegue: exclusivamente el runtime XformAI (formato `.xrt`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 13,3 tokens/s en Dimensity 1200 con 4 hilos; latencia de codificación de imagen de 4,7 s para 512 x 512; 1,9 s para 11 s de audio.
- Limitación de pruebas: el autor no pudo comparar contra la implementación de referencia porque el checkpoint original excede la memoria de la máquina de pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma 3n E2B IT xrt (este) | E2B (2.000 M efectivos) | No disponible | Texto, imagen, audio | Gemma | `.xrt` | Hugging Face, 0 descargas |
| google/gemma-3n-E2B-it | E2B (2.000 M efectivos) | No disponible en esta ficha | Texto, imagen, audio | Gemma | safetensors | Hugging Face (modelo base oficial) |
| Gemma 3n E4B IT | E4B (4.000 M efectivos) | No disponible en esta ficha | Texto, imagen, audio | Gemma | safetensors | Hugging Face (variante mayor de la misma familia) |

La comparación relevante es contra el modelo base oficial: este paquete no aporta mejoras de calidad, solo un formato de despliegue cuantizado a 4 bits para el runtime XformAI. Frente al checkpoint original en safetensors, la ventaja es el tamaño reducido y la ejecución verificada en móvil; la desventaja es la dependencia de un runtime propietario y la ausencia de benchmarks comparativos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un empaquetado del modelo base, hereda los sesgos de Gemma 3n, que no se detallan aquí.
- Riesgo de alucinación: no evaluado; el autor no publica comparación de puntuaciones con la implementación de referencia.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada y los idiomas soportados no se listan; todos los ejemplos de la model card están en inglés.
- Restricciones de licencia: los pesos están bajo Gemma Terms of Use, lo que impone obligaciones específicas de uso (incluida la política de uso prohibido de Google) que deben revisarse antes de cualquier despliegue comercial.
- Formato propietario: el archivo `.xrt` solo es utilizable con el runtime XformAI; no hay herramientas de conversión documentadas a GGUF, safetensors ni otros formatos estándar.
- Falta de validación: el autor no pudo comparar contra la implementación de referencia por falta de memoria en la máquina de pruebas, y no se han publicado resultados de benchmarks.
- Funcionalidades no implementadas: la model card indica explícitamente que no se ha trabajado el vídeo ni "the other widths" (otras cuantizaciones).
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta, sin comunidad ni soporte documentado.
- Rendimiento en GPU: el autor reporta que solicitar la GPU del teléfono no mejora la velocidad, lo que sugiere que el runtime puede no estar optimizado para aceleración por hardware.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/XformAI-india/gemma-3n-E2B-it-xrt
- Modelo base: https://huggingface.co/google/gemma-3n-E2B-it
- Términos de uso de Gemma: no disponible en la información proporcionada
- Documentación del runtime XformAI: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
