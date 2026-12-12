# UnimeType/Transliteration-4.3-4B

## Resumen

UnimeType Transliteration 3.0 4B es un modelo de lenguaje especializado en transliteración, desarrollado por UnimeType a partir de Qwen/Qwen3.5-4B. Su función es convertir texto romanizado o escrito en ASCII a la escritura nativa de 12 idiomas (chino pinyin, romaji japonés, hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano), funcionando como motor de método de entrada (IME) determinista y ejecutable en local. Resuelve el problema de tener que cambiar de teclado entre aplicaciones o a mitad de una frase: el usuario mantiene una disposición ASCII limpia y el modelo transforma el texto en su lugar cuando lo desea.

El modelo se distribuye en formato MLX con cuantización de 6 bits (3,4 GB de repositorio) y cuenta con 4.205.751.296 parámetros. Emplea un template sin modo de razonamiento (se baken las etiquetas think vacías directamente en el chat template), de modo que emite el texto convertido desde el primer token y elimina la latencia de cadena de pensamiento. La familia oficial incluye variantes de 0,8B, 2B, 4B y 9B, con pesos en MLX 6-bit, BF16 safetensors y GGUF (Q4_K_M y Q8_0).

La relevancia actual radica en su enfoque "capability-first anti-crutch": funciona de forma autónoma con recuperación difusa de pinyin y errores de teclas adyacentes, sin diccionario externo, y además puede aprovechar una retícula de bigramas local (0,3 ms) para mejorar la recuperación de homófonos entre 13 y 16 puntos porcentuales. Está pensado para despliegue en dispositivo (macOS, Windows, Linux, iOS, Android y ChromeOS) y para preservar términos en inglés, handles, URLs, código, rutas, números y saltos de línea durante la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen3.5-4B); pesos en MLX 6-bit |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit (MLX); la familia ofrece BF16 safetensors y GGUF Q4_K_M y Q8_0 en otros repos |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); repos hermanos en BF16 safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B sin cuantizar en BF16 y se ajusta mediante SFT híbrido con un esquema de representación equilibrado en cuatro vías: un 47,5% de casos "bare" sin hanzi y con segmentación silábica determinista ("seg"), un 24,2% de retícula ruidosa o conflictiva con override, y un 28,3% de retícula limpia de bigramas ("lattice"). El protocolo de conversión es `unimetype-convert-short-v3`, con 0 tokens de system prompt, y admite tanto entrada desnuda o segmentada por sílabas como soporte opcional de retícula de palabras por bigramas.

Entre las innovaciones destacables están el entrenamiento con cambio de código técnico bilingüe auténtico, contexto circundante bidireccional (coma inicial y formato "before … after"), un lexicon personal con hits positivos y resistencia a distractores, y reconversión de conjunto cerrado 5x (`rejected_outputs`). El template de chat incorpora las etiquetas think vacías directamente en `chat_template.jinja`, lo que garantiza salida en el primer token y elimina la latencia de CoT. El ajuste cubre recuperación difusa de pinyin (in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, ü/u) y corrección de teclas adyacentes intercambiadas (por ejemplo, "zhegn" → 正, "kaung" → 框, "xign" → 性, "naincha" → 奶茶).

## Capacidades

- Transliteración determinista de entrada romanizada o ASCII a escritura nativa en 12 idiomas y 13 modos de salida.
- Modos específicos: pinyin chino, romaji japonés en variantes `natural` y `kana`, hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.
- Preservación de términos en inglés insertados, `@handles`, URLs, fragmentos de código, rutas de archivo, números y saltos de línea.
- Recuperación difusa de pinyin y corrección de errores de teclas adyacentes sin diccionario externo.
- Soporte opcional de retícula de bigramas local para mejorar la recuperación de homófonos y override de candidatos engañosos según el contexto.
- Contexto circundante bidireccional y lexicon personal con resistencia a distractores.
- Template sin modo de razonamiento: salida directa en el primer token, sin latencia de cadena de pensamiento.
- Generación de texto conversacional según el pipeline declarado (`text-generation`), aunque la especialización real es la transliteración.

## Casos de uso

