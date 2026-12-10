# UnimeType/Transliteration-2.0-4B

## Resumen

UnimeType Transliteration 2.0 4B (v2.6) es un modelo de transliteración para métodos de entrada (IME) desarrollado por UnimeType, afinado a partir de Qwen/Qwen3.5-4B en BF16 y publicado en formato MLX de 6 bits. Su función es convertir texto romanizado o escrito en ASCII (pinyin, romaji, hinglish, arabizi, transliteraciones cirílicas, griegas, vietnamitas y de lenguas romances) al sistema de escritura nativo correspondiente, sin alterar términos en inglés, menciones, URLs, rutas de fichero ni saltos de línea.

La versión v2.6 amplía la cobertura de 4 idiomas a 12 idiomas con 13 modos de salida, empleando un mensaje de usuario en JSON compacto y un system prompt vacío (cero tokens de prefijo). El modelo está pensado para ejecutarse en local sobre Apple Silicon mediante `mlx-lm`, con alternativas en safetensors BF16 y GGUF para `llama.cpp`, LM Studio y Ollama. La familia oficial incluye variantes de 0,8B, 4B y 9B; esta ficha cubre el tier intermedio de 4B.

Con 4.205.751.296 parámetros y licencia Apache 2.0, el modelo se posiciona como motor determinista de conversión en el dispositivo, orientado a teclados y aplicaciones de escritura que necesitan latencia baja y funcionamiento sin conexión. Su relevancia actual radica en que evita el cambio de distribución de teclado entre aplicaciones y a mitad de frase, manteniendo una disposición ASCII limpia para atajos, LaTeX, controles WASD o terminales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-4B; tag `qwen3_5`) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit (este repo); BF16 safetensors y GGUF Q4_K_M / Q8_0 en repos hermanos |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); también BF16 safetensors y GGUF en repos separados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B sin cuantizar en BF16 y se afina para una tarea de transliteración determinista. La model card no detalla la arquitectura interna más allá de la referencia al modelo base, ni especifica el número de tokens de entrenamiento, la composición del dataset (identificado como `dataset_v5.1`) ni si se aplicaron técnicas de RLHF o DPO. La información disponible indica únicamente el protocolo de conversión `unimetype-convert-short-v3`, basado en un mensaje de usuario JSON compacto de una sola línea y un system prompt vacío.

La innovación técnica destacable es la plantilla de chat no-thinking incondicional: el `chat_template.jinja` incluye etiquetas think vacías precompiladas, de modo que `mlx-lm`, `llama.cpp` y LM Studio emiten el texto convertido desde el primer token, sin latencia de razonamiento. Además, v2.6 incorpora reparación de erratas por teclas adyacentes en escritura a ciegas (por ejemplo, `shujuuk` a 数据库) y respeto de un léxico dinámico de contactos y marcas sin secuestro homófono falsos positivos, emitiendo `UNIMETYPE_NO_ALTERNATIVE` cuando se agotan las alternativas de reconversión de conjunto cerrado.

## Capacidades

