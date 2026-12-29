# perennialtech/hayai-ocr-v2.7-supernova-cjk

## Resumen

hayai-ocr-v2.7-supernova-cjk es un ajuste fino (fine-tune) del modelo de visión-lenguaje JustANormalTinkerer/hayai-ocr-v2.7-supernova, orientado específicamente al reconocimiento óptico de caracteres (OCR) en cómics, manga y manhwa en chino (simplificado y tradicional) y coreano, manteniendo la precisión en japonés e inglés. Lo publica perennialtech con licencia Apache 2.0 y un tamaño aproximado de 157 millones de parámetros, con una arquitectura híbrida de codificador visual SigLIP2 NaFlex y un decodificador transformer de 12 capas con atención GQA y vocabulario de 16.004 tokens.

El modelo resuelve un problema muy concreto del sector: el OCR de texto en viñetas de cómic se degrada mucho cuando se mezclan alfabetos CJK, fuentes estilizadas, onomatopeyas y diálogo con caracteres repetidos. Este ajuste hereda la arquitectura y el tokenizador del modelo base sin cambios, y mejora de forma medible la exactitud en chino y coreano (CER del 3,25 % en cómics chinos frente al 20,77 % del modelo base) manteniendo un tamaño pequeño que permite inferencia en GPU de consumo.

