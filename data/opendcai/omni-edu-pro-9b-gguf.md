# OpenDCAI/Omni-Edu-Pro-9B-GGUF

## Resumen

Omni-Edu-Pro-9B es un modelo multimodal de tipo image-text-to-text orientado al ámbito educativo, desarrollado por OpenDCAI. Esta ficha concreta corresponde a la versión GGUF del modelo base `OpenDCAI/Omni-Edu-Pro-9B`, convertida y cuantizada con llama.cpp para su ejecución local en CPU y GPU de consumo. Con 8.953.803.264 parámetros totales (aproximadamente 9B), el modelo acepta entradas de imagen y texto y genera respuestas conversacionales, lo que lo sitúa en la categoría de modelos de visión-lenguaje (VLM) de tamaño medio.

La relevancia de esta versión radica en su empaquetado: al distribuirse en formato GGUF con cuantizaciones desde BF16 hasta Q4_K_M, permite desplegar un modelo multimodal de 9B en hardware modesto, incluyendo un fichero mmproj separado para el codificador visual. El modelo se publica bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en herramientas como llama-server, Ollama o Cherry Studio.

La información pública disponible sobre esta versión es limitada: la model card se centra en instrucciones de descarga y ejecución, sin detallar arquitectura interna, composición del dataset de entrenamiento ni resultados de benchmarks. Los datos de arquitectura, contexto e idiomas no están especificados por el autor en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; detalles internos no especificados) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantizacion | BF16 (16.69 GiB), Q8_0 (8.87 GiB), Q6_K (6.85 GiB), Q4_K_M (5.24 GiB); mmproj en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. Por la etiqueta de pipeline (`image-text-to-text`) y la presencia de un fichero `mmproj` separado, se trata de un modelo multimodal compuesto por un codificador visual y un modelo de lenguaje, empaquetados de forma que llama.cpp pueda procesar imágenes junto a texto. El fichero mmproj en F16 es compartido por las cuatro cuantizaciones del modelo principal.

Tampoco se especifican los datos de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card únicamente documenta el proceso de conversión y cuantización con llama.cpp a partir del modelo base `OpenDCAI/Omni-Edu-Pro-9B`. El ejemplo de ejecución incluye el flag `--reasoning off`, lo que sugiere que el modelo base incorpora algún modo de razonamiento configurable, pero no se detalla su funcionamiento.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes combinadas con texto (image-text-to-text), útil para tareas como interpretación de diagramas, gráficos o material educativo visual.
- Modo de razonamiento configurable (el ejemplo de ejecución permite desactivarlo con `--reasoning off`); no se detallan sus características.
- Ejecución local mediante llama.cpp, con servidor compatible con la API de OpenAI (`/v1`).
- Integración con clientes de escritorio como Cherry Studio.
- Capacidades de tool calling, agentes o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Tutoría educativa con material visual: el modelo puede recibir una imagen de un ejercicio, diagrama o gráfico y generar explicaciones en texto, aprovechando su naturaleza image-text-to-text para asistir a estudiantes en la interpretación de contenidos.
- Despliegue local en aulas o entornos sin conexión: gracias a las cuantizaciones Q4_K_M (5.24 GiB) y Q6_K (6.85 GiB), puede ejecutarse en equipos con GPU de consumo, lo que permite ofrecer asistencia educativa sin depender de servicios en la nube.
- Asistente conversacional integrado en aplicaciones de escritorio: mediante llama-server y la API compatible con OpenAI en `http://127.0.0.1:8080/v1`, se puede conectar a clientes como Cherry Studio para construir un asistente de estudio personal.
- Análisis de apuntes y material escaneado: al aceptar entradas de imagen, puede procesar fotografías de páginas de libros o pizarras y generar resúmenes o respuestas sobre su contenido.
- Prototipado de pipelines multimodales: el formato GGUF y la separación del mmproj facilitan experimentar con visión-lenguaje en entornos de investigación con recursos limitados.
- Generación de material didáctico: el modelo puede redactar preguntas, explicaciones o ejercicios a partir de contexto textual o visual, útil para docentes que preparan contenido.
- Evaluación de modelos educativos en local: al ser Apache 2.0 y ejecutable con llama.cpp, sirve como base para comparativas y pruebas de calidad en tareas pedagógicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo principal): ~16.7 GiB en BF16, ~8.9 GiB en Q8_0, ~6.9 GiB en Q6_K y ~5.2 GiB en Q4_K_M. Hay que sumar la memoria del fichero mmproj en F16 para el procesado de imágenes.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una GPU de 24 GB (RTX 3090/4090, A10G) permite ejecutar Q8_0 o Q6_K con margen; una GPU de 16 GB puede alojar Q4_K_M y parte del contexto.
- GPU de consumo: sí, cabe en tarjetas de 8-12 GB con Q4_K_M, aunque con contexto reducido; el ejemplo de la model card usa `-c 8192`.
- Opciones de despliegue: llama.cpp (`llama-server`), cliente compatible con la API de OpenAI en `/v1`, Cherry Studio como interfaz; Ollama y vLLM no se mencionan explícitamente en la documentación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Omni-Edu-Pro-9B (esta ficha) | ~9B | no disponible | Sí (image-text-to-text) | Apache 2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente sobre modelos comparables de la misma categoría (VLM de ~9B orientados a educación) en la documentación proporcionada para establecer una comparativa fiable.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, datos de entrenamiento ni procesos de alineación, por lo que no es posible evaluar riesgos de sesgo con la información disponible.
- Riesgo de alucinación inherente a los modelos generativos; en contextos educativos conviene verificar las respuestas, especialmente en matemáticas, ciencias y datos factuales.
- No se especifican los idiomas soportados; el rendimiento fuera del inglés o del castellano es desconocido.
- La longitud de contexto no está documentada; el valor de 8192 del ejemplo es solo una configuración de ejecución, no una especificación del modelo.
- Aunque la licencia es Apache 2.0, deben revisarse los ficheros LICENSE y NOTICE del repositorio para confirmar obligaciones de atribución.
- El modo de razonamiento está desactivado en el ejemplo de ejecución; su comportamiento y calidad no están documentados.
- Al ser una cuantización GGUF, puede haber una ligera pérdida de calidad respecto al modelo base en BF16, especialmente en Q4_K_M.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/OpenDCAI/Omni-Edu-Pro-9B-GGUF
- Modelo base: https://huggingface.co/OpenDCAI/Omni-Edu-Pro-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
