# themes12/Pappim-Typhoon2-2B

## Resumen

Pappim-Typhoon2-2B es un modelo de visión-lenguaje (image-text-to-text) especializado en OCR de documentos históricos impresos en escritura tai tham (Lanna), empleada en el norte de Tailandia. Lo desarrolla el usuario themes12 y parte del modelo base typhoon-ai/typhoon-ocr2-2b, un VLM de aproximadamente 2B parámetros. Resuelve un problema muy concreto: transcribir líneas de libros impresos con tipos móviles de plomo entre 1896 y 1964, un material escaso en digitalizaciones de calidad y prácticamente ausente en los corpus OCR generalistas.

El modelo implementa una salida de doble cabeza en una sola pasada: primero emite una transcripción diplomática (1:1 con los glifos originales, actuando como cadena de pensamiento visual) y después una versión normalizada en Unicode tai tham moderno con orden canónico C-M-V-T-F y normalización NFC. Esta separación permite conservar la fidelidad paleográfica y, a la vez, obtener texto limpio para búsqueda y análisis lingüístico.

Es relevante porque demuestra que un modelo de 2B parámetros, ajustado con LoRA sobre un VLM pequeño, puede alcanzar precisión competitiva en un dominio tan específico como el OCR histórico del norte de Tailandia, con un consumo de VRAM en bfloat16 de aproximadamente 4,8 GB, lo que lo hace viable en GPU de consumo y en entornos tipo Colab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (ViT + patch merger + decoder de lenguaje), base typhoon-ocr2-2b |
| Parametros totales | ~2B (según nombre del modelo y model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; adapter LoRA incluido) |
| Idiomas soportados | nod (tai tham / lanna), th (tailandés), pi (pali), en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers), con adapter PEFT/LoRA en lora_adapter/ |

## Arquitectura y entrenamiento

El modelo parte de typhoon-ai/typhoon-ocr2-2b, un VLM compuesto por un codificador visual ViT, un módulo patch merger y un decoder de lenguaje. Sobre esta base se aplicó un fine-tuning con LoRA de tipo all-linear que cubre las tres partes (ViT, patch merger y decoder), y posteriormente se fusionaron los adaptadores en pesos bfloat16 independientes. La resolución visual está precalibrada en preprocessor_config.json.

El entrenamiento se realizó sobre el dataset themes12/Pappim-Lanna, un corpus de 34 volúmenes históricos con líneas verificadas manualmente. La evaluación reportada usa 373 líneas human-verificadas (16.874 caracteres diplomáticos) repartidas en 8 libros, dos familias tipográficas (1906 y 1954) y condiciones de escaneo nítidas, pesadas y de microfilm. La innovación técnica destacable es la salida dual en una sola pasada: la transcripción diplomática sirve como cadena de pensamiento visual y alimenta la normalización canónica C-M-V-T-F con NFC, alcanzando un 100 % de gramática válida según la model card. No se detallan en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- OCR de líneas de texto impreso en escritura tai tham (rango Unicode U+1A20–U+1AAF) sobre imágenes de libros históricos.
- Salida dual en una sola pasada: transcripción diplomática 1:1 y normalización canónica C-M-V-T-F con NFC.
- Manejo de distintas familias tipográficas de imprenta (1906, 1954) y de condiciones de escaneo variables (nítidas, con tinta pesada, microfilm).
- Procesamiento de documentos multi-idioma del corpus: tai tham/lanna, tailandés, pali e inglés (por ejemplo, diccionarios inglés-lao).
- Salida estructurada por línea, apta para tareas de extracción y catalogación.
- No se documentan en la información disponible capacidades de tool calling, agentes, audio ni modo de razonamiento extendido más allá de la cadena diplomática.

## Casos de uso

- Digitalización de fondos bibliográficos históricos: el modelo transcribe líneas de libros impresos entre 1896 y 1964, lo que permite convertir catálogos de imprentas de Chiang Mai en texto buscable sin intervención manual línea a línea.
- Investigación filológica y paleográfica: la salida diplomática conserva la forma exacta de los glifos, útil para estudiar variantes tipográficas y evolución de la escritura tai tham.
- Construcción de corpus lingüísticos normalizados: la salida canónica C-M-V-T-F con NFC facilita el análisis morfológico y la búsqueda en bases de datos de texto.
- Lectura asistida de microfilm: el modelo mantiene un CER estricto bajo (alrededor del 4 % en la línea de microfilm del benchmark) en escaneos de baja calidad, un escenario habitual en archivos.
- Catalogación de diccionarios y materiales bilingües: con un 66 % de coincidencia exacta de entrada en el diccionario inglés-lao del benchmark, sirve como primer paso para extraer entradas léxicas.
- Despliegue en entornos con recursos limitados: con unos 4,8 GB de VRAM en bfloat16, puede ejecutarse en una GPU de consumo o en Colab para prototipos de digitalización a pequeña escala.
- Integración en visores web de archivo: el modelo alimenta lectores interactivos como pappim-lanna.t3m.dev, donde se muestran transcripciones alineadas con recortes de página.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre Pappim-Bench Extended (373 líneas) y Core-74 (74 líneas), con cero solapamiento de páginas:

