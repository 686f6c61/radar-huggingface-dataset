# UnimeType/Transliteration-4.3-9B-Safetensors

## Resumen

UnimeType Transliteration 4.3 9B es un modelo de lenguaje especializado en transliteración para motores de entrada (IME) en dispositivo, desarrollado por UnimeType. Se trata de un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-9B en precisión BF16 sin cuantizar, con 8.953.803.264 parámetros totales. Su función es convertir texto romanizado o escrito en ASCII a escritura nativa en 12 idiomas y 13 modos de salida, preservando términos en inglés, handles, URLs, fragmentos de código, rutas de fichero, números y saltos de línea.

El modelo resuelve el problema de tener que cambiar de teclado entre aplicaciones o a mitad de frase: mantiene una disposición ASCII limpia para atajos de una tecla, comandos LaTeX, controles WASD o flujos de terminal, y convierte el texto romanizado in situ cuando el usuario lo desea. Cubre pinyin chino, romaji japonés (modos natural y kana), hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.

La versión 3.0 introduce una arquitectura de entrenamiento «capability-first anti-crutch» con representación balanceada en cuatro vías, plantilla no-thinking incondicional con cero latencia de CoT y una familia completa de cuatro niveles (0.8B, 2B, 4B y 9B). Este repositorio concreto aloja los pesos estándar en safetensors BF16 del nivel 9B, el de mayor precisión offline de la familia, con una latencia P50 de 471 ms en Apple M5 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-9B, tag `qwen3_5_text`) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 safetensors (este repo); la familia ofrece MLX 6-bit y GGUF Q4_K_M y Q8_0 en repos separados |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); tamano del repo 17.9 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso derivado de Qwen3.5-9B, con 8.953.803.264 parámetros. El ajuste fino se realizó sobre los pesos originales en BF16 sin cuantizar. El entrenamiento emplea una estrategia SFT híbrida denominada «4-Way Capability-First Anti-Crutch», con una representación balanceada: un 47.5% de casos bare sin hanzi o con segmentación silábica determinista («seg»), un 24.2% de casos con lattice ruidoso o conflictivo que debe sobrescribirse y un 28.3% de casos con lattice bigrama limpio. Esta mezcla permite que el modelo funcione de forma autónoma sin diccionario externo y que, cuando se le proporciona un lattice bigrama local, aproveche la recuperación de homófonos y sobrescriba candidatos engañosos según el contexto circundante.

El protocolo de conversión es `unimetype-convert-short-v3`, con 0 tokens de system prompt y soporte de entrada bare o segmentada por sílabas, más un lattice de palabras bigrama opcional. Entre las innovaciones destacables figuran el entrenamiento en code-switching técnico bilingüe auténtico, el contexto circundante bidireccional con coma inicial y formato «before … after», un lexicon personal con hits positivos y resistencia a distractores, y reconversión de conjunto cerrado 5× para salidas rechazadas. La plantilla de chat incorpora de forma incondicional las etiquetas think vacías directamente en `chat_template.jinja`, de modo que cada runtime emite el texto convertido en el primer token con cero latencia de CoT.

## Capacidades

- Transliteración determinista de texto romanizado o ASCII a escritura nativa en 12 idiomas y 13 modos de salida.
- Pinyin chino con recuperación de pinyin difuso nativo: confusiones `in/ing`, `en/eng`, `an/ang`, `zh/z`, `ch/c`, `sh/s`, `n/l` y `ü/u`.
- Recuperación de intercambio de teclas adyacentes sin diccionario externo: `zhegn` → 正, `kaung` → 框, `xign` → 性, `naincha` → 奶茶.
- Romaji japonés en modos natural y kana.
- Hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.
- Preservación de términos en inglés intercalados, `@handles`, URLs, fragmentos de código, rutas de fichero, números y saltos de línea.
- Soporte opcional de lattice bigrama local (0.3 ms) para recuperación adicional de homófonos (+13–16 pp) y sobrescritura de candidatos engañosos por contexto.
- Contexto circundante bidireccional con coma inicial y formato «before … after».
- Lexicon personal con hits positivos y resistencia a distractores.
- Reconversión de conjunto cerrado 5× sobre salidas rechazadas.
- Plantilla no-thinking con cero latencia de CoT.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Escritura multilingüe en el escritorio: el usuario mantiene una disposición ASCII y convierte pinyin, romaji o hinglish a escritura nativa in situ cuando lo necesita, sin cambiar de teclado entre Slack, Mail, WhatsApp, WeChat o LINE.
- Flujos de desarrollo con atajos de una tecla: al preservar el layout ASCII, permite mantener atajos de una tecla en Figma o Blender, controles WASD en juegos y comandos LaTeX en Overleaf sin conflicto con la entrada nativa.
- Terminal e IDE: la preservación de rutas de fichero, fragmentos de código, números y saltos de línea permite usar el modelo en entornos de línea de comandos y editores sin corromper la sintaxis.
- Mensajería con code-switching técnico: el entrenamiento en code-switching auténtico de desarrollador permite mezclar términos en inglés con escritura nativa en conversaciones de trabajo sin perder los términos técnicos.
- Corrección de pinyin difuso en dispositivo: la recuperación nativa de confusiones `in/ing`, `zh/z` o `n/l` y de teclas adyacentes permite escribir con errores tipográficos habituales y obtener el carácter correcto sin diccionario externo.
- Entrada con lexicon personal: el soporte de lexicon con hits positivos y resistencia a distractores permite adaptar la conversión a nombres propios, jerga de equipo o terminología de dominio.
- Despliegue offline de alta precisión: el nivel 9B en BF16 ofrece la máxima precisión de la familia para equipos de escritorio con recursos suficientes, con una latencia P50 de 471 ms en Apple M5 Pro.
- Integración como motor IME en aplicaciones: el protocolo `unimetype-convert-short-v3` con 0 tokens de system prompt y salida en el primer token facilita la integración en clientes de escritorio y apps de teclado.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a la suite ciega de 648 casos sin solapamiento y a la suite Holdout-Unspaced 41 de pinyin chino continuo sin espacios. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Benchmark | Modelo | Resultado |
|---|---|---|
| Suite ciega 648 casos | Transliteration-3.0-4B (BF16) | 81.0% |
| Suite ciega 648 casos | Transliteration-3.0-4B (MLX 6-bit) | 80.7% (P50 173 ms) |
| Suite ciega 648 casos | Transliteration-2.0-4B | 65.0% |
| Suite ciega 648 casos | Transliteration-3.0-0.8B | 70.7% |
| Suite ciega 648 casos | Transliteration-2.0-9B | 68.7% |
| Holdout-Unspaced 41 (pinyin continuo) | Transliteration-3.0-9B | 43.9% |
| Holdout-Unspaced 41 (pinyin continuo) | Transliteration-3.0-4B | 41.5% |
| Holdout-Unspaced 41 (pinyin continuo) | DeepSeek V4.1 Flash (nube) | 29.3% |

