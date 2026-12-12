# UnimeType/Transliteration-4.3-4B-Safetensors

## Resumen

UnimeType Transliteration 4.3 4B es un modelo de transliteración de 4.205.751.296 parámetros (aproximadamente 4,2B) afinado a partir de Qwen/Qwen3.5-4B, desarrollado por UnimeType. Su propósito es actuar como motor de método de entrada (IME) determinista y on-device: convierte texto romanizado o escrito en ASCII a escritura nativa en 12 idiomas y 13 modos de salida, incluyendo pinyin chino, romaji japonés, hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano, preservando términos en inglés, menciones, URLs, rutas de ficheros y saltos de línea.

El modelo se distribuye en formato BF16 safetensors estándar, con licencia Apache 2.0, y forma parte de una familia de cuatro tamaños (0,8B, 2B, 4B y 9B) disponibles también en MLX 6-bit y GGUF. La versión 4.3 se etiqueta como v3.0 en la model card e introduce una mejora de precisión de +16 puntos porcentuales respecto a la versión 2.0 en su suite ciega de 648 casos, alcanzando un 81,0% en el tier 4B.

Es relevante para desarrolladores que necesitan integrar conversión de escritura en aplicaciones de escritorio y móviles sin depender de la nube, con latencias del orden de 173 ms (P50) en Apple M5 Pro para el tier 4B en MLX 6-bit. El modelo emplea una plantilla de chat sin razonamiento (non-thinking), de modo que emite el texto convertido desde el primer token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, fine-tune de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 safetensors (repo principal); MLX 6-bit; GGUF Q4_K_M y Q8_0 en repos separados |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un fine-tune supervisado (SFT) del transformer Qwen/Qwen3.5-4B en versión BF16 sin cuantizar. La model card describe un entrenamiento con representación balanceada en cuatro vías: un 47,5% de casos "bare" sin hanzi y con segmentación silábica determinista, un 24,2% de casos con lattice ruidoso o conflictivo para forzar la corrección por contexto, y un 28,3% de casos con lattice Bigram limpio. Esta estrategia, denominada "Capability-First Anti-Crutch", busca que el modelo funcione de forma autónoma con pinyin difuso nativo (in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, ü/u) y recuperación de intercambios de teclas adyacentes (por ejemplo, "zhegn" → 正, "kaung" → 框, "xign" → 性), sin depender de un diccionario externo, y que además aproveche un lattice Bigram local de 0,3 ms para ganar entre 13 y 16 puntos de recall de homófonos cuando está disponible.

El entrenamiento incluye datos de code-switching técnico real de entornos de desarrollo, contexto circundante bidireccional (leading-comma y "before … after"), un lexicon personal con hits positivos y resistencia a distractores, y reconversión cerrada 5×. La plantilla de chat incorpora las etiquetas think vacías directamente en chat_template.jinja, de modo que la latencia de CoT es cero y el modelo emite la conversión en el primer token.

## Capacidades

- Transliteración de pinyin chino a hanzi, incluyendo pinyin continuo sin espacios (modo no espaciado).
- Conversión de romaji japonés a escritura natural y a kana.
- Transliteración de hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.
- Preservación de términos en inglés inline, @handles, URLs, fragmentos de código, rutas de ficheros, números y saltos de línea.
- Recuperación de pinyin difuso y de intercambios de teclas adyacentes sin diccionario externo.
- Uso opcional de lattice Bigram local para mejorar el recall de homófonos.
- Soporte de lexicon personal y resistencia a distractores.
- Plantilla de chat sin razonamiento (etiquetas think vacías) para conversión determinista en el primer token.
- Compatibilidad con endpoints (tag endpoints_compatible) y con toolkits de inferencia local (Ollama, LM Studio, llama.cpp, MLX).
- Capacidades multilingües limitadas a los 12 idiomas declarados; no se documentan visión, audio ni tool calling genérico.

## Casos de uso

