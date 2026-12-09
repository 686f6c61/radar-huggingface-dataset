# UnimeType/Transliteration-3.0-2B-Safetensors

## Resumen

UnimeType Transliteration 3.0 2B es un modelo de lenguaje especializado en transliteración para motores de entrada (IME) que funciona en local, desarrollado por UnimeType y publicado bajo licencia Apache 2.0. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-2B, con 1.881.825.088 parámetros reales en pesos safetensors, y su propósito es convertir texto romanizado o escrito en ASCII a escritura nativa en 12 idiomas y 13 modos de salida distintos, sin necesidad de cambiar de teclado.

El modelo resuelve un problema muy concreto: los usuarios que trabajan con varios sistemas de escritura (pinyin chino, romaji japonés, hinglish hindi, arabizi árabe, cirílico, griego, vietnamita, y lenguas latinas como español, francés, portugués, alemán e italiano) necesitan alternar entre teclados y aplicaciones. Esta versión 3.0 introduce una arquitectura de entrenamiento supervisado "capability-first anti-crutch" que permite al modelo funcionar de forma autónoma, sin diccionario externo, o apoyarse opcionalmente en una retícula de bigramas local para mejorar la recuperación de homófonos.

La relevancia de esta versión radica en su salto de precisión respecto a la familia 2.0 y en su diseño para inferencia en dispositivo: plantilla de chat no-thinking con latencia cero de cadena de pensamiento, soporte para MLX, safetensors y GGUF, y un tamaño que cabe en portátiles y equipos de sobremesa con poca memoria. El modelo está pensado para integrarse en la aplicación de teclado de UnimeType y en pipelines de desarrollo que necesiten transliteración determinista en tiempo real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5 text), ajuste fino SFT |
| Parámetros totales | 1.881.825.088 (aproximadamente 1,9 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (safetensors), MLX 6-bit, GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); también disponibles MLX y GGUF en repos separados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de la familia Qwen3.5, y se ajusta mediante SFT (supervised fine-tuning) con un protocolo propietario denominado `unimetype-convert-short-v3`. Este protocolo define una conversión compacta con 0 tokens de system prompt y soporte opcional de segmentación silábica y retícula de bigramas. El entrenamiento emplea una representación equilibrada en cuatro vías: un 47,5 % de casos "bare" sin hanzi y con división silábica determinista, un 24,2 % de casos con retícula ruidosa o conflictiva que el modelo debe sobrescribir, y un 28,3 % de casos con retícula bigrama limpia. Esta mezcla busca que el modelo funcione tanto de forma autónoma como asistido por un diccionario local.

Entre las innovaciones técnicas destacables, la model card menciona una plantilla de chat no-thinking que incorpora directamente las etiquetas think vacías en `chat_template.jinja`, de modo que el modelo emite texto convertido desde el primer token y elimina la latencia de cadena de pensamiento. También se entrena con contexto circundante bidireccional (coma inicial y formato "before … after"), un léxico personal con resistencia a distractores, y una tarea de reconversión de conjunto cerrado con 5 repeticiones y salidas rechazadas. El entrenamiento incluye code-switching técnico bilingüe auténtico de entornos de desarrollo y trabajo.

## Capacidades

- Transliteración determinista de texto romanizado a escritura nativa en 12 idiomas y 13 modos de salida, incluyendo pinyin chino, romaji japonés (modos natural y kana), hinglish hindi, arabizi árabe, cirílico ruso, griego, vietnamita y lenguas latinas.
- Preservación de términos en inglés inline, menciones `@handles`, URLs, fragmentos de código, rutas de archivo, números y saltos de línea durante la conversión.
- Recuperación de pinyin difuso nativo sin diccionario externo: confusión `in/ing`, `en/eng`, `an/ang`, `zh/z`, `ch/c`, `sh/s`, `n/l`, `ü/u`, y recuperación de intercambios de teclas adyacentes como `zhegn` → 正, `kaung` → 框, `xign` → 性, `naincha` → 奶茶.
- Soporte opcional de retícula de bigramas local (0,3 ms) para mejorar la recuperación de homófonos en un 13-16 pp en clientes de escritorio UnimeType.
- Contexto circundante bidireccional y léxico personal con resistencia a distractores.
- Tarea de reconversión de conjunto cerrado con 5 repeticiones.
- Plantilla de chat no-thinking con latencia cero de CoT.
- Capacidades multilingües en 13 idiomas, con especial énfasis en code-switching técnico bilingüe.
- No se menciona soporte explícito de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Teclado IME de escritorio y móvil: el modelo convierte en el dispositivo texto romanizado a escritura nativa en tiempo real, con latencias P50 de 106 ms en Apple M5 Pro para el tier 2B, lo que lo hace adecuado para su integración en la aplicación UnimeType en macOS, Windows, Linux, iOS, Android y ChromeOS.
- Entrada de pinyin chino en entornos de desarrollo: permite escribir pinyin sin espacios o con errores tipográficos y obtener hanzi correctos, con recuperación de confusiones `in/ing` y `zh/z`, útil para desarrolladores que alternan entre código ASCII y comentarios en chino.
- Comunicación multilingüe en mensajería: convierte hinglish a devanagari, arabizi a árabe, romaji a kana o griego transliterado a alfabeto griego en Slack, WhatsApp, WeChat o LINE sin cambiar de teclado.
- Preservación de código y rutas en documentación técnica: al mantener términos en inglés, URLs, rutas y fragmentos de código, el modelo sirve para escribir documentación bilingüe en Overleaf o editores Markdown sin romper comandos LaTeX ni enlaces.
- Atajos de teclado en herramientas creativas: al conservar una disposición ASCII limpia para atajos de una tecla en Figma, Blender o controles WASD en juegos, el modelo permite convertir solo cuando se desea, sin sacrificar la ergonomía de las aplicaciones.
- Sustitución de IME basados en nube: al ser determinista y ejecutarse en local, es adecuado para entornos con requisitos de privacidad o sin conectividad, como terminales, IDE o portátiles con poca memoria (1,4-2,1 GB en el tier 2B).
- Normalización de texto para pipelines de NLP: la tarea de reconversión de conjunto cerrado y el contexto circundante permiten usarlo para limpiar y normalizar corpus romanizados antes de procesos de búsqueda o indexación.

