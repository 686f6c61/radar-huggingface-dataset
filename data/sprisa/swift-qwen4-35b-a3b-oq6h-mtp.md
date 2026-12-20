# sprisa/Swift-Qwen4-35B-A3B-oQ6h-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ6h-mtp es una cuantización de 6 bits en formato oQh trellis (versión 2) del modelo ukisai/Swift-Qwen4-35B-A3B, una variante ajustada (fine-tune) orientada al razonamiento eficiente del Qwen4-35B-A3B de Qwen. La publica el usuario sprisa y está pensada para ejecutarse en Apple Silicon mediante la librería MLX y, específicamente, el runtime oMLX 0.8.6rc2 o superior, ya que los formatos oQh no son cargables por mlx-lm ni mlx-vlm.

El paquete incluye el modelo de lenguaje, el codificador de visión, la tabla de embeddings n-gram y la cabeza de predicción multi-token (MTP), lo que permite usar Lightning MTP en oMLX. La cuantización reduce el modelo a 48,5 GB en disco (frente a los 105,1 GiB del BF16 de referencia) con una divergencia KL media de 0,026 respecto al original, lo que la sitúa como una opción intermedia entre las variantes oQ8e (mayor fidelidad, mayor tamaño) y oQ3h (menor tamaño, mayor deriva).

