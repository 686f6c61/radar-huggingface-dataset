# paulccg/Muse-Glimmer-1.5-30B-mmproj-GGUF

## Resumen

Muse-Glimmer-1.5-30B-mmproj-GGUF es un repositorio de cuantizaciones GGUF del proyector multimodal (mmproj) de Muse Glimmer 1.5 30B, un modelo multimodal de 30.000 millones de parámetros de meta-models. Lo publica el usuario paulccg el 23 de diciembre de 2026, con una actualización al día siguiente. El repositorio no contiene el modelo de lenguaje completo, sino únicamente el codificador visual y el proyector necesarios para añadir entrada de imagen a una cuantización de texto GGUF ya existente de Muse Glimmer 1.5 30B.

El objetivo es reducir el coste en disco y en memoria que exige el componente visual en llama.cpp. El autor ofrece dos variantes cuantizadas a IQ4_XS: Compact, de 953,67 MiB, que reduce la descarga del mmproj original de Meta (1.587,19 MiB) a menos de 1 GB, y Wide, de 1.023,98 MiB, que añade unos 70 MiB y evita la cuantización Q3_K para conservar más fidelidad en las características de imagen. Con un límite de 256 tokens de imagen, llama.cpp planifica 1.013 MiB (Compact) y 1.084 MiB (Wide) para pesos y búferes del codificador visual.

Ambos archivos son experimentales. Según el autor, Wide mantuvo características de imagen más cercanas a BF16 que Compact en cuatro imágenes de prueba, y la versión INT4 original de Meta fue la más cercana. El pipeline declarado es image-feature-extraction, la licencia es Apache 2.0 y el repositorio ocupa 2,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector multimodal (codificador visual más proyector) para llama.cpp; arquitectura del modelo de lenguaje base no disponible |
| Parametros totales | 30B en el modelo base (Muse-Glimmer-1.5-30B); parámetros del mmproj no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no especificada para el modelo base; ejemplos de llama.cpp con `-c 4096` |
| Tipos de cuantizacion | IQ4_XS (variantes Compact y Wide); el modelo base tiene cuantizaciones IQ3_XXS, Q4_K_M, Q8_0, BF16, INT4 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivos `mmproj-*.gguf` para llama.cpp) |

## Arquitectura y entrenamiento

El repositorio distribuye únicamente el archivo mmproj, que contiene el codificador visual y el proyector que traduce las características de imagen al espacio de tokens del modelo de lenguaje. No se proporcionan detalles sobre la arquitectura interna del codificador visual (familia, número de capas o resolución de entrada), ni sobre el proyector. El modelo de lenguaje base es Muse-Glimmer-1.5-30B de meta-models, del que el autor indica que el archivo Compact reduce la descarga de 1,66 GB a algo menos de 1 GB y que la variante Wide evita Q3_K para preservar mejor las características de imagen.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO del modelo base ni del mmproj. El modelo base dispone de un modelo draft DFlash-2 de Meta que puede combinarse con las cuantizaciones de texto en llama.cpp, pero no se dan detalles sobre su funcionamiento. El autor documenta que las estimaciones de memoria corresponden al backend CPU de llama.cpp b13638 con Flash Attention, sin medir VRAM máxima ni probar CUDA.

## Capacidades

- Entrada de imagen en llama.cpp: el mmproj habilita entrada visual cuando se combina con una cuantización de texto GGUF de Muse Glimmer 1.5 30B.
- Extracción de características de imagen (pipeline declarado como image-feature-extraction).
- Comprensión de gráficos y diagramas: el autor usa ChartQA para evaluar la fidelidad de las respuestas.
- Límite configurable de tokens de imagen (>256 o 1.024 tokens) para ajustar memoria frente a legibilidad de texto pequeño.
- Ajuste de memoria: el autor indica que Compact reduce el pico de memoria del servidor en 633 MiB frente a la variante INT4 de Meta en su ejecución de prueba.
- Soporte de decodificación greedy frente a otros modos no especificado en la información disponible.
- No se indica soporte de tool calling, agentes, thinking mode, audio ni capacidades multilingües específicas.

## Casos de uso