No se han publicado resultados de la suite ciega para el nivel 9B en la información disponible; solo se documentan los del 4B y el 0.8B, además del resultado de pinyin continuo del 9B.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17.9 GB solo para los pesos, más el overhead de activaciones y caché KV; se recomienda un mínimo de 24 GB de VRAM para margen operativo.
- GPU recomendadas: A100, H100 o RTX 4090 para BF16; en consumer GPU, una RTX 4090 (24 GB) es el mínimo práctico para BF16, y tarjetas con 16 GB requieren cuantización.
- Cabe en consumer GPU: sí, en RTX 4090 con BF16; en GPUs de 16 GB o menos es necesario recurrir a las variantes GGUF Q4_K_M o Q8_0 o a MLX 6-bit de la familia.
- Opciones de despliegue: transformers, vLLM, llama.cpp, LM Studio, Ollama (la model card enlaza Modelfiles y toolkit de inferencia local en GitHub), además de MLX en Apple Silicon.
- Huella de la familia 9B: aproximadamente 5.7–7.5 GB en las variantes cuantizadas (MLX 6-bit y GGUF).
- Latencia: P50 de 471 ms en Apple M5 Pro para el nivel 9B (la referencia de 173 ms corresponde al 4B en MLX 6-bit). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 4.3 9B (este) | 8.95B | no disponible | 43.9% en Holdout-Unspaced 41 | apache-2.0 | safetensors BF16, MLX 6-bit, GGUF |
| UnimeType Transliteration 3.0 4B | no disponible | no disponible | 81.0% en suite ciega 648; 41.5% en Holdout-Unspaced 41 | apache-2.0 | safetensors BF16, MLX 6-bit, GGUF |
| UnimeType Transliteration 3.0 0.8B | no disponible | no disponible | 70.7% en suite ciega 648 | apache-2.0 | safetensors BF16, MLX 6-bit, GGUF |
| DeepSeek V4.1 Flash (nube) | no disponible | no disponible | 29.3% en Holdout-Unspaced 41 | no disponible | servicio en nube |

No se dispone de datos de benchmarks estándar ni de otros modelos de transliteración comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado: está diseñado para transliteración en el contexto de un IME, no como modelo de propósito general; su uso fuera de esa tarea no está documentado.
- Riesgo de alucinación en la conversión: aunque el objetivo es determinista, la transliteración de pinyin difuso o de entradas ambiguas puede producir caracteres incorrectos, especialmente en pinyin continuo sin espacios (43.9% en Holdout-Unspaced 41 para el 9B).
- Dependencia del contexto: la recuperación de homófonos y la sobrescritura de candidatos engañosos dependen del lattice bigrama y del contexto circundante; sin ellos, la precisión en casos ambiguos es menor.
- Cobertura lingüística limitada a los 12 idiomas y 13 modos documentados; otros idiomas o sistemas de escritura no están soportados.
- Longitud de contexto no documentada, lo que impide garantizar el comportamiento en entradas largas.
- Sesgos: no se documentan sesgos específicos, pero al derivar de Qwen3.5-9B puede heredar los del modelo base.
- Licencia apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-9B y de los componentes de terceros.
- Requisitos de hardware elevados en BF16 (17.9 GB de pesos), lo que limita el despliegue en equipos sin GPU de gama alta o sin cuantización.
- Los benchmarks publicados son internos del autor y no han sido verificados de forma independiente.

## Enlaces

- [Hugging Face: UnimeType/Transliteration-4.3-9B-Safetensors](https://huggingface.co/UnimeType/Transliteration-4.3-9B-Safetensors)
- [Modelo base: Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
- [Toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3 (GitHub)](https://github.com/UnimeType/transliteration)
- [Playground interactivo (Hugging Face Space)](https://huggingface.co/spaces/UnimeType/Transliteration-Playground)
- [Descarga de la app de teclado UnimeType](https://unimetype.com/download?utm_source=huggingface&utm_medium=referral&utm_campaign=transliteration_3_0)
- [Sitio web de UnimeType](https://unimetype.com/?utm_source=huggingface&utm_medium=referral&utm_campaign=transliteration_3_0)
- [Variante 9B MLX 6-bit](https://huggingface.co/UnimeType/Transliteration-3.0-9B)
- [Variante 9B GGUF](https://huggingface.co/UnimeType/Transliteration-3.0-9B-GGUF)
- [Variante 4B BF16 Safetensors](https://huggingface.co/UnimeType/Transliteration-3.0-4B-Safetensors)
- [Variante 0.8B BF16 Safetensors](https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-Safetensors)
