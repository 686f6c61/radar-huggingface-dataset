# UnimeType/Transliteration-4.3-0.8B-Safetensors

## Resumen

UnimeType Transliteration 4.3 0.8B es un modelo de transliteración para métodos de entrada (IME) desarrollado por UnimeType, afinado a partir de Qwen/Qwen3.5-0.8B. Su función es convertir texto romanizado o escrito en ASCII a escrituras nativas en 12 idiomas (pinyin chino, romaji japonés, hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano), preservando términos en inglés, URLs, rutas de archivo, código y saltos de línea. Resuelve el problema de tener que cambiar de teclado entre aplicaciones o a mitad de frase.

El modelo se distribuye en formato BF16 safetensors con 752.393.024 parámetros reales (etiquetado comercialmente como 0.8B) y forma parte de una familia de cuatro tamaños (0.8B, 2B, 4B y 9B) con variantes MLX 6-bit, BF16 y GGUF. Está diseñado para inferencia en dispositivo (on-device), incluyendo móvil y navegador vía WASM en el tier de 0.8B, con una huella de aproximadamente 0.6-0.8 GB.

La relevancia actual radica en su enfoque determinista y de baja latencia: usa una plantilla de chat sin razonamiento explícito (etiquetas think vacías precompiladas en el template) para emitir la conversión en el primer token, y un protocolo JSON compacto (`unimetype-convert-short-v3`) con prompt de sistema vacío y temperatura 0. La versión 4.3 introduce un entrenamiento híbrido de cuatro vías que combina entrada sin caracteres hanzi, segmentación silábica y una retícula opcional de bigramas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5, tag `qwen3_5_text`) |
| Parámetros totales | 752.393.024 (safetensors); etiquetado comercial 0.8B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (este repo); MLX 6-bit; GGUF Q4_K_M y Q8_0 en repos hermanos |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Qwen3.5-0.8B, con fine-tuning supervisado (SFT) sobre el modelo base en BF16 sin cuantizar. El entrenamiento de la versión 4.3 emplea una estrategia denominada "4-Way Capability-First Anti-Crutch Hybrid SFT", con una representación balanceada: 47,5% de entradas sin hanzi (bare) o con segmentación silábica determinista, 24,2% de retícula (lattice) ruidosa o conflictiva para forzar la corrección por contexto, y 28,3% de retícula bigrama limpia. El conjunto de datos incluye code-switching auténtico de entornos de desarrollo y trabajo, contexto circundante bidireccional (coma inicial y formato "before … after"), un léxico personal con refuerzo de aciertos y resistencia a distractores, y reconversión de conjunto cerrado con salidas rechazadas.

La innovación técnica principal es la plantilla de chat no-razonadora incondicional: el tokenizador inyecta directamente las etiquetas think vacías en `chat_template.jinja`, de modo que cualquier runtime emite el texto convertido desde el primer token, eliminando la latencia de cadena de pensamiento. El protocolo `unimetype-convert-short-v3` usa un objeto JSON de una sola línea como mensaje de usuario, sin prompt de sistema y con temperatura 0, lo que garantiza salidas deterministas. El modelo funciona de forma autónoma con recuperación difusa de pinyin (confusiones in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, ü/u y transposiciones de teclas adyacentes) sin diccionario externo, y puede aprovechar opcionalmente una retícula local de bigramas de 0,3 ms que aporta entre 13 y 16 puntos porcentuales de recall de homófonos.

## Capacidades