- Teclado IME de escritorio: integración en la aplicación UnimeType para macOS, Windows, Linux, iOS, Android y ChromeOS, convirtiendo pinyin, romaji o arabizi en escritura nativa en el mismo campo de texto sin cambiar de teclado.
- Edición de código y terminal: al preservar rutas, URLs y fragmentos de código, el modelo permite escribir comandos o identificadores en ASCII y convertir solo el texto natural en la misma sesión de IDE o terminal.
- Mensajería multilingüe: conversación en Slack, Mail, WhatsApp, WeChat o LINE con code-switching entre inglés y el idioma nativo, manteniendo menciones y enlaces intactos.
- Entrada en juegos y aplicaciones con atajos de tecla única: al mantener el layout ASCII para WASD y atajos de Figma o Blender, el usuario convierte texto solo cuando lo necesita.
- Escritura académica en LaTeX: conversión de texto romanizado a griego o ruso dentro de Overleaf sin romper comandos LaTeX ni expresiones matemáticas.
- Despliegue on-device en portátiles: el tier 4B en GGUF Q4_K_M o MLX 6-bit ocupa aproximadamente 2,7–3,5 GB y permite un IME local con latencia P50 de 173 ms en Apple M5 Pro.
- Procesamiento por lotes de normalización de texto: conversión determinista de corpus romanizados a escritura nativa en pipelines offline, gracias a la plantilla sin razonamiento y a la salida en el primer token.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado |
|---|---|---|
| Suite ciega de 648 casos (zero-overlap) | Transliteration-3.0-4B (BF16) | 81,0% |
| Suite ciega de 648 casos (zero-overlap) | Transliteration-3.0-4B (MLX 6-bit) | 80,7% (P50 173 ms en M5 Pro) |
| Suite ciega de 648 casos (zero-overlap) | Transliteration-2.0-4B | 65,0% |
| Suite ciega de 648 casos (zero-overlap) | Transliteration-3.0-0.8B | 70,7% |
| Suite ciega de 648 casos (zero-overlap) | Transliteration-2.0-9B | 68,7% |
| Holdout-Unspaced 41 (pinyin continuo sin espacios) | Transliteration-3.0-9B | 43,9% |
| Holdout-Unspaced 41 (pinyin continuo sin espacios) | Transliteration-3.0-4B | 41,5% |
| Holdout-Unspaced 41 (pinyin continuo sin espacios) | DeepSeek V4.1 Flash (nube) | 29,3% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GB de pesos, por lo que se recomiendan 10–12 GB de VRAM para margen de activaciones y contexto.
- VRAM estimada en GGUF Q4_K_M: aproximadamente 2,7–3,5 GB según el tier, apto para GPU de consumo.
- VRAM estimada en MLX 6-bit: aproximadamente 2,7–3,5 GB en Apple Silicon.
- GPU recomendadas: A100 o H100 para BF16 en servidor; RTX 4090, RTX 3090 o superiores para BF16 en estación de trabajo; GPU de consumo con 4–8 GB para GGUF Q4_K_M.
- Cabe en GPU de consumo: sí, en formato GGUF Q4_K_M o Q8_0 y en MLX 6-bit; en BF16 requiere GPU de gama alta.
- Opciones de despliegue: transformers, vLLM, llama.cpp, LM Studio, Ollama y MLX en Apple Silicon.
- Latencia: P50 de 173 ms para el tier 4B en MLX 6-bit sobre Apple M5 Pro; P50 de 106 ms para el tier 2B y 67 ms para el 0,8B en el mismo hardware. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (suite ciega 648) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 4.3 4B | 4,2B | no disponible | 81,0% (BF16), 80,7% (MLX 6-bit) | Apache 2.0 | HF: safetensors, MLX 6-bit, GGUF |
| UnimeType Transliteration 3.0 0.8B | 0,8B | no disponible | 70,7% | Apache 2.0 | HF: safetensors, MLX 6-bit, GGUF |
| UnimeType Transliteration 3.0 9B | 9B | no disponible | 43,9% en Holdout-Unspaced 41 | Apache 2.0 | HF: safetensors, MLX 6-bit, GGUF |
| DeepSeek V4.1 Flash | no disponible | no disponible | 29,3% en Holdout-Unspaced 41 | no disponible | servicio en nube |

No se dispone de datos de benchmarks estándar ni de otros modelos de transliteración comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en transliteración e IME; no es un modelo de propósito general y su rendimiento en tareas de razonamiento, código o matemáticas no está documentado.
- La suite de evaluación es propia del autor (648 casos ciegos y Holdout-Unspaced 41), por lo que los porcentajes no son directamente comparables con benchmarks académicos.
- El rendimiento en pinyin continuo sin espacios es bajo en términos absolutos (41,5% en el tier 4B), lo que limita su uso en ese modo sin lattice o contexto adicional.
- Los 12 idiomas declarados son el alcance real del modelo; no se garantiza calidad en idiomas fuera de esa lista.
- Riesgo de alucinación en entradas ambiguas o fuera de distribución, especialmente en pinyin difuso sin contexto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B puede tener sus propias condiciones que conviene revisar.
- La plantilla sin razonamiento implica que no hay verificación interna de la conversión; en producción conviene validar la salida en dominios sensibles.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.
- El repo tiene 26 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es aún muy limitada.

## Enlaces

- [Hugging Face: UnimeType/Transliteration-4.3-4B-Safetensors](https://huggingface.co/UnimeType/Transliteration-4.3-4B-Safetensors)
- [Modelo base: Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- [Toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3 (GitHub)](https://github.com/UnimeType/transliteration)
- [Playground interactivo en Hugging Face Spaces](https://huggingface.co/spaces/UnimeType/Transliteration-Playground)
- [Descarga de la aplicación UnimeType Keyboard](https://unimetype.com/download)
- [Sitio web de UnimeType](https://unimetype.com/)
- [Variante MLX 6-bit del tier 4B](https://huggingface.co/UnimeType/Transliteration-3.0-4B)
- [Variante GGUF del tier 4B](https://huggingface.co/UnimeType/Transliteration-3.0-4B-GGUF)