- Despliegue de un modelo multimodal local con llama.cpp en equipos con memoria limitada: el archivo Compact de 953,67 MiB permite añadir visión a una cuantización IQ3_XXS del modelo de texto sin superar 1 GB adicionales de pesos y búferes.
- Análisis de gráficos y preguntas sobre charts en entorno local: el autor evaluó el flujo con las 100 preguntas de ChartQA, con respuestas exactas cercanas a las de la versión INT4 de Meta.
- Extracción de características visuales en pipelines de preprocesado: el pipeline declarado, image-feature-extraction, encaja con tareas de indexado o embedding de imágenes antes de otro modelo.
- Revisión de documentos con texto pequeño y diagramas en servidores CPU: usando llama-server con `--image-max-tokens 256`, Compact o Wide pueden procesar imágenes con un presupuesto de memoria planificado de 1.013-1.084 MiB.
- Prototipado de aplicaciones multimodal con presupuesto de RAM ajustado: la tabla del autor indica que un servidor llama.cpp con Compact y 256 tokens de imagen requiere 1.013 MiB para el componente visual, frente a 1.647 MiB con INT4 o 3.734 MiB con BF16.
- Integración en un entorno de servidor HTTP compartido: el ejemplo del autor expone `llama-server` en `127.0.0.1:8080` con opciones para desactivar la offload de mmproj y fijar la caché, adecuado para equipos con GPU limitada o sin CUDA.

## Benchmarks y rendimiento

El autor publica una evaluación propia con 100 preguntas de ChartQA (50 humanas y 50 de máquina sobre 99 gráficos), usando el modelo de texto IQ3_XXS de Magnitude, llama.cpp b13638 en CPU, límite de 256 tokens de imagen y decodificación greedy:

| Archivo de vision | Exactas /100 | Relajadas /100 | Misma respuesta que INT4 de Meta | Alcanza limite 64 tokens |
|---|---:|---:|---:|---:|
| Meta INT4 | 54 | 59 | 100 | 1 |
| Compact | 54 | 61 | 91 | 1 |
| Wide | 54 | 61 | 92 | 1 |
| Unsloth BF16 | 54 | 61 | 89 | 2 |
| Unsloth Q8_0 | 52 | 59 | 92 | 1 |
| Unsloth Q4_K_M | 54 | 59 | 98 | 1 |

La puntuación relajada acepta valores dentro del 5 % de un objetivo no nulo. Según el autor, Compact cambió nueve respuestas respecto a INT4 de Meta: acertó dos que INT4 falló y falló dos que INT4 acertó. El propio autor advierte que una muestra de 100 preguntas no basta para establecer un ranking.

Memoria planificada en CPU con Flash Attention (llama.cpp b13638), en MiB:

| Archivo de vision | Tamano en disco | Plan CPU con 256 tokens | Plan CPU con 1.024 tokens |
|---|---:|---:|---:|
| Compact | 953,67 MiB | 1.013 MiB | 1.216 MiB |
| Wide | 1.023,98 MiB | 1.084 MiB | 1.286 MiB |
| Meta INT4 | 1.587,19 MiB | 1.647 MiB | 1.850 MiB |
| Unsloth Q4_K_M | 1.587,19 MiB | 1.647 MiB | 1.850 MiB |
| Unsloth Q8_0 | 1.960,08 MiB | 2.020 MiB | 2.222 MiB |
| Unsloth BF16 | 3.674,30 MiB | 3.734 MiB | 3.937 MiB |

