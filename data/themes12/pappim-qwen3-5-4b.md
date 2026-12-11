# themes12/Pappim-Qwen3.5-4B

## Resumen

Pappim-Qwen3.5-4B es un modelo de visión-lenguaje especializado en OCR de documentos históricos impresos en escritura Tai Tham (Lanna), un sistema de escritura del norte de Tailandia que se usó en libros impresos con tipos móviles de plomo entre 1896 y 1964. Lo desarrolla el usuario themes12 y se construye mediante un fine-tuning LoRA de espectro completo sobre Qwen/Qwen3.5-4B, un modelo base multimodal de 4B parámetros. El resultado es un checkpoint de 4.539.265.536 parámetros con licencia Apache 2.0.

El modelo resuelve un problema muy concreto: la transcripción fiable de líneas de texto en escritura Tai Tham (rango Unicode U+1A20–U+1AAF) procedentes de libros impresos antiguos, incluyendo escaneos de calidad irregular y microfilm. Su innovación principal es una salida de doble cabeza en una sola pasada: por cada imagen de línea emite una transcripción diplomática (1:1 con los glifos originales) y una transcripción normalizada en Unicode moderno con la gramática canónica C-M-V-T-F.

Es relevante porque combina OCR histórico, normalización lingüística y un formato de salida estructurado y validable, con una tasa de gramática válida del 100 % reportada por el autor. Está pensado como modelo por defecto de la familia Pappim, equilibrando precisión y velocidad frente a las variantes de 2B, 3B y 27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-4B); ViT + patch merger + decodificador de lenguaje, fine-tuning LoRA all-linear fusionado |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; se incluye adaptador LoRA en `lora_adapter/`) |
| Idiomas soportados | nod (tai del norte), th (tailandés), pi (pali), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); adaptador PEFT LoRA incluido |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un vision-language model con codificador visual ViT, un módulo de fusión de parches (patch merger) y un decodificador de lenguaje. Sobre esa base se aplica un fine-tuning LoRA de tipo `all-linear` que cubre las tres partes (ViT, patch merger y decodificador), y los pesos resultantes se fusionan en un checkpoint standalone en bfloat16. La resolución visual está precalibrada en `preprocessor_config.json`.

El entrenamiento se realiza sobre el dataset themes12/Pappim-Lanna, orientado a líneas de libros impresos históricos en Tai Tham. La salida se estructura en dos cabezas generadas en una sola pasada: una transcripción diplomática que actúa como cadena de pensamiento visual y una normalización canónica en Unicode Tai Tham con orden C-M-V-T-F y normalización NFC. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- OCR de líneas de texto en escritura Tai Tham (Lanna) sobre imágenes de libros impresos históricos.
- Salida dual en una sola pasada: transcripción diplomática y normalización Unicode canónica C-M-V-T-F.
- Manejo de distintas familias tipográficas de plomo (se citan 1906 y 1954) y de condiciones de escaneo diversas (nítidas, con tinta pesada, microfilm).
- Procesamiento de documentos de varias columnas y de diccionarios bilingües (se evalúa un diccionario inglés-lao de 1906).
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text).
- Conversación multimodal mediante plantilla de chat de Qwen, con opción de desactivar el modo de razonamiento (`enable_thinking=False`).
- Cobertura lingüística de tai del norte, tailandés, pali e inglés.
- No se documentan en la información disponible capacidades de tool calling, function calling ni razonamiento multi-paso más allá de la cadena diplomática.

## Casos de uso

- Digitalización de fondos bibliográficos: procesar página a página los libros impresos en Lanna entre 1896 y 1964 para generar transcripciones diplomáticas y normalizadas que alimenten un repositorio digital con texto buscable.
- Preservación de patrimonio documental: convertir microfilm de periódicos históricos (se evalúa un caso de 1906-1926) en texto Unicode Tai Tham utilizable por herramientas modernas, reduciendo la dependencia de transcriptores manuales.
- Corpus lingüísticos para investigación: producir pares diplomático/normalizado que permitan estudiar la evolución tipográfica y ortográfica del Tai Tham impreso, gracias a la separación explícita de ambas capas.
- Enriquecimiento de catálogos de biblioteca: extraer entradas y líneas de diccionarios y manuales bilingües (por ejemplo, el diccionario inglés-lao de 1906) para crear índices y metadatos estructurados.
- Digitalización de textos legales y religiosos: transcribir códigos legales de 1950 o textos de dharma de 1932 con una tasa de error de carácter baja reportada (CER diplomático estricto en torno al 3-5 % según el libro).
- Herramienta de apoyo a editores y filólogos: integrar el modelo en un flujo de revisión humana donde la salida normalizada válida al 100 % sirva como borrador y la diplomática como referencia para la verificación.
- Procesamiento por lotes en pipelines de digitalización: al ser un modelo de 4B con aproximadamente 9,5 GB de VRAM en bfloat16, puede desplegarse en una GPU de gama alta de consumo para recortes de línea a gran escala.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto Pappim-Bench (373 líneas verificadas manualmente, sin solapamiento de páginas):