- Escritura multilingüe en el escritorio: un usuario mantiene una disposición ASCII única y convierte in situ el texto romanizado a pinyin, kana, árabe o cirílico cuando lo necesita, sin cambiar de teclado entre Slack, Mail, WhatsApp, WeChat o LINE.
- Atajos de una sola tecla en herramientas creativas: al conservar la disposición ASCII limpia, permite usar atajos de Figma o Blender, comandos LaTeX en Overleaf, controles WASD en juegos y flujos de Terminal/IDE sin conflictos con la entrada nativa.
- Entrada en dispositivos móviles y de borde: la familia incluye el tier 0,8B orientado a móvil y WASM en navegador, adecuado para teclados en iOS y Android con huella de memoria reducida.
- Comunicación en mensajería con code-switching: el modelo preserva términos en inglés, handles y URLs mientras convierte el resto, lo que encaja en conversaciones informales bilingües.
- Procesamiento por lotes de texto romanizado: integración en pipelines que normalizan hinglish, arabizi o greeklish a escritura nativa para indexación o análisis posterior.
- Asistentes de escritura para desarrolladores: conversión de comentarios o documentación romanizada a la escritura local conservando fragmentos de código, rutas y números.
- Despliegue local sin conexión: al ejecutarse con MLX, llama.cpp, LM Studio u Ollama, sirve para entornos con requisitos de privacidad donde no se puede enviar texto a la nube.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado |
|---|---|---|
| Suite ciega de 648 casos (zero-overlap) | Transliteration-3.0-4B | 81,0% |
| Suite ciega de 648 casos (MLX 6-bit) | Transliteration-3.0-4B | 80,7% (P50 173 ms en Apple M5 Pro) |
| Suite ciega de 648 casos | Transliteration-2.0-4B | 65,0% |
| Suite ciega de 648 casos | Transliteration-3.0-0.8B | 70,7% |
| Suite ciega de 648 casos | Transliteration-2.0-9B | 68,7% |
| Holdout-Unspaced 41 (pinyin continuo sin espacios) | Transliteration-3.0-9B | 43,9% |
| Holdout-Unspaced 41 (pinyin continuo sin espacios) | Transliteration-3.0-4B | 41,5% |
| Holdout-Unspaced 41 (pinyin continuo sin espacios) | DeepSeek V4.1 Flash (nube) | 29,3% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7-3,5 GB para el tier 4B según el propio autor (MLX 6-bit); el repositorio ocupa 3,4 GB.
- GPU recomendadas: Apple Silicon para la variante MLX 6-bit (medición sobre M5 Pro); para BF16 safetensors se requiere mayor memoria y se recomiendan GPU tipo A100 o H100 según el runtime.
- Cabe en GPU de consumo: sí, el tier 4B en 6-bit o GGUF Q4_K_M está pensado para portátiles y escritorios de gama media; el tier 0,8B apunta a móvil y navegador.
- Opciones de despliegue: MLX (variante de este repositorio), PyTorch/vLLM con BF16 safetensors, y llama.cpp, LM Studio u Ollama con GGUF Q4_K_M o Q8_0.
- Latencia: P50 de 173 ms para el 4B MLX en Apple M5 Pro; P50 de 106 ms para el 2B, 67 ms para el 0,8B y 471 ms para el 9B en el mismo hardware. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (suite ciega 648) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 3.0 4B | 4,21B | no disponible | 81,0% | apache-2.0 | MLX 6-bit, BF16 safetensors, GGUF |
| UnimeType Transliteration 3.0 9B | no disponible | no disponible | no disponible en la suite general; 43,9% en Holdout-Unspaced 41 | apache-2.0 | MLX 6-bit, BF16 safetensors, GGUF |
| UnimeType Transliteration 3.0 0.8B | no disponible | no disponible | 70,7% | apache-2.0 | MLX 6-bit, BF16 safetensors, GGUF |
| DeepSeek V4.1 Flash (nube) | no disponible | no disponible | 29,3% en Holdout-Unspaced 41 | no disponible | servicio en nube |

## Limitaciones y advertencias

- El modelo está especializado en transliteración e IME; no es un modelo generalista de razonamiento, código o matemáticas, pese a declarar el pipeline `text-generation`.
- El rendimiento medido (81,0% en la suite ciega) implica que aproximadamente uno de cada cinco casos de la suite no se resuelve correctamente; conviene validar en el dominio propio antes de producción.
- El pinyin continuo sin espacios sigue siendo difícil: el mejor resultado de la familia es 43,9% (tier 9B) en Holdout-Unspaced 41.
- La variante de este repositorio es MLX 6-bit, por lo que requiere Apple Silicon; para otras plataformas hay que acudir a los repos hermanos en BF16 o GGUF.
- La mejora de recuperación de homófonos de 13-16 puntos porcentuales depende de la retícula de bigramas local de los clientes de escritorio de UnimeType; los usuarios de API, Ollama o LM Studio no la aprovechan.
- No se han publicado datos de sesgos, riesgo de alucinación ni longitud de contexto en la información disponible.
- La licencia apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-4B.
- El repositorio tiene solo 23 descargas y 0 likes, por lo que la validación comunitaria es aún muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-4.3-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado UnimeType: https://unimetype.com/download
- Sitio del proyecto: https://unimetype.com/
- Repos hermanos: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B, https://huggingface.co/UnimeType/Transliteration-3.0-2B, https://huggingface.co/UnimeType/Transliteration-3.0-9B, https://huggingface.co/UnimeType/Transliteration-3.0-4B-Safetensors, https://huggingface.co/UnimeType/Transliteration-3.0-4B-GGUF
