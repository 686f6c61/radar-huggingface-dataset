# strangelab/manga-ocr-base-fp16-safetensors

## Resumen

manga-ocr-base-fp16-safetensors es una conversión a media precisión (FP16) del modelo kha-white/manga-ocr-base, un sistema de reconocimiento óptico de caracteres (OCR) especializado en texto japonés presente en viñetas y bocadillos de manga. Lo publica el usuario strangelab (Strange Lab), que no entrena un modelo nuevo sino que reempaqueta los pesos originales en formato safetensors con almacenamiento de 16 bits, reduciendo el tamaño de descarga de 444,14 MB a 222,04 MB.

El modelo resuelve un problema muy concreto: extraer transcripciones de texto japonés a partir de recortes de imagen de páginas de manga, una tarea con tipografías verticales, furigana, caracteres manuscritos estilizados y ruido de tramado que los OCR genéricos manejan mal. Se integra directamente con las herramientas Manga OCR (librería Python) y Mokuro (visor de manga que detecta y lee páginas completas).

Con 111 millones de parámetros y una arquitectura vision-encoder-decoder, es un modelo ligero pensado para ejecutarse en CPU, incluso en Apple Silicon, sin necesidad de GPU. Su relevancia actual radica en que permite pipelines de digitalización y traducción de manga con un consumo de memoria y disco notablemente menor que el checkpoint original, manteniendo una calidad de transcripción prácticamente idéntica según los benchmarks aportados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (transformer) |
| Parametros totales | 111.005.952 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (almacenamiento); permite computo FP32 reconfigurando `dtype` en config.json |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint original kha-white/manga-ocr-base: un encoder visual que procesa el recorte de imagen y un decoder de texto autorregresivo que genera la transcripción en japonés. Esta estructura vision-encoder-decoder es la habitual en tareas de image-to-text y permite alimentar directamente imágenes de bocadillos o paneles sin un pipeline OCR clásico de detección de líneas y reconocimiento por separado.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si hubo etapas de RLHF o ajuste supervisado, más allá de lo que documente la model card del modelo base original. La contribución de Strange Lab se limita a la conversión de los pesos existentes a almacenamiento de media precisión y a su publicación en safetensors; no se ha realizado un reentrenamiento. El autor reporta que los pesos compactos mantienen la transcripción del modelo original en 112 de 112 recortes de un título y en 79 de 80 recortes de artistas distintos, con una reducción de un carácter de edición de referencia en el conjunto de prueba.

## Capacidades

- Reconocimiento de texto japonés en recortes de imagen de manga (bocadillos, cartelas, onomatopeyas).
- Transcripción de texto vertical y horizontal presente en páginas de cómic japonés.
- Integración con Manga OCR para OCR de recortes individuales.
- Integración con Mokuro para detección y lectura de páginas completas.
- Ejecución en CPU con memoria moderada (aproximadamente 1,89 GiB en FP16 y 2,13 GiB en FP32 según el benchmark del autor).
- Conversión a cómputo FP32 sobre los mismos pesos compactos para mejorar velocidad en CPU de Apple Silicon.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo puramente image-to-text.
- No dispone de capacidades de visión general más allá del OCR de texto japonés.

## Casos de uso

- Digitalización de mangas para archivo: procesar tomos completos con Mokuro para generar registros de página con las líneas reconocidas, usando los pesos compactos para reducir el espacio en disco del pipeline.
- Traducción asistida de manga: extraer el texto japonés de cada bocadillo con Manga OCR y pasarlo a un traductor posterior, manteniendo el orden de lectura original.
- Lectura de manga en dispositivos con recursos limitados: al ejecutarse en CPU con menos de 2 GiB de memoria pico, es adecuado para portátiles, mini-PC o entornos sin GPU.
- Investigación en OCR de japonés: servir como línea base ligera para comparar técnicas de detección y reconocimiento sobre corpus de manga etiquetados.
- Creación de visores o lectores interactivos: integrar la transcripción en aplicaciones que superpongan texto seleccionable o traducciones sobre las viñetas.
- Automatización de bibliotecas personales: ejecutar lotes de volúmenes con `--no_cache` para regenerar reconocimientos cuando se actualice el modelo o el detector.
- Pruebas de regresión de calidad OCR: usar el conjunto de benchmark del autor (recortes de varios artistas) para validar que cambios de infraestructura no degradan la transcripción.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Recortes de un mismo título (112 recortes) | 112 de 112 coincidencias con el modelo original |
| Recortes de 80 artistas distintos (JMangaBench Read) | 79 de 80 coincidencias; una edición de referencia menos |
| Referencias completas tras normalización | 50 coincidencias en ambos modelos |
| Tiempo en CPU Apple M4, capítulo de 56 páginas (FP16) | 227,0 s |
| Tiempo en CPU Apple M4, capítulo de 56 páginas (FP32) | 81,2 s |
| Memoria pico en FP16 | 1,89 GiB |
| Memoria pico en FP32 | 2,13 GiB |
| Líneas reconocidas en el capítulo de prueba | 677 (idénticas en FP16 y FP32) |