| Categoria | Metrica | Pappim ROVER | Qwen3.8-27B | Qwen3.5-4B (este) | Typhoon2-2B | Ministral3-3B |
|---|---|---|---|---|---|---|
| Global (373 lineas) | Precision de caracter diplomatico (%) | 96,32 | 94,94 | 94,84 | 94,59 | 94,26 |
| Global (373 lineas) | CER diplomatico estricto (%) | 3,68 | 5,06 | 5,16 | 5,41 | 5,74 |
| Global (373 lineas) | CER normalizado equivalente (%) | 4,10 | 5,36 | 5,60 | 5,92 | 6,19 |
| Global (373 lineas) | Coincidencia exacta de linea (%) | 38,87 | 30,83 | 31,37 | 29,22 | 26,54 |
| Global (373 lineas) | Gramatica C-M-V-T-F valida (%) | 100,0 | 100,0 | 100,0 | 100,0 | 100,0 |
| Core-74 (74 lineas) | CER diplomatico estricto (%) | 5,40 | 5,88 | 6,28 | 6,31 | 6,25 |
| Core-74 (74 lineas) | CER normalizado equivalente (%) | 5,47 | 5,93 | 6,57 | 6,54 | 6,54 |

Desglose por libro (CER diplomático estricto, este checkpoint frente a la variante de 27B):

| Libro | Pappim ROVER | Qwen3.8-27B | Qwen3.5-4B (este) |
|---|---|---|---|
| E-60--01 Dharma Prose (1932) | 3,85 | 4,20 | 5,50 |
| E-60--02 Civil Law Lecture (c. 1897) | 3,48 | 4,34 | 4,38 |
| E-60--03 Lao Second Reader (1913) | 4,76 | 5,01 | 6,29 |
| E-60--46 English-Lao Dictionary (1906) | 3,56 | 5,93 | 5,34 |
| E-60--48 Northern Thai Primer (1952-1954) | 3,50 | 6,80 | 5,02 |
| E-60--49 Lanna Legal Code (1950) | 3,45 | 5,21 | 5,06 |
| E-60--55 Two-Column Geography (1896) | 3,99 | 6,36 | 5,40 |
| E-60--59 Microfilm Newspaper (1913) | 3,06 | 4,11 | 4,72 |

En el diccionario inglés-lao de 1906, este checkpoint alcanza un 80,0 % de coincidencia exacta de entrada, igualando a ROVER y por encima del 72,0 % de la variante de 27B.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9,5 GB en bfloat16 según la model card; el repo ocupa 9,4 GB.
- GPU recomendadas: A100 o H100 para despliegue en producción y procesamiento por lotes; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en una sola tarjeta.
- GPU de consumo: cabe en tarjetas de 16 GB o más en bfloat16; en tarjetas de 12 GB requeriría cuantización (no se publican pesos cuantizados en la información disponible).
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `AutoProcessor`, `device_map="auto"` y `torch.bfloat16`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER dip. estricto (%) | Coincidencia exacta (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Pappim-Qwen3.5-4B | 4,54B | no disponible | 5,16 | 31,37 | Apache 2.0 | Hugging Face |
| Pappim-Qwen3.8-27B | 27B (aprox.) | no disponible | 5,06 | 30,83 | no disponible | Hugging Face |
| Pappim-Typhoon2-2B | 2B (aprox.) | no disponible | 5,41 | 29,22 | no disponible | Hugging Face |
| Pappim-Ministral3-3B | 3B (aprox.) | no disponible | 5,74 | 26,54 | no disponible | Hugging Face |

Dentro de la familia Pappim, este checkpoint de 4B ofrece un CER diplomático estricto de 5,16 %, ligeramente por encima del 27B (5,06 %) pero con mejor coincidencia exacta de línea (31,37 % frente a 30,83 %) y un coste de cómputo mucho menor. Frente a las variantes de 2B y 3B, mejora en ambas métricas. No se dispone de datos de benchmarks de modelos OCR genéricos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en líneas de texto Tai Tham impresas; su rendimiento en otros dominios, escrituras o documentos manuscritos no está documentado.
- La evaluación se limita a 373 líneas de 8 libros; el conjunto es pequeño y puede no representar toda la variabilidad tipográfica y de escaneo existente.
- Riesgo de alucinación en glifos ambiguos o degradados; la coincidencia exacta de línea es del 31,37 %, por lo que se recomienda revisión humana en flujos de producción.
- La salida normalizada válida al 100 % garantiza el formato gramatical, no necesariamente la corrección semántica del contenido transcrito.
- El contexto máximo, los sesgos lingüísticos y el comportamiento en idiomas distintos de nod, th, pi y en no están documentados.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales que conviene verificar antes de un despliegue comercial.
- No se publican pesos cuantizados ni integraciones con motores de inferencia de alto rendimiento, lo que limita el despliegue optimizado.
- El checkpoint se publicó en diciembre de 2026 con muy pocas descargas (9) y sin likes, por lo que su validación por la comunidad es aún inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/themes12/Pappim-Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/themes12/Pappim-Lanna
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 27B: https://huggingface.co/themes12/Pappim-Qwen3.8-27B
- Variante 2B: https://huggingface.co/themes12/Pappim-Typhoon2-2B
- Variante 3B: https://huggingface.co/themes12/Pappim-Ministral3-3B
- Adaptador LoRA incluido: https://huggingface.co/themes12/Pappim-Qwen3.5-4B/tree/main/lora_adapter
