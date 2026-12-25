# nl1cs/gemmbeddings-text

## Resumen

Gemmbeddings-text es la parte de codificador de texto del proyecto Gemmbeddings, una conversión a Core ML del modelo multimodal de embeddings `google/embeddinggemma-2` de Google, publicada por el usuario nl1cs. El modelo original proyecta texto, imágenes y audio en un mismo espacio vectorial; este repositorio distribuye únicamente el componente de texto, empaquetado para ejecutarse en el Apple Neural Engine en iOS 18 y macOS 15 o posteriores.

La contribución relevante no es un modelo nuevo, sino una reingeniería de grafos y pesos orientada a inferencia local en dispositivos Apple: atención con `einsum` 4D por cabeza, RMSNorm basada en convoluciones, RoPE partido y tablas de cuantización de 6 bits por cada 16 canales de salida, junto con una tabla de tokens en int8 de 262.144 filas. El resultado son paquetes de 116 MB con ocho tamaños de secuencia (de 64 a 1152 tokens) que comparten un único archivo de pesos, con una similitud coseno mínima de 0,9980 frente al modelo fp32 de Google.

Su interés radica en que permite búsqueda semántica, similitud de frases y recuperación de documentos enteramente en local, sin GPU y sin salida a red, con un coste en disco de unos 258 MB para la instalación completa de texto y degradación medible muy pequeña en benchmarks de recuperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder (embeddinggemma-2) convertido a Core ML; atención con `einsum` 4D por cabeza, RMSNorm basada en convoluciones, RoPE partido y proyecciones PLE por capa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Hasta 1152 tokens; paquetes separados de 64, 80, 144, 288, 512, 576, 768 y 1152 tokens |
| Tipos de cuantizacion | Codificador de texto: tablas de búsqueda de 6 bits (k-means por cada 16 canales de salida); RMSNorm en fp16; tabla de tokens int8 con una escala fp16 por fila |
| Idiomas soportados | no disponible (las pruebas del autor incluyen alemán y japonés con emoji) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlpackage` + `weight.bin`), `embeddings.q8`, `tokenizer.flat` con memoria mapeada, `manifest.json` con SHA-256 de cada archivo |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: parte de `google/embeddinggemma-2` y reescribe sus grafos para el Apple Neural Engine. El codificador de texto usa atención con `einsum` 4D por cabeza y `softmax` en el eje de canales, reducciones de RMSNorm implementadas con convoluciones (mantenidas en fp16) y RoPE partido por mitades, además de proyecciones PLE por capa. Los pesos se comprimen mediante tablas de búsqueda de 6 bits generadas por k-means sobre grupos de 16 canales de salida; la variante de 4 bits se probó y se descartó porque hacía caer los embeddings a 0,92-0,97 en coseno y el NDCG@10 de SciFact a 0,826.

El rango de activación de cada entrada de normalización se midió sobre texto, imágenes y audio reales y se reescaló para evitar desbordamientos en fp16 (en imágenes el máximo es 12.248 frente al límite de 65.504). La tabla de tokens tiene 262.144 filas de 512 dimensiones en int8 con una escala fp16 por fila, lo que mantiene un error de en torno al 1 % por valor y una similitud coseno de al menos 0,99984 respecto a la tabla de 16 bits. El tokenizador `tokenizer.flat` reproduce el vocabulario y el orden de fusiones exactos del `tokenizer.json` de Google, con identificadores idénticos en todas las pruebas.

No hay información sobre datos de entrenamiento, número de tokens ni procesos de RLHF o DPO, ya que corresponden al modelo base de Google y no se detallan en esta conversión.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación (pipeline `feature-extraction`).
- Ocho presupuestos de secuencia (64 a 1152 tokens) para ajustar latencia y consumo de memoria.
- Similitud de frases y frases-documento (benchmarks STS-B).
- Búsqueda semántica en corpus documentales, incluidos documentos largos (probado con un documento de 966 tokens).
- Búsqueda sobre código fuente (probado en el conjunto de validación del autor).
- Funcionamiento multilingüe parcial: se validaron entradas en alemán y japonés con emoji.
- Ejecución íntegra en el Apple Neural Engine, incluida en tareas en segundo plano de iOS donde la ejecución en GPU Metal no está permitida.
- Etiquetas de pipeline adicionales declaradas: `image-feature-extraction` y `audio` (corresponden a los paquetes `vision/` y `audio/` del proyecto, no incluidos en este repositorio).
- No es un modelo generativo: no dispone de tool calling, modo de razonamiento ni capacidades de agente.

## Casos de uso

- Búsqueda semántica local en apps de iOS y macOS: indexar notas, correos o artículos con el paquete de 512 tokens y consultar por similitud en el Neural Engine, sin enviar datos a servidores externos.
- Recuperación aumentada en local (RAG offline): generar embeddings fp16 con similitud coseno ≥ 0,9980 respecto a fp32 y almacenarlos en un índice vectorial embebido en la app.
- Atención al cliente con detección de duplicados: agrupar tickets e incidencias repetidas comparando embeddings de hasta 288 o 512 tokens, con coste de disco de 258 MB.
- Búsqueda de código en herramientas de desarrollo: indexar ficheros y fragmentos de código (el autor valida específicamente code search) para localización de funciones por descripción en lenguaje natural.
- Clasificación y enrutamiento de documentos largos: usar el paquete de 1152 tokens para representar informes o contratos completos y decidir la cola o el sistema de destino por similitud con prototipos.
- Aplicaciones de accesibilidad y procesamiento en segundo plano: ejecutar la extracción de características en tareas `BGProcessingTask` de iOS, donde Metal está restringido y el Neural Engine sigue disponible.
- Deduplicación de un catálogo en alemán o japonés: el autor valida entradas en ambos idiomas, incluidos emojis, con la misma fidelidad que en inglés.

## Benchmarks y rendimiento

| Metrica | Google fp16 Core ML (FluidInference) | Esta version (tabla de tokens 8 bits) | Esta version (tabla de tokens 16 bits) |
|---|---|---|---|
| SciFact NDCG@10 | 0.8543 | 0.8490 | 0.8516 |
| STS-B Spearman | 0.8750 | 0.8741 | 0.8741 |

Fidelidad frente al modelo fp32 de Google (similitud coseno de la peor muestra, medida con la librería Swift en un Mac M5):

| Entrada | Casos | Peor coseno |
|---|---|---|
| Texto (consultas, documentos, búsqueda de código, alemán, japonés con emoji, documento de 966 tokens) | 11 | 0.9980 |
| Imágenes (todos los niveles de detalle) | 16 | 0.9980 |
| Texto con imagen | 1 | 0.9983 |
| Audio (clips de 4, 6 y 12 s) | 3 | 0.9985 |
| Texto con audio | 1 | 0.9983 |

El autor señala que la diferencia en SciFact entre las tablas de 8 y 16 bits procede de 3 de 300 consultas en las que dos resultados vecinos intercambian posición, y que una tabla de 6 bits obtuvo 0.8514, por encima de la de 8 bits, lo que sitúa estas diferencias dentro del ruido de desempate. No se han publicado resultados de MMLU, HumanEval ni GSM8K, ya que no es un modelo generativo.

## Requisitos de hardware

- Ejecución en Apple Neural Engine: requiere iOS 18 o macOS 15 o posterior.
- Disco: 258 MB para la instalación solo de texto (los 8 tamaños comparten un `weight.bin`); el proyecto completo con imagen y audio suma 599 MB (no incluidos en este repositorio de 1,7 GB, que contiene los paquetes fuente).
- Memoria en dispositivo: el autor documenta para el codificador de imagen una reducción de 152 MB a 29 MB en iPhone 13 a 280 tokens; no se publica la cifra equivalente para el codificador de texto.
- GPU: no requiere GPU dedicada; no hay soporte CUDA, ROCm ni Metal como ruta principal. La ejecución en GPU Metal está desaconsejada porque no funciona en tareas en segundo plano de iOS.
- No existe despliegue con vLLM, TGI, llama.cpp ni Ollama: el formato es Core ML y la librería de referencia es la Swift `ntna141/Gemmbeddings`.
- Latencia y throughput: el autor indica que el codificador de imagen va 3× más rápido en iPhone 13 al ejecutarse en el Neural Engine; no se publican cifras de latencia para el codificador de texto. Los benchmarks de recuperación se midieron con un texto por llamada a 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nl1cs/gemmbeddings-text (esta ficha) | no disponible | Hasta 1152 tokens en 8 paquetes | SciFact NDCG@10 0.8490; STS-B 0.8741; coseno ≥ 0.9980 vs fp32 | Apache 2.0 | Core ML para iOS 18 / macOS 15; 430 descargas |
| google/embeddinggemma-2 (modelo base) | no disponible | no disponible | Referencia fp32 del proyecto; equivalente a los resultados de la fila anterior más 0,849-0,852 en SciFact | Apache 2.0 | Hugging Face, pesos en safetensors (no detallado aquí) |
| Conversión fp16 Core ML de FluidInference | no disponible | no disponible | SciFact NDCG@10 0.8543; STS-B 0.8750 | no disponible | Core ML; citada como referencia en la model card |
| Paquetes `vision/` y `audio/` del mismo proyecto | no disponible | Presupuestos de imagen de 70 a 1120 tokens; audio hasta 30 s | Coseno ≥ 0.9980 en imagen y 0.99990-0.99998 en voz (6 bits) | Apache 2.0 | Incluidos en el repositorio completo, no en esta ficha |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no razona y no admite tool calling ni uso como agente. Cualquier expectativa de chatbot o de resumen queda fuera de su alcance.
- La cuantización introduce una pérdida medible: 0.0053 puntos de NDCG@10 en SciFact respecto a la conversión fp16, achacada por el autor a desempates en 3 de 300 consultas.
- La tabla de tokens en int8 tiene un error aproximado del 1 % por valor frente a la versión de 16 bits; se puede sustituir por la tabla de 16 bits si se prioriza fidelidad sobre tamaño.
- La ficha no indica los idiomas soportados oficialmente; las pruebas multilingües se limitan a alemán y a japonés con emoji, así que el comportamiento en otras lenguas no está verificado.
- La ventana máxima es de 1152 tokens: los documentos más largos deben trocearse en fragmentos, con el coste de recuperación que ello implica.
- Dependencia total del ecosistema Apple: no es ejecutable en Linux, Windows ni Android, ni en versiones de iOS anteriores a la 18 o de macOS anteriores a la 15.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y la atribución a Google como titular del modelo base.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de recuperación incorrecta por similitud superficial; conviene calibrar umbrales de coseno por caso de uso.
- El proyecto se publica sin validación externa aparente: 0 likes y 430 descargas en el momento de la consulta, y los benchmarks de fidelidad los reporta el propio autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nl1cs/gemmbeddings-text
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Librería Swift del proyecto: https://github.com/ntna141/Gemmbeddings
