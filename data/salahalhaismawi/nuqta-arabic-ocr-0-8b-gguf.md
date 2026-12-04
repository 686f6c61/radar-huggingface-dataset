# SalahALHaismawi/Nuqta-Arabic-OCR-0.8B-GGUF

## Resumen

Nuqta-Arabic-OCR-0.8B es un modelo de visión-lenguaje especializado en reconocimiento óptico de caracteres (OCR) para árabe impreso, desarrollado por SalahALHaismawi. Resuelve un problema concreto y poco cubierto por los modelos generalistas: la transcripción fiel de texto árabe con sus signos diacríticos (tashkeel) tal como aparecen impresos en la página, sin añadirlos ni eliminarlos. Con 809 millones de parámetros, está diseñado para ejecutarse íntegramente en local, incluso en teléfonos móviles, sin conexión a red.

Esta ficha documenta la versión GGUF del modelo, publicada para su uso con llama.cpp. El repositorio incluye dos cuantizaciones del modelo de lenguaje (Q4_K_M de 560 MB y Q8_0 de 873 MB) y un codificador visual en precisión f16 (205 MB) que siempre debe acompañar al modelo. La arquitectura multimodal sigue el esquema Qwen3.5 con soporte mtmd de llama.cpp, lo que permite cargarlo en cualquier aplicación construida sobre una versión reciente de esa librería.

El modelo es relevante por su tamaño reducido (unos 1,6 GB de RAM en funcionamiento con contexto de 8192 tokens), su licencia Apache 2.0 y su enfoque en un nicho mal atendido: el OCR árabe con diacríticos fieles. Incluye ajustes preconfigurados en los propios ficheros GGUF (decodificación greedy, temperatura 0, talla mínima de imagen) para que las aplicaciones basadas en llama.cpp funcionen sin configuración manual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje multimodal, esquema Qwen3.5 con soporte mtmd de llama.cpp |
| Parametros totales | 809.551.168 (0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (recomendado; el valor por defecto reserva unos 5,5 GB de RAM) |
| Tipos de cuantizacion | Q4_K_M (560 MB), Q8_0 (873 MB); codificador visual en f16 (205 MB) |
| Idiomas soportados | Árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors con 809.551.168 parametros |

## Arquitectura y entrenamiento

El modelo es un vision-lenguaje de 0,8B parámetros que combina un codificador visual con un modelo de lenguaje de arquitectura tipo Qwen3.5, integrado mediante el soporte multimodal mtmd de llama.cpp. El repositorio GGUF separa explícitamente el codificador visual (`nuqta-ocr-0.8b-mmproj-f16.gguf`, 205 MB), que debe cargarse siempre junto al modelo de lenguaje. El modelo fue entrenado con imágenes de página a una resolución recomendada de aproximadamente 2,4 megapíxeles; la model card señala que entrenar y servir a esa resolución es determinante para la precisión, y que una imagen de página pequeña degrada notablemente la lectura.

Los detalles de composición del dataset de entrenamiento, número de tokens y si hubo etapas de RLHF o DPO no están disponibles en la información proporcionada. La model card menciona evaluación sobre conjuntos de KITAB-Bench (Hindawi, PATS-OCR, SynthesizeAR, Adab) y Misraj-DocOCR, y remite a un artículo académico (arXiv:2612.03484) para los detalles completos. Una innovación destacable es la inclusión de ajustes de inferencia embebidos en los ficheros GGUF: decodificación greedy (temperatura 0, top-K 1, sin penalizaciones de repetición), razonamiento desactivado en la plantilla de chat y talla mínima de imagen de aproximadamente 1 megapíxel, de modo que las aplicaciones compatibles los aplican sin configuración. Según la model card, esto elevó la tasa de caracteres correctos de una página pequeña del 92,9 % al 98,4 % en su prueba.

## Capacidades

- Reconocimiento de texto árabe impreso con transcripción fiel de los diacríticos (tashkeel) visibles, sin añadir ni eliminar signos.
- Modo de transcripción sin diacríticos, útil cuando se busca texto limpio para búsqueda o indexación.
- Conversión de documentos a Markdown, preservando encabezados, párrafos, listas y tablas en orden de lectura.
- Procesamiento de páginas completas, líneas de texto y recortes de palabras (evaluado en conjuntos de poesía y líneas sintéticas).
- Ejecución completamente offline en Android, iOS, Mac, Windows y Linux, sobre CPU o GPU.
- Integración con API compatible con OpenAI mediante `llama-server` (una imagen más el prompt por petición).
- No dispone de tool calling ni de razonamiento multi-paso como capacidades destacadas; el modo de razonamiento está desactivado por defecto y la model card recomienda descartar el bloque think vacío que puede aparecer al inicio de la respuesta.
- Capacidad multilingüe limitada al árabe.

## Casos de uso

- Digitalización de libros árabes con diacríticos: el modelo transcribe páginas completas conservando el tashkeel impreso, lo que permite generar ediciones digitales fieles de obras clásicas o religiosas sin revisión manual exhaustiva de los signos vocálicos.
- Aplicaciones móviles de lectura asistida: con Q4_K_M (560 MB) y unos 1,6 GB de RAM totales, cabe en teléfonos Android e iOS; los autores publican apps listas que descargan los ficheros una vez y leen páginas sin conexión, con primeras palabras en unos 2 segundos.
- Indexación y búsqueda de documentos escaneados: la modalidad sin diacríticos produce texto normalizado adecuado para motores de búsqueda y pipelines de recuperación de información sobre corpus árabes.
- Extracción de tablas y estructura documental: el prompt de Markdown convierte documentos con encabezados, listas y tablas en orden de lectura, útil para ingestión en sistemas de gestión documental.
- Procesamiento por lotes en servidor sin GPU: con `llama-server` se expone una API compatible con OpenAI; en CPU de portátil (8 hilos) una página a 2,4 MP tarda unos 39 segundos y una línea unos 2 segundos, suficiente para volúmenes moderados.
- Digitalización de poesía árabe: aunque el conjunto Adab (recortes de palabras de poesía) muestra el error más alto (CER 0,291 en Q4_K_M), el modelo sigue siendo utilizable para este dominio con revisión humana.
- Asistencia a la accesibilidad: lectura en voz alta o conversión a texto de material impreso árabe en dispositivos sin conectividad, gracias a la ejecución completamente local.

## Benchmarks y rendimiento

La model card proporciona una comparación entre el modelo bf16 (vLLM) y la cuantización Q4_K_M (llama.cpp, CPU) con decodificación greedy y normalización KITAB-Bench, medida como tasa de error de caracteres (CER, menor es mejor) sobre las primeras 40 imágenes de cada conjunto:

| Conjunto KITAB-Bench | bf16 | Q4_K_M GGUF |
|---|---|---|
| Hindawi (páginas de libro con tashkeel, talla recomendada) | 0,031 | 0,028 |
| PATS-OCR (líneas impresas) | 0,009 | 0,014 |
| SynthesizeAR (líneas sintéticas) | 0,041 | 0,038 |
| Adab (recortes de palabras de poesía) | 0,275 | 0,291 |

Según la model card, las diferencias están dentro del ruido entre páginas. En los benchmarks completos, el modelo de 0,8B obtiene KITAB-Bench CER 0,117 y Misraj-DocOCR MARS 77,1. No se han publicado en la información disponible resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) ni comparaciones con otros modelos de OCR.

