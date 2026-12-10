# UnimeType/Transliteration-2.0-9B

## Resumen

UnimeType Transliteration 2.0 9B (v2.6) es un modelo de lenguaje especializado en transliteración para teclados de entrada (IME) que convierte texto romanizado o ASCII en escritura nativa para 12 idiomas, incluyendo pinyin chino, romaji japonés, hinglish hindi, arabizi árabe, cirílico ruso, griego, vietnamita y cinco lenguas europeas (español, francés, portugués, alemán e italiano). Lo desarrolla UnimeType, empresa centrada en herramientas de escritura multilingüe, y se presenta como motor de inferencia local determinista para su aplicación de teclado multiplataforma.

El modelo parte de Qwen/Qwen3.5-9B (BF16 sin cuantizar) y se distribuye en este repositorio como checkpoint MLX de 6 bits con 8.953.803.264 parámetros. Su propósito es resolver la fricción de cambiar de teclado entre aplicaciones y a mitad de frase: el usuario escribe en ASCII y el modelo transforma en el lugar solo los segmentos que requieren escritura nativa, preservando términos en inglés, URLs, rutas, código y números.

La versión v2.6 amplía de 4 a 12 idiomas (13 modos de salida), elimina el prompt de sistema (protocolo `unimetype-convert-short-v3` con 0 tokens de sistema), añade recuperación de erratas por teclas adyacentes y una plantilla de chat no-thinking que emite texto en el primer token. Se distribuye bajo licencia Apache 2.0 y está orientado a ejecución en dispositivo (Apple Silicon vía MLX, llama.cpp, LM Studio, Ollama).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-9B), fine-tune para transliteración |
| Parámetros totales | 8.953.803.264 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MLX 6-bit (este repo); BF16 Safetensors y GGUF Q4_K_M / Q8_0 en repos hermanos |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX 6-bit) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del transformer decoder-only Qwen3.5-9B sobre el dataset interno `dataset_v5.1`, orientado específicamente a la tarea de transliteración IME. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del corpus, aunque sí indica que el entrenamiento se hizo sobre el checkpoint BF16 sin cuantizar y que la versión distribuida aquí está cuantizada a 6 bits para MLX. No se documenta el uso de RLHF o DPO.

La innovación principal es el protocolo `unimetype-convert-short-v3`: un mensaje de usuario en JSON compacto de una línea con prompt de sistema vacío, lo que elimina el coste de tokens de prefijo y mantiene compatibilidad directa con clientes de la familia 2.0. La plantilla de chat incorpora de forma incondicional las etiquetas think vacías en `chat_template.jinja`, de modo que el modelo emite el texto convertido en el primer token sin latencia de razonamiento. También incorpora recuperación de erratas por teclas adyacentes (por ejemplo `shujuuk` → `数据库`) y respeto de un léxico dinámico para contactos y marcas.

## Capacidades

- Transliteración de pinyin chino a caracteres han.
- Conversión de romaji japonés en dos modos: `natural` y `kana`.
- Transliteración de hinglish hindi, arabizi árabe, ruso, griego y vietnamita.
- Conversión de español, francés, portugués, alemán e italiano a su escritura nativa con acentos y diacríticos.
- Preservación de términos en inglés, `@handles`, URLs, fragmentos de código, rutas de archivo, números y saltos de línea.
- Recuperación de erratas por teclas adyacentes en escritura rápida.
- Soporte de léxico dinámico para entradas de contactos y marcas sin falsos positivos por homófonos.
- Emisión de `UNIMETYPE_NO_ALTERNATIVE` cuando se agotan las alternativas de reconversión de conjunto cerrado.
- Modo no-thinking por defecto (sin latencia de tokens de razonamiento).
- Soporte multilingüe en 12 idiomas y 13 modos de salida.

## Casos de uso

