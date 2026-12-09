# UnimeType/Transliteration-3.0-4B

## Resumen

UnimeType Transliteration 3.0 4B es un modelo de lenguaje especializado en transliteración para métodos de entrada (IME), desarrollado por UnimeType y afinado a partir de Qwen/Qwen3.5-4B. Su función no es la generación de texto libre, sino convertir de forma determinista texto escrito en ASCII o en romanización a la escritura nativa de 12 idiomas (13 modos de salida): pinyin chino, romaji japonés, hinglish, arabizi, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano. Resuelve el problema de tener que cambiar de teclado entre aplicaciones y a mitad de frase, permitiendo mantener una distribución ASCII limpia y convertir solo cuando se desea.

El modelo tiene 4.205.751.296 parámetros (aproximadamente 4B) y se distribuye en formato MLX cuantizado a 6 bits, con un tamaño de repositorio de 3,4 GB. La familia completa incluye las variantes 0.8B, 2B, 4B y 9B, con pesos en MLX 6-bit, BF16 safetensors y GGUF (Q4_K_M y Q8_0). La versión 3.0 introduce una mejora de 16 puntos porcentuales en precisión respecto a la 2.0 en la variante 4B, según la suite ciega de 648 casos del autor.

La relevancia actual del modelo radica en su enfoque de inferencia en dispositivo (on-device) con latencia baja: 173 ms de mediana (P50) en un Apple M5 Pro para la variante 4B en MLX 6-bit. Está pensado para integrarse en la aplicación de teclado UnimeType y en flujos de trabajo de desarrolladores que necesitan escribir en varios alfabetos sin abandonar atajos de teclado, comandos LaTeX, controles WASD o rutas de ficheros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5), fine-tuning supervisado (SFT) |
| Parámetros totales | 4.205.751.296 (aproximadamente 4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MLX 6-bit (este repo); BF16 safetensors y GGUF Q4_K_M y Q8_0 en repos hermanos |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); también BF16 safetensors y GGUF en variantes separadas |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4B parámetros, y se ha afinado mediante SFT con un protocolo propio denominado `unimetype-convert-short-v3`. El entrenamiento emplea una representación equilibrada en cuatro vías: un 47,5% de casos sin hanzi (entrada romanizada pura) o con segmentación silábica determinista ("seg"), un 24,2% de casos con retícula (lattice) ruidosa o conflictiva que el modelo debe sobrescribir, y un 28,3% de casos con lattice Bigram limpio. Esta mezcla busca que el modelo funcione tanto de forma autónoma como con el apoyo opcional de un diccionario externo.

Entre las innovaciones técnicas destacan el entrenamiento con contexto circundante bidireccional (comas iniciales y pares "before … after"), un léxico personal (`lexicon`) con resistencia a distractores, y una plantilla de chat no pensante que incorpora las etiquetas think vacías directamente en `chat_template.jinja`, de modo que el modelo emite texto convertido desde el primer token y elimina la latencia de cadena de pensamiento. El modelo conserva términos en inglés intercalados, menciones `@handle`, URLs, fragmentos de código, rutas de ficheros, números y saltos de línea.

## Capacidades

- Transliteración determinista de entrada romanizada o ASCII a escritura nativa en 12 idiomas y 13 modos de salida.
- Pinyin chino con recuperación de errores tipográficos: confusión `in/ing`, `en/eng`, `an/ang`, `zh/z`, `ch/c`, `sh/s`, `n/l`, `ü/u` y transposición de teclas adyacentes (por ejemplo, `zhegn` → 正, `kaung` → 框).
- Romaji japonés en modo `natural` y modo `kana`.
- Hinglish (hindi), arabizi (árabe), ruso, griego (greeklish), vietnamita, español, francés, portugués, alemán e italiano.
- Preservación de términos en inglés intercalados, URLs, `@handles`, código en línea, rutas y números.
- Soporte de contexto circundante bidireccional y de léxico personal con resistencia a distractores.
- Protocolo de conversión en JSON compacto de una sola línea (`unimetype-convert-short-v3`), con 0 tokens de system prompt.
- Modo de reconversión cerrada (`reconvert`) con 5 variantes y `rejected_outputs`.
- No incluye tool calling, function calling ni razonamiento multi-paso; es un motor de transliteración, no un agente.

## Casos de uso