No se han publicado benchmarks del modelo de lenguaje base (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria: los planes de memoria del autor son estimaciones de búferes del backend CPU con llama.cpp b13638 y Flash Attention; el pico de VRAM en CUDA no está medido. Para Compact, 1.013 MiB con 256 tokens de imagen y 1.216 MiB con 1.024 tokens; para Wide, 1.084 MiB y 1.286 MiB respectivamente. La memoria del modelo de texto y de su contexto es adicional.
- GPU recomendadas: no disponible. El autor indica que no ha probado CUDA.
- GPU de consumo: no hay datos. El modelo base de 30B requiere, según la cuantización de texto y el contexto elegidos, más memoria que la del componente visual; no se dispone de cifras verificadas.
- Despliegue: llama.cpp b13638 (llama-server) con el archivo mmproj; el ejemplo del autor usa `--no-mmproj-offload`, `-ngl 0`, `-fa on`, `-np 1`, `-ub 128`, `-b 512`, `-c 4096`, `-ctk f16`, `-ctv f16`, `--cache-ram 0`.
- Cuantizaciones de texto compatibles mencionadas: IQ3_XXS de Magnitude y 58 compilaciones adicionales listadas en la herramienta del autor; Meta DFlash-2 como modelo draft opcional.
- Latencia y throughput: no disponibles. El autor indica que el pico de memoria varió 633 MiB al pasar a Compact respecto a INT4 en su ejecución de prueba, pero no ofrece cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros del componente visual | Tamano en disco (mmproj) | Memoria planificada (256 tokens) | Licencia | Notas |
|---|---|---:|---:|---|---|
| Muse-Glimmer-1.5-30B-mmproj Compact (este repo) | no disponible | 953,67 MiB | 1.013 MiB | Apache 2.0 | Experimental; 91/100 respuestas iguales a INT4 de Meta |
| Muse-Glimmer-1.5-30B-mmproj Wide (este repo) | no disponible | 1.023,98 MiB | 1.084 MiB | Apache 2.0 | Experimental; evita Q3_K; 92/100 iguales a INT4 |
| Meta INT4 | no disponible | 1.587,19 MiB | 1.647 MiB | no disponible | Referencia original del autor; 100/100 iguales a sí mismo |
| Unsloth Q4_K_M | no disponible | 1.587,19 MiB | 1.647 MiB | no disponible | Mismo plan de memoria que Meta INT4; 98/100 iguales a INT4 |
| Unsloth BF16 | no disponible | 3.674,30 MiB | 3.734 MiB | no disponible | Mayor tamaño; 89/100 iguales a INT4 |

No se proporcionan modelos comparables de otros fabricantes en la información disponible.

## Limitaciones y advertencias

- El repositorio contiene solo el mmproj: no incluye el modelo de lenguaje. Es imprescindible disponer de una cuantización GGUF de texto de Muse Glimmer 1.5 30B para generar respuestas.
- Variantes experimentales: el autor declara explícitamente que Compact y Wide son experimentales.
- Evaluación limitada: 100 preguntas de ChartQA, decodificación greedy y un único modelo de texto (IQ3_XXS); el autor advierte que dos respuestas de diferencia no establecen un ranking.
- Cambios de respuesta: Compact coincidió con INT4 de Meta en 91 de 100 respuestas; no es posible asumir equivalencia exacta con las cuantizaciones originales.
- Memoria: las cifras son planes de búfer en CPU con llama.cpp b13638; el pico de VRAM en GPU y el rendimiento en CUDA no están medidos.
- Legibilidad: el autor indica que un límite de tokens de imagen menor ahorra memoria pero puede dificultar la lectura de texto pequeño.
- Idiomas: no se especifican idiomas soportados en la información disponible.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Riesgo de alucinación: no se documenta de forma específica; conviene validar las respuestas en tareas sensibles.
- Licencia Apache 2.0: se declara en el repositorio; el uso comercial queda sujeto a los términos de la licencia y a las condiciones del modelo base de meta-models, no detalladas en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/paulccg/Muse-Glimmer-1.5-30B-mmproj-GGUF
- Descarga de Compact (IQ4_XS): https://huggingface.co/paulccg/Muse-Glimmer-1.5-30B-mmproj-GGUF/resolve/main/mmproj-Muse-Glimmer-1.5-30B-Compact-IQ4_XS.gguf
- Descarga de Wide (IQ4_XS): https://huggingface.co/paulccg/Muse-Glimmer-1.5-30B-mmproj-GGUF/resolve/main/mmproj-Muse-Glimmer-1.5-30B-Wide-IQ4_XS.gguf
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Mmproj original INT4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/blob/916bf4e6737f6e99751310a7d4c569f21da516aa/mmproj-Muse-Glimmer-1.5-30B-INT4.gguf
- Cuantización de texto IQ3_XXS de Magnitude: https://huggingface.co/magnitudedev/Muse-Glimmer-1.5-30B-GGUF/tree/a0b873f58bfa56735dbf948ca50f84178e1c7754/IQ3_XXS
- Calculadora de memoria: https://paul-cch.github.io/which-gguf/muse-glimmer/?vision=compact&cap=256
- Comparativa de respuestas: https://paul-cch.github.io/which-gguf/muse-glimmer/#answers
- Release de llama.cpp b13638: https://github.com/ggml-org/llama.cpp/releases/tag/b13638
- Protocolo de evaluación ChartQA: https://github.com/paul-cch/which-gguf/blob/13da2abc0e1fcb5cd7f4c7a0f5c038ef9698c589/tools/glimmer/README.md#paired-chartqa-protocol
- Estudio Q8 y Q4: https://github.com/paul-cch/which-gguf/blob/glimmer-v1.2/tools/glimmer/unsloth.md
- Visor offline y comparaciones: https://github.com/paul-cch/which-gguf/releases/tag/glimmer-v1.2
- Dataset ChartQA: https://huggingface.co/datasets/HuggingFaceM4/ChartQA
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Archivos del repositorio: `memory.csv`, `chartqa.csv`, `answers.json`, `SHA256SUMS`
