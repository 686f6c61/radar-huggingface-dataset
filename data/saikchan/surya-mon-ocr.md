# saikchan/surya-mon-ocr

## Resumen

Surya Mon OCR es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto impreso en idioma mon (mnw), una lengua austroasiática escrita con alfabeto birmano. Lo desarrolla el autor saikchan mediante ajuste fino con LoRA sobre Surya OCR 2.5 de Datalab, utilizando la arquitectura qwen3_5 con 689 millones de parámetros totales y capacidad de entrada image-text-to-text.

El modelo resuelve la escasez de herramientas OCR para el alfabeto mon, que comparte muchos caracteres con el birmano pero tiene diferencias ortográficas que los modelos genéricos no capturan bien. Puede procesar páginas completas, incluidas maquetaciones de dos y tres columnas, así como recortes de una línea o un párrafo, y tolera mezcla de mon con birmano e inglés. Según la model card, alcanza un 99,0 % de precisión de caracteres en cuatro páginas reales de prueba.

Es relevante porque los recursos para OCR del alfabeto mon son muy limitados y este modelo combina una base sólida (Surya 2.5) con datos sintéticos generados en fuentes que soportan mon, efectos de escaneo y texto de Wikipedia en mon, birmano e inglés simple. El modelo se publica bajo licencia OpenRAIL modificada de Datalab y está disponible en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (image-text-to-text, base Surya OCR 2.5 con LoRA) |
| Parametros totales | 689.356.864 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | mon (mnw), birmano (my), ingles (en) |
| Licencia | openrail (licencia OpenRAIL-M modificada de Datalab) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Surya OCR 2.5 (arquitectura qwen3_5, etiqueta image-text-to-text), un modelo multimodal que combina un codificador visual con un modelo de lenguaje. El ajuste se realizó con LoRA de rango 32 y alpha 64 sobre el modelo de lenguaje y el codificador visual, fusionando después los pesos adaptados en los pesos finales. El resultado es un modelo de 689 millones de parámetros que devuelve HTML con etiquetas como párrafos, que después se limpian para obtener texto plano.

El entrenamiento es totalmente sintético y progresivo. La versión 2 se entrenó con 80.000 imágenes de líneas generadas por ordenador y 10.000 imágenes de párrafos mezcladas con líneas. La versión 3 añadió 8.000 páginas generadas con una o varias columnas y bloques recortados de ellas, más una última fase corta con 1.100 páginas sintéticas adicionales y 300 copias alteradas de cinco páginas reales. Las imágenes incluyen efectos de escaneo, desvanecimiento, desenfoque y estiramiento, generadas con fuentes que soportan mon. El texto de entrenamiento proviene de una pequeña colección de texto mon y de Wikipedia (20231101.mnw con la letra င escrita como ၚ, birmano 20231101.my e inglés simple 20231101.simple, CC BY-SA).

Las instrucciones de entrenamiento completo y el código están en el repositorio de GitHub NaiSaikChan/mon-ocr. El autor indica que se use transformers 5.17.0 exactamente, porque las versiones 5.18 y posteriores cargan mal el tokenizador y producen caracteres rotos. En GPU NVIDIA se recomienda instalar flash-linear-attention para acelerar la inferencia.

## Capacidades

- OCR de páginas completas con maquetaciones de dos y tres columnas, devolviendo el texto columna por columna y con línea en blanco entre párrafos.
- OCR de recortes de una línea o un párrafo.
- Reconocimiento de texto mixto mon con algo de birmano e inglés en la misma página.
- Salida en HTML con etiquetas que se limpian a texto plano mediante utilidades incluidas en el repositorio.
- Soporte de línea de comandos (script mon_ocr.py con opciones --page, --json y --device) y de uso desde Python mediante la clase MonOCR.
- Selección automática de dispositivo: GPU NVIDIA, GPU Apple (mps) o CPU.
- Decodificación greedy (do_sample=False) y límite de salida recomendado de 4.600 tokens por página.
- Escritura normalizada: la letra င se devuelve como ၚ, y los caracteres similares ဝ (letra) y ၀ (dígito) se resuelven según el contexto.

## Casos de uso

- Digitalización de periódicos y revistas en mon: el modelo procesa páginas completas de dos y tres columnas a 99,0 % de precisión de caracteres en las pruebas del autor, lo que permite construir archivos digitales de publicaciones históricas sin segmentar manualmente las columnas.
- Creación de corpus de texto mon para entrenamiento de modelos de lenguaje: las páginas escaneadas se convierten en texto plano columna por columna, con salida JSON opcional para integrarse en pipelines de procesamiento por lotes.
- Traducción y transcripción de documentos legales o administrativos en mon: los recortes de párrafos se leen con un 98,5 % de precisión de caracteres, y el usuario puede revisar manualmente los segmentos de baja confianza.
- Archivo de bibliotecas y colecciones patrimoniales: el modelo corre en CPU o GPU dedicada y su tamaño de 1,4 GB permite integrarlo en flujos de escaneo masivo con revisión humana posterior.
- Análisis de contenido mixto mon-birmano-inglés: publicaciones monolingües o con pie de foto en inglés se procesan en una sola pasada gracias al entrenamiento multilingüe.
- Extracción de texto desde capturas de prensa en aplicaciones móviles o escritorio: la API Python (MonOCR.read y read_page) permite incorporar el OCR a una aplicación de acceso a noticias en mon.
- Investigación lingüística sobre ortografía mon: el modelo normaliza la letra င a ၚ y distingue letra y dígito según vecinos, lo que facilita comparar textos normalizados entre fuentes.

