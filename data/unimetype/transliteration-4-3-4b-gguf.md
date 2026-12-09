# UnimeType/Transliteration-4.3-4B-GGUF

## Resumen

UnimeType Transliteration 4.3 4B es un motor de transliteración para métodos de entrada (IME) afinado a partir de Qwen/Qwen3.5-4B y distribuido en formato GGUF. Lo desarrolla UnimeType con el objetivo de ofrecer un único teclado ASCII que convierta texto romanizado a escritura nativa en 12 idiomas (13 modos de salida), sin cambiar de teclado ni de aplicación. El modelo está pensado para ejecutarse en local, en el propio dispositivo, con latencias de decodificación bajas.

La versión 4.3 introduce una arquitectura de entrenamiento "capability-first" en cuatro vías de representación, que combina entradas sin Hanzi, segmentación silábica determinista, un lattice de bigramas opcional y corrección de candidatos ruidosos. Esto permite que el modelo funcione de forma autónoma (sin diccionario externo) y, a la vez, aproveche el lattice local de UnimeType en clientes de escritorio. El modelo base tiene 4.205.751.296 parámetros y se ofrece en cuantizaciones Q4_K_M y Q8_0.

La relevancia actual radica en su enfoque de despliegue en el borde (edge): con un tamaño de repositorio de 7,2 GB y un template de chat sin razonamiento explícito (etiquetas think vacías), el modelo emite la conversión en el primer token, lo que reduce la latencia en flujos de escritura interactiva. Es una pieza especializada, no un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B); no se detalla la variante exacta |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (4-bit k-quant) y Q8_0 (8-bit) en GGUF; el modelo base se distribuye en BF16 safetensors y MLX 6-bit en otros repos |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (este repo); safetensors BF16 y MLX 6-bit en repos hermanos |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B en BF16 sin cuantizar y se afina mediante SFT para la tarea de transliteración. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición completa del dataset. La model card describe un entrenamiento en cuatro vías: un 47,5 % de entradas sin Hanzi (bare) o con segmentación silábica determinista, un 24,2 % de ejemplos con lattice ruidoso o conflictivo y un 28,3 % de ejemplos con lattice de bigramas limpio. Además, se menciona entrenamiento con cambio de código técnico bilingüe, contexto circundante bidireccional, un léxico personal con resistencias a distractores y reconversión en conjunto cerrado.

La innovación destacable es el protocolo `unimetype-convert-short-v3`: se envía un objeto JSON de una sola línea como mensaje de usuario, con system prompt vacío y temperatura 0. El template de chat incorpora de forma incondicional las etiquetas think vacías, de modo que el modelo no genera cadena de razonamiento y emite la conversión en el primer token. El modelo admite funcionamiento autónomo con recuperación difusa de pinyin nativo (confusiones in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, ü/u) y corrección de teclas adyacentes intercambiadas, así como el uso opcional de un lattice de bigramas local de 0,3 ms que aporta, según el autor, entre 13 y 16 puntos porcentuales de recall de homófonos.

## Capacidades

- Transliteración de texto romanizado o ASCII a escritura nativa en 12 idiomas y 13 modos de salida: pinyin chino, romaji japonés (modos natural y kana), hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.
- Preservación de términos en inglés insertados, menciones @, URL, fragmentos de código, rutas de fichero, números y saltos de línea.
- Recuperación difusa de pinyin nativo y corrección de intercambios de teclas adyacentes sin diccionario externo.
- Soporte opcional de lattice de bigramas y de léxico personal para mejorar el recall de homófonos y resistir distractores.
- Contexto circundante bidireccional (before/after) y contexto de coma inicial.
- Reconversión en conjunto cerrado con salidas rechazadas.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.
- Capacidades multilingües limitadas a la tarea de transliteración en los idiomas listados; no es un modelo conversacional de propósito general.

## Casos de uso

