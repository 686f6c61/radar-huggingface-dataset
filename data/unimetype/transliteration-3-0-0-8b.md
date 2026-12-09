# UnimeType/Transliteration-3.0-0.8B

## Resumen

UnimeType Transliteration 3.0 0.8B es un motor de transliteración para métodos de entrada (IME) desarrollado por UnimeType, afinado a partir de Qwen/Qwen3.5-0.8B. Su función es convertir texto escrito en ASCII o en romanización (pinyin, romaji, hinglish, arabizi, etc.) al alfabeto nativo correspondiente de 12 idiomas, preservando términos en inglés, URLs, rutas de ficheros, código y saltos de línea. Resuelve el problema de tener que cambiar de teclado entre aplicaciones o a mitad de frase, manteniendo una distribución ASCII limpia para atajos y flujos de trabajo técnicos.

El modelo tiene 752.393.024 parámetros y se distribuye en formato MLX de 6 bits (0,6 GB de repositorio), pensado para inferencia en dispositivo, incluyendo Apple Silicon, móvil y WASM en navegador. Forma parte de una familia de cuatro tamaños (0.8B, 2B, 4B y 9B) con variantes en MLX 6-bit, BF16 Safetensors y GGUF.

La versión 3.0 introduce un entrenamiento SFT híbrido de cuatro vías con enfoque "capability-first" que permite funcionar de forma autónoma o con una lattice opcional de bigramas, además de una plantilla no reflexiva que elimina la latencia de cadena de pensamiento. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-0.8B) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit (este repo); BF16 Safetensors; GGUF Q4_K_M y Q8_0 en repos separados |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX 6-bit); variantes BF16 y GGUF en repos hermanos |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Qwen3.5-0.8B, afinado mediante SFT con una representación equilibrada de cuatro vías: 47,5% de casos "bare" sin hanzi (segmentación silábica determinista), 24,2% de casos con lattice ruidosa o conflictiva que el modelo debe sobrescribir, y 28,3% de casos con lattice de bigramas limpia. Este diseño permite que el modelo funcione de forma autónoma con recuperación fuzzy de pinyin nativo (confusiones `in/ing`, `en/eng`, `an/ang`, `zh/z`, `ch/c`, `sh/s`, `n/l`, `ü/u`) y recuperación de teclas adyacentes intercambiadas (`zhegn` → 正, `kaung` → 框), sin diccionario externo.

El entrenamiento incluye code-switching técnico bilingüe auténtico, contexto circundante bidireccional (coma inicial y `before … after`), un léxico personal con resistencia a distractores y reconversión cerrada 5×. La plantilla de chat incorpora las etiquetas think vacías directamente en `chat_template.jinja`, de modo que el modelo emite texto convertido desde el primer token, eliminando la latencia de razonamiento. El protocolo de conversión es `unimetype-convert-short-v3`, con 0 tokens de system prompt.

## Capacidades

- Transliteración de pinyin chino, romaji japonés (modos `natural` y `kana`), hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.
- Preservación de términos en inglés inline, `@handles`, URLs, fragmentos de código, rutas de ficheros, números y saltos de línea.
- Recuperación fuzzy de pinyin nativo y corrección de teclas adyacentes intercambiadas sin diccionario externo.
- Soporte opcional de lattice de bigramas local (0,3 ms) que aporta +13–16 pp de recall de homófonos en clientes de escritorio UnimeType.
- Contexto circundante bidireccional y léxico personal con resistencia a distractores.
- Reconversión cerrada 5× (`rejected_outputs`).
- Plantilla no reflexiva con 0 latencia de CoT.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Escritura multilingüe en el escritorio: el usuario mantiene una distribución ASCII única y convierte pinyin, romaji o hinglish al alfabeto nativo solo cuando lo desea, sin cambiar de teclado entre Slack, Mail, WhatsApp, WeChat o LINE.
- Flujos de trabajo técnicos: al preservar atajos de una tecla en Figma o Blender, comandos LaTeX en Overleaf, controles WASD en juegos y rutas de Terminal/IDE, el modelo permite escribir código y comandos sin que la transliteración interfiera.
- Mensajería móvil en dispositivo: con 0,6 GB en MLX 6-bit y latencia P50 de 67 ms en M5 Pro, es adecuado para teclados en iOS y Android que requieren conversión local sin conexión.
- Entrada en navegador vía WASM: el tamaño reducido del tier 0.8B permite ejecutar la transliteración dentro del navegador para aplicaciones web que necesitan entrada en escritura nativa.
- Comunicación con code-switching: al conservar términos en inglés inline y manejar contexto circundante, sirve para conversaciones bilingües donde se mezclan palabras técnicas en inglés con texto en hindi, árabe o chino.
- Corrección de errores de tecleo: la recuperación de teclas adyacentes (`zhegn` → 正, `naincha` → 奶茶) permite ofrecer sugerencias robustas en teclados compactos o con pulsaciones imprecisas.
- Aplicaciones de accesibilidad: la conversión determinista y de baja latencia facilita la entrada de texto para usuarios que dependen de romanización en lugar de teclados nativos.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a su suite ciega de 648 casos sin solapamiento y a un conjunto de pinyin continuo sin espacios (Holdout-Unspaced 41). Se presentan a continuación; no se dispone de resultados en benchmarks estándar como MMLU o HumanEval.

