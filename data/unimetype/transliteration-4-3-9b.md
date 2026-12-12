# UnimeType/Transliteration-4.3-9B

## Resumen

UnimeType Transliteration 4.3 9B es un modelo de transliteración para motores de entrada (IME) desarrollado por UnimeType, afinado a partir de Qwen/Qwen3.5-9B. Su función es convertir texto romanizado o escrito en ASCII (pinyin, romaji, hinglish, arabizi, cyrillic, greeklish, vietnamita y lenguas latinas) al sistema de escritura nativo correspondiente, preservando términos en inglés, handles, URL, rutas de ficheros, código y saltos de línea. Cubre 12 idiomas con 13 modos de salida y está pensado para ejecutarse en local, sin conexión.

El modelo se distribuye en formato MLX cuantizado a 6 bits, con 8.953.803.264 parámetros totales y un repositorio de 7,3 GB, lo que lo sitúa como la variante insignia de la familia Transliteration 3.0 (que incluye también 0.8B, 2B y 4B). La familia se ofrece además en BF16 Safetensors para PyTorch/vLLM y en GGUF (Q4_K_M y Q8_0) para llama.cpp, LM Studio y Ollama.

Su relevancia actual radica en el enfoque "on-device": un único teclado para varios idiomas sin cambiar de distribución, con latencia de decodificación baja y un protocolo compacto (`unimetype-convert-short-v3`) que no consume tokens de system prompt. La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-9B); no se detalla si es denso o MoE |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit (este repo); la familia ofrece BF16 Safetensors y GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX 6-bit); también BF16 safetensors y GGUF en repos hermanos |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B sin cuantizar en BF16 y se afina mediante SFT híbrido con un esquema de representación equilibrado en cuatro vías: un 47,5 % de casos "bare" sin hanzi con segmentación silábica determinista, un 24,2 % de casos con lattice ruidoso o conflictivo, y un 28,3 % de casos con lattice Bigram limpio. Este diseño "capability-first anti-crutch" permite que el modelo funcione de forma autónoma con recuperación de pinyin difuso (in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, ü/u) y corrección de teclas adyacentes, sin necesidad de diccionario externo, y que además aproveche un lattice Bigram local de 0,3 ms cuando está disponible en los clientes de escritorio de UnimeType.

El entrenamiento incluye datos de code-switching técnico real, contexto envolvente (`before … after`), lexicon personal con resistencia a distractores y reconversión de conjunto cerrado. La plantilla de chat incorpora de forma incondicional las etiquetas think vacías, de modo que el modelo emite texto convertido desde el primer token, eliminando la latencia de cadena de pensamiento. No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Transliteración de pinyin chino a hanzi, incluido pinyin continuo sin espacios (Holdout-Unspaced).
- Conversión de romaji japonés en modos `natural` y `kana`.
- Transliteración de hinglish a devanagari, arabizi a árabe, cyrillic, greeklish, vietnamita y lenguas latinas (español, francés, portugués, alemán, italiano).
- Preservación de términos en inglés inline, `@handles`, URL, code spans, rutas de ficheros, números y saltos de línea.
- Recuperación de pinyin difuso y corrección de teclas adyacentes sin diccionario externo.
- Soporte opcional de lattice Bigram para aumentar la recuperación de homófonos (+13–16 pp según el autor).
- Contexto envolvente (`before … after`) y lexicon personal con resistencia a distractores.
- Reconversión de conjunto cerrado (`rejected_outputs`).
- Protocolo compacto `unimetype-convert-short-v3` con 0 tokens de system prompt.
- Generación de texto conversacional (pipeline text-generation), aunque su fin principal es la transliteración.
- No se documenta soporte de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Teclado IME de escritorio multiplataforma: el modelo convierte en el lugar la entrada romanizada a escritura nativa en macOS, Windows, Linux, iOS, Android y ChromeOS, manteniendo una distribución ASCII limpia para atajos de una tecla.
- Entornos de diseño y 3D: al conservar la distribución ASCII, permite usar atajos de Figma o Blender y controles WASD en juegos sin cambiar de teclado, transliterando solo cuando se solicita.
- Flujos de desarrollo y terminal: preserva comandos LaTeX en Overleaf, rutas de ficheros, code spans y URLs, por lo que puede integrarse en IDEs y terminales sin romper la sintaxis.
- Mensajería multilingüe: conversión en el lugar en Slack, Mail, WhatsApp, WeChat o LINE para usuarios que alternan entre idiomas en una misma frase.
- Aplicaciones móviles y de borde: la variante 0.8B de la familia (aproximadamente 0,6–0,8 GB, P50 67 ms en M5 Pro) permite despliegue en móvil y WASM en navegador; la 9B queda para equipos de escritorio con más recursos.
- Procesamiento por lotes de normalización de texto: conversión de corpus romanizados a escritura nativa preservando términos técnicos y estructura, útil en pipelines de datos multilingües.
- Asistentes de escritura con lexicon personal: el soporte de lexicon con resistencia a distractores permite adaptar la conversión al vocabulario propio del usuario (nombres, jerga, marcas).

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a la familia 3.0 y a la suite ciega de 648 casos sin solapamiento. No se han publicado resultados específicos de esta versión 4.3 en la información disponible.