Su relevancia ahora es doble: por un lado, demuestra que un modelo de 157 M de parámetros puede superar en exactitud a modelos de más de 800 M en OCR de manga multilingüe; por otro, publica gráficos ONNX en BF16 con KV estática exportables a TensorRT-RTX, orientados a despliegue en producción con latencias y rendimiento por encima de 100 recortes por segundo en una RTX 3080.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Visión-lenguaje: codificador SigLIP2 NaFlex + decodificador transformer de 12 capas con GQA |
| Parametros totales | 158.379.408 (metadatos del Hub; ~157 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; genera hasta 256 tokens nuevos con max_new_tokens |
| Tipos de cuantizacion | No disponible (se publican pesos FP32 en safetensors y grafos ONNX en BF16; no se detallan cuantizaciones de usuario) |
| Idiomas soportados | Chino (simplificado y tradicional), japonés, coreano e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (395 tensores FP32 en model.safetensors) y ONNX (opset 23, BF16) |

## Arquitectura y entrenamiento

El modelo mantiene intacta la arquitectura del modelo base hayai-ocr-v2.7-supernova: un codificador visual SigLIP2 con NaFlex (manejo flexible de parches, con niveles ampliados de 128 a 1024 parches) acoplado a un decodificador de 12 capas con atención de grupos de consulta (GQA) y vocabulario de 16.004 tokens. La disposición de tensores, el tokenizador y la configuración no cambian respecto al upstream ni respecto a la variante previa hayai-ocr-v2.7-supernova-zh, lo que lo convierte en un reemplazo directo (drop-in) para quien ya haya integrado cualquiera de los dos.

El ajuste se centra en cómics en chino simplificado y tradicional y en cómics coreanos, preservando japonés e inglés. La model card no detalla el número total de tokens de entrenamiento ni la composición del dataset, ni si se usaron técnicas de RLHF o DPO; no hay información disponible sobre esas fases. La evaluación publicada utiliza precisión BF16, max_new_tokens=256 y los niveles extendidos de parches NaFlex (128..1024), con decodificación voraz y repetition_penalty=1.0 para no penalizar caracteres repetidos, que son legítimos en diálogo CJK. Se incluye además una exportación ONNX estática en BF16 (visión, decodificador y decodificador con KV estática) orientada a TensorRT-RTX, con equivalencia comprobada entre KV concatenada y KV estática y validación con onnx.checker.

## Capacidades

- OCR de texto en imágenes de cómic, manga y manhwa en chino (simplificado y tradicional) y coreano, con soporte de japonés e inglés.
- Extracción de texto de recortes (crops) de viñetas, incluidas fuentes estilizadas, texto vertical y onomatopeyas (SFX).
- Manejo de diálogo CJK con caracteres repetidos sin penalización de repetición.
- Flexibilidad de entrada mediante parches NaFlex (desde 128 hasta 1024 parches según el tamaño y la resolución del recorte).
- Flujo de inferencia con API propia del modelo (model.ocr), procesador AutoProcessor y soporte de use_cuda_graph.
- Exportación a ONNX (opset 23, BF16) con grafos de visión y decodificador estáticos para despliegue acelerado.
- Capacidad de feature extraction y de modelo de visión-lenguaje, tal y como indican las etiquetas del Hub.
- Capacidades de razonamiento, agentes o tool calling no disponibles para este modelo (es un modelo de OCR especializado, no un asistente general).

## Casos de uso

- Digitalización de catálogos de manga y manhwa: el modelo convierte recortes de viñetas en texto estructurado con un CER del 3,25 % en cómics chinos y un 4,67 % en el corpus completo de cómics coreanos, adecuado para pipelines de digitalización masiva.
- Traducción asistida de cómics: al detectar con precisión chino, coreano y japonés en la misma obra, permite alimentar sistemas de traducción sin tener que cambiar de modelo según el idioma de la viñeta.
- Lectura accesible (texto a voz): incorporar OCR sobre viñetas permite generar audiolibros de manga; el tamaño de 157 M y el rendimiento de ~118 recortes/s en una RTX 3080 lo hacen viable incluso en servidores modestos.
- Indexación y búsqueda sobre archivos editoriales: extraer texto de miles de páginas y construir un índice de búsqueda semántica para editores y bibliotecas, aprovechando que el modelo mantiene japonés e inglés además de chino y coreano.
- Detección de calidad en producción editorial: ejecutar el OCR sobre las pruebas de impresión para verificar que el texto renderizado coincide con el guion, reduciendo erratas en publicaciones CJK.
- Análisis de mercado de cómic coreano: procesar el corpus del benchmark de cómics coreanos (861 recortes, 161 artistas) para detectar tendencias léxicas y tipográficas con precisión de caracteres por debajo del 2 %.
- Despliegue en edge o estaciones locales: al exportar los grafos ONNX BF16 con KV estática, se puede integrar en aplicaciones de escritorio o en servidores con RTX 3080 sin depender de frameworks de servicio pesados.
- Onomatopeyas y efectos de sonido: la variante de evaluación SFX obtiene un 93,16 % de exact match y un CER del 2,91 %, útil para videojuegos y edición que necesitan transcribir SFX.

## Benchmarks y rendimiento

La model card publica evaluaciones en BF16 con max_new_tokens=256 y niveles de parches extendidos (128..1024). JMangaBench usa el scorer oficial RIN v1.2 (manga_nar_semantic_r10_20261020).

| Benchmark | Stock v2.7 Supernova | v2.7 Supernova ZH | v2.7 Supernova CJK |
| :--- | :---: | :---: | :---: |
| Cómics chinos (held-out, 1.055 crops) — CER / EM | 20,77 % / 37,44 % | 3,18 % / 87,20 % (3,35 % con parches por defecto) | **3,25 % / 87,20 %** |
| Cómics coreanos (held-out, 861 crops) — sl-CER resueltos / cola dura / completo | 6,28 % / 33,02 % / 11,74 % | 2,10 % / 17,40 % / 5,22 % | **1,47 % / 17,14 % / 4,67 %** |
| JMangaBench_Read v1.3.3 Main (7.789) — Composite / 1-NED / EM / CER | 98,77 / 99,16 / 95,60 % / 0,83 % | 98,58 / 99,05 / 95,03 % / 0,95 % | **98,50 / 99,01 / 94,97 % / 1,02 %** |
| JMangaBench_Read v1.3.3 SFX (380) — 1-NED / EM / CER / EM NFKC | 97,22 / 92,63 % / 2,75 % / 87,63 % | 96,86 / 92,63 % / 3,16 % / 87,63 % | **97,14 / 93,16 % / 2,91 % / 88,16 %** |
| JMangaBench_Hard v1.1 (2.980) — Score / EM / CER | 97,06 / 91,38 % / 3,30 % | 96,82 / 90,91 % / 3,50 % | **96,87 / 91,01 % / 3,44 %** |
| hayai-synth-multilingual (ja / ko / en / zh CER) | 1,97 % / 2,10 % / 3,34 % / 2,31 % | 1,68 % / 2,30 % / 2,94 % / 2,99 % | **2,01 % / 2,73 % / 3,62 % / 3,46 %** |

Detalle del benchmark coreano (861 crops, 161 artistas; intervalos de confianza bootstrap al 95 % agrupados por artista sobre 663 crops resueltos):

| Modelo | Params | sl-CER resuelto (95 % CI) | sp-CER resuelto (95 % CI) | EM resuelto | sl-CER Hangul | Unánimes (n=480) | Full (n=826) | Rendimiento (RTX 3080) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **v2.7 Supernova CJK** | **157 M** | **1,47 %** [0,90, 2,22] | **1,94 %** [1,35, 2,69] | **91,10 %** | **0,93 %** | 0,98 % (95,00 % EM) | **4,67 %** | **118,2 crops/s** |
| sorryhyun/paddleocr-vl-1.8-manga-ft (v1.3) | 818 M | 1,84 % [1,27, 2,51] | 2,04 % [1,50, 2,69] | 87,93 % | 1,35 % | **0,91 %** (93,96 % EM) | 5,04 % | 30,9 crops/s |
| v2.7 Supernova ZH | 157 M | 2,10 % [1,45, 2,89] | 2,50 % [1,84, 3,29] | 87,63 % | 1,64 % | 1,17 % (93,33 % EM) | 5,22 % | 118,2 crops/s |
| sorryhyun/paddleocr-vl-1.8-manga-ft (v1.2) | 818 M | 2,42 % [1,71, 3,29] | 2,41 % [1,76, 3,23] | 85,97 % | 1,69 % | 1,28 % (92,50 % EM) | 5,47 % | 30,9 crops/s |
| Stock v2.7 Supernova | 157 M | 6,28 % [4,56, 8,32] | 7,07 % [5,29, 9,19] | 79,49 % | 6,35 % | 4,05 % (86,46 % EM) | 11,74 % | 107,9 crops/s |

Comparaciones declaradas por el autor: frente a v2.7 Supernova ZH, mejora emparejada de −0,63 pp en sl-CER resuelto (p = 0,0009), −0,56 pp en sp-CER, +3,47 pp en EM y −0,55 pp en corpus completo; las fugas de kana japonés bajan de 5 a 1 y no hay bucles de repetición. Frente a sorryhyun/paddleocr-vl-1.8-manga-ft v1.3 (818 M), obtiene +3,17 pp en EM resuelto (p = 0,012), CER solo de Hangul del 0,93 % frente al 1,35 %, CER en cómics chinos del 4,58 % frente al 6,89 %, con 3,8× más rendimiento y 5,2× menos parámetros.

Rendimiento del grafo ONNX estático en una NVIDIA GeForce RTX 3080 (SM 8.6, TensorRT-RTX 1.8.2.18, BF16): la model card incluye una tabla de carga de trabajo (cómics chinos, 256...) cuyos valores concretos de rendimiento y latencia no están disponibles completos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ~157 M de parámetros en BF16 se estima un peso de modelo alrededor de 0,3 GB, a lo que hay que sumar las activaciones del codificador SigLIP2 NaFlex (que varían con el número de parches, de 128 a 1024); no hay cifras oficiales publicadas.
- GPU recomendadas: la model card reporta pruebas en RTX 3080 (SM 8.6) con TensorRT-RTX 1.8.2.18 en BF16, alcanzando 118,2 crops/s. No se publican cifras para A100, H100 u otras GPU de centro de datos.
- GPU de consumo: sí cabe en GPU de consumo de gama media-alta, según los resultados publicados en RTX 3080; no se publican resultados para tarjetas de menos VRAM.
- Opciones de despliegue: biblioteca transformers con AutoModel/AutoProcessor y trust_remote_code=True (código propio: modeling_hayai.py, processing_hayai.py, configuration_hayai.py); grafos ONNX (opset 23) de visión, decodificador y decodificador con KV estática, exportables a TensorRT-RTX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 118,2 crops/s en RTX 3080 (bs=32, niveles de parches, BF16, SDPA PyTorch) y 107,9 crops/s para el modelo base; frente a 30,9 crops/s de paddleocr-vl-1.8-manga-ft (bs=16, ordenado por área). Se recomienda usar use_cuda_graph=True en la inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | EM resuelto (coreano) | sl-CER resuelto | Licencia | Disponibilidad |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **hayai-ocr-v2.7-supernova-cjk** | 157 M | Genera hasta 256 tokens nuevos (contexto no publicado) | 91,10 % | 1,47 % | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| v2.7 Supernova ZH | 157 M | Igual que el anterior | 87,63 % | 2,10 % | Apache 2.0 (según base) | Hugging Face (perennialtech) |
| Stock v2.7 Supernova | 157 M | Igual que el anterior | 79,49 % | 6,28 % | Apache 2.0 | Hugging Face (JustANormalTinkerer) |
| sorryhyun/paddleocr-vl-1.8-manga-ft (v1.3) | 818 M | No disponible | 87,93 % | 1,84 % | No disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo está especializado en OCR de cómic, manga y manhwa; no es un asistente general ni un modelo de chat, por lo que no debe usarse para tareas de razonamiento general, agentes o tool calling.
- La model card advierte de usar decodificación voraz y repetition_penalty=1.0: aplicar penalizaciones de repetición penaliza caracteres repetidos válidos en diálogo CJK y degrada la salida.
- Hay que mantener japonés e inglés pese al ajuste, pero los benchmarks sintéticos muestran un ligero empeoramiento en esos idiomas (CER en japonés 2,01 % frente a 1,97 % del stock; inglés 3,62 % frente a 3,34 %); conviene validar en el dominio propio.
- En el JMangaBench_Read Main y JMangaBench_Hard los valores de este ajuste son ligeramente inferiores a los del stock (EM 94,97 % frente a 95,60 %), lo que indica un pequeño compromiso en los benchmarks generales a cambio de la mejora en chino y coreano.
- La cola dura de cómics coreanos (163 ítems no resueltos de 861) sigue siendo el punto más difícil: el sl-CER en el corpus completo es del 4,67 %, muy superior al 1,47 % de los resueltos; prever revisión humana en ese subtipo.
- Se requiere trust_remote_code=True, lo que implica ejecutar código Python publicado por el autor; revisar el código antes de desplegar en entornos restringidos.
- licencia Apache 2.0 permite uso comercial, pero es obligación revisar las licencias del modelo base y de los datos de entrenamiento subyacentes (la model card no detalla el dataset).
- La ventana de contexto y la cuantización no están documentadas; no asumir valores distintos de los publicados.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de redactar la ficha, lo que supone poca validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/perennialtech/hayai-ocr-v2.7-supernova-cjk
- Modelo base: https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2.7-supernova
- Variante previa en chino: https://huggingface.co/perennialtech/hayai-ocr-v2.7-supernova-zh
- Modelo comparable: https://huggingface.co/sorryhyun/paddleocr-vl-1.8-manga-ft
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
