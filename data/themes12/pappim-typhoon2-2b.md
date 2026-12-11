# themes12/Pappim-Typhoon2-2B

## Resumen

Pappim-Typhoon2-2B es un modelo de visión-lenguaje (VLM) especializado en OCR de línea para libros históricos impresos en escritura Lanna Tai Tham (rango Unicode U+1A20-U+1AAF), publicados entre 1896 y 1964 en el norte de Tailandia. Lo desarrolla el usuario themes12 y parte como fine-tuning del modelo base typhoon-ai/typhoon-ocr2-2b, un checkpoint de 2B parámetros de la familia Typhoon. Su propósito es transcribir líneas de texto impresas con tipos móviles de plomo de la región de Chiang Mai, un patrimonio documental que hasta ahora carecía de herramientas OCR específicas.

El modelo resuelve un problema concreto: la transcripción fiable de escritura Tai Tham histórica impresa, que combina glifos de tipos móviles con una gramática de apilamiento compleja (consonante, marca medial, vocal, tono, final). Para ello emplea una salida de doble cabeza en un solo paso: una transcripción "diplomatic" que reproduce fielmente los glifos originales (actuando como cadena de pensamiento visual) y una transcripción "normalized" que aplica la forma canónica moderna C-M-V-T-F con normalización NFC.

Con 2.213.241.664 parámetros y aproximadamente 4,8 GB de VRAM en bfloat16, el modelo está pensado para entornos con recursos limitados, incluidas GPU de consumo y Google Colab. Su licencia Apache 2.0 y su tamaño compacto lo hacen accesible para proyectos de digitalización de archivos, bibliotecas y colecciones patrimoniales sin necesidad de infraestructura de gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language Model (ViT + Patch Merger + decodificador de lenguaje), basado en typhoon-ocr2-2b |
| Parámetros totales | 2.213.241.664 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat16 (pesos publicados); el adaptador LoRA se distribuye por separado |
| Idiomas soportados | nod (tai del norte/kam mueang), th (tailandés), pi (pali), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); incluye adaptador PEFT en lora_adapter/ |

## Arquitectura y entrenamiento

El modelo se construye sobre typhoon-ai/typhoon-ocr2-2b, un VLM de 2B parámetros con un codificador visual ViT, un módulo Patch Merger y un decodificador de lenguaje. El fine-tuning se realizó con LoRA de rango completo sobre todas las capas lineales (all-linear), abarcando el ViT, el Patch Merger y el decodificador de lenguaje, y posteriormente se fusionó en pesos bfloat16 autónomos. El preprocesador incluye una resolución visual precalibrada en preprocessor_config.json.

El entrenamiento se apoya en el dataset themes12/Pappim-Lanna, orientado a líneas de libros históricos impresos en Lanna Tai Tham. La innovación principal es la salida de doble cabeza en un solo paso: el modelo genera primero la transcripción diplomatic (glifos 1:1, que sirve como razonamiento visual) y después la normalized (forma canónica C-M-V-T-F con NFC). Según la model card, esta segunda salida alcanza un 100,0 % de tasa de gramática válida en el benchmark. Se incluye además el checkpoint LoRA en bruto para inspección o adaptación continua a otros dominios.

## Capacidades

- OCR de línea de libros históricos impresos en Lanna Tai Tham (U+1A20-U+1AAF), incluyendo tipos móviles de plomo de las familias de 1906 y 1954.
- Transcripción diplomatic: reproducción 1:1 de los glifos originales, útil para estudios filológicos y paleográficos.
- Transcripción normalized: salida canónica moderna en Unicode Tai Tham con orden C-M-V-T-F y normalización NFC.
- Salida dual en un solo paso de inferencia (diplomatic + normalized), sin necesidad de dos pasadas.
- Procesamiento de imágenes en condiciones de escaneo diversas: nítidas, con tinta pesada y microfilm.
- Manejo de documentos de varias columnas (p. ej. geografía a dos columnas de 1896).
- Soporte multilingüe para tai del norte, tailandés, pali e inglés en el contexto de los documentos históricos.
- Compatible con la API de transformers mediante AutoModelForImageTextToText y AutoProcessor.
- Incluye adaptador PEFT (LoRA) para inspección y ajuste continuado.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso de agentes en la información disponible.