## Benchmarks y rendimiento

La model card publica precisión de caracteres (100 % menos tasa de error de caracteres, sin contar espacios):

| Conjunto de prueba | Versión 2 | Versión 3 (esta) |
|---|---|---|
| 4 páginas reales completas (4.936 caracteres) | 39,6 % | 99,0 % |
| 24 recortes de material impreso real (1.233 caracteres) | 98,1 % | 98,5 % |

Las cuatro páginas obtuvieron 98,1 %, 99,6 %, 99,7 % y 98,4 % individualmente, e incluyen una página de periódico a dos columnas y una revista a tres columnas. Ninguna imagen de prueba se usó en entrenamiento. El autor advierte que los conjuntos son pequeños y que las páginas provienen de la misma colección que las cinco páginas reales de entrenamiento, por lo que otros materiales pueden dar resultados distintos. Las comillas curvas y rectas y los guiones largo y corto se consideran equivalentes.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Espacio en disco: aproximadamente 1,4 GB para el modelo más las librerías Python; el repositorio de Hugging Face ocupa 4,1 GB.
- VRAM estimada: no disponible en la información proporcionada; el modelo tiene 689 millones de parámetros y funciona en CPU o GPU Apple o NVIDIA.
- GPU recomendadas: no hay lista específica publicada. La model card menciona GPU NVIDIA (con flash-linear-attention opcional) y GPU Apple (mps). La ejecución en CPU es posible pero más lenta.
- Consumo de memoria en GPU de consumo: no disponible.
- Despliegue: transformers 5.17.0 obligatorio (las versiones 5.18 y posteriores rompen el tokenizador), script mon_ocr.py, biblioteca flash-linear-attention en NVIDIA, y kits de despliegue no detallados (no se citan vLLM, llama.cpp u Ollama).
- Latencia: una página tarda entre 20 y 55 segundos en la GPU Apple que probó el autor; no hay datos de latencia en NVIDIA ni throughput.
- Requisitos software: Python 3.10 o superior, torch, torchvision, pillow y huggingface_hub.

## Comparativa con modelos similares

| Modelo | Parametros | Base | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Surya Mon OCR (saikchan) | 689 M | Surya OCR 2.5 (qwen3_5) | mnw, my, en | no disponible | openrail | HF: saikchan/surya-mon-ocr |
| Surya OCR 2.5 (Datalab) | no disponible | qwen3_5 | multilingüe | no disponible | modificada OpenRAIL-M | HF: datalab-to/surya-ocr-2.5 |
| Alternativas OCR para mon | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El único modelo comparable certado y mencionado en la información disponible es Surya OCR 2.5, del que este finetune hereda la arquitectura y la licencia. No hay datos públicos en la información proporcionada sobre otros modelos OCR específicos para el idioma mon.

## Limitaciones y advertencias

- La escritura a mano no ha sido entrenada ni evaluada; el modelo es solo para texto impreso.
- Los títulos en negrita o decorativos y la impresión desvaída concentran la mayoría de los errores.
- Puede confundir letras visualmente parecidas, como ဝ် y ၚ်, ဒ y ဖ, o ွ y ္ပ, y sustituir una ortografía rara por una más común similar.
- Las tablas se devuelven como texto plano sin filas ni columnas y no fueron medidas.
- En raras ocasiones el texto entra en un bucle de repetición; el autor recomienda recortar la imagen en partes más pequeñas y volver a leer.
- Los saltos de línea dentro de un párrafo normalmente no se conservan.
- Los conjuntos de prueba son pequeños y comparten colección con parte del entrenamiento real, por lo que la precisión puede bajar en material distinto.
- La licencia OpenRAIL-M modificada de Datalab impone restricciones de uso; conviene revisar el archivo LICENSE antes de un uso comercial.
- transformers debe ser exactamente la versión 5.17.0; otras versiones producen caracteres corruptos.
- Es imprescindible la revisión humana de cualquier texto importante por los errores de caracteres y bucles descritos.
- Se necesitan una imagen por página o recortes de una sola línea o párrafo, texto recto y un pequeño margen; el desenfoque o las imágenes muy pequeñas aumentan los errores.
- No hay datos publicados sobre sesgos del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saikchan/surya-mon-ocr
- Modelo base Surya OCR 2.5: https://huggingface.co/datalab-to/surya-ocr-2.5
- Código de entrenamiento: https://github.com/NaiSaikChan/mon-ocr
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Licencia del modelo: LICENSE (referenciado en la model card, no incluido como URL directa)
