# UnimeType/Transliteration-3.0-2B

## Resumen

UnimeType Transliteration 3.0 2B es un modelo de lenguaje especializado en transliteración para motores de entrada (IME), desarrollado por UnimeType. Se trata de un fine-tune del modelo base Qwen/Qwen3.5-2B, orientado a convertir texto escrito en caracteres romanos o ASCII a la escritura nativa de 12 idiomas (13 modos de salida), incluyendo pinyin chino, romaji japonés, hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano. El modelo está pensado para ejecutarse en local, sin conexión, como motor de teclado unificado.

La propuesta central es permitir al usuario mantener una distribución ASCII limpia para atajos de teclado, comandos de terminal o controles de juegos, y convertir el texto romanizado a escritura nativa únicamente cuando se desee. El modelo preserva términos en inglés inline, menciones `@`, URLs, fragmentos de código, rutas de fichero, números y saltos de línea.

Esta versión 3.0 se distribuye en formato MLX de 6 bits para Apple Silicon, con 1.881.825.088 parámetros reales (aproximadamente 1,88 mil millones) y un tamaño de repositorio de 1,5 GB. Forma parte de una familia de cuatro tamaños (0.8B, 2B, 4B y 9B) con variantes en MLX, safetensors BF16 y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.5-2B) |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit (este repo); BF16 safetensors y GGUF Q4_K_M / Q8_0 en repos hermanos |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX 6-bit) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B sin cuantizar en BF16 y se afina mediante SFT híbrido con un enfoque que el autor denomina "capability-first anti-crutch". El entrenamiento emplea una representación equilibrada en cuatro vías: un 47,5% de casos sin Hanzi (bare) o con segmentación silábica determinista ("seg"), un 24,2% de casos con lattice ruidoso o conflictivo para forzar la corrección por contexto, y un 28,3% de casos con lattice Bigram limpio. El objetivo es que el modelo funcione de forma autónoma sin diccionario externo, pero que también pueda aprovechar una lattice Bigram local de 0,3 ms en los clientes de escritorio de UnimeType para ganar entre 13 y 16 puntos porcentuales de recall de homófonos.

El protocolo de conversión se denomina `unimetype-convert-short-v3` y opera con 0 tokens de system prompt, sobre texto bare o segmentado por sílabas, con soporte opcional de lattice de palabras Bigram. La plantilla de chat incluye una plantilla de no-pensamiento incondicional: las etiquetas think se insertan ya cerradas en `chat_template.jinja`, de modo que el modelo emite el texto convertido en el primer token, eliminando la latencia de cadena de pensamiento. El entrenamiento cubre code-switching real de desarrollador y entorno laboral, contexto circundante bidireccional (coma inicial y formato "before … after"), un lexicon personal con hits positivos y resistencia a distractores, y reconversión en conjunto cerrado con cinco repeticiones.

## Capacidades

- Transliteración de pinyin chino a caracteres Hanzi, con recuperación de pinyin difuso nativo (`in/ing`, `en/eng`, `an/ang`, `zh/z`, `ch/c`, `sh/s`, `n/l`, `ü/u`) y de intercambios de teclas adyacentes (`zhegn` → 正, `kaung` → 框, `xign` → 性, `naincha` → 奶茶).
- Transliteración de romaji japonés en dos modos: `natural` y `kana`.
- Transliteración de hinglish (hindi), arabizi (árabe), ruso, griego (greeklish), vietnamita, español, francés, portugués, alemán e italiano.
- Preservación de términos en inglés inline, menciones `@`, URLs, fragmentos de código, rutas de fichero, números y saltos de línea.
- Soporte de lexicon personal con hits positivos y resistencia a distractores.
- Contexto circundante bidireccional (coma inicial y formato "before … after").
- Reconversión en conjunto cerrado con cinco repeticiones (rejected_outputs).
- Plantilla de no-pensamiento: emisión del texto convertido en el primer token, sin latencia de CoT.
- No se menciona soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Teclado unificado multilingüe: el usuario mantiene una distribución ASCII para atajos de una tecla en Figma o Blender, comandos LaTeX en Overleaf, controles WASD en juegos y flujos de terminal o IDE, y convierte el texto romanizado a escritura nativa solo cuando lo desea, sin cambiar de teclado entre aplicaciones ni a mitad de frase.
- Mensajería multiplataforma: conversión in-place de texto romanizado a escritura nativa al alternar entre Slack, Mail, WhatsApp, WeChat o LINE, preservando menciones `@`, URLs y números.
- Entrada de pinyin chino en local: recuperación de homófonos y de errores de tecleo adyacente sin diccionario externo, adecuada para portátiles y equipos de escritorio con poca RAM (huella de 1,4–2,1 GB).
- Entrada de romaji japonés: conversión a kana o a escritura natural según el modo seleccionado, para usuarios que escriben en un teclado ASCII.
- Escritura en árabe, ruso, griego, hindi y vietnamita desde teclado latino: arabizi, transliteración cirílica, greeklish, hinglish y vietnamita romanizado a escritura nativa.
- Entornos de desarrollo bilingües: el modelo conserva fragmentos de código, rutas de fichero y términos técnicos en inglés mientras convierte el texto natural circundante, lo que encaja en flujos de trabajo de desarrollador con code-switching.
- Despliegue offline en dispositivos Apple Silicon: al distribuirse en MLX 6-bit con latencia P50 de 106 ms en un M5 Pro, es apto para motores de entrada locales sin conexión.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a la suite ciega de 648 casos sin solapamiento del autor. No se dispone de resultados para el tier 2B en los benchmarks citados; los datos disponibles son de los tiers 4B, 9B y 0.8B.