| Modelo | Suite ciega 648 casos | Holdout-Unspaced 41 | Latencia P50 (M5 Pro) |
|---|---|---|---|
| Transliteration-3.0-0.8B (MLX 6-bit) | 70,7% | no disponible | 67 ms |
| Transliteration-3.0-4B | 81,0% (MLX 6-bit 80,7%) | 41,5% | 173 ms |
| Transliteration-3.0-9B | no disponible | 43,9% | 471 ms |
| Transliteration-2.0-4B | 65,0% | no disponible | no disponible |
| Transliteration-2.0-9B | 68,7% | no disponible | no disponible |
| DeepSeek V4.1 Flash (cloud) | no disponible | 29,3% | no disponible |

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 0,6–0,8 GB en MLX 6-bit; las variantes BF16 y GGUF Q4_K_M/Q8_0 ocupan tamaños similares o superiores según cuantización.
- GPU recomendadas: Apple Silicon (M5 Pro y equivalentes) para MLX; cualquier GPU consumer con al menos 1 GB libre para las variantes GGUF.
- Cabe en GPU consumer: sí, en cualquier GPU con 2 GB o más de VRAM, y en hardware móvil.
- Opciones de despliegue: MLX (este repo), llama.cpp, LM Studio, Ollama (con Modelfiles oficiales), PyTorch/vLLM con la variante BF16 Safetensors, y WASM en navegador.
- Latencia: P50 de 67 ms en M5 Pro para el tier 0.8B MLX 6-bit. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Suite ciega | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 3.0 0.8B | 752 M | no disponible | 70,7% | Apache 2.0 | MLX, BF16, GGUF |
| UnimeType Transliteration 3.0 2B | no disponible | no disponible | no disponible | Apache 2.0 | MLX, BF16, GGUF |
| UnimeType Transliteration 3.0 4B | no disponible | no disponible | 81,0% | Apache 2.0 | MLX, BF16, GGUF |
| UnimeType Transliteration 2.0 9B | no disponible | no disponible | 68,7% | Apache 2.0 | no disponible |

No se dispone de datos de modelos de transliteración de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en transliteración; no se documentan capacidades generales de razonamiento, código o matemáticas más allá de la preservación de fragmentos técnicos.
- La suite de evaluación es propia del autor (648 casos) y no equivale a benchmarks estándar; los porcentajes no son directamente comparables con MMLU, HumanEval o GSM8K.
- El rendimiento en pinyin continuo sin espacios es bajo en términos absolutos (43,9% en el tier 9B, 41,5% en el 4B), lo que limita su uso en entradas ambiguas sin separadores.
- La recuperación fuzzy y la corrección de teclas adyacentes dependen del entrenamiento; no se documentan tasas de error por idioma.
- El repositorio principal es MLX 6-bit; para otros entornos hay que acudir a los repos hermanos de BF16 o GGUF, con posibles diferencias de precisión.
- Riesgo de alucinación en términos fuera del dominio de entrenamiento o en léxicos personales no cubiertos.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni soporte.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado: https://unimetype.com/download
- Sitio del proyecto: https://unimetype.com/
- Variante BF16 Safetensors: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-Safetensors
- Variante GGUF: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-GGUF
- Tier 2B: https://huggingface.co/UnimeType/Transliteration-3.0-2B
- Tier 4B: https://huggingface.co/UnimeType/Transliteration-3.0-4B
- Tier 9B: https://huggingface.co/UnimeType/Transliteration-3.0-9B