## Benchmarks y rendimiento

La model card proporciona resultados de la suite ciega de 648 casos sin solapamiento y del conjunto Holdout-Unspaced 41, pero no incluye tablas comparativas con MMLU, HumanEval o GSM8K. Los datos disponibles son:

| Modelo / conjunto | Resultado |
|---|---|
| Transliteration-3.0-4B (suite ciega 648) | 81,0 % (MLX 6-bit: 80,7 % a P50 173 ms) |
| Transliteration-2.0-4B (suite ciega 648) | 65,0 % |
| Transliteration-3.0-0.8B (suite ciega 648) | 70,7 % |
| Transliteration-2.0-9B (suite ciega 648) | 68,7 % |
| Transliteration-3.0-9B (Holdout-Unspaced 41) | 43,9 % |
| Transliteration-3.0-4B (Holdout-Unspaced 41) | 41,5 % |
| DeepSeek V4.1 Flash (Holdout-Unspaced 41) | 29,3 % |
| Transliteration-3.0-2B (latencia P50 en M5 Pro) | 106 ms |

No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4-2,1 GB en el tier 2B según la model card, dependiendo de la cuantización.
- GPU recomendadas: no se especifican modelos concretos; el modelo está diseñado para ejecutarse en portátiles y equipos de sobremesa con poca memoria, y la model card cita Apple Silicon (M5 Pro) con MLX 6-bit.
- Cabe en GPU de consumo: sí, por su tamaño de aproximadamente 1,9 mil millones de parámetros y su huella de 1,4-2,1 GB; es adecuado para tarjetas con 4 GB o más de VRAM en cuantizaciones GGUF.
- Opciones de despliegue: transformers con safetensors BF16, MLX 6-bit en Apple Silicon, llama.cpp, LM Studio y Ollama mediante GGUF Q4_K_M y Q8_0, y vLLM con safetensors BF16.
- Latencia y throughput: P50 de 106 ms en Apple M5 Pro para el tier 2B; no se proporcionan datos de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration-3.0-2B | ~1,9 B | no disponible | P50 106 ms en M5 Pro; sin benchmark estándar publicado | Apache 2.0 | Hugging Face (safetensors, MLX, GGUF) |
| UnimeType Transliteration-3.0-0.8B | ~0,8 B | no disponible | 70,7 % en suite ciega 648 | Apache 2.0 | Hugging Face (safetensors, MLX, GGUF) |
| UnimeType Transliteration-3.0-4B | ~4 B | no disponible | 81,0 % en suite ciega 648; P50 173 ms en M5 Pro | Apache 2.0 | Hugging Face (safetensors, MLX, GGUF) |
| UnimeType Transliteration-3.0-9B | ~9 B | no disponible | 43,9 % en Holdout-Unspaced 41; P50 471 ms en M5 Pro | Apache 2.0 | Hugging Face (safetensors, MLX, GGUF) |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en transliteración e IME; no se han publicado resultados en tareas generales de lenguaje como MMLU, HumanEval o GSM8K, por lo que su uso como modelo de propósito general no está validado.
- La longitud de contexto no se especifica en la información disponible, lo que limita la planificación de cargas con entradas largas.
- El rendimiento en pinyin chino sin espacios es bajo en términos absolutos: 43,9 % para el tier 9B y 41,5 % para el 4B en Holdout-Unspaced 41, aunque supera a DeepSeek V4.1 Flash (29,3 %).
- La model card no detalla sesgos conocidos ni riesgos de alucinación específicos; al ser un modelo determinista de conversión, el riesgo principal es la conversión incorrecta de términos ambiguos o nombres propios.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificarse contra los términos del modelo base Qwen/Qwen3.5-2B y las dependencias de la aplicación UnimeType.
- El modelo está diseñado para funcionar con el protocolo `unimetype-convert-short-v3`; usarlo fuera de ese protocolo puede degradar la calidad de conversión.
- La información sobre latencia y rendimiento procede del fabricante y se refiere a hardware Apple Silicon con MLX 6-bit; el rendimiento en otras plataformas puede variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-3.0-2B-Safetensors
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio GitHub con toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado UnimeType: https://unimetype.com/download
- Sitio web de UnimeType: https://unimetype.com/
- Variante MLX 6-bit del tier 2B: https://huggingface.co/UnimeType/Transliteration-3.0-2B
- Variante GGUF del tier 2B: https://huggingface.co/UnimeType/Transliteration-3.0-2B-GGUF