- Escritura multilingüe en el teclado UnimeType: el modelo convierte en el dispositivo el texto romanizado a escritura nativa sin cambiar de distribución de teclado, manteniendo los atajos ASCII en aplicaciones como Figma o Blender.
- Flujos de desarrollo con LaTeX y terminal: permite escribir comandos LaTeX en Overleaf o comandos de shell en ASCII y convertir solo los fragmentos en lengua nativa, gracias a la preservación de rutas, código y números.
- Mensajería en varias aplicaciones (Slack, Mail, WhatsApp, WeChat, LINE): el modelo gestiona la conversión en el lugar dentro de conversaciones multi-turno, conservando menciones y URLs.
- Entrada de pinyin chino sin diccionario externo: la recuperación de errores tipográficos y la segmentación silábica permiten escribir pinyin continuo sin espacios y obtener hanzi, útil en entornos sin conectividad.
- Entrada de romaji japonés para usuarios no nativos: los modos `natural` y `kana` permiten escribir japonés desde un teclado ASCII en macOS, Windows, Linux, iOS, Android y ChromeOS.
- Localización de contenido y pruebas de IME: los equipos pueden usar la variante 0.8B o 2B para pruebas automatizadas de conversión en CI y la 4B o 9B para validación de precisión en escritorio.
- Asistentes de escritura para árabe y hindi en teclados occidentales: arabizi e hinglish se convierten a escritura nativa preservando términos técnicos en inglés.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado |
|---|---|---|
| Suite ciega de 648 casos (sin solapamiento) | Transliteration-3.0-4B (BF16) | 81,0% |
| Suite ciega de 648 casos (sin solapamiento) | Transliteration-3.0-4B (MLX 6-bit) | 80,7% (P50 173 ms en M5 Pro) |
| Suite ciega de 648 casos (sin solapamiento) | Transliteration-2.0-4B | 65,0% |
| Suite ciega de 648 casos (sin solapamiento) | Transliteration-3.0-0.8B | 70,7% |
| Suite ciega de 648 casos (sin solapamiento) | Transliteration-2.0-9B | 68,7% |
| Pinyin continuo sin espacios (Holdout-Unspaced 41) | Transliteration-3.0-9B | 43,9% |
| Pinyin continuo sin espacios (Holdout-Unspaced 41) | Transliteration-3.0-4B | 41,5% |
| Pinyin continuo sin espacios (Holdout-Unspaced 41) | DeepSeek V4.1 Flash (nube) | 29,3% |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K; el modelo está especializado en transliteración y el autor reporta únicamente sus suites propias.

## Requisitos de hardware

- VRAM estimada: 2,7–3,5 GB para la variante 4B en MLX 6-bit, según el autor.
- GPU recomendadas: Apple Silicon (M5 Pro reportado con P50 de 173 ms); para BF16 safetensors se requiere una GPU con memoria suficiente para aproximadamente 8 GB de pesos en BF16, como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, la variante MLX 6-bit y las GGUF Q4_K_M y Q8_0 están pensadas para portátiles y equipos de sobremesa con poca RAM.
- Opciones de despliegue: MLX (Apple Silicon), PyTorch/vLLM con BF16 safetensors, llama.cpp, LM Studio y Ollama (con los Modelfiles del repositorio de GitHub del autor).
- Latencia: P50 de 173 ms para 4B en MLX 6-bit en Apple M5 Pro; la variante 0.8B reporta P50 de 67 ms y la 9B, P50 de 471 ms en el mismo hardware.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (suite 648) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration-3.0-4B | ~4B | No disponible | 81,0% | Apache 2.0 | MLX 6-bit, BF16, GGUF |
| UnimeType Transliteration-2.0-4B | ~4B | No disponible | 65,0% | Apache 2.0 | MLX, BF16, GGUF |
| UnimeType Transliteration-3.0-0.8B | ~0,8B | No disponible | 70,7% | Apache 2.0 | MLX 6-bit, BF16, GGUF |
| UnimeType Transliteration-3.0-9B | ~9B | No disponible | No disponible (43,9% en Holdout-Unspaced 41) | Apache 2.0 | MLX 6-bit, BF16, GGUF |

No se dispone en la información proporcionada de comparativas con modelos de transliteración de otros fabricantes más allá de la referencia del autor a DeepSeek V4.1 Flash en la prueba de pinyin continuo sin espacios (29,3% frente al 41,5% de la variante 4B).

## Limitaciones y advertencias

- Modelo especializado: no es adecuado para generación de texto libre, razonamiento general, código o matemáticas; su uso previsto es la transliteración en IME.
- Riesgo de alucinación en la conversión: aunque el diseño busca ser determinista, la recuperación de errores tipográficos y la elección entre homófonos puede producir conversiones incorrectas, especialmente en pinyin continuo sin espacios (precisión del 41,5% en la variante 4B).
- Precisión global del 81,0% en la suite del autor: implica que aproximadamente uno de cada cinco casos de la suite no se resuelve correctamente, por lo que se recomienda validación en producción.
- Idiomas: cubre 12 idiomas; no se documenta soporte para otras escrituras o lenguas fuera de la lista.
- Longitud de contexto: no disponible en la información proporcionada; conviene verificar el límite real antes de usarlo con entradas largas.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y verificar las obligaciones de la licencia del modelo base Qwen3.5-4B.
- Dependencia de la plantilla de chat no pensante: si se modifica `chat_template.jinja` se puede alterar el comportamiento de conversión y añadir latencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es aún inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-3.0-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de inferencia local, Modelfiles de Ollama y especificación short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado UnimeType: https://unimetype.com/download
- Sitio del proyecto: https://unimetype.com/
- Variante 0.8B: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B
- Variante 2B: https://huggingface.co/UnimeType/Transliteration-3.0-2B
- Variante 9B: https://huggingface.co/UnimeType/Transliteration-3.0-9B
- Variante 4B BF16 safetensors: https://huggingface.co/UnimeType/Transliteration-3.0-4B-Safetensors
- Variante 4B GGUF: https://huggingface.co/UnimeType/Transliteration-3.0-4B-GGUF