- Transliteración de pinyin chino, romaji japonés (modos `natural` y `kana`), hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.
- Preservación de términos en inglés insertados, `@handles`, URLs, fragmentos de código, rutas de fichero, números y saltos de línea.
- Reparación de erratas por transposición de teclas adyacentes en escritura rápida a ciegas.
- Soporte de léxico dinámico para entradas de contactos y marcas.
- Emisión de alternativa controlada (`UNIMETYPE_NO_ALTERNATIVE`) en reconversión de conjunto cerrado.
- Plantilla de chat no-thinking: salida directa sin tokens de razonamiento.
- Compatibilidad drop-in con todos los clientes de `Transliteration-2.0`.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Teclado IME de escritorio: integración en la aplicación UnimeType para convertir romanización en el lugar del cursor mientras se mantiene una disposición ASCII única en macOS, Windows, Linux y ChromeOS.
- Escritura multilingüe en mensajería: conversación en Slack, Mail, WhatsApp, WeChat o LINE sin cambiar de distribución de teclado entre aplicaciones ni a mitad de frase.
- Flujos técnicos con atajos: mantener WASD en juegos, comandos LaTeX en Overleaf o atajos de una tecla en Figma y Blender, convirtiendo solo cuando se desea escritura nativa.
- Terminal e IDE: conservar rutas, comandos y fragmentos de código intactos gracias a la preservación de code spans y file paths, transliterando únicamente el texto natural.
- Inferencia en el dispositivo en Apple Silicon: despliegue con `mlx-lm` en formato 6-bit para latencia baja y funcionamiento sin conexión en equipos de sobremesa y portátiles.
- Navegador y WebAssembly: uso del tier 0,8B para inferencia en el navegador mediante el playground, con el 4B como opción de escritorio equilibrada.
- Reparación de erratas en entrada rápida: corrección de transposiciones en escritura a ciegas en aplicaciones de productividad sin necesidad de reescribir la palabra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos del checkpoint de 4B en la información disponible. La model card cita cifras del tier 9B (92,09 % de precisión estricta en el conjunto alineado v4 de 708 casos y 90,94 % en Core-5), pero no atribuye métricas al modelo de 4B.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6-3,5 GB según la tabla de la familia para el tier 4B (huella indicada por el autor, aplicable con cuantización 6-bit y GGUF Q4_K_M).
- GPU recomendadas: Apple Silicon para MLX 6-bit; GPU con soporte de `llama.cpp` o vLLM para las variantes safetensors y GGUF.
- Cabe en GPU de consumo: sí, con huella de 2,6-3,5 GB, compatible con tarjetas de gama media y con memoria unificada de Apple Silicon.
- Opciones de despliegue: `mlx-lm`, `llama.cpp`, LM Studio, Ollama (Modelfiles incluidos en el repositorio de GitHub), vLLM con safetensors BF16 y WebAssembly en navegador para el tier 0,8B.
- Latencia y throughput: no disponibles de forma numérica; la plantilla no-thinking elimina la latencia de tokens de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 2.0 4B | 4,2B | no disponible | IME transliteración, 12 idiomas | Apache 2.0 | MLX, safetensors, GGUF |
| UnimeType Transliteration 2.0 0.8B | 0,8B (aprox.) | no disponible | IME transliteración, mismo protocolo | Apache 2.0 | MLX, safetensors, GGUF |
| UnimeType Transliteration 2.0 9B | 9B (aprox.) | no disponible | IME transliteración, tier insignia | Apache 2.0 | MLX, safetensors, GGUF |
| UnimeType Transliteration 3.0 4B | 4B (aprox.) | no disponible | Sucesor con 12 idiomas y recuperación fuzzy de pinyin | Apache 2.0 | Colección 3.0 |

## Limitaciones y advertencias

- Modelo especializado en transliteración: no está diseñado como modelo conversacional general ni para razonamiento abierto.
- Repositorio preservado por reproducibilidad: el autor recomienda migrar a Transliteration 3.0 para obtener mayor precisión y recuperación de erratas fuzzy de pinyin.
- La información disponible no detalla sesgos conocidos ni tasas de alucinación medibles; al ser una tarea de conversión determinista, el riesgo se concentra en conversiones incorrectas de homófonos.
- Longitud de contexto no documentada: conviene validar el comportamiento con entradas largas antes de usarlo en producción.
- La lista de idiomas del campo `language` de Hugging Face (en, zh, ja, hi, ar) es más reducida que la soportada por el modelo (12 idiomas); verificar la cobertura real por modo.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y la atribución correspondiente.
- El checkpoint de este repositorio es MLX 6-bit; para otros entornos hay que usar los repos hermanos de safetensors o GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/UnimeType/Transliteration-2.0-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GitHub (toolkit, Modelfiles, especificación short-v3): https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado: https://unimetype.com/download
- Metodología de evaluación: https://unimetype.com/blog/how-we-evaluate-transliteration-models
- Colección Transliteration 3.0: https://huggingface.co/collections/UnimeType/unimetype-transliteration-30-6b195ff092b85e9a6d3a7a80
- Sucesor 3.0 4B: https://huggingface.co/UnimeType/Transliteration-3.0-4B
- Tier 0,8B MLX: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B
- Tier 0,8B safetensors: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B-Safetensors
- Tier 0,8B GGUF: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B-GGUF
- Tier 4B safetensors: https://huggingface.co/UnimeType/Transliteration-2.0-4B-Safetensors
- Tier 4B GGUF: https://huggingface.co/UnimeType/Transliteration-2.0-4B-GGUF
- Tier 9B MLX: https://huggingface.co/UnimeType/Transliteration-2.0-9B
- Tier 9B safetensors: https://huggingface.co/UnimeType/Transliteration-2.0-9B-Safetensors
- Tier 9B GGUF: https://huggingface.co/UnimeType/Transliteration-2.0-9B-GGUF