Es relevante porque demuestra que es posible ejecutar un MoE de 35B parámetros totales con capacidad de visión y razonamiento en equipos Apple de memoria unificada alta (96 GB en las mediciones del autor), con un compromiso controlado de calidad y con la posibilidad de descargar a SSD la tabla n-gram de 17,9 GB para bajar el consumo en memoria a 30,1 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con codificador de visión y cabeza MTP |
| Parámetros totales | 35B (según el nombre del modelo; recuento sin verificar) |
| Parámetros activos | A3B (aproximadamente 3B activos, según el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | oQ6h (6 bits, precisión alta, formato oQh trellis v2); cabeza MTP en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato oQh trellis v2 para MLX/oMLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con aproximadamente 35B parámetros totales y unos 3B activos por token. Sobre esa base, UkisAI aplicó un fine-tune orientado a un razonamiento más eficiente en tokens (reasoning-efficient). El paquete cuantizado conserva el modelo de lenguaje, el codificador de visión (pipeline image-text-to-text), una tabla de embeddings n-gram de 17,9 GB y la cabeza de predicción multi-token (MTP) que habilita la decodificación especulativa Lightning MTP en oMLX. La cabeza MTP se mantiene en 8 bits y, según el autor, Swift no modifica la del modelo base, por lo que la tasa de aceptación del draft puede ser algo inferior a la del original.

La cuantización se realizó con el cuantizador oQ de oMLX v0.8.6rc2 en nivel oQ6 y precisión oQh (alta precisión). La matriz de sensibilidad se midió sobre ukisai/Swift-Qwen4-35B-A3B-MLX-8bit, una copia cuantizada del mismo fine-tune, de modo que el plan de bits sigue los pesos de Swift y no los del modelo base. La calibración usó la matriz de importancia oQe del conjunto oqe_code_multilingual, con 384 muestras de 512 tokens; durante la calibración estuvieron activos 31.473 de los 31.488 expertos enrutados (99,95%). El plan de bits promueve a 8 bits los bloques MoE completos de las capas 13, 17, 21, 22, 23, 25 y 26, a diferencia de una cuantización oQ6h del modelo base, que promueve las capas 17, 22, 23, 25, 26, 33 y 36. El informe completo de calibración se distribuye como `oq_imatrix_report.json`.

## Capacidades

- Generación de texto y razonamiento con modo de esfuerzo configurable (la evaluación usa `xhigh` reasoning effort).
- Procesamiento de imagen y texto (image-text-to-text) mediante el codificador de visión incluido.
- Generación de código y matemáticas, con calibración específica sobre un conjunto multilingüe de código.
- Decodificación especulativa mediante cabeza MTP (Lightning MTP en oMLX).
- Embeddings n-gram con posibilidad de mantener la tabla en SSD (SSD N-gram Offload) para reducir el uso de memoria.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente de razonamiento local en Apple Silicon: el modelo puede ejecutarse en un Mac con memoria unificada de 96 GB (30,1 GB de pesos con SSD N-gram Offload activado) para tareas de razonamiento complejo con esfuerzo alto, manteniendo los datos en el dispositivo.
- Análisis de documentos con imágenes: al incluir codificador de visión, puede procesar capturas, diagramas o páginas escaneadas junto con texto para extraer información estructurada o responder preguntas sobre el contenido.
- Generación y revisión de código en local: la calibración sobre un conjunto multilingüe de código y la evaluación en GPQA-Diamond lo hacen adecuado para asistencia de programación en entornos sin conexión a la nube.
- Evaluación de modelos y experimentación en investigación: el paquete incluye el informe de calibración y métricas de deriva KL frente a BF16, lo que facilita reproducir estudios de cuantización y comparar variantes oQ6h, oQ3h y oQ8e.
- Despliegue con restricciones de memoria: con SSD N-gram Offload activado, los pesos bajan a 30,1 GB, permitiendo ejecutar el modelo en equipos donde la variante sin offload (48,1 GB) no cabría junto con la caché KV.
- Prototipado de pipelines multimodales: el pipeline image-text-to-text permite construir demos de pregunta-respuesta sobre imágenes o de descripción automática sin depender de servicios externos.
- Inferencia acelerada con decodificación especulativa: la cabeza MTP incluida permite reducir la latencia de generación en oMLX mediante Lightning MTP, útil en aplicaciones interactivas.

## Benchmarks y rendimiento

Resultados en GPQA-Diamond (harness de UkisAI, `xhigh` reasoning effort, temperatura 1.0, top_p 0.95, top_k 20, límite de 100k tokens de salida). Las variantes de sprisa se evaluaron con una sola semilla (198 preguntas, error estándar aproximado de ±2,5 puntos); el resto son resultados publicados de UkisAI con 5 semillas.

| Cuantización | Tamaño | GPQA-Diamond | Tokens medios | Tokens mediana |
|---|---|---|---|---|
| sprisa oQ6h-ngram (1 semilla) | 66,7 GiB | 87,88% | 5.627 | 1.191 |
| BF16 (referencia, 5 semillas) | 105,1 GiB | 87,17% | 5.702 | 980 |
| sprisa oQ8e (1 semilla) | 57,8 GiB | 86,36% | 5.369 | 1.140 |
| GGUF Q8_0 (5 semillas) | 55,9 GiB | 85,96% | 5.650 | 1.026 |
| Este modelo, oQ6h (1 semilla) | 45,2 GiB | 85,86% | 6.254 | 967 |
| GGUF Q4_K_M (5 semillas) | 33,6 GiB | 83,94% | 5.903 | 1.043 |

Tres de las 198 respuestas alcanzaron el límite de 100k tokens de salida y se contabilizan como incorrectas, lo que eleva la media de tokens; sin ellas la media sería de unos 4.800 tokens. La mediana, que esas tres respuestas no alteran, coincide con la de BF16. El autor indica que las tres puntuaciones de sprisa están dentro del ruido entre sí y respecto a BF16.

Deriva respecto a BF16 (KL forzado por profesor sobre 32.768 tokens reservados: 8 archivos de la biblioteca estándar de Python y 8 artículos de test de WikiText-2, 2.048 tokens cada uno, ninguno en los datos de calibración de oQ; perplejidad de BF16 en este texto: 2,971):

| Build | Tamaño en disco | KL media, código | KL media, prosa | KL media, total | KL p99 |
|---|---|---|---|---|---|
| oQ8e | 62,1 GB | no disponible en el extracto | no disponible en el extracto | 0,023 | no disponible en el extracto |
| oQ6h-ngram | 71,6 GB | no disponible en el extracto | no disponible en el extracto | 0,024 | no disponible en el extracto |
| oQ6h (este modelo) | 48,5 GB | no disponible en el extracto | no disponible en el extracto | 0,026 | no disponible en el extracto |
| oQ3h-ngram | 59,0 GB | no disponible en el extracto | no disponible en el extracto | 0,089 | no disponible en el extracto |
| oQ3h | 30,9 GB | no disponible en el extracto | no disponible en el extracto | 0,097 | no disponible en el extracto |

## Requisitos de hardware

- Memoria de pesos medida en oMLX: 30,1 GB con SSD N-gram Offload activado y 48,1 GB con el offload desactivado. La caché KV y los búferes de ejecución se suman a estas cifras.
- La tabla n-gram ocupa 17,9 GB y puede permanecer en SSD con la opción SSD N-gram Offload de oMLX, que lee solo las filas necesarias por token.
- Equipo de referencia del autor: Apple M5 Ultra con 96 GB de memoria unificada.
- GPU recomendadas: no disponible en la información proporcionada (el formato oQh trellis v2 está orientado a MLX/oMLX sobre Apple Silicon; no se documenta compatibilidad con GPU NVIDIA).
- Compatibilidad con GPU de consumo: no disponible; el modelo requiere oMLX 0.8.6rc2 o superior y no puede cargarse con mlx-lm ni mlx-vlm.
- Opciones de despliegue: oMLX 0.8.6rc2 o superior con Trust Remote Code activado (el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño en disco | Memoria con offload | Deriva KL frente a BF16 | GPQA-Diamond | Licencia | Runtime |
|---|---|---|---|---|---|---|
| sprisa oQ8e-mtp | 62,1 GB | 38,1 GB | 0,023 | 86,36% (1 semilla) | Apache 2.0 | MLX estándar |
| sprisa oQ6h-ngram-mtp | 71,6 GB | 30,1 GB | 0,024 | 87,88% (1 semilla) | Apache 2.0 | oMLX 0.8.6rc2+ |
| sprisa oQ6h-mtp (este modelo) | 48,5 GB | 30,1 GB | 0,026 | 85,86% (1 semilla) | Apache 2.0 | oMLX 0.8.6rc2+ |
| sprisa oQ3h-ngram-mtp | 59,0 GB | 17,8 GB | 0,089 | no disponible | Apache 2.0 | oMLX 0.8.6rc2+ |
| sprisa oQ3h-mtp | 30,9 GB | 17,8 GB | 0,097 | no disponible | Apache 2.0 | oMLX 0.8.6rc2+ |
| GGUF Q8_0 (referencia del autor) | 55,9 GiB | no disponible | no disponible | 85,96% (5 semillas) | no disponible | no disponible |
| GGUF Q4_K_M (referencia del autor) | 33,6 GiB | no disponible | no disponible | 83,94% (5 semillas) | no disponible | no disponible |

El autor recomienda oQ6h-ngram cuando se usa SSD N-gram Offload (misma memoria que este modelo y un 7% menos de deriva), oQ3h-ngram si la memoria es escasa (17,8 GB con offload, pero unas 3,7 veces más deriva que oQ6h-ngram) y oQ8e si se necesita ejecutar fuera de oMLX o minimizar la deriva.

## Limitaciones y advertencias

- Requiere oMLX 0.8.6rc2 o superior; mlx-lm, mlx-vlm y versiones anteriores de oMLX no pueden cargarlo.
- Requiere activar Trust Remote Code: el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio, lo que implica revisar dicho código antes de usarlo en producción.
- La cabeza MTP proviene sin cambios del modelo base, por lo que la tasa de aceptación del draft puede ser inferior a la del original.
- Las puntuaciones de GPQA-Diamond de este modelo se obtuvieron con una sola semilla (error estándar aproximado de ±2,5 puntos), por lo que no son directamente comparables con las medias de 5 semillas.
- Tres respuestas alcanzaron el límite de 100k tokens de salida en la evaluación y se contabilizaron como incorrectas, lo que indica riesgo de generaciones muy largas con esfuerzo de razonamiento alto.
- La deriva KL frente a BF16 es de 0,026 de media, superior a la de oQ8e (0,023) y oQ6h-ngram (0,024).
- Sesgos conocidos, riesgo de alucinación e idiomas soportados: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y las atribuciones correspondientes.
- El recuento de parámetros de 35B y los 3B activos proceden del nombre del modelo y están marcados como no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ6h-mtp
- Modelo base (fine-tune): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQ8e: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ8e-mtp
- Variante oQ6h-ngram: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ6h-ngram-mtp
- Variante oQ3h-ngram: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ3h-ngram-mtp
- Variante oQ3h: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ3h-mtp
- Copia MLX 8-bit usada para medir sensibilidad: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-8bit
- Runtime oMLX: https://github.com/jundot/omlx
- Harness de evaluación de UkisAI: https://github.com/UkisAI/Benchmark_configs