| Modelo / prueba | Resultado | Notas |
|---|---|---|
| Transliteration-3.0-4B (suite ciega 648) | 81,0 % (MLX 6-bit 80,7 %, P50 173 ms) | Frente a 65,0 % de 2.0-4B |
| Transliteration-3.0-0.8B (suite ciega 648) | 70,7 % | Supera al 2.0-9B (68,7 %) |
| Transliteration-3.0-9B (Holdout-Unspaced 41) | 43,9 % | Pinyin chino continuo sin espacios |
| Transliteration-3.0-4B (Holdout-Unspaced 41) | 41,5 % | — |
| DeepSeek V4.1 Flash (Holdout-Unspaced 41) | 29,3 % | Referencia en la nube citada por el autor |
| Latencia 9B MLX 6-bit | P50 471 ms en Apple M5 Pro | Huella aproximada 5,7–7,5 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para la variante 9B: aproximadamente 5,7–7,5 GB según la información del autor (MLX 6-bit).
- GPU recomendadas: Apple Silicon (M-series) para MLX; para BF16 Safetensors, GPU con al menos 18–20 GB de VRAM (A100, H100, RTX 4090 24 GB).
- Cabe en GPU de consumo: sí, la variante 6-bit y las GGUF Q4_K_M/Q8_0 en tarjetas con 8–12 GB o más; la BF16 requiere 24 GB o superior.
- Opciones de despliegue: MLX (este repo), PyTorch/vLLM con BF16 Safetensors, llama.cpp, LM Studio y Ollama con GGUF; existe un toolkit de inferencia local y Modelfiles de Ollama en el repositorio de GitHub del autor.
- Latencia: P50 de 471 ms para el 9B MLX 6-bit en Apple M5 Pro; P50 de 173 ms para el 4B y 106 ms para el 2B en el mismo hardware.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| UnimeType Transliteration 4.3 9B | 8,95 B | no disponible | Apache 2.0 | MLX 6-bit, BF16, GGUF | Este modelo; 12 idiomas, 13 modos |
| UnimeType Transliteration 3.0 4B | no disponible | no disponible | Apache 2.0 | MLX 6-bit, BF16, GGUF | 81,0 % en suite ciega; P50 173 ms |
| UnimeType Transliteration 3.0 0.8B | no disponible | no disponible | Apache 2.0 | MLX 6-bit, BF16, GGUF | 70,7 % en suite ciega; P50 67 ms |
| DeepSeek V4.1 Flash | no disponible | no disponible | no disponible | API en la nube | 29,3 % en Holdout-Unspaced 41 |

La comparación con modelos de propósito general no resulta directa, ya que este modelo está especializado en transliteración de IME y no en razonamiento o generación abierta.

## Limitaciones y advertencias

- El modelo está especializado en transliteración; su uso como generador de texto general no está validado y puede degradar la calidad respecto al Qwen3.5-9B base.
- Riesgo de alucinación en la conversión de entradas ambiguas o fuera de distribución; la suite ciega del autor reporta un 81,0 % en el 4B, lo que implica errores residuales notables.
- El rendimiento en pinyin continuo sin espacios es limitado (43,9 % en el 9B según el autor).
- No se documentan sesgos específicos ni evaluación de sesgos en la información disponible.
- La longitud de contexto no está especificada; entradas muy largas podrían truncarse o degradar la calidad.
- La variante de este repositorio es MLX 6-bit; para otros runtimes deben usarse los repos hermanos (BF16 Safetensors o GGUF).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B y de los datos de entrenamiento.
- El modelo depende de la plantilla de chat con etiquetas think vacías para evitar latencia de CoT; integraciones que no respeten `chat_template.jinja` pueden comportarse de forma distinta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-4.3-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio GitHub (toolkit de inferencia, Modelfiles de Ollama, especificación short-v3): https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado: https://unimetype.com/download
- Sitio del autor: https://unimetype.com
- Variantes de la familia: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B, https://huggingface.co/UnimeType/Transliteration-3.0-2B, https://huggingface.co/UnimeType/Transliteration-3.0-4B, https://huggingface.co/UnimeType/Transliteration-3.0-9B
- Variantes BF16: https://huggingface.co/UnimeType/Transliteration-3.0-9B-Safetensors
- Variantes GGUF: https://huggingface.co/UnimeType/Transliteration-3.0-9B-GGUF