## Casos de uso

- Digitalización de archivos patrimoniales: procesar lotes de líneas escaneadas de libros Lanna impresos entre 1896 y 1964 para generar transcripciones diplomatic y normalized, facilitando la creación de corpus digitales consultables.
- Investigación filológica y paleográfica: la salida diplomatic permite a los investigadores comparar variantes tipográficas de las imprentas de Chiang Mai sin perder información de los glifos originales.
- Preservación de microfilm: el modelo ha sido evaluado en condiciones de microfilm (libro E-60--59, CER estricto del 4,07 %), lo que lo hace adecuado para recuperar contenido de copias de baja calidad.
- Digitalización de diccionarios bilingües históricos: en el diccionario inglés-lao de 1906 alcanza un 66,0 % de coincidencia exacta de entrada, útil para indexar entradas léxicas automáticamente.
- Procesamiento de textos legales y religiosos: los códigos legales Lanna (1950) y la prosa dhármica (1932) se transcriben con CER estrictos del 5,39 % y 4,46 % respectivamente, lo que permite construir ediciones críticas asistidas.
- Despliegue en entornos con recursos limitados: con ~4,8 GB de VRAM en bfloat16, puede ejecutarse en GPU de consumo y en Google Colab, lo que democratiza el acceso a herramientas OCR para instituciones con presupuesto reducido.
- Integración en pipelines de bibliotecas digitales: al ser compatible con transformers y Apache 2.0, puede incorporarse en flujos de digitalización existentes sin restricciones de licencia para uso comercial.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark de themes12/Pappim-Lanna (373 líneas verificadas manualmente, 16.874 caracteres diplomatic, 8 libros, sin solapamiento de páginas):

| Categoría | Subconjunto | Métrica | Pappim ROVER | Pappim-Qwen3.8-27B | Pappim-Qwen3.5-4B | Pappim-Typhoon2-2B | Pappim-Ministral3-3B |
|---|---|---|---|---|---|---|---|
| Global (373 líneas) | Pappim-Bench Extended | Precisión de carácter diplomatic (%) | 96,32 | 94,94 | 94,84 | 94,59 | 94,26 |
| Global (373 líneas) | Pappim-Bench Extended | CER estricto diplomatic (%) | 3,68 | 5,06 | 5,16 | 5,41 | 5,74 |
| Global (373 líneas) | Pappim-Bench Extended | CER normalizado equivalente (%) | 4,10 | 5,36 | 5,60 | 5,92 | 6,19 |
| Global (373 líneas) | Pappim-Bench Extended | Coincidencia exacta de línea (%) | 38,87 | 30,83 | 31,37 | 29,22 | 26,54 |
| Global (373 líneas) | Pappim-Bench Extended | C-M-V-T-F válido (%) | 100,0 | 100,0 | 100,0 | 100,0 | 100,0 |
| Conjunto difícil (74 líneas) | Pappim-Bench Core-74 | Precisión de carácter diplomatic (%) | 94,60 | 94,12 | 93,72 | 93,69 | 93,75 |
| Conjunto difícil (74 líneas) | Pappim-Bench Core-74 | CER estricto diplomatic (%) | 5,40 | 5,88 | 6,28 | 6,31 | 6,25 |
| Conjunto difícil (74 líneas) | Pappim-Bench Core-74 | CER normalizado equivalente (%) | 5,47 | 5,93 | 6,57 | 6,54 | 6,54 |

Desglose por libro (CER estricto diplomatic, %):