- Teclado de entrada multilingüe en escritorio: el modelo se integra en la app UnimeType para convertir in-situ el texto romanizado en escritura nativa sin cambiar de distribución de teclado, manteniendo atajos ASCII en Figma, Blender o LaTeX.
- Escritura en movilidad en iOS y Android: la variante 0.8B cubre móvil y WASM en navegador, mientras que el 9B se reserva para escritorio con mayor precisión offline.
- Mensajería multilingüe en Slack, Mail, WhatsApp, WeChat o LINE: el modelo preserva handles, URLs y términos en inglés dentro de la misma frase, lo que permite alternar idiomas sin romper el formato.
- Entornos de desarrollo y terminal: al no tocar rutas, comandos ni fragmentos de código, el modelo puede activarse en IDE y terminal sin corromper la sintaxis.
- Procesamiento por lotes de romanización: conversión de transcripciones o datasets romanizados a escritura nativa para 12 idiomas en pipelines locales.
- Recuperación de erratas en tecleo rápido: la corrección de transposiciones por teclas adyacentes resulta útil en formularios y apps de chat donde el usuario escribe rápido en un teclado latino.
- Despliegue offline en hardware de consumo: al caber en 5,6–7,4 GB, permite ejecutar el motor en Apple Silicon y GPUs consumer sin conexión a la nube.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia comparada |
|---|---|---|
| Suite alineada v4 (708 casos), precisión estricta | 92,09 % | +1,27 pp frente a DeepSeek V4.1 Flash (con prompt de sistema de ~2.800 tokens) |
| Core-5 | 90,94 % | +0,64 pp frente a la nube |
| Dogfood-30 | 76,7 % | Igual que la nube |
| OOD-Unseen-20 (reparación de sonda) | 90,0 % (18/20) | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,6–7,4 GB según cuantización y backend (el repo MLX 6-bit ocupa 7,3 GB en disco).
- GPU recomendadas: Apple Silicon con MLX (M1/M2/M3/M4), GPUs NVIDIA consumer y profesionales vía llama.cpp o vLLM con los repos BF16/GGUF.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más de VRAM usando GGUF Q4_K_M; el 6-bit MLX requiere memoria unificada de al menos 8 GB.
- Opciones de despliegue: MLX (`mlx-lm`), llama.cpp, LM Studio, Ollama (Modelfiles publicados en el repositorio de GitHub), vLLM y TGI con los pesos BF16 Safetensors.
- Latencia y throughput: no disponibles de forma numérica; la plantilla no-thinking elimina los tokens de razonamiento, por lo que la generación empieza en el primer token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 2.0 9B | 8,95 B | no disponible | 12 (13 modos) | Apache 2.0 | MLX 6-bit, BF16, GGUF |
| UnimeType Transliteration 2.0 4B | no disponible | no disponible | 12 | Apache 2.0 | MLX, BF16, GGUF |
| UnimeType Transliteration 2.0 0.8B | no disponible | no disponible | 12 | Apache 2.0 | MLX, BF16, GGUF |
| DeepSeek V4.1 Flash (referencia en model card) | no disponible | no disponible | no disponible | no disponible | API en la nube |

La model card solo ofrece comparación cuantitativa frente a DeepSeek V4.1 Flash en la suite de evaluación propia. No se dispone de comparativas con otros modelos de transliteración en la información proporcionada.

## Limitaciones y advertencias

- El repositorio está marcado como preservado para reproducibilidad: el autor recomienda migrar a la familia 3.0 (0.8B / 2B / 4B / 9B), con hasta +16 pp de precisión ciega y recuperación independiente de pinyin difuso y erratas.
- La cuantización a 6 bits puede introducir degradación frente al checkpoint BF16 original en casos límite.
- No se documenta la longitud de contexto soportada, lo que limita su uso en documentos largos.
- El modelo está especializado en transliteración IME; no es adecuado como modelo de propósito general para razonamiento, código o matemáticas.
- Riesgo de alucinación en entradas ambiguas o fuera de distribución; la model card reporta 90,0 % en OOD-Unseen-20, lo que implica un 10 % de fallo en ese conjunto.
- El respeto del léxico dinámico y la emisión de `UNIMETYPE_NO_ALTERNATIVE` dependen de que el cliente implemente correctamente el protocolo `unimetype-convert-short-v3`.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B y de los datasets empleados.
- No se han publicado análisis de sesgos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-2.0-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio GitHub (toolkit, Modelfiles Ollama, spec short-v3): https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la app de teclado: https://unimetype.com/download
- Metodología de evaluación y guía LM Studio: https://unimetype.com/blog/how-we-evaluate-transliteration-models
- Colección familia 3.0: https://huggingface.co/collections/UnimeType/unimetype-transliteration-30-6b195ff092b85e9a6d3a7a80
- Modelo 3.0 9B: https://huggingface.co/UnimeType/Transliteration-3.0-9B
- Repo hermano 9B BF16 Safetensors: https://huggingface.co/UnimeType/Transliteration-2.0-9B-Safetensors
- Repo hermano 9B GGUF: https://huggingface.co/UnimeType/Transliteration-2.0-9B-GGUF
- Repo 4B MLX: https://huggingface.co/UnimeType/Transliteration-2.0-4B
- Repo 0.8B MLX: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B
- Sitio del proyecto: https://unimetype.com