Los datos provienen del benchmark publicado por el autor en el repositorio del modelo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo de OCR.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para CPU. En FP16 el pico de memoria residente medido es de 1,89 GiB y en FP32 de 2,13 GiB.
- GPU recomendadas: no disponibles; cualquier GPU con al menos 2-3 GB de memoria podría ejecutarlo, pero el caso de uso documentado es CPU.
- Cabe en cualquier GPU de consumo e incluso en sistemas sin GPU dedicada.
- Opciones de despliegue: Manga OCR (librería Python), Mokuro (CLI), y transformers con pipeline image-to-text. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en un Apple M4, un capítulo de 56 páginas tarda 227,0 s en FP16 y 81,2 s en FP32, con los mismos resultados. El autor recomienda FP32 en CPU de Apple Silicon por ser más rápido con estos pesos compactos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| strangelab/manga-ocr-base-fp16-safetensors | 111 M | no disponible | ja | Apache 2.0 | safetensors (FP16) | Conversion compacta del original; 222,04 MB |
| kha-white/manga-ocr-base | 111 M | no disponible | ja | Apache 2.0 | PyTorch (FP32) | Modelo original; 444,14 MB |
| OCR genericos multilingues (p. ej. Tesseract, PaddleOCR) | variable | no aplica | multi | variable | variable | No especializados en tipografia de manga; rendimiento inferior en texto vertical y estilizado |

La comparación directa más relevante es con el checkpoint original de kha-white, del que este modelo es una conversión. Frente a OCR genéricos, la ventaja es la especialización en manga japonés; la desventaja es que no cubre otros idiomas ni tipos de documento.

## Limitaciones y advertencias

- Solo reconoce japonés; no soporta otros idiomas ni texto latino de forma fiable.
- Es un modelo de OCR, no un modelo conversacional: no razona, no sigue instrucciones complejas ni soporta tool calling.
- El comportamiento del modelo original ante recortes vacíos o sin texto se mantiene; puede producir salidas espurias en imágenes sin caracteres.
- La calidad depende de que el detector previo (Mokuro) haya recortado correctamente los bocadillos; en recortes individuales hay que proporcionar el texto ya aislado.
- Riesgo de errores en tipografías muy estilizadas, furigana pequeño, texto manuscrito o imágenes de baja resolución; el benchmark del autor muestra un caso de discrepancia en 80 recortes de artistas distintos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base original y de los datos de entrenamiento subyacentes.
- El modelo se publicó con fechas de creación y actualización de finales de 2026 según los metadatos; verificar la vigencia y el mantenimiento del repositorio antes de usarlo en producción.
- No se documentan sesgos específicos más allá de los inherentes al corpus de entrenamiento original, sobre el que no hay información detallada en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/manga-ocr-base-fp16-safetensors
- Modelo base original: https://huggingface.co/kha-white/manga-ocr-base
- Checkpoint upstream referenciado: https://huggingface.co/kha-white/manga-ocr-base/tree/aa6573bd10b0d446cbf622e29c3e084914df9741
- Benchmark del autor: benchmark.json (en el repositorio del modelo)
- JMangaBench Read: https://github.com/muscgab/JMangaBench_Read/tree/2b9162cf7ce398b829da0306b8c6d252d23f8061
- Fuente del benchmark de páginas: https://www.densho810.com/free/
- Librería Manga OCR: https://pypi.org/project/manga-ocr/
- Mokuro: https://pypi.org/project/mokuro/
