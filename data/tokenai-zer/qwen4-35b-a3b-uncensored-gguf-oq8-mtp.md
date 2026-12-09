# TokenAI-zer/Qwen4-35B-A3B-Uncensored-GGUF-oQ8-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-oQ8-mtp es una cuantización no oficial en formato oMLX oQ8 del modelo Qwen4-35B-A3B Uncensored en BF16, publicada por el usuario independiente TokenAI-zer. El modelo base lo desarrolla AtomicChat, que a su vez parte de un Qwen4 de Alibaba. Esta variante está pensada específicamente para Apple Silicon y conserva tanto el codificador de visión como la cabeza MTP (multi-token prediction) del modelo origen, lo que permite decodificación especulativa Lightning MTP en oMLX.

Se trata de un modelo de arquitectura MoE con 56.823 millones de parámetros totales, de los cuales 35.038B corresponden al modelo de lenguaje, 20.480B a una tabla de embeddings de n-gramas y 0.859B a la cabeza MTP, más un codificador de visión de 0.447B. La ventana de contexto declarada en la configuración es de 1.048.576 tokens, aunque el contexto usable depende de la memoria disponible. Es relevante ahora porque combina tres tendencias actuales: cuantización de alta fidelidad (8.736 bits por peso efectivos), decodificación especulativa integrada y soporte multimodal, todo empaquetado para el stack MLX de Apple.

La licencia es Apache 2.0 y los idiomas soportados son inglés y chino. El repositorio ocupa 62,1 GB y se distribuye en 13 archivos safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE híbrida con Gated DeltaNet y Qwen Sparse Attention en proporción 3:1) |
| Parametros totales | 56.823.261.843 (56.823B) |
| Parametros activos | 35.038B en el modelo de lenguaje; 256 expertos enrutados con top-8 más un experto compartido |
| Longitud de contexto | 1.048.576 tokens declarados en config; el contexto usable depende de la memoria disponible |
| Tipos de cuantizacion | oMLX oQ8: Affine 8-bit con grupo 64 (mayoría), grupo 32 (tabla de n-gramas) y grupo 128 (una parte); BF16 en el codificador de visión; I64 residual |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (13 shards, 57,79 GiB) |

Datos adicionales de la cuantización:

| Componente | Pesos lógicos | Almacenamiento | Bits/peso efectivos | Formato principal |
|---|---|---|---|---|
| Modelo de lenguaje | 35,038B | 34,65 GiB | 8,50 | Affine 8-bit, grupo 64 |
| Tabla de embeddings de n-gramas | 20,480B | 21,46 GiB | 9,00 | Affine 8-bit, grupo 32 |
| Cabeza MTP | 0,859B | 0,85 GiB | 8,50 | Affine 8-bit, grupo 64 |
| Codificador de visión | 0,447B | 0,83 GiB | 16,00 | BF16 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de 40 capas que alterna Gated DeltaNet y Qwen Sparse Attention en una proporción 3:1, con tamaño oculto de 2048, 256 expertos enrutados (top-8 más un experto compartido) y una tabla de embeddings de n-gramas ubicada en la capa 2. Incorpora además una cabeza MTP de una capa que habilita la decodificación especulativa Lightning MTP de oMLX, y un codificador de visión que lo convierte en un modelo image-text-to-text.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo origen. La model card de esta variante solo documenta el proceso de cuantización: se construyó a partir de los pesos BF16 fusionados de AtomicChat (revisión `95e7771c7eddf10c46201b6f425bf03d353b175c`), con grupo por defecto de 64 y la opción preserve-MTP de oQ activada. AtomicChat reporta que su checkpoint BF16 fusionado alcanza un 89,392% de acuerdo top-1 y un KL medio de 0,09548 frente al modelo Qwen BF16 original.

## Capacidades

- Generación de texto y razonamiento con modo de esfuerzo de razonamiento configurable (`reasoning_effort`).
- Generación de código, incluyendo funciones con type hints, docstrings y tests (validado en las pruebas de velocidad con una función de fusión de intervalos y tres tests de pytest).
- Comprensión de imágenes (pipeline image-text-to-text con codificador de visión de 0,447B en BF16).
- Decodificación especulativa mediante cabeza MTP integrada, con tasas de aceptación de borradores entre el 69,9% y el 79,9% en las pruebas publicadas.
- Capacidades multilingües limitadas a inglés y chino.
- Soporte de contexto largo de hasta 1.048.576 tokens según configuración.
- Requiere Trust Remote Code activado, ya que el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio (`tokenization_qwen4.py`, `encoding_qwen4.py`).
- No se documenta explícitamente soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Asistencia de código en local sobre Apple Silicon: el modelo genera funciones con type hints, docstrings y tests, y su decodificación especulativa MTP acelera la generación en un MacBook Pro con M5 Max, lo que lo hace adecuado para asistentes de programación sin conexión.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto, útil para extracción de información en flujos de trabajo locales.
- Procesamiento de contexto muy largo: con 1.048.576 tokens declarados, sirve para resumir o consultar corpus extensos, siempre que la memoria unificada del equipo lo permita.
- Generación de contenido sin filtros editoriales: la variante "uncensored" está orientada a escenarios creativos o de investigación donde se requiere menor restricción de contenido.
- Prototipado e investigación en decodificación especulativa: la cabeza MTP conservada permite experimentar con Lightning MTP y medir tasas de aceptación en distintos prompts.
- Despliegue en estaciones de trabajo Apple de gama alta: el formato MLX y el tamaño de 62 GB encajan en equipos con 128 GB de memoria unificada, como el M5 Max usado en las pruebas.
- Evaluación comparativa de cuantizaciones: la existencia de la variante oQ4-mtp (35,24 GB) permite comparar calidad y velocidad frente a oQ8 en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son pruebas de velocidad de decodificación realizadas por el autor:

| Variante | Ejecución | Tokens generados | Tokens de razonamiento | Velocidad de decodificación | Borradores MTP aceptados |
|---|---|---|---|---|---|
| oQ4-mtp | 1 | 1.503 | 462 | 126,9 tok/s | 838/1.151 (72,8%) |
| oQ4-mtp | 2 | 962 | 0 | 106,2 tok/s | 489/612 (79,9%) |
| oQ4-mtp | 3 | 826 | 18 | 154,3 tok/s | 477/611 (78,1%) |
| oQ8-mtp | 1 | 913 | 3 | 95,6 tok/s | 521/745 (69,9%) |
| oQ8-mtp | 2 | 1.080 | 8 | 84,2 tok/s | 577/725 (79,6%) |
| oQ8-mtp | 3 | 751 | 6 | 126,9 tok/s | 416/535 (77,8%) |

Medido el 2026-12-09 en un MacBook Pro con Apple M5 Max (18 núcleos de CPU, 40 de GPU, 128 GB de memoria unificada, macOS 27.2.1) y oMLX 0.8.6rc1, con `reasoning_effort=low`, `max_tokens=4096` y Lightning MTP activado. Velocidad media de decodificación: 102,2 tok/s para oQ8 y 129,1 tok/s para oQ4. Son pruebas cortas de una sola petición; no evalúan precisión ni contexto largo.

## Requisitos de hardware

- Espacio en disco: 57,82 GiB (62,08 GB) para el directorio completo del modelo.
- Memoria: diseñado para Apple Silicon con memoria unificada; las pruebas se hicieron con 128 GB. En oQ8 la tabla de n-gramas se mapeó desde SSD con Memory Guard en modo `aggressive`.
- GPU: exclusivamente Apple Silicon (MLX). No hay soporte documentado para CUDA ni ROCm en esta variante.
- Hardware de referencia: Apple M5 Max con 40 núcleos de GPU. No se documentan requisitos para chips anteriores (M1, M2, M3, M4).
- Despliegue: oMLX 0.8.6rc1 o superior, con Trust Remote Code activado. El tokenizador usa `tiktoken`, que oMLX incluye.
- Throughput: 84,2 a 126,9 tok/s en decodificación para oQ8 según la prueba publicada; 106,2 a 154,3 tok/s para oQ4.
- No cabe en GPUs de consumo tipo RTX 4090 por el formato MLX y el tamaño de 62 GB; no aplica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF-oQ8-mtp (este) | 56,823B totales | 1.048.576 | MLX safetensors | Apache 2.0 | 8,736 bits/peso, ~102 tok/s en M5 Max |
| Qwen4-35B-A3B-Uncensored-GGUF-oQ4-mtp | 56,823B totales | 1.048.576 | MLX safetensors | Apache 2.0 | 4,958 bits/peso, 35,24 GB, ~129 tok/s |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (BF16) | 56,823B totales | 1.048.576 | BF16 safetensors / GGUF / FP8 / NVFP4 | Apache 2.0 | Modelo origen; 89,392% acuerdo top-1 frente a Qwen BF16 |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Cuantización con pérdida: el autor advierte explícitamente que la cuantización es lossy; la fidelidad respecto al BF16 no es total.
- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan código Python del repositorio, lo que implica un riesgo de seguridad si no se audita.
- Idiomas limitados a inglés y chino; no hay soporte documentado de castellano.
- El contexto usable real depende de la memoria disponible, no de los 1.048.576 tokens declarados en configuración.
- Modelo "uncensored": menor alineación y filtros de seguridad reducidos, con mayor riesgo de generar contenido inapropiado o dañino.
- Riesgo de alucinación no cuantificado: no se publican evaluaciones de veracidad ni de benchmarks estándar.
- Dependencia de hardware Apple Silicon y de oMLX 0.8.6rc1 o superior; no es portable a otros stacks sin conversión.
- Proyecto no oficial: TokenAI-zer es independiente de AtomicChat, Qwen y Alibaba Cloud, por lo que no hay garantía de mantenimiento ni soporte.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.
- Las pruebas de velocidad son de una sola petición y no evalúan precisión ni contexto largo, según reconoce el propio autor.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Uncensored-GGUF-oQ8-mtp
- Variante oQ4: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Uncensored-GGUF-oQ4-mtp
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Pesos BF16 fusionados: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/95e7771c7eddf10c46201b6f425bf03d353b175c/bf16
- Licencia del modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/blob/95e7771c7eddf10c46201b6f425bf03d353b175c/bf16/LICENSE
- Sección de benchmarks del modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF#safetensors