- Escritura multilingüe en el escritorio: un usuario escribe en ASCII y el modelo convierte en el lugar a la escritura nativa, manteniendo una única distribución de teclado para atajos de una tecla en Figma, Blender, Overleaf, juegos con WASD y terminal/IDE.
- Mensajería entre aplicaciones: conversión en el sitio en Slack, Mail, WhatsApp, WeChat o LINE sin cambiar de teclado ni de aplicación, gracias a la preservación de menciones, URL y saltos de línea.
- Entrada de pinyin chino en local: recuperación de homófonos con confusiones típicas (in/ing, zh/z, sh/s) y corrección de teclas intercambiadas, adecuada para portátiles y escritorios con poca RAM.
- Entrada de romaji japonés: modos natural y kana para redactar en japonés desde un teclado ASCII, útil en entornos de desarrollo y documentación técnica bilingüe.
- Entrada de hinglish, arabizi, cirílico, griego y vietnamita: conversión de texto romanizado a escritura nativa en contextos de cambio de código, con preservación de términos técnicos en inglés.
- Integración en aplicaciones de escritorio mediante el toolkit de inferencia local, los Modelfiles de Ollama y el protocolo JSON corto, con temperatura 0 para resultados deterministas.
- Despliegue en el borde y WebAssembly: la variante de 0,8B y el formato GGUF Q4_K_M permiten ejecución en runtimes móviles y en el navegador; la variante de 4B se orienta a escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta una latencia P50 de aproximadamente 185 ms para el modelo 4B en MLX sobre Apple M5 Pro, y una latencia de 0,3 ms para el lattice de bigramas local. No se ofrecen cifras de MMLU, HumanEval, GSM8K ni métricas de precisión de transliteración.

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 7,2 GB en total; Q4_K_M se sitúa en torno a 2,7-3,5 GB según la tabla de la familia para el tier 4B, y Q8_0 es mayor, en el rango de 5,7-7,5 GB indicado para el tier 9B, por lo que conviene consultar el tamaño exacto de cada fichero.
- GPU recomendadas: no se especifican modelos concretos; el autor cita Apple Silicon con MLX 6-bit y ejecución en CPU/GPU mediante llama.cpp, LM Studio y Ollama.
- Cabe en GPU de consumo: sí, con Q4_K_M en tarjetas con 4-8 GB de VRAM; Q8_0 requiere más margen.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (con Modelfiles del repositorio de GitHub), MLX en Apple Silicon y vLLM/PyTorch con los safetensors BF16 del repo hermano.
- Latencia y throughput: P50 de aproximadamente 185 ms para 4B en MLX sobre Apple M5 Pro; no se aportan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 4.3 4B (este) | 4,2 B | no disponible | Transliteración IME, 12 idiomas | apache-2.0 | GGUF, safetensors, MLX |
| UnimeType Transliteration 4.3 0.8B | no disponible | no disponible | Transliteración IME, 12 idiomas | apache-2.0 | GGUF, safetensors, MLX |
| UnimeType Transliteration 4.3 2B | no disponible | no disponible | Transliteración IME, 12 idiomas | apache-2.0 | GGUF, safetensors, MLX |
| UnimeType Transliteration 4.3 9B | no disponible | no disponible | Transliteración IME, 12 idiomas | apache-2.0 | GGUF, safetensors, MLX |

No se dispone de datos de benchmarks ni de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en transliteración: no es adecuado como modelo conversacional de propósito general ni para razonamiento abierto.
- Riesgo de alucinación en la conversión: la recuperación difusa de pinyin y la corrección de teclas pueden producir candidatos incorrectos en entradas ambiguas.
- El beneficio de 13-16 puntos porcentuales de recall depende del lattice de bigramas local de UnimeType; sin él, el rendimiento en homófonos es menor.
- No se documentan sesgos conocidos ni limitaciones de contexto o idioma más allá de la lista de idiomas soportados.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B.
- El template de chat incorpora etiquetas think vacías de forma incondicional; los runtimes que no respeten el template pueden alterar el comportamiento.
- No se especifican la longitud de contexto ni el número de tokens de entrenamiento, lo que dificulta evaluar entradas largas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; su madurez en producción no está contrastada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/UnimeType/Transliteration-4.3-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Toolkit de inferencia local y Modelfiles de Ollama: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado: https://unimetype.com/download
- Sitio del proyecto: https://unimetype.com/
- Repos hermanos: https://huggingface.co/UnimeType/Transliteration-4.3-0.8B, https://huggingface.co/UnimeType/Transliteration-4.3-2B, https://huggingface.co/UnimeType/Transliteration-4.3-9B
- Safetensors BF16: https://huggingface.co/UnimeType/Transliteration-4.3-4B-Safetensors
- MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-4.3-4B
