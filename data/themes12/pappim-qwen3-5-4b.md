# themes12/Pappim-Qwen3.5-4B

## Resumen
Pappim-Qwen3.5-4B es un modelo de visión-lenguaje (image-text-to-text) especializado en OCR de líneas de texto impreso histórico en escritura tai tham (lanna, rango Unicode U+1A20-U+1AAF), desarrollado por el usuario themes12 sobre el modelo base Qwen/Qwen3.5-4B. Resuelve la transcripción de libros impresos en tipografía de plomo de las imprentas de Chiang Mai (1896-1964), un dominio con escasez de modelos capaces de leer correctamente glifos históricos.

El modelo produce en una sola pasada dos salidas encadenadas: una transcripción diplomática (fiel 1:1 al glifo impreso, usada como cadena de razonamiento visual) y una normalización canónica en Unicode Tai Tham con gramática C-M-V-T-F y NFC. Se ha afinado con LoRA all-linear sobre ViT, patch merger y decoder, fusionado en pesos bfloat16.

Su relevancia actual radica en que cubre un nicho documental sin apenas cobertura: OCR de corpus históricos en lanna para digitalización patrimonial, con 4B de parámetros y licencia Apache 2.0, lo que permite despliegue local en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language modelo basado en Qwen/Qwen3.5-4B (ViT + patch merger + decoder de lenguaje); detalles internos no disponibles |
| Parametros totales | ~4B (según nombre del modelo y model card) |
| Parametros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | nod (northern thai / kam mueang), th (tailandés), pi (pali), en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 9.4 GB), más adaptador LoRA en `lora_adapter/` |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B, un modelo multimodal de ~4B parámetros con encoder visual ViT, patch merger y decoder de lenguaje. El ajuste se realizó con LoRA de rango completo en todas las capas lineales (`all-linear`) cubriendo ViT, patch merger y decoder, y posteriormente se fusionó en pesos bfloat16 independientes. La resolución visual está precalibrada en `preprocessor_config.json`.

Los datos de entrenamiento provienen del dataset `themes12/Pappim-Lanna`, un corpus de 34 volúmenes históricos con anotaciones de líneas verificadas por humanos. La evaluación se hizo sobre 373 líneas verificadas (16.874 caracteres diplomáticos) de 8 libros con dos familias tipográficas (1906 y 1954) y condiciones de escaneo nítidas, densas y de microfilm. No se detalla el número de tokens de entrenamiento ni si hubo RLHF/DPO.

La innovación técnica principal es la salida dual en una sola pasada: primero se emite la transcripción diplomática y después la normalizada, de modo que la primera actúa como cadena de razonamiento visual para la segunda. El modelo garantiza un 100% de validez gramatical C-M-V-T-F en la salida normalizada según la model card.

## Capacidades
- OCR de líneas de texto impreso histórico en escritura tai tham (lanna) con transcripción diplomática 1:1.
- Normalización canónica a Unicode Tai Tham con orden C-M-V-T-F y forma NFC.
- Salida dual en una sola pasada (diplomatic + normalized) como razonamiento visual encadenado.
- Procesamiento de imágenes de página o línea (pipeline image-text-to-text).
- Comprensión de tailandés, northern thai (kam mueang), pali e inglés en el dominio documental.
- Conversacional según los tags del repositorio, aunque la model card no detalla el formato de diálogo.
- No se documentan tool calling, function calling, capacidades de agente ni modo thinking.

## Casos de uso
- Digitalización patrimonial de libros lanna: digitalizar volúmenes impresos entre 1896 y 1964 en tipografía de plomo, obteniendo transcripción diplomática para preservación y normalizada para búsqueda, gracias a la salida dual en una pasada.
- Creación de corpus de entrenamiento para OCR: usar la salida diplomática como etiqueta de referencia fiel al glifo para entrenar modelos posteriores o validar anotaciones humanas.
- Lectura de microfilm y escaneos degradados: el modelo se entrenó y evaluó con condiciones de microfilm (CER estricto del 3,06% en el libro de periódico en microfilm), lo que lo hace adecuado para archivos con calidad irregular.
- Investigación filológica y lingüística: separar la forma histórica del glifo (diplomatic) de la forma normalizada permite estudiar variantes ortográficas y evolución de la escritura tai tham.
- Indexación y búsqueda en bibliotecas digitales: la salida normalizada con 100% de validez gramatical C-M-V-T-F permite indexar texto lanna en sistemas de búsqueda modernos.
- Visor interactivo de colecciones: integración en aplicaciones web tipo el lector interactivo del autor (pappim-lanna.t3m.dev) para mostrar escaneos con resaltado de cajas y transcripción alineada.
- Procesamiento de diccionarios bilingües históricos: la model card reporta un 80% de coincidencia exacta de entrada en el English-Lao Dictionary (1906), útil para extraer entradas de diccionarios impresos.

## Benchmarks y rendimiento

Evaluación con cero solapamiento de páginas sobre `themes12/Pappim-Lanna` (config `benchmark`, 373 líneas verificadas, 16.874 caracteres diplomáticos, 8 libros, tipografías 1906 y 1954):

