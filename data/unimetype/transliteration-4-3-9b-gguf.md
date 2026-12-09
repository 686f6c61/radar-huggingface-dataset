# UnimeType/Transliteration-4.3-9B-GGUF

## Resumen

UnimeType Transliteration 4.3 9B es un modelo de lenguaje especializado en transliteración para motores de entrada (IME, *input method editor*) en dispositivo. Lo desarrolla UnimeType y se distribuye como un ajuste fino del modelo base Qwen3.5-9B de Alibaba, cuantizado en formato GGUF. Su función no es la conversación general, sino convertir texto romanizado o escrito en ASCII a la escritura nativa de 12 idiomas (pinyin chino, romaji japonés, hinglish, arabizi, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano) preservando elementos en inglés, URLs, rutas de fichero, código y saltos de línea.

El modelo resuelve un problema concreto de usabilidad: permitir una única disposición de teclado ASCII para atajos, comandos LaTeX, controles de juegos o flujos de terminal, y convertir el texto a escritura nativa solo cuando el usuario lo desea, sin cambiar de teclado ni de aplicación. Con 8.953.803.264 parámetros totales y una arquitectura transformer heredada de Qwen3.5, se ofrece en cuatro tamaños (0.8B, 2B, 4B y 9B); esta ficha cubre la variante 9B, la de mayor precisión offline según el autor.

La relevancia actual reside en su enfoque de inferencia local y determinista: plantilla sin modo de razonamiento (latencia de CoT cero), protocolo JSON compacto y cuantizaciones Q4_K_M y Q8_0 pensadas para ejecutarse en portátiles, escritorio y runtimes WASM. La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B, sin datos adicionales de arquitectura interna) |
| Parámetros totales | 8.953.803.264 |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (4-bit k-quant) y Q8_0 (8-bit casi sin pérdida); también existen MLX 6-bit y BF16 Safetensors en la familia |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repositorio); Safetensors BF16 y MLX 6-bit en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B en BF16 sin cuantizar y se ajusta mediante SFT con un enfoque que el autor denomina "capability-first anti-crutch hybrid". El entrenamiento usa una representación equilibrada en cuatro vías: un 47,5 % de casos "bare" sin hanzi o con segmentación silábica determinista, un 24,2 % de casos con retícula (*lattice*) ruidosa o conflictiva para forzar la corrección, y un 28,3 % de casos limpios de bigramas. Este diseño busca que el modelo funcione de forma autónoma, sin diccionario externo, y que además pueda aprovechar una retícula de bigramas local de 0,3 ms cuando el cliente de escritorio la proporciona, ganando entre 13 y 16 puntos porcentuales de recuerdo de homófonos.

El ajuste incluye datos de cambio de código técnico bilingüe auténtico, contexto circundante bidireccional (coma inicial y formato "before … after"), léxico personal con resistencia a distractores y reconversión cerrada 5×. Una innovación destacable es la plantilla de chat no condicional: el tokenizador inserta las etiquetas think vacías directamente en `chat_template.jinja`, de modo que el modelo emite texto convertido desde el primer token y elimina la latencia de cadena de pensamiento. El protocolo de inferencia, denominado `unimetype-convert-short-v3`, consiste en un objeto JSON de una sola línea como mensaje de usuario, con prompt de sistema vacío y temperatura 0.

## Capacidades

- Transliteración determinista de pinyin chino a hanzi, con recuperación de errores de tecleo adyacente y pinyin difuso (in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, ü/u).
- Conversión de romaji japonés en dos modos: natural y kana.
- Transliteración de hinglish a devanagari, arabizi a árabe, y de entrada romanizada a ruso, griego y vietnamita.
- Conversión de texto ASCII a español, francés, portugués, alemán e italiano con acentos y caracteres propios.
- Preservación de términos en inglés intercalados, menciones @, URLs, fragmentos de código, rutas de fichero, números y saltos de línea.
- Soporte de contexto circundante (palabras antes y después) para desambiguar homófonos.
- Soporte de léxico personal con hits positivos y resistencia a distractores.
- Reconversión cerrada con lista de salidas rechazadas.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; el modelo está diseñado para una tarea única de conversión.

## Casos de uso

