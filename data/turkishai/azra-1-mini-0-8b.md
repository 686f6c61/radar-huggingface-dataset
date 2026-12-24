# turkishai/Azra-1-Mini-0.8b

## Resumen

Azra 1-Mini 0.8b es un modelo de visión-lenguaje (VLM) de 0,8 mil millones de parámetros especializado en OCR de turco otomano, desarrollado por OttomanNLP y distribuido en un espejo comunitario por turkishai bajo licencia Apache 2.0. Resuelve un problema muy concreto: la transcripción de textos otomanos tanto en escritura nesih (impresa y caligráfica) como en rika/riqa (manuscrita), un dominio con muy pocos recursos y en el que los modelos propietarios generalistas fallan con frecuencia.

Su relevancia radica en la relación entre tamaño y rendimiento: con menos de mil millones de parámetros logra resultados competitivos frente a modelos propietarios de gran escala. En el conjunto de prueba de rika manuscrita alcanza un 67,08 % de precisión por caracteres (100 % − CER), frente al 58,46 % de Gemini 3.1 Pro y el 54,99 % de Qwen 3.8 Max; en nesih obtiene un 80,23 %, solo por detrás de Gemini 3.1 Pro (82,82 %).

Está pensado para ejecutarse en hardware modesto mediante transformers, vLLM o cuantización en GGUF, lo que facilita la digitalización de archivos históricos en entornos con presupuesto limitado. Un caveat importante del autor: el modelo está ajustado para imágenes de una sola línea de texto y requiere segmentación previa si se aplica sobre páginas completas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en Qwen3.5 (`Qwen3_5ForConditionalGeneration`), transformer con codificador de visión |
| Parametros totales | 852.985.920 (~0,85 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo de 1,7 GB sugiere fp16/bf16) |
| Idiomas soportados | otomano (`ott`), turco (`tr`), arabe (`ar`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un modelo de visión-lenguaje de tipo transformer construido sobre la familia Qwen3.5, con un codificador visual acoplado a un decodificador de lenguaje de 0,8 mil millones de parámetros; en `transformers` se carga mediante `Qwen3_5ForConditionalGeneration` y `AutoProcessor`, procesando las imágenes con `qwen_vl_utils`. La salida es texto plano (transcripción), no texto en formato estructurado ni bounding boxes, ya que la tarea está orientada a OCR línea a línea.

El autor no publica el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO. Sí indica que el modelo fue ajustado (fine-tuned) específicamente para imágenes de una línea de texto (`satır bazlı görüntüler`) y optimizado para dos escrituras: nesih (impresa/caligráfica) y rika/riqa (manuscrita). La evaluación se realizó con métrica de precisión por caracteres (100 % − CER, tasa de error de caracteres), con ejemplos cualitativos que muestran CER entre 0,00 % y 9,44 % por línea en ambos conjuntos.

## Capacidades

- Transcripción de texto otomano en escritura nesih (impresa y caligráfica) a partir de imágenes.
- Transcripción de texto otomano en escritura rika/riqa manuscrita, donde el modelo lidera los benchmarks publicados.
- Procesamiento de imagen a texto como tarea de pipeline principal (`image-to-text`).
- Soporte multilingüe para otomano (`ott`), turco (`tr`) y árabe (`ar`), coherente con el alfabeto otomano de base árabe.
- Salida en texto plano con signos de puntuación y, en algunos casos, signos diacríticos árabes reproducidos fielmente.
- Compatibilidad con vLLM y `transformers` con `qwen_vl_utils`.
- No se documentan tool calling, function calling, modo agente ni razonamiento multi-paso en la información disponible.
- No se documenta modo «thinking» ni etiquetas think.

## Casos de uso

- Digitalización de colecciones archivísticas: el modelo convierte imágenes de líneas de manuscritos otomanos en texto Unicode editable, lo que permite indexar catálogos históricos y hacer búsqueda sobre corpus no transcritos.
- Investigación filológica e histórica: investigadores que trabajan con textos en rika pueden obtener una primera transcripción automática con CER aproximado por debajo del 10 %, reduciendo el esfuerzo manual de revisión cuando el modelo acierta en la mayoría de caracteres por línea.
- Procesos OCR por lotes en entornos con presupuesto limitado: con 0,8 B de parámetros puede ejecutarse en GPU de consumidor o incluso CPU con cuantización, adecuado para archivos que no pueden enviar imágenes a servicios propietarios en la nube por confidencialidad.
- Pipelines de segmentación + OCR: integrado tras un segmentador de líneas (por ejemplo, modelos de detección de layout o herramientas de visión), el modelo funciona como motor de reconocimiento por línea dentro de un flujo OCR completo sobre páginas de libros o documentos.
- Preservación de patrimonio cultural: proyectos de bibliotecas y hemerotecas pueden transcribir grandes volúmenes de periódicos y libros otomanos a gran escala con hardware modesto.
- Integración en aplicaciones vLLM: al estar soportado por vLLM, se puede servir como endpoint HTTP de OCR para aplicaciones de consulta documental, permitiendo fragmentar el texto reconocido y almacenarlo en bases vectoriales.
- Evaluación y etiquetado de datasets OCR: sirve como modelo de referencia rápido para pre-etiquetar líneas de texto en la construcción de datasets de entrenamiento en turco otomano.
- Sistemas de ayuda a la lectura de documentos antiguos en tiempo casi real: dada una imagen de línea, devuelve la transcripción en menos de un segundo en GPU moderna, útil para interfaces de consulta de archivos digitalizados.

## Benchmarks y rendimiento

El autor publica resultados de precisión por caracteres (`100 % − CER`) frente a modelos propietarios en dos conjuntos de prueba otomanos.

Conjunto de prueba de nesih (impreso/caligráfico):

| Modelo | Precisión (%) | Puesto |
|---|---|---|
| Gemini 3.1 Pro | 82,82 % | 1.º |
| Azra 1-Mini 0.8b | 80,23 % | 2.º |
| Qwen 3.8 Max | 74,26 % | 3.º |

Conjunto de prueba de rika (manuscrito):

| Modelo | Precisión (%) | Puesto |
|---|---|---|
| Azra 1-Mini 0.8b | 67,08 % | 1.º |
| Gemini 3.1 Pro | 58,46 % | 2.º |
| Qwen 3.8 Max | 54,99 % | 3.º |

Los ejemplos cualitativos del autor muestran CER por línea de 0,00 % (varias líneas nesih), 2,08 %, 2,17 % en nesih, y CER de 4,62 %, 5,38 %, 8,54 %, 8,79 % y 9,41 % en rika. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,7 GB en fp16 para los pesos (tamaño del repo 1,7 GB), más la memoria intermedia de imágenes y el residual de activaciones; se estima capacidad práctica en 4 GB o más de VRAM en fp16 con un proceso de inferencia normal.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM funciona; en entornos de servidor A100, H100 o L40S permiten gran paralelismo por instancia.
- GPU de consumidor: cabe holgadamente en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y GPUs integradas con 8 GB o más; con cuantización GGUF (p. ej. Q4) el peso se reduce a ~0,5 GB y puede ejecutarse en CPU.
- Opciones de despliegue: `transformers` con `AutoProcessor`, `Qwen3_5ForConditionalGeneration` y `qwen_vl_utils`; vLLM (etiqueta `vllm` en el repo); llama.cpp/GGUF si se obtiene una cuantización compatible, aunque el repo solo publica safetensors.
- Latencia y throughput estimados: no disponibles; con 0,8 B parámetros se espera una inferencia por línea en el orden de décimas de segundo en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión nesih | Precisión rika | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Azra 1-Mini 0.8b | 0,85 B | no disponible | 80,23 % | 67,08 % | Apache 2.0 | Hugging Face (espejo turkishai; original OttomanNLP) |
| Gemini 3.1 Pro | no disponible (propietario) | no disponible | 82,82 % | 58,46 % | propietaria | API de pago |
| Qwen 3.8 Max | no disponible (propietario) | no disponible | 74,26 % | 54,99 % | propietaria | API de pago |

No se han publicado en la información disponible comparativas con modelos OCR abiertos de la misma categoría (p. ej. Tesseract otomano o VLMs generalistas abiertos como Qwen2-VL/Qwen2.5-VL) sobre estos conjuntos.

## Limitaciones y advertencias

- Sesgos y dominio limitado: entrenado solo para turco otomano en escrituras nesih y rika; su rendimiento en otros idiomas, alfabetos o estilos caligráficos no se ha evaluado y probablemente sea muy inferior.
- Entrada a nivel de línea: el autor advierte explícitamente de que el modelo está ajustado para imágenes de una sola línea y puede no alcanzar precisión óptima sobre páginas completas sin recorte o segmentación previa.
- Alucinación plausible: en OCR, los errores suelen ser sustituciones y omisiones de caracteres que permanecen legibles; no hay garantía de detección de errores y requiere revisión humana en trabajos filológicos o de archivo.
- Signos diacríticos y puntuación: los ejemplos muestran inconsistencias puntuales, como comillas tipográficas, «y» sin punto o «ک» frente a «ك», lo que puede impactar búsquedas posteriores.
- Tasa de error no trivial: la precisión de 67,08 % en rika implica un CER medio de en torno a un 33 % por conjunto, por lo que el texto generado no debe considerarse transcripción definitiva en manuscritos.
- Sin datos de contexto, entrenamiento ni cuantizaciones oficiales: no se puede estimar el coste de entrenamiento, el número de tokens vistos ni el rendimiento en ventanas largas.
- Repo espejo: el repositorio `turkishai/Azra-1-Mini-0.8b` es una copia comunitaria de `OttomanNLP/Azra-1-Mini-0.8b` con 0 descargas y 0 likes; los enlaces de código de la model card apuntan al repo original, que es donde deben contrastarse pesos, commits y documentación.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero no hay declaración explícita sobre datos de entrenamiento; conviene revisar la model card original para restricciones de terceros.
- No documenta tool calling, agentes ni razonamiento: no es un modelo para tareas de razonamiento, código o matemáticas; su uso debe restringirse a OCR/transcripción.

## Enlaces

- Espejo en Hugging Face: https://huggingface.co/turkishai/Azra-1-Mini-0.8b
- Modelo original: https://huggingface.co/OttomanNLP/Azra-1-Mini-0.8b
- Árbol de ficheros del commit original: https://huggingface.co/OttomanNLP/Azra-1-Mini-0.8b/tree/7c1c429e9f3d3bad1d59b6ef802264f694b171be
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
