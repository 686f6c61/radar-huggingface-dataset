# UnimeType/Transliteration-3.0-4B-Safetensors

## Resumen

UnimeType Transliteration 3.0 4B es un modelo de lenguaje especializado en transliteración para motores de entrada (IME) en dispositivo. Lo desarrolla UnimeType y se construye como un ajuste fino supervisado (SFT) sobre Qwen/Qwen3.5-4B, partiendo de pesos BF16 sin cuantizar. Su función es convertir texto romanizado o escrito en ASCII a la escritura nativa de 12 idiomas (13 modos de salida), preservando en el proceso términos en inglés, menciones con arroba, URL, fragmentos de código, rutas de fichero, números y saltos de línea.

El modelo resuelve un problema concreto de usabilidad: permitir una única distribución de teclado ASCII para escribir en chino (pinyin), japonés (romaji), hindi (hinglish), árabe (arabizi), ruso, griego, vietnamita, español, francés, portugués, alemán e italiano, y convertir el texto romanizado a escritura nativa solo cuando el usuario lo desee. Está pensado para ejecutarse localmente y de forma determinista, con latencia baja, en lugar de depender de servicios en la nube.

Con 4.205.751.296 parámetros y un repositorio de 8,4 GB en safetensors, se sitúa como la variante intermedia de la familia 3.0 (0.8B, 2B, 4B, 9B). La licencia es Apache 2.0 y la arquitectura declarada en los tags es qwen3_5_text. La model card reporta una mejora de 16 puntos porcentuales en precisión respecto a la versión 2.0 del mismo tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tag `qwen3_5_text`), ajuste fino de Qwen/Qwen3.5-4B |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (este repo); MLX 6-bit; GGUF Q4_K_M y Q8_0 (repos hermanos) |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de unos 4,2 mil millones de parámetros, y se ajusta mediante SFT sobre datos específicos de transliteración. La model card describe un entrenamiento con representación equilibrada en cuatro vías: un 47,5 % de casos «bare» sin hanzi y con segmentación silábica determinista («seg»), un 24,2 % de casos con retícula (lattice) ruidosa o conflictiva que el modelo debe sobrescribir, y un 28,3 % de casos con lattice Bigram limpio. Esta mezcla busca que el modelo funcione tanto de forma autónoma como apoyado por un diccionario externo opcional.

Entre las innovaciones técnicas destacadas, la plantilla de chat incorpora de forma incondicional la secuencia de etiquetas think vacías en `chat_template.jinja`, de modo que el runtime emite texto convertido desde el primer token y elimina la latencia de cadena de pensamiento. El protocolo se denomina `unimetype-convert-short-v3` y opera con cero tokens de system prompt. El entrenamiento incluye datos de cambio de código técnico bilingüe, contexto circundante (coma inicial y formato «before … after»), un léxico personal con refuerzo de aciertos y resistencia a distractores, y reconversión en conjunto cerrado con salidas rechazadas. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Transliteración de pinyin chino a hanzi, incluido pinyin continuo sin espacios (Holdout-Unspaced), con recuperación de pinyin difuso nativo (in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, ü/u) y de intercambios de teclas adyacentes (por ejemplo, zhegn a 正, kaung a 框, xign a 性, naincha a 奶茶).
- Transliteración de romaji japonés en dos modos: natural y kana.
- Conversión de hinglish a escritura devanagari para hindi.
- Conversión de arabizi a escritura árabe.
- Transliteración de ruso, griego y vietnamita romanizados.
- Conversión de español, francés, portugués, alemán e italiano romanizados a su escritura nativa (resolución de diacríticos y caracteres especiales).
- Preservación de términos en inglés intercalados, menciones con arroba, URL, fragmentos de código, rutas de fichero, números y saltos de línea.
- Soporte de contexto circundante para desambiguar candidatos homófonos.
- Integración opcional con una retícula Bigram local (0,3 ms) que aporta entre 13 y 16 puntos porcentuales de recuperación de homófonos en los clientes de escritorio de UnimeType.
- Compatibilidad con endpoints y despliegue en Ollama, LM Studio y llama.cpp mediante los repositorios GGUF.

## Casos de uso

- Motor de entrada en escritorio: el modelo actúa como backend de conversión de un IME que permite escribir en una única distribución ASCII y convertir in situ a la escritura nativa, con latencia P50 de 173 ms en Apple M5 Pro para la variante MLX 6-bit.
- Escritura multilingüe en aplicaciones de mensajería: al preservar menciones, URL y términos en inglés, permite redactar en Slack, Mail, WhatsApp, WeChat o LINE sin cambiar de teclado ni perder el formato del texto.
- Flujos de trabajo de desarrollador: mantiene comandos LaTeX en Overleaf, rutas de fichero, fragmentos de código y atajos de una sola tecla en editores y terminales, convirtiendo solo el texto que el usuario decide.
- Entornos creativos y de diseño: conserva los atajos de tecla única en Figma o Blender y los controles WASD en juegos mientras permite escribir en escritura nativa cuando se necesita.
- Aplicaciones móviles y de borde: las variantes 0.8B y 2B, junto con la 4B, permiten ejecución en dispositivo en iOS, Android, ChromeOS, macOS, Windows y Linux, sin enviar texto del usuario a la nube.
- Procesamiento por lotes de normalización de texto romanizado: dado que el modelo funciona de forma determinista y sin cadena de pensamiento, puede emplearse para convertir grandes volúmenes de texto romanizado a escritura nativa en pipelines offline.
- Asistentes de accesibilidad: usuarios con teclados limitados a ASCII pueden producir texto en 12 idiomas sin disponer de una distribución de teclado nativa.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado |
|---|---|---|
| Suite ciega de 648 casos sin solapamiento | Transliteration-3.0-4B (BF16) | 81,0 % |
| Suite ciega de 648 casos sin solapamiento | Transliteration-3.0-4B (MLX 6-bit) | 80,7 % (P50 173 ms) |
| Suite ciega de 648 casos sin solapamiento | Transliteration-2.0-4B | 65,0 % |
| Suite ciega de 648 casos sin solapamiento | Transliteration-3.0-0.8B | 70,7 % |
| Suite ciega de 648 casos sin solapamiento | Transliteration-2.0-9B | 68,7 % |
| Holdout-Unspaced 41 (pinyin continuo) | Transliteration-3.0-4B | 41,5 % |
| Holdout-Unspaced 41 (pinyin continuo) | Transliteration-3.0-9B | 43,9 % |
| Holdout-Unspaced 41 (pinyin continuo) | DeepSeek V4.1 Flash (nube) | 29,3 % |