| Categoría | Subconjunto | Métrica | Pappim ROVER | Pappim-Qwen3.8-27B | Pappim-Qwen3.5-4B | Pappim-Typhoon2-2B | Pappim-Ministral3-3B |
|---|---|---|---|---|---|---|---|
| Global (373 líneas) | Pappim-Bench Extended | Diplomatic Char Acc (%) | 96,32 | 94,94 | 94,84 | 94,59 | 94,26 |
| Global | Pappim-Bench Extended | Strict Dip CER (%) | 3,68 | 5,06 | 5,16 | 5,41 | 5,74 |
| Global | Pappim-Bench Extended | Equiv Norm CER (%) | 4,10 | 5,36 | 5,60 | 5,92 | 6,19 |
| Global | Pappim-Bench Extended | Exact Line Match (%) | 38,87 | 30,83 | 31,37 | 29,22 | 26,54 |
| Global | Pappim-Bench Extended | Valid C-M-V-T-F (%) | 100,0 | 100,0 | 100,0 | 100,0 | 100,0 |
| Core-74 | Pappim-Bench Core-74 | Diplomatic Char Acc (%) | 94,60 | 94,12 | 93,72 | 93,69 | 93,75 |
| Core-74 | Pappim-Bench Core-74 | Strict Dip CER (%) | 5,40 | 5,88 | 6,28 | 6,31 | 6,25 |
| Core-74 | Pappim-Bench Core-74 | Equiv Norm CER (%) | 5,47 | 5,93 | 6,57 | 6,54 | 6,54 |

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

En el English-Lao Dictionary (1906), Exact Entry Match: ROVER 80,0%, Qwen3.8-27B 72,0%, Qwen3.5-4B 80,0%, Typhoon2-2B 66,0%, Ministral3-3B 66,0%.

## Requisitos de hardware
- VRAM estimada para inferencia: ~9,5 GB en bfloat16 según la model card.
- GPU recomendadas: no se especifican modelos concretos; por los ~9,5 GB en bfloat16 cabe en GPU de consumo de gama alta (RTX 4090, 24 GB) y en GPUs de datacenter como A100/H100. En GPUs con 8-12 GB sería necesario cuantizar (no se publican cuantizaciones GGUF oficiales).
- Cabe en consumer GPU: sí, en tarjetas con al menos ~10-12 GB de VRAM en bfloat16; en tarjetas de 8 GB se requeriría cuantización, no disponible en el repo.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `AutoProcessor` (ejemplo oficial); también se incluye el adaptador LoRA en `lora_adapter/` para inspección o adaptación continua. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Strict Dip CER (%) | Exact Line Match (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Pappim-Qwen3.5-4B | ~4B | OCR lanna tai tham | 5,16 | 31,37 | Apache 2.0 | Hugging Face |
| Pappim-Qwen3.8-27B | 27B | OCR lanna tai tham (flagship) | 5,06 | 30,83 | no disponible | Hugging Face |
| Pappim-Typhoon2-2B | 2B | OCR lanna tai tham (ligero) | 5,41 | 29,22 | no disponible | Hugging Face |
| Pappim-Ministral3-3B | 3B | OCR lanna tai tham (Transformer puro) | 5,74 | 26,54 | no disponible | Hugging Face |
| Pappim ROVER | no disponible | Ensemble / sistema de fusión | 3,68 | 38,87 | no disponible | no disponible como checkpoint público |

El modelo de 4B se sitúa como opción por defecto del autor por su equilibrio precisión/velocidad: supera a Typhoon2-2B y Ministral3-3B en CER global y queda ligeramente por detrás del 27B, con un tamaño 6-7 veces menor.

## Limitaciones y advertencias
- Dominio muy restringido: entrenado específicamente para líneas de texto impreso lanna; su comportamiento fuera de ese dominio (texto general, otras escrituras, imágenes naturales) no está documentado.
- Riesgo de alucinación en glifos degradados o tipografías no vistas: la Exact Line Match global es del 31,37%, por lo que la mayoría de líneas no son exactas aunque el CER sea bajo.
- Sesgo de corpus: los datos cubren 8 libros y dos familias tipográficas (1906 y 1954); el rendimiento en otras imprentas o periodos no se ha evaluado.
- Longitud de contexto no disponible: no se puede garantizar el procesamiento de páginas completas frente a líneas individuales.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B puede tener condiciones adicionales que conviene revisar.
- El alcance del recuento de parámetros no está verificado; el tamaño de pesos y la VRAM deben tomarse como estimaciones de la model card.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/themes12/Pappim-Qwen3.5-4B
- Dataset de entrenamiento y benchmark: https://huggingface.co/datasets/themes12/Pappim-Lanna
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Lector web interactivo: https://pappim-lanna.t3m.dev/
- Catálogo de 34 volúmenes: https://pappim-lanna.t3m.dev/catalog
- Página sobre el proyecto y datasets: https://pappim-lanna.t3m.dev/about
- Modelo hermano 2B: https://huggingface.co/themes12/Pappim-Typhoon2-2B
- Modelo hermano 3B: https://huggingface.co/themes12/Pappim-Ministral3-3B
- Modelo hermano 27B: https://huggingface.co/themes12/Pappim-Qwen3.8-27B
- Adaptador LoRA incluido: https://huggingface.co/themes12/Pappim-Qwen3.5-4B/tree/main/lora_adapter