| Categoria | Metrica | Pappim ROVER | Qwen3.8-27B | Qwen3.5-4B | Typhoon2-2B | Ministral3-3B |
|---|---|---|---|---|---|---|
| Overall (373 lineas) | Diplomatic Char Acc (%) | 96,32 | 94,94 | 94,84 | 94,59 | 94,26 |
| Overall (373 lineas) | Strict Dip CER (%) | 3,68 | 5,06 | 5,16 | 5,41 | 5,74 |
| Overall (373 lineas) | Equiv Norm CER (%) | 4,10 | 5,36 | 5,60 | 5,92 | 6,19 |
| Overall (373 lineas) | Exact Line Match (%) | 38,87 | 30,83 | 31,37 | 29,22 | 26,54 |
| Overall (373 lineas) | Valid C-M-V-T-F (%) | 100,0 | 100,0 | 100,0 | 100,0 | 100,0 |
| Core Hard Set (74 lineas) | Diplomatic Char Acc (%) | 94,60 | 94,12 | 93,72 | 93,69 | 93,75 |
| Core Hard Set (74 lineas) | Strict Dip CER (%) | 5,40 | 5,88 | 6,28 | 6,31 | 6,25 |

Desglose por libro (Strict Dip CER, %):

| Libro | Pappim ROVER | Qwen3.8-27B | Qwen3.5-4B | Typhoon2-2B | Ministral3-3B |
|---|---|---|---|---|---|
| E-60--01 Dharma Prose (1932) | 3,85 | 4,20 | 5,50 | 4,46 | 5,50 |
| E-60--02 Civil Law Lecture (c. 1897) | 3,48 | 4,34 | 4,38 | 4,81 | 4,65 |
| E-60--03 Lao Second Reader (1913) | 4,76 | 5,01 | 6,29 | 6,24 | 6,96 |
| E-60--46 English-Lao Dictionary (1906) | 3,56 | 5,93 | 5,34 | 5,64 | 5,04 |
| E-60--48 Northern Thai Primer (1952-1954) | 3,50 | 6,80 | 5,02 | 8,04 | 9,28 |
| E-60--49 Lanna Legal Code (1950) | 3,45 | 5,21 | 5,06 | 5,39 | 5,10 |
| E-60--55 Two-Column Geography (1896) | 3,99 | 6,36 | 5,40 | 6,19 | 6,03 |
| E-60--59 Microfilm Newspaper (1906-1926) | 3,06 | 4,11 | 4,72 | 4,07 | 4,79 |

En coincidencia exacta de entrada del diccionario inglés-lao, Typhoon2-2B obtiene un 66 %, frente al 80 % de Qwen3.5-4B y ROVER, y el 72 % de Qwen3.8-27B.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,8 GB en bfloat16 según la model card.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el modelo en bfloat16; A100 y H100 quedan sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060/4060 con 8 GB o superiores, y en entornos Colab.
- Opciones de despliegue: transformers con AutoModelForImageTextToText; el adapter LoRA incluido permite inspección o adaptación adicional. No se documentan en la información disponible integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Strict Dip CER (%) | Exact Line Match (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Pappim-Typhoon2-2B | ~2B | no disponible | 5,41 | 29,22 | apache-2.0 | Hugging Face |
| Pappim-Qwen3.5-4B | 4B | no disponible | 5,16 | 31,37 | no disponible | Hugging Face |
| Pappim-Ministral3-3B | 3B | no disponible | 5,74 | 26,54 | no disponible | Hugging Face |
| Pappim-Qwen3.8-27B | 27B | no disponible | 5,06 | 30,83 | no disponible | Hugging Face |

Typhoon2-2B es la variante más ligera de la familia Pappim; queda por detrás de Qwen3.5-4B y Qwen3.8-27B en CER estricto y coincidencia exacta, pero con un tamaño y unos requisitos de VRAM notablemente menores.

## Limitaciones y advertencias

- Dominio muy restringido: está entrenado para líneas de texto impreso en tai tham entre 1896 y 1964; no es un OCR generalista ni cubre manuscritos.
- El rendimiento varía mucho por libro: el CER estricto va del 3,06 % en el periódico en microfilm al 8,04 % en el manual de tailandés del norte.
- La coincidencia exacta de línea es baja (29,22 %), por lo que la salida requiere revisión o postprocesado en flujos de producción.
- Riesgo de alucinación en glifos poco frecuentes o imágenes degradadas; no se documentan sesgos específicos en la información disponible.
- Idiomas limitados a nod, th, pi y en; no se garantiza comportamiento fuera de ese conjunto.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base typhoon-ocr2-2b y de los datos de entrenamiento.
- No se documentan la longitud de contexto ni los formatos de cuantización, lo que limita la planificación de despliegues optimizados.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño exacto de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/themes12/Pappim-Typhoon2-2B
- Modelo base: https://huggingface.co/typhoon-ai/typhoon-ocr2-2b
- Dataset: https://huggingface.co/datasets/themes12/Pappim-Lanna
- Variante Qwen3.5-4B: https://huggingface.co/themes12/Pappim-Qwen3.5-4B
- Variante Ministral3-3B: https://huggingface.co/themes12/Pappim-Ministral3-3B
- Variante Qwen3.8-27B: https://huggingface.co/themes12/Pappim-Qwen3.8-27B
- Lector web interactivo: https://pappim-lanna.t3m.dev/
- Catálogo de 34 volúmenes: https://pappim-lanna.t3m.dev/catalog
- Información y datasets: https://pappim-lanna.t3m.dev/about