La model card no reporta resultados en benchmarks estándar de propósito general como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 a 3,5 GB según la model card (cifra que corresponde probablemente a la variante MLX 6-bit o a cuantizaciones bajas); en BF16 los 4,2 mil millones de parámetros requieren del orden de 8,4 GB solo para los pesos.
- GPU recomendadas: para BF16, GPU con al menos 12-16 GB de VRAM (RTX 4090, A100, H100); para cuantizaciones GGUF Q4_K_M y Q8_0, GPU de consumo con 4-8 GB.
- Cabe en GPU de consumo: sí, en las variantes GGUF Q4_K_M y Q8_0 y en MLX 6-bit para Apple Silicon.
- Opciones de despliegue: transformers, vLLM (BF16 safetensors), llama.cpp, LM Studio y Ollama (GGUF), MLX en Apple Silicon, y toolkit de inferencia local del autor en GitHub.
- Latencia: P50 de 173 ms en Apple M5 Pro para la variante MLX 6-bit del 4B; no se dispone de datos de throughput para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión (suite ciega 648) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration-3.0-4B | 4,2B | No disponible | 81,0 % | Apache 2.0 | Safetensors, MLX, GGUF |
| UnimeType Transliteration-3.0-9B | No disponible | No disponible | No disponible en la suite general; 43,9 % en Holdout-Unspaced | Apache 2.0 | Safetensors, MLX, GGUF |
| UnimeType Transliteration-3.0-0.8B | No disponible | No disponible | 70,7 % | Apache 2.0 | Safetensors, MLX, GGUF |
| UnimeType Transliteration-2.0-4B | No disponible | No disponible | 65,0 % | Apache 2.0 | Safetensors, MLX, GGUF |
| DeepSeek V4.1 Flash | No disponible | No disponible | 29,3 % (solo Holdout-Unspaced) | No disponible | Nube |

No se dispone de datos para comparar con modelos de transliteración de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo en la información disponible; al derivar de Qwen3.5-4B puede heredar sesgos de su modelo base.
- Riesgo de alucinación en la conversión: la suite ciega reporta un 81,0 % de acierto en el 4B, lo que implica que aproximadamente uno de cada cinco casos puede producir una conversión incorrecta.
- El rendimiento en pinyin continuo sin espacios es bajo (41,5 % en el 4B), por lo que no es fiable para ese caso de uso sin apoyo de lattice.
- La longitud de contexto no está documentada, lo que limita la planificación para entradas largas.
- El modelo está especializado en transliteración; no debe emplearse como modelo de propósito general para razonamiento, código o matemáticas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B.
- La latencia y el rendimiento solo están documentados para Apple M5 Pro con MLX 6-bit; no hay datos para otras plataformas.
- El modelo tiene cero descargas y cero «likes» en el momento de la consulta, por lo que carece de validación de la comunidad.

## Enlaces

- [Hugging Face: UnimeType/Transliteration-3.0-4B-Safetensors](https://huggingface.co/UnimeType/Transliteration-3.0-4B-Safetensors)
- [Modelo base: Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- [Repositorio GitHub de inferencia local y especificación short-v3](https://github.com/UnimeType/transliteration)
- [Playground interactivo en Hugging Face Spaces](https://huggingface.co/spaces/UnimeType/Transliteration-Playground)
- [Descarga de la aplicación de teclado UnimeType](https://unimetype.com/download)
- [Sitio web de UnimeType](https://unimetype.com/)
- [Variante 0.8B (MLX 6-bit)](https://huggingface.co/UnimeType/Transliteration-3.0-0.8B)
- [Variante 0.8B (BF16 Safetensors)](https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-Safetensors)
- [Variante 0.8B (GGUF)](https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-GGUF)
- [Variante 2B (MLX 6-bit)](https://huggingface.co/UnimeType/Transliteration-3.0-2B)
- [Variante 2B (BF16 Safetensors)](https://huggingface.co/UnimeType/Transliteration-3.0-2B-Safetensors)
- [Variante 2B (GGUF)](https://huggingface.co/UnimeType/Transliteration-3.0-2B-GGUF)
- [Variante 4B (MLX 6-bit)](https://huggingface.co/UnimeType/Transliteration-3.0-4B)
- [Variante 4B (GGUF)](https://huggingface.co/UnimeType/Transliteration-3.0-4B-GGUF)
- [Variante 9B (MLX 6-bit)](https://huggingface.co/UnimeType/Transliteration-3.0-9B)
- [Variante 9B (BF16 Safetensors)](https://huggingface.co/UnimeType/Transliteration-3.0-9B-Safetensors)
- [Variante 9B (GGUF)](https://huggingface.co/UnimeType/Transliteration-3.0-9B-GGUF)
