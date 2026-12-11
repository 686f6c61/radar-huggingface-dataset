# themes12/Pappim-Ministral3-3B

## Resumen

Pappim-Ministral3-3B es un modelo de visión-lenguaje de 3B parámetros especializado en el reconocimiento óptico de caracteres (OCR) de líneas de texto impreso en escritura Tai Tham (también llamada Lanna o Kam Mueang), utilizada en libros del norte de Tailandia impresos con tipos móviles de plomo entre 1896 y 1964. Lo desarrolla el usuario themes12 y se construye mediante un ajuste fino completo (LoRA all-linear sobre ViT, patch merger y decodificador) del modelo base mistralai/Ministral-3-3B-Instruct-2512-BF16. El resultado se fusiona en pesos bfloat16 independientes.

El modelo resuelve un problema muy concreto: la digitalización fiable de documentos históricos en una escritura compleja con más de 1000 años de antigüedad, cuyas reglas de composición (consonante, marca medial, vocal, tono, final) son difíciles de modelar con OCR convencional. Para ello emplea una salida de doble cabeza en una sola pasada: una transcripción diplomática (1:1 con el glifo impreso, que actúa como cadena de pensamiento visual) y una normalización canónica en Unicode moderno con gramática C-M-V-T-F y NFC.

Es relevante ahora porque demuestra que un modelo de 3B parámetros, ejecutable en una GPU de consumo con unos 8 GB de VRAM en bfloat16, puede alcanzar un 94,26 % de precisión de carácter en la tarea, compitiendo con alternativas de 4B, 27B y 2B del mismo autor. La licencia Apache 2.0 y la inclusión del adaptador LoRA en bruto facilitan su reutilización e inspección.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer puro visión-lenguaje (ViT Pixtral + decodificador Ministral-3) |
| Parámetros totales | 3.849.090.048 (≈3,85B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16; el adaptador LoRA permite otras) |
| Idiomas soportados | nod (tai del norte), th (tailandés), pi (pali), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) + adaptador PEFT LoRA en `lora_adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-3B-Instruct-2512-BF16, una arquitectura transformer multimodal que combina un codificador visual tipo Pixtral ViT con un decodificador de lenguaje Ministral-3. Sobre esta base se aplica un ajuste fino con LoRA `all-linear` que cubre el ViT, el patch merger y el decodificador de lenguaje; posteriormente los adaptadores se fusionan en pesos bfloat16 autónomos. El `preprocessor_config.json` incluye una resolución visual precalibrada para la tarea de OCR de líneas.

El entrenamiento se realiza sobre el dataset themes12/Pappim-Lanna, compuesto por líneas de libros históricos impresos en tipos de plomo (familias de 1906 y 1954) con condiciones de escaneo nítidas, pesadas y de microfilm. La innovación técnica principal es la salida de doble cabeza en una sola pasada: el modelo genera primero la transcripción diplomática (que sirve como cadena de pensamiento visual) y después la normalización canónica C-M-V-T-F en Unicode NFC, alcanzando un 100 % de tasa de gramática válida. No se documentan detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF/DPO.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) de líneas de texto impreso en escritura Tai Tham (rango U+1A20–U+1AAF).
- Generación de dos salidas en una sola pasada: transcripción diplomática 1:1 y normalización canónica moderna.
- Normalización Unicode con gramática C-M-V-T-F y NFC, con tasa de validez del 100 % según el autor.
- Procesamiento de imágenes de línea (image-text-to-text) con resolución visual precalibrada.
- Soporte de conversación multimodal mediante plantilla de chat (`apply_chat_template`).
- Capacidades multilingües limitadas a los idiomas declarados: tai del norte, tailandés, pali e inglés.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso más allá de la cadena diplomática.
- No se documentan capacidades de audio ni modo de pensamiento explícito.

## Casos de uso

- Digitalización de archivos históricos: procesar líneas escaneadas de libros impresos en Lanna entre 1896 y 1964 para obtener texto diplomático y normalizado, adecuado por su entrenamiento específico en tipos de plomo y condiciones de microfilm.
- Creación de corpus lingüísticos: generar transcripciones normalizadas en Unicode Tai Tham para estudios de lingüística histórica y del tailandés septentrional, gracias a la salida C-M-V-T-F validada al 100 %.
- Preservación digital en bibliotecas: integrar el modelo en pipelines de digitalización para convertir imágenes de páginas en texto buscable, con la ventaja de que cabe en una GPU de consumo de ~8 GB.
- Investigación sobre escrituras minoritarias: usar el adaptador LoRA incluido para continuar el ajuste fino hacia otras variantes o dominios documentales.
- Transcripción asistida para académicos: ofrecer al investigador las dos salidas (diplomática y normalizada) para comparar la forma original del glifo con la forma canónica moderna.
- Sistemas de lectura accesible: alimentar lectores o interfaces que conviertan imágenes de documentos históricos en texto Tai Tham moderno para hablantes de tai del norte.
- Evaluación comparativa de OCR histórico: servir como referencia de 3B dentro de la familia Pappim para medir el equilibrio entre precisión y requisitos de hardware.

## Benchmarks y rendimiento

Evaluación con cero solapamiento de páginas sobre el conjunto `benchmark` de themes12/Pappim-Lanna (373 líneas verificadas manualmente, 16.874 caracteres diplomáticos, 8 libros, 2 familias tipográficas y condiciones de escaneo nítidas, pesadas y de microfilm):

| Categoría | Subconjunto | Métrica | Pappim-Ministral3-3B | Pappim-Qwen3.5-4B | Pappim-Typhoon2-2B | Pappim-Qwen3.8-27B |
|---|---|---|---|---|---|---|
| Global (373 líneas) | Pappim-Bench Extended | Precisión de carácter diplomático (%) | 94,26 | 94,84 | 94,59 | 94,94 |
| Global | Pappim-Bench Extended | CER diplomático estricto (%) | 5,74 | 5,16 | 5,41 | 5,06 |
| Global | Pappim-Bench Extended | CER normalizado equivalente (%) | 6,19 | 5,60 | 5,92 | 5,36 |
| Global | Pappim-Bench Extended | Coincidencia exacta de línea (%) | 26,54 | 31,37 | 29,22 | 30,83 |
| Global | Pappim-Bench Extended | C-M-V-T-F válido (%) | 100,0 | 100,0 | 100,0 | 100,0 |
| Núcleo difícil (74 líneas) | Pappim-Bench Core-74 | Precisión de carácter diplomático (%) | 93,75 | 93,72 | 93,69 | 94,12 |
| Núcleo difícil | Pappim-Bench Core-74 | CER diplomático estricto (%) | 6,25 | 6,28 | 6,31 | 5,88 |
| Libro E-60--01 (1932) | Dharma Prose | CER diplomático estricto (%) | 5,50 | 5,50 | 4,46 | 4,20 |
| Libro E-60--02 (c. 1897) | Civil Law Lecture | CER diplomático estricto (%) | 4,65 | 4,38 | 4,81 | 4,34 |
| Libro E-60--03 (1913) | Lao Second Reader | CER diplomático estricto (%) | 6,96 | 6,29 | 6,24 | 5,01 |
| Libro E-60--46 (1906) | English-Lao Dictionary | CER diplomático estricto (%) | 5,04 | 5,34 | 5,64 | 5,93 |
| Libro E-60--46 (1906) | English-Lao Dictionary | Coincidencia exacta de entrada (%) | 66,0 | 80,0 | 66,0 | 72,0 |
| Libro E-60--48 (1952-1954) | Northern Thai Primer | CER diplomático estricto (%) | 9,28 | 5,02 | 8,04 | 6,80 |
| Libro E-60--49 (1950) | Lanna Legal Code | CER diplomático estricto (%) | 5,10 | 5,06 | 5,39 | 5,21 |
| Libro E-60--55 (1896) | Two-Column Geography | CER diplomático estricto (%) | 6,03 | 5,40 | 6,19 | 6,36 |
| Libro E-60--59 (1906-1926) | Microfilm Newspaper | CER diplomático estricto (%) | 4,79 | 4,72 | 4,07 | 4,11 |

Los datos son los publicados por el autor en la model card. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,2 GB en bfloat16 (dato del autor); no se documentan cifras para cuantizaciones de 8 o 4 bits.
- GPU recomendadas: A100 o H100 para despliegue de alto rendimiento; RTX 4090 para uso individual con holgura.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8-12 GB de VRAM (RTX 3080/3090, RTX 4070/4080/4090); no se confirma funcionamiento en GPUs de 6 GB o menos.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `device_map="auto"`; el adaptador LoRA permite despliegues con PEFT. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER diplomático estricto (%) | Coincidencia exacta de línea (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Pappim-Ministral3-3B | 3,85B | no disponible | 5,74 | 26,54 | Apache 2.0 | Hugging Face |
| Pappim-Qwen3.5-4B | 4B (aprox.) | no disponible | 5,16 | 31,37 | no disponible | Hugging Face |
| Pappim-Typhoon2-2B | 2B (aprox.) | no disponible | 5,41 | 29,22 | no disponible | Hugging Face |
| Pappim-Qwen3.8-27B | 27B (aprox.) | no disponible | 5,06 | 30,83 | no disponible | Hugging Face |

Los cuatro modelos pertenecen a la misma familia Pappim y comparten tarea y dataset de evaluación. El autor recomienda Pappim-Qwen3.5-4B como opción por defecto y Pappim-Qwen3.8-27B como referencia de máxima precisión. No se dispone de datos de contexto ni de licencia de las variantes Qwen y Typhoon en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en OCR de líneas Tai Tham impresas; no es un modelo de propósito general.
- Precisión inferior a las variantes de 4B y 27B de la misma familia en CER diplomático (5,74 % frente a 5,16 % y 5,06 %) y en coincidencia exacta de línea (26,54 % frente a 31,37 % y 30,83 %).
- Rendimiento especialmente débil en el libro E-60--48 (Northern Thai Primer, 1952-1954), con un CER del 9,28 %, muy por encima del resto de libros.
- Riesgo de alucinación en glifos poco frecuentes o en escaneos de baja calidad; el autor no documenta análisis específicos de sesgos.
- Idiomas limitados a nod, th, pi y en; no se garantiza un comportamiento correcto fuera de estos.
- Longitud de contexto no documentada, lo que impide planificar usos con documentos de gran extensión en una sola pasada.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Ministral-3-3B-Instruct-2512-BF16 y del dataset themes12/Pappim-Lanna antes de un uso comercial.
- El modelo se publicó el 11 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados más allá de los publicados por el autor.
- No se documentan integraciones probadas con servidores de inferencia de alto rendimiento ni cifras de latencia en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/themes12/Pappim-Ministral3-3B
- Dataset Pappim-Lanna: https://huggingface.co/datasets/themes12/Pappim-Lanna
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Variante Pappim-Qwen3.5-4B: https://huggingface.co/themes12/Pappim-Qwen3.5-4B
- Variante Pappim-Typhoon2-2B: https://huggingface.co/themes12/Pappim-Typhoon2-2B
- Variante Pappim-Qwen3.8-27B: https://huggingface.co/themes12/Pappim-Qwen3.8-27B
- Adaptador LoRA incluido: https://huggingface.co/themes12/Pappim-Ministral3-3B/tree/main/lora_adapter
