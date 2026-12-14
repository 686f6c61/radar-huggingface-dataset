# themes12/Pappim-Qwen3.8-27B

## Resumen

Pappim-Qwen3.8-27B es un modelo vision-lenguaje especializado en OCR de líneas de texto en escritura tai tham (Lanna), el alfabeto histórico empleado en el norte de Tailandia, Laos y zonas del norte de Birmania. Lo desarrolla el usuario themes12 y se construye mediante un fine-tuning LoRA de pila completa sobre Qwen/Qwen3.8-27B, un modelo multimodal de aproximadamente 27.000 millones de parámetros. Su propósito concreto es transcribir documentos impresos con tipos móviles de las imprentas de Chiang Mai entre 1896 y 1964, un corpus escasamente cubierto por los modelos OCR generalistas.

El modelo resuelve un problema de nicho: la lectura automática de libros históricos en tai tham (rango Unicode U+1A20-U+1AAF) que combinan tipografías de plomo, condiciones de escaneado dispares (nítidas, con tinta pesada, microfilm) y una ortografía prenormativa. Para ello emite una salida de doble cabeza en una sola pasada: una transcripción diplomática fiel al glifo original y una normalización canónica moderna en Unicode tai tham con orden C-M-V-T-F y NFC.

Es relevante ahora porque digitaliza patrimonio documental del norte de Tailandia con tasas de acierto de carácter superiores al 94 % en su benchmark interno, y porque se distribuye bajo licencia Apache 2.0 junto con el adaptador LoRA sin fusionar, lo que facilita la inspección y la adaptación a dominios cercanos. El checkpoint forma parte de una familia de cuatro modelos (2B, 3B, 4B y este 27B) con el mismo pipeline de salida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (ViT + patch merger + decodificador de lenguaje), fine-tuning LoRA all-linear |
| Parámetros totales | 27B (según el nombre del modelo y el modelo base Qwen/Qwen3.8-27B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | nod (tai tham / lanna), th, pi, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); incluye adaptador PEFT LoRA en `lora_adapter/` |
| Tamaño del repositorio | 55,8 GB |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.8-27B |
| Dataset de entrenamiento | themes12/Pappim-Lanna |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, una arquitectura multimodal compuesta por un codificador visual ViT, un módulo patch merger y un decodificador de lenguaje. El fine-tuning aplica LoRA de pila completa (`all-linear`) sobre las tres partes (ViT, patch merger y decodificador) y posteriormente fusiona los adaptadores en pesos bfloat16 autónomos. La configuración del preprocesador incluye una resolución visual precalibrada en `preprocessor_config.json`. El repositorio conserva además el checkpoint LoRA en bruto para inspección o adaptación continuada.

El entrenamiento se apoya en el corpus themes12/Pappim-Lanna, que reúne 34 volúmenes históricos digitalizados de imprentas de plomo de Chiang Mai (1892-1964). El benchmark asociado contiene 373 líneas verificadas manualmente (16.874 caracteres diplomáticos) sobre 8 libros, dos familias tipográficas (1906 y 1954) y tres condiciones de escaneado (nítida, tinta pesada, microfilm), con solapamiento de páginas estrictamente nulo respecto al entrenamiento. La innovación técnica destacable es la salida de doble cabeza en una sola pasada: la transcripción diplomática actúa como cadena de pensamiento visual y alimenta la normalización canónica C-M-V-T-F, que alcanza un 100 % de gramática válida según la model card. No se detalla en la información disponible el número de tokens de entrenamiento ni si se emplearon RLHF o DPO.

## Capacidades