| Benchmark | Modelo | Resultado |
|---|---|---|
| Suite ciega 648 casos | Transliteration-3.0-4B | 81,0% (MLX 6-bit: 80,7% a P50 173 ms) |
| Suite ciega 648 casos | Transliteration-2.0-4B | 65,0% |
| Suite ciega 648 casos | Transliteration-3.0-0.8B | 70,7% |
| Suite ciega 648 casos | Transliteration-2.0-9B | 68,7% |
| Holdout-Unspaced 41 (pinyin continuo sin espacios) | Transliteration-3.0-9B | 43,9% |
| Holdout-Unspaced 41 (pinyin continuo sin espacios) | Transliteration-3.0-4B | 41,5% |
| Holdout-Unspaced 41 (pinyin continuo sin espacios) | DeepSeek V4.1 Flash (nube) | 29,3% |

Latencia P50 en Apple M5 Pro: 106 ms para el tier 2B MLX 6-bit. No se han publicado resultados de benchmarks del tier 2B en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 1,4–2,1 GB para el tier 2B (según la tabla de la familia).
- GPU recomendadas: Apple Silicon con soporte MLX (el modelo se distribuye en MLX 6-bit); para otras plataformas existen repos hermanos con safetensors BF16 y GGUF.
- Cabe en GPU de consumo: sí, por su huella de 1,4–2,1 GB; está pensado para portátiles compactos y equipos de escritorio con poca RAM.
- Opciones de despliegue: MLX (este repo), PyTorch/vLLM con safetensors BF16, llama.cpp, LM Studio y Ollama con GGUF (Q4_K_M y Q8_0).
- Latencia: P50 de 106 ms en Apple M5 Pro para el tier 2B MLX 6-bit. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 3.0 2B | ~1,88 mil millones | no disponible | no disponible (tier 2B) | apache-2.0 | MLX 6-bit, BF16 safetensors, GGUF |
| UnimeType Transliteration 3.0 0.8B | no disponible | no disponible | 70,7% en suite ciega 648 | apache-2.0 | MLX 6-bit, BF16 safetensors, GGUF |
| UnimeType Transliteration 3.0 4B | no disponible | no disponible | 81,0% en suite ciega 648 | apache-2.0 | MLX 6-bit, BF16 safetensors, GGUF |
| UnimeType Transliteration 3.0 9B | no disponible | no disponible | 43,9% en Holdout-Unspaced 41 | apache-2.0 | MLX 6-bit, BF16 safetensors, GGUF |

Como alternativas externas de la misma categoría (transliteración de pinyin), la model card cita DeepSeek V4.1 Flash en la nube, con 29,3% en Holdout-Unspaced 41 frente al 43,9% del tier 9B. No se dispone de datos de rendimiento del tier 2B frente a modelos externos.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks del tier 2B; los datos de rendimiento disponibles corresponden a otros tamaños de la familia.
- El rendimiento en pinyin continuo sin espacios es bajo en términos absolutos (41,5–43,9% en Holdout-Unspaced 41 para los tiers 4B y 9B), por lo que la conversión de pinyin sin segmentar sigue siendo un caso difícil.
- El modelo está especializado en transliteración; no se documentan capacidades generales de razonamiento, código, matemáticas, tool calling ni agentes.
- La recuperación de homófonos mejora entre 13 y 16 puntos porcentuales solo cuando se usa junto con la lattice Bigram local de los clientes de escritorio de UnimeType; el uso autónomo depende del pinyin difuso nativo.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser un modelo generativo aplicado a una tarea determinista, conviene validar la salida en producción.
- La licencia apache-2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen3.5-2B, cuyas condiciones deben verificarse por separado.
- Longitud de contexto no disponible, lo que limita la planificación de cargas con entradas largas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/UnimeType/Transliteration-3.0-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3 (GitHub): https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado UnimeType: https://unimetype.com/download
- Sitio de UnimeType: https://unimetype.com/
- Repo hermano 2B BF16 safetensors: https://huggingface.co/UnimeType/Transliteration-3.0-2B-Safetensors
- Repo hermano 2B GGUF: https://huggingface.co/UnimeType/Transliteration-3.0-2B-GGUF
- Repo hermano 0.8B MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B
- Repo hermano 4B MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-3.0-4B
- Repo hermano 9B MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-3.0-9B