## Requisitos de hardware

- RAM estimada: unos 1,6 GB en total con contexto de 8192 tokens y `--image-max-tokens 4096`; el contexto por defecto reserva aproximadamente 5,5 GB.
- Tamaño en disco: Q4_K_M 560 MB más codificador visual 205 MB; Q8_0 873 MB más codificador visual 205 MB.
- CPU: funciona en CPU sin GPU; medido en portátil de 8 hilos, una página a 2,4 MP tarda 39 segundos en total (18 s de codificación de imagen) y a 1,2 MP tarda 21 segundos (6 s de codificación). Una línea de texto tarda unos 2 segundos.
- GPU: la model card menciona GPU de teléfono (Metal en iPhone) como aceleración; no se especifican requisitos de VRAM ni GPU de escritorio concretas (A100, H100, RTX 4090) en la información disponible.
- Cabe holgadamente en cualquier GPU de consumo e incluso en dispositivos móviles; el cuello de botella es la memoria del sistema, no la VRAM.
- Despliegue: llama.cpp (`llama-mtmd-cli` para CLI, `llama-server` para API compatible con OpenAI), aplicaciones basadas en mtmd, y apps de chat como PocketPal, LM Studio, Jan u Ollama que usen llama.cpp reciente. Probado con el commit `5aeac37` (octubre de 2026).
- Ajustes críticos: `--temp 0`, `-c 8192`, `--image-max-tokens 4096`, imagen de página escalada a unos 2,4 MP (1,2 MP como compromiso en móviles lentos).

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de OCR árabe con los que establecer una comparativa de parámetros, contexto, rendimiento y licencia. La model card únicamente compara el modelo consigo mismo (bf16 frente a Q4_K_M) y no cita alternativas. Por tanto, la comparativa con modelos de la misma categoría se indica como no disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nuqta-Arabic-OCR-0.8B GGUF | 0,8B | 8192 | Apache 2.0 | GGUF en Hugging Face |
| Alternativas de OCR árabe | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta árabe; no es un modelo multilingüe ni un OCR generalista.
- La precisión depende críticamente de la talla de entrada: las páginas deben escalarse a unos 2,4 MP (nunca por encima); las imágenes pequeñas degradan la lectura de forma notable.
- El conjunto Adab (poesía, recortes de palabras) muestra un CER de 0,275–0,291, muy superior al resto; el dominio poético requiere revisión humana.
- Puede generar un bloque think vacío al inicio de la respuesta que debe descartarse; el razonamiento debe permanecer desactivado.
- Algunas aplicaciones de chat sobrescriben los ajustes embebidos con sus propios valores por defecto; si la salida es incorrecta, hay que fijar manualmente temperatura 0, top-K 1, sin penalizaciones, contexto 8192 y máximo de tokens nuevos 4096.
- Riesgo de alucinación en texto dañado o de baja calidad: no se documentan tasas específicas de inserción de texto no presente en la imagen.
- No se documentan sesgos conocidos ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del artículo asociado antes de un despliegue en producción.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-0.8B-GGUF
- Modelo base: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-0.8B
- Artículo (arXiv:2612.03484): https://arxiv.org/abs/2612.03484
- Sitio web y guías: https://salahalhaismawi.github.io/nuqta-ocr/
- Guía de OCR árabe offline: https://salahalhaismawi.github.io/nuqta-ocr/guides/run-arabic-ocr-offline/
- Repositorio con apps Android e iOS: https://github.com/SalahAlHaismawi/nuqta-ocr/tree/main/apps
- Librería nuqta-ocr: https://github.com/SalahAlHaismawi/nuqta-ocr
- llama.cpp: https://github.com/ggml-org/llama.cpp