- OCR de líneas de texto en escritura tai tham histórica (U+1A20-U+1AAF) sobre imágenes de páginas impresas con tipos móviles.
- Salida dual en una sola pasada: transcripción diplomática 1:1 y normalización canónica moderna en Unicode tai tham (orden C-M-V-T-F, NFC).
- Manejo de múltiples condiciones de escaneado: páginas nítidas, con tinta pesada y microfilm de baja calidad.
- Cobertura de varias familias tipográficas de plomo (evaluado con las de 1906 y 1954).
- Procesamiento de documentos multicolumna (evaluado en un libro de geografía a dos columnas de 1896).
- Comprensión de texto bilingüe histórico, incluido un diccionario inglés-lao de 1906.
- Capacidades multilingües en nod, th, pi y en, heredadas del modelo base y del corpus.
- Soporte de conversación multimodal (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte explícito de tool calling ni de razonamiento multi-paso en la información disponible.

## Casos de uso

- Digitalización de archivos coloniales y misioneros: el modelo transcribe líneas de libros impresos entre 1896 y 1964 con un CER diplomático estricto del 5,06 % en el benchmark, lo que permite convertir catálogos completos en texto buscable sin revisión manual línea a línea.
- Preservación de patrimonio en bibliotecas del norte de Tailandia: dado que la salida normalizada alcanza un 100 % de gramática C-M-V-T-F válida, los textos pueden indexarse directamente en bases de datos Unicode sin postprocesado lingüístico.
- Investigación filológica: la transcripción diplomática preserva la variación ortográfica prenormativa, útil para estudiar la evolución de la imprenta tai tham entre las familias tipográficas de 1906 y 1954.
- Recuperación de prensa histórica en microfilm: el modelo mantiene un CER del 4,11 % en el libro de periódico microfilmado (1906-1926), un escenario donde los OCR genéricos fallan por ruido y bajo contraste.
- Extracción de entradas de diccionarios bilingües: en el diccionario inglés-lao de 1906 logra un 72 % de coincidencia exacta de entrada, adecuado para construir léxicos históricos paralelos.
- Lectura asistida en visores web: integrado en el visor interactivo pappim-lanna.t3m.dev, permite a investigadores comparar el escaneo, las cajas delimitadoras y la transcripción de los 34 volúmenes lado a lado.
- Adaptación a colecciones cercanas: el adaptador LoRA incluido en `lora_adapter/` permite reentrenar sobre nuevas colecciones de escrituras brahámicas del sudeste asiático sin partir de cero.

## Benchmarks y rendimiento

Resultados de la model card sobre Pappim-Bench Extended (373 líneas, sin solapamiento de páginas):

| Categoría | Subconjunto | Métrica | Pappim ROVER | Pappim-Qwen3.8-27B | Pappim-Qwen3.5-4B | Pappim-Typhoon2-2B | Pappim-Ministral3-3B |
|---|---|---|---|---|---|---|---|
| Global (373 líneas) | Extended | Precisión de carácter diplomática (%) | 96,32 | 94,94 | 94,84 | 94,59 | 94,26 |
| Global | Extended | CER diplomático estricto (%) | 3,68 | 5,06 | 5,16 | 5,41 | 5,74 |
| Global | Extended | CER normalizado equivalente (%) | 4,10 | 5,36 | 5,60 | 5,92 | 6,19 |
| Global | Extended | Coincidencia exacta de línea (%) | 38,87 | 30,83 | 31,37 | 29,22 | 26,54 |
| Global | Extended | Gramática C-M-V-T-F válida (%) | 100,0 | 100,0 | 100,0 | 100,0 | 100,0 |
| Núcleo difícil (74 líneas) | Core-74 | Precisión de carácter diplomática (%) | 94,60 | 94,12 | 93,72 | 93,69 | 93,75 |
| Núcleo difícil | Core-74 | CER diplomático estricto (%) | 5,40 | 5,88 | 6,28 | 6,31 | 6,25 |
| Núcleo difícil | Core-74 | CER normalizado equivalente (%) | 5,47 | 5,93 | 6,57 | 6,54 | 6,54 |

Desglose por libro (CER diplomático estricto, %):

| Libro | Pappim ROVER | Qwen3.8-27B | Qwen3.5-4B | Typhoon2-2B | Ministral3-3B |
|---|---|---|---|---|---|
| E-60--01 (prosa dharma, 1932) | 3,85 | 4,20 | 5,50 | 4,46 | 5,50 |
| E-60--02 (derecho civil, c. 1897) | 3,48 | 4,34 | 4,38 | 4,81 | 4,65 |
| E-60--03 (lector lao, 1913) | 4,76 | 5,01 | 6,29 | 6,24 | 6,96 |
| E-60--46 (diccionario inglés-lao, 1906) | 3,56 | 5,93 | 5,34 | 5,64 | 5,04 |
| E-60--48 (cartilla tailandesa del norte, 1952-1954) | 3,50 | 6,80 | 5,02 | 8,04 | 9,28 |
| E-60--49 (código legal lanna, 1950) | 3,45 | 5,21 | 5,06 | 5,39 | 5,10 |
| E-60--55 (geografía a dos columnas, 1896) | 3,99 | 6,36 | 5,40 | 6,19 | 6,03 |
| E-60--59 (periódico en microfilm, 1906-1926) | 3,06 | 4,11 | 4,72 | 4,07 | 4,79 |

La columna Pappim ROVER corresponde a un sistema de fusión de los cuatro modelos, no a un checkpoint individual. El modelo destaca en coincidencia exacta de línea (30,83 %) frente a los modelos pequeños, pero pierde frente a Qwen3.5-4B en varios libros individuales (E-60--46, E-60--48 y E-60--55), un patrón que conviene tener en cuenta al elegir checkpoint por colección.

## Requisitos de hardware

- VRAM estimada: aproximadamente 54 GB en bfloat16, según la model card. La cuantización a 8 bits reduciría el requisito a unos 28-30 GB y a 4 bits a unos 15-16 GB, aunque no se han publicado pesos cuantizados oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para bfloat16 sin sharding. En GPUs de 48 GB (L40S, RTX 6000 Ada) haría falta sharding o cuantización.
- GPU de consumo: no cabe en bfloat16 en ninguna consumer GPU actual. Con cuantización a 4 bits podría intentarse en RTX 4090 (24 GB) o RTX 5090 (32 GB), pero no hay pesos GGUF publicados en la información disponible.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `device_map="auto"` (documentado en la model card). vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER dip. estricto (%) | Coincidencia exacta (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Pappim-Qwen3.8-27B | 27B | no disponible | 5,06 | 30,83 | Apache 2.0 | Hugging Face |
| Pappim-Qwen3.5-4B | 4B | no disponible | 5,16 | 31,37 | no disponible | Hugging Face |
| Pappim-Typhoon2-2B | 2B | no disponible | 5,41 | 29,22 | no disponible | Hugging Face |
| Pappim-Ministral3-3B | 3B | no disponible | 5,74 | 26,54 | no disponible | Hugging Face |

La comparativa relevante es interna a la familia Pappim, ya que no se documentan alternativas públicas de OCR tai tham con benchmarks comparables. El 27B ofrece la mejor precisión de carácter global (94,94 %), pero su ventaja sobre el 4B es de apenas 0,10 puntos porcentuales en esa métrica y de 0,10 puntos de CER, mientras que el 4B supera al 27B en coincidencia exacta de línea (31,37 % frente a 30,83 %) y en varios libros concretos. El sistema de fusión ROVER, que combina los cuatro modelos, supera a cualquiera de ellos por separado.

## Limitaciones y advertencias

- El modelo está especializado en líneas de texto tai tham impresas con tipos de plomo entre 1896 y 1964; su rendimiento fuera de ese dominio (manuscritos, escritura contemporánea, otras escrituras brahámicas) no está documentado.
- El benchmark es interno y pequeño (373 líneas, 8 libros); la varianza por libro es alta, con CER que oscila entre 4,11 % y 6,80 % en el 27B.
- Pierde frente al modelo de 4B en tres de los ocho libros evaluados, lo que sugiere que el tamaño no garantiza mejor resultado en todas las tipografías.
- La coincidencia exacta de línea es baja (30,83 %), por lo que en producción se requiere revisión humana o un sistema de fusión tipo ROVER para obtener transcripciones completas fiables.
- Riesgo de alucinación en glifos poco frecuentes o imágenes degradadas: la salida diplomática puede generar caracteres plausibles pero incorrectos, especialmente en microfilm con bajo contraste.
- Sesgos del corpus: procede de imprentas de Chiang Mai y de misioneros, por lo que puede infrarrepresentar variantes regionales de tai tham de Laos o Birmania.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los derechos de los materiales fuente del dataset themes12/Pappim-Lanna antes de redistribuir transcripciones.
- El requisito de ~54 GB de VRAM en bfloat16 limita el despliegue a hardware de centro de datos; no hay pesos cuantizados oficiales publicados.
- No se documentan la longitud de contexto, los detalles de entrenamiento (tokens, RLHF/DPO) ni el soporte de tool calling, lo que dificulta planificar integraciones agénticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/themes12/Pappim-Qwen3.8-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset del corpus: https://huggingface.co/datasets/themes12/Pappim-Lanna
- Adaptador LoRA incluido: https://huggingface.co/themes12/Pappim-Qwen3.8-27B/tree/main/lora_adapter
- Visor web interactivo: https://pappim-lanna.t3m.dev/
- Catálogo de 34 volúmenes: https://pappim-lanna.t3m.dev/catalog
- Página sobre el proyecto y datasets: https://pappim-lanna.t3m.dev/about
- Modelo hermano 4B: https://huggingface.co/themes12/Pappim-Qwen3.5-4B
- Modelo hermano 2B: https://huggingface.co/themes12/Pappim-Typhoon2-2B
- Modelo hermano 3B: https://huggingface.co/themes12/Pappim-Ministral3-3B