| Libro | Descripción | Pappim ROVER | Qwen3.8-27B | Qwen3.5-4B | Typhoon2-2B | Ministral3-3B |
|---|---|---|---|---|---|---|
| E-60--01 | Prosa dhármica (1932) | 3,85 | 4,20 | 5,50 | 4,46 | 5,50 |
| E-60--02 | Lección de derecho civil (c. 1897) | 3,48 | 4,34 | 4,38 | 4,81 | 4,65 |
| E-60--03 | Segundo lector lao (1913) | 4,76 | 5,01 | 6,29 | 6,24 | 6,96 |
| E-60--46 | Diccionario inglés-lao (1906) | 3,56 | 5,93 | 5,34 | 5,64 | 5,04 |
| E-60--48 | Cartilla tai del norte (1952-1954) | 3,50 | 6,80 | 5,02 | 8,04 | 9,28 |
| E-60--49 | Código legal Lanna (1950) | 3,45 | 5,21 | 5,06 | 5,39 | 5,10 |
| E-60--55 | Geografía a dos columnas (1896) | 3,99 | 6,36 | 5,40 | 6,19 | 6,03 |
| E-60--59 | Periódico en microfilm (1906-1926) | 3,06 | 4,11 | 4,72 | 4,07 | 4,79 |

Este checkpoint (Pappim-Typhoon2-2B) registra 5,41 % de CER estricto, 5,92 % de CER normalizado equivalente y 29,22 % de coincidencia exacta de línea en el benchmark global.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,8 GB en bfloat16, según la model card.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; el modelo está diseñado para ser compatible con Colab y GPU de consumo.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares con 8 GB o más de VRAM.
- Opciones de despliegue: transformers con AutoModelForImageTextToText y AutoProcessor; el adaptador LoRA está disponible en lora_adapter/ para despliegues PEFT.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

Comparación con los otros miembros de la familia Pappim, según datos de la model card:

| Modelo | Parámetros | CER estricto (%) | CER normalizado (%) | Coincidencia exacta (%) | Licencia |
|---|---|---|---|---|---|
| Pappim ROVER (ensemble) | no disponible | 3,68 | 4,10 | 38,87 | no disponible |
| Pappim-Qwen3.8-27B | 27B | 5,06 | 5,36 | 30,83 | no disponible |
| Pappim-Qwen3.5-4B | 4B | 5,16 | 5,60 | 31,37 | no disponible |
| Pappim-Typhoon2-2B | 2B | 5,41 | 5,92 | 29,22 | Apache 2.0 |
| Pappim-Ministral3-3B | 3B | 5,74 | 6,19 | 26,54 | no disponible |

Respecto a modelos generalistas de OCR, no se dispone de resultados comparativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado en la model card; como todo modelo generativo, puede producir transcripciones plausibles pero incorrectas, especialmente en glifos dañados o poco frecuentes.
- Limitaciones de contexto o idioma: el modelo está especializado en líneas de libros Lanna Tai Tham impresos entre 1896 y 1964; no está pensado para escritura manuscrita ni para otros sistemas de escritura.
- Rendimiento variable por documento: en la cartilla tai del norte (E-60--48) el CER estricto sube al 8,04 %, muy por encima de la media, lo que indica dificultades con ciertos tipos de impresión.
- La coincidencia exacta de línea es baja (29,22 %), por lo que en aplicaciones que requieran transcripción perfecta se necesitará revisión humana.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base typhoon-ocr2-2b y del dataset.
- El modelo está orientado a OCR de línea, no a páginas completas; se requiere segmentación previa de las líneas.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para flujos autónomos complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/themes12/Pappim-Typhoon2-2B
- Dataset Pappim-Lanna: https://huggingface.co/datasets/themes12/Pappim-Lanna
- Modelo base typhoon-ocr2-2b: https://huggingface.co/typhoon-ai/typhoon-ocr2-2b
- Pappim-Qwen3.5-4B: https://huggingface.co/themes12/Pappim-Qwen3.5-4B
- Pappim-Ministral3-3B: https://huggingface.co/themes12/Pappim-Ministral3-3B
- Pappim-Qwen3.8-27B: https://huggingface.co/themes12/Pappim-Qwen3.8-27B
- Adaptador LoRA: https://huggingface.co/themes12/Pappim-Typhoon2-2B/tree/main/lora_adapter