- Escritura multilingüe en el escritorio: el usuario mantiene una disposición ASCII y convierte en el sitio el texto romanizado a la escritura nativa cuando lo necesita, gracias al protocolo JSON de una línea y a la temperatura 0 que garantizan salida determinista.
- Desarrollo en IDE y terminal: al preservar rutas de fichero, fragmentos de código y URLs, el modelo permite escribir comandos y después convertir solo el texto natural sin romper la sintaxis.
- Mensajería en múltiples aplicaciones: con 12 idiomas y 13 modos, un mismo motor cubre conversaciones en Slack, WhatsApp, WeChat o LINE sin cambiar de teclado entre aplicaciones ni a mitad de frase.
- Entrada en dispositivos de gama baja: la variante 9B en Q4_K_M ocupa aproximadamente 5,7–7,5 GB, lo que permite ejecución local en portátiles y escritorios sin GPU dedicada mediante llama.cpp u Ollama.
- Aplicaciones de accesibilidad y productividad: usuarios que trabajan con atajos de una sola tecla en Figma, Blender o juegos WASD pueden mantener el layout limpio y convertir el texto solo al final.
- Integración en pipelines de escritorio: el toolkit de inferencia local y los Modelfiles de Ollama del repositorio GitHub permiten empaquetar el motor dentro de un cliente IME sin dependencia de servicios en la nube.
- Corrección de tecleo en pinyin: la recuperación de intercambios de teclas adyacentes (por ejemplo, "zhegn" a 正 o "kaung" a 框) resulta útil en motores de entrada que deben tolerar errores humanos sin diccionario externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta una latencia P50 de aproximadamente 185 ms para la variante 4B en MLX sobre Apple M5 Pro, y una ganancia de 13–16 puntos porcentuales de recuerdo de homófonos al usar la retícula de bigramas local de 0,3 ms. No se proporcionan cifras para la variante 9B ni métricas como MMLU, HumanEval o GSM8K, que además no son representativas para una tarea de transliteración.

## Requisitos de hardware

- VRAM estimada: entre 5,7 y 7,5 GB según la cuantización (Q4_K_M en el extremo inferior, Q8_0 en el superior), según el autor.
- GPU recomendadas: no se especifican modelos concretos; por el rango de memoria, una RTX 4090 (24 GB) o una A100/H100 permiten ejecutar Q8_0 con holgura, aunque el modelo está pensado para inferencia local en CPU.
- GPU de consumo: cabe en tarjetas con 8 GB o más de VRAM en Q4_K_M; en Q8_0 conviene disponer de 10–12 GB.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (con Modelfiles del repositorio), MLX en Apple Silicon y runtimes WebAssembly para la variante 0.8B.
- Latencia y throughput: solo se documenta P50 de aproximadamente 185 ms para 4B MLX en Apple M5 Pro; no hay datos para 9B ni cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 4.3 9B | 8.953.803.264 | No disponible | Transliteración IME, 12 idiomas | Apache 2.0 | GGUF, Safetensors, MLX |
| UnimeType Transliteration 4.3 4B | No disponible | No disponible | Transliteración IME, mismo conjunto de idiomas | Apache 2.0 | GGUF, Safetensors, MLX |
| UnimeType Transliteration 4.3 0.8B | No disponible | No disponible | Transliteración IME para edge y WASM | Apache 2.0 | GGUF, Safetensors, MLX |
| Qwen3.5-9B (modelo base) | 9B (aproximado) | No disponible | Modelo de lenguaje general | No disponible en la información | Safetensors |

La comparación más directa es con las otras variantes de la propia familia: el 9B es la opción de mayor precisión offline, el 4B se sitúa como punto de equilibrio para escritorio y el 0.8B está orientado a móvil y navegador. Frente al modelo base Qwen3.5-9B, la diferencia es de especialización: el ajuste fino sustituye la conversación general por una tarea de conversión determinista. No se dispone de información sobre otros modelos de transliteración comparables.

## Limitaciones y advertencias

- El modelo está especializado en transliteración; no es adecuado para conversación general, razonamiento abierto ni generación de código libre.
- Riesgo de alucinación en la selección de hanzi u otros caracteres cuando la entrada es ambigua o el contexto circundante es escaso; el autor recomienda usar contexto y léxico para mitigarlo.
- No se documenta la longitud de contexto, por lo que entradas muy largas pueden degradar la conversión o truncarse.
- El rendimiento depende del modo de salida y del idioma; los 13 modos no están cubiertos por métricas públicas en esta información.
- La latencia de 185 ms corresponde a la variante 4B en MLX; no hay garantías equivalentes para el 9B en otros entornos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B, cuya licencia no se detalla en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente del comportamiento en producción.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/UnimeType/Transliteration-4.3-9B-GGUF)
- [Modelo base Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
- [Toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3 (GitHub)](https://github.com/UnimeType/transliteration)
- [Playground interactivo (Hugging Face Space)](https://huggingface.co/spaces/UnimeType/Transliteration-Playground)
- [Descarga de la aplicación de teclado UnimeType](https://unimetype.com/download)
- [Sitio web de UnimeType](https://unimetype.com/)
- [Variante 0.8B](https://huggingface.co/UnimeType/Transliteration-4.3-0.8B)
- [Variante 2B](https://huggingface.co/UnimeType/Transliteration-4.3-2B)
- [Variante 4B](https://huggingface.co/UnimeType/Transliteration-4.3-4B)
- [Variante 9B en MLX 6-bit](https://huggingface.co/UnimeType/Transliteration-4.3-9B)
- [Variante 9B en BF16 Safetensors](https://huggingface.co/UnimeType/Transliteration-4.3-9B-Safetensors)