- Transliteración determinista de texto romanizado a escritura nativa en 12 idiomas y 13 modos de salida (incluye romaji en modos `natural` y `kana`).
- Recuperación difusa de pinyin sin diccionario externo: corrección de confusiones vocálicas y consonánticas y de teclas adyacentes (por ejemplo, `zhegn` → 正, `kaung` → 框, `xign` → 性).
- Preservación de términos en inglés inline, `@handles`, URLs, fragmentos de código, rutas de archivo, números y saltos de línea.
- Soporte de contexto circundante bidireccional para desambiguar candidatos homófonos.
- Léxico personal (`lexicon`) con resistencia a distractores.
- Reconversión de conjunto cerrado (`reconvert`) con manejo de salidas rechazadas.
- Code-switching técnico bilingüe entrenado sobre datos reales de desarrollo.
- Sin modo de razonamiento: salida directa en el primer token (0 tokens de prompt de sistema, 0 latencia de CoT).
- No se menciona soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Teclado IME de escritorio y móvil: el modelo convierte en el dispositivo texto romanizado a escritura nativa sin cambiar de teclado, adecuado por su huella de 0,6-0,8 GB en el tier 0.8B y su licencia Apache 2.0 para integración comercial.
- Entrada de pinyin chino con corrección difusa: un usuario escribe `jian pan de yingxiao zhen bu cuo` con contexto `刚换了新机械轴` y obtiene `键盘的音效真不错`, gracias al entrenamiento con contexto circundante y recuperación de confusiones.
- Escritura técnica bilingüe en entornos de desarrollo: preserva términos en inglés, rutas y fragmentos de código mientras convierte el resto, útil para desarrolladores que alternan Slack, correo y terminal con un único layout ASCII.
- Atajos de una sola tecla en aplicaciones creativas y juegos: al mantener un layout ASCII limpio, el modelo permite conservar atajos en Figma, Blender, comandos LaTeX en Overleaf y controles WASD, convirtiendo solo cuando se solicita.
- Procesamiento por lotes determinista en pipelines: con temperatura 0 y protocolo JSON de una línea, se puede integrar en servicios de normalización de texto o en la generación de datasets de transliteración reproducibles.
- Inferencia en navegador vía WASM: el tier 0.8B está pensado para ejecutarse en el navegador, lo que habilita demos y editores web sin backend.
- Aplicaciones de mensajería multiplataforma: conversión in-place entre WhatsApp, WeChat, LINE, Mail y Slack sin cambiar de teclado, con soporte de 12 idiomas en una sola instancia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una latencia P50 de aproximadamente 185 ms para el tier 4B en MLX sobre Apple M5 Pro, y una retícula de bigramas de 0,3 ms con +13-16 pp de recall de homófonos, pero no se aportan cifras para el tier 0.8B ni métricas de precisión por idioma.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5 GB en BF16 para los pesos (752 M de parámetros); el repo ocupa 1,5 GB. En GGUF Q4_K_M la huella baja a la franja de 0,6-0,8 GB indicada para el tier 0.8B.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para BF16; el modelo está pensado para CPU y aceleradores integrados más que para GPUs de datacenter.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (RTX 3060 y superiores, e incluso iGPU), y en Apple Silicon vía MLX 6-bit.
- Opciones de despliegue: transformers (BF16 safetensors), llama.cpp, LM Studio, Ollama (hay Modelfiles publicados), vLLM (según la tabla de la familia) y MLX en Apple Silicon; también WASM en navegador para el tier 0.8B.
- Latencia y throughput: no disponibles para el tier 0.8B; la referencia de 185 ms P50 corresponde al tier 4B en MLX sobre Apple M5 Pro.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 4.3 0.8B | 752 M | No disponible | Transliteración IME determinista, 12 idiomas | Apache 2.0 | HF (BF16, MLX, GGUF) |
| UnimeType Transliteration 4.3 2B | No disponible | No disponible | Misma familia, tier compacto de portátil | Apache 2.0 | HF (BF16, MLX, GGUF) |
| UnimeType Transliteration 4.3 4B | No disponible | No disponible | Misma familia, tier de escritorio (P50 ~185 ms en MLX) | Apache 2.0 | HF (BF16, MLX, GGUF) |
| Qwen/Qwen3.5-0.8B (modelo base) | ~0,8 B | No disponible | LLM generalista | No disponible en la información | HF |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en transliteración IME; no es un LLM generalista y no debe usarse para generación de texto abierta, razonamiento o código.
- La longitud de contexto no está documentada; el protocolo espera mensajes JSON de una sola línea, por lo que entradas muy largas pueden degradar la calidad.
- El rendimiento en el tier 0.8B no está cuantificado con benchmarks públicos; la precisión por idioma es desconocida.
- Riesgo de alucinación en candidatos homófonos cuando el contexto es ambiguo o escaso; la corrección difusa puede producir conversiones plausibles pero incorrectas.
- El modo sin razonamiento precompilado impide el uso de cadena de pensamiento para desambiguaciones complejas.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre datos de code-switching técnico, puede estar sesgado hacia vocabulario de desarrollo y entornos laborales.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-0.8B, cuya licencia no se detalla en la información disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del rendimiento en producción.

## Enlaces

- Hugging Face (este repo, BF16 safetensors): https://huggingface.co/UnimeType/Transliteration-4.3-0.8B-Safetensors
- Variante MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-4.3-0.8B
- Variante GGUF: https://huggingface.co/UnimeType/Transliteration-4.3-0.8B-GGUF
- Repositorios de la familia 2B, 4B y 9B: https://huggingface.co/UnimeType/Transliteration-4.3-2B , https://huggingface.co/UnimeType/Transliteration-4.3-4B , https://huggingface.co/UnimeType/Transliteration-4.3-9B
- Repositorio GitHub (toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3): https://github.com/UnimeType/transliteration
- Space de demostración interactiva: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado UnimeType: https://unimetype.com/download
- Sitio del proyecto: https://unimetype.com
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
