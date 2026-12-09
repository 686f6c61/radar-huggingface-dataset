# UnimeType/Transliteration-3.0-4B-GGUF

## Resumen

UnimeType Transliteration 3.0 4B es un modelo de lenguaje especializado en transliteración para motores de entrada (IME) que funciona en local. Lo desarrolla UnimeType y parte del modelo base Qwen/Qwen3.5-4B, sobre el que se ha aplicado un fine-tuning supervisado (SFT) para convertir texto romanizado o escrito en ASCII a la escritura nativa de 12 idiomas y 13 modos de salida: pinyin chino, romaji japonés (en variantes natural y kana), hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.

La propuesta del modelo es resolver un problema cotidiano de los usuarios multilingües: disponer de un único teclado ASCII limpio que permita escribir en cualquier aplicación (editores de código, terminal, juegos, mensajería) y convertir el texto a escritura nativa solo cuando se desee, sin cambiar de distribución de teclado ni de aplicación. Para ello el modelo está entrenado con el protocolo `unimetype-convert-short-v3`, que no consume tokens de system prompt y admite entrada segmentada por sílabas o con soporte opcional de una retícula de bigramas.

Con 4.205.751.296 parámetros y un tamaño de repositorio de 7,2 GB en formato GGUF, el modelo se distribuye en cuantizaciones Q4_K_M y Q8_0, pensadas para ejecución en dispositivos de consumo mediante llama.cpp, Ollama o LM Studio. La versión 3.0 declara una mejora de 16 puntos porcentuales de precisión frente a la 2.0 en la misma talla y una latencia P50 de 173 ms en Apple M5 Pro con MLX 6-bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4-bit k-quant) y Q8_0 (8-bit) en GGUF; BF16 en safetensors y MLX 6-bit en otros repositorios de la familia |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (este repositorio); safetensors BF16 y MLX 6-bit en los repositorios hermanos de la familia |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4B parámetros, y se especializa mediante fine-tuning supervisado con un esquema que el autor denomina "4-Way Capability-First Anti-Crutch Hybrid SFT". El entrenamiento combina cuatro representaciones de forma equilibrada: un 47,5 % de casos sin hanzi y con segmentación silábica determinista ("seg"), un 24,2 % de retícula ruidosa o conflictiva para forzar la corrección por contexto, y un 28,3 % de retícula limpia de bigramas ("lattice"). El objetivo es que el modelo funcione de forma autónoma con recuperación difusa de pinyin (confusiones `in/ing`, `en/eng`, `an/ang`, `zh/z`, `ch/c`, `sh/s`, `n/l`, `ü/u`) y de intercambios de teclas adyacentes (`zhegn` → 正, `kaung` → 框), sin depender de un diccionario externo, y que además pueda aprovechar una retícula local de bigramas de 0,3 ms cuando el cliente de escritorio la proporciona.

El protocolo de conversión `unimetype-convert-short-v3` opera con cero tokens de system prompt y admite entrada desnuda o segmentada por sílabas, con soporte opcional de retícula de bigramas. El modelo está entrenado para preservar términos en inglés insertados en el texto, menciones `@handle`, URLs, fragmentos de código, rutas de fichero, números y saltos de línea, y para manejar contexto circundante (coma inicial y construcciones "before … after") y un léxico personal. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Transliteración de pinyin chino a caracteres hanzi, con tolerancia a errores de pinyin difuso y a intercambios de teclas adyacentes.
- Transliteración de romaji japonés en dos modos de salida: `natural` y `kana`.
- Conversión de hinglish (hindi romanizado) a escritura devanagari.
- Conversión de arabizi (árabe romanizado) a escritura árabe.
- Transliteración de ruso, griego y vietnamita romanizados a sus escrituras nativas.
- Transliteración de español, francés, portugués, alemán e italiano (modos de salida para estas lenguas latinas).
- Preservación de términos en inglés, `@handles`, URLs, fragmentos de código, rutas de fichero, números y saltos de línea durante la conversión.
- Soporte de contexto circundante (coma inicial, construcciones "before … after") y de léxico personal.
- Soporte opcional de retícula de bigramas local para mejorar la recuperación de homófonos en clientes de escritorio.
- Capacidad declarada de generación de texto al estar basado en un modelo conversacional (`text-generation`, etiqueta `conversational`), aunque su especialización es la transliteración.
- No se indica soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Teclado IME de escritorio: integrar el modelo en un cliente de escritorio (macOS, Windows, Linux) para convertir en el sitio el texto romanizado a escritura nativa sin cambiar de distribución de teclado, aprovechando la latencia P50 de 173 ms en Apple M5 Pro con MLX 6-bit.
- Escritura multilingüe en aplicaciones de mensajería: el usuario escribe en ASCII en Slack, Mail, WhatsApp, WeChat o LINE y el modelo translitera solo cuando se solicita, preservando URLs y menciones.
- Entornos de desarrollo y terminal: mantener un layout ASCII limpio para atajos de una tecla en Figma o Blender, comandos LaTeX en Overleaf, controles WASD en juegos y flujos de terminal o IDE, y convertir a escritura nativa únicamente el texto que lo requiera.
- Procesamiento por lotes de texto romanizado: usar la variante Q8_0 con llama.cpp o LM Studio para normalizar grandes volúmenes de pinyin, romaji o hinglish a escritura nativa en pipelines offline.
- Aplicaciones móviles y web: desplegar la cuantización Q4_K_M en runtimes móviles o WebAssembly para ofrecer transliteración en el dispositivo sin conexión.
- Investigación en IME y transliteración: emplear el modelo como referencia reproducible para evaluar la recuperación de pinyin difuso y la corrección de errores de tecleo, dado que el autor publica una suite ciega de 648 casos y un conjunto Holdout-Unspaced de 41 casos.
- Asistentes de escritura para usuarios bilingües: combinar el modelo con un léxico personal para adaptar la transliteración a nombres propios y jerga del usuario, manteniendo el contexto circundante de la frase.

## Benchmarks y rendimiento

| Benchmark | Modelo / variante | Resultado |
|---|---|---|
| Suite ciega de 648 casos (zero-overlap) | Transliteration-3.0-4B (BF16) | 81,0 % |
| Suite ciega de 648 casos (zero-overlap) | Transliteration-3.0-4B (MLX 6-bit) | 80,7 % (P50 173 ms en M5 Pro) |
| Suite ciega de 648 casos (zero-overlap) | Transliteration-2.0-4B | 65,0 % |
| Suite ciega de 648 casos (zero-overlap) | Transliteration-3.0-0.8B | 70,7 % |
| Suite ciega de 648 casos (zero-overlap) | Transliteration-2.0-9B | 68,7 % |
| Holdout-Unspaced 41 (pinyin continuo sin espacios) | Transliteration-3.0-9B | 43,9 % |
| Holdout-Unspaced 41 (pinyin continuo sin espacios) | Transliteration-3.0-4B | 41,5 % |
| Holdout-Unspaced 41 (pinyin continuo sin espacios) | DeepSeek V4.1 Flash (cloud) | 29,3 % |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,7–3,5 GB para la variante de 4B según el autor, coherente con Q4_K_M (unos 2,7 GB) y Q8_0 (unos 3,5 GB); el repositorio completo ocupa 7,2 GB.
- GPU recomendadas: no se especifican modelos de GPU concretos; el autor reporta latencias en Apple Silicon (M5 Pro) con MLX 6-bit.
- Cabe en GPU de consumo: sí, con las cuantizaciones Q4_K_M y Q8_0 en tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (el autor publica Modelfiles), MLX en Apple Silicon, vLLM con safetensors BF16, y runtimes móviles o WebAssembly con Q4_K_M.
- Latencia y throughput: P50 de 173 ms en M5 Pro con MLX 6-bit para la variante de 4B; no se detalla throughput en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration-3.0-4B | 4,2 B | no disponible | 81,0 % (suite de 648 casos) | apache-2.0 | GGUF, safetensors, MLX |
| UnimeType Transliteration-3.0-9B | no disponible | no disponible | 43,9 % en Holdout-Unspaced 41 | apache-2.0 | GGUF, safetensors, MLX |
| UnimeType Transliteration-3.0-0.8B | no disponible | no disponible | 70,7 % (suite de 648 casos) | apache-2.0 | GGUF, safetensors, MLX |
| Qwen/Qwen3.5-4B (base) | 4,2 B | no disponible | no disponible | no disponible | safetensors |
| DeepSeek V4.1 Flash (cloud) | no disponible | no disponible | 29,3 % en Holdout-Unspaced 41 | no disponible | API en la nube |

## Limitaciones y advertencias

- El modelo está especializado en transliteración; su uso como modelo conversacional general puede degradar la calidad frente al Qwen3.5-4B base.
- El autor reporta una precisión del 81,0 % en su suite ciega de 648 casos, lo que implica que aproximadamente uno de cada cinco casos no se resuelve correctamente; en pinyin continuo sin espacios la precisión baja al 41,5 % en la variante de 4B.
- No se detalla la longitud de contexto soportada, lo que limita la planificación de entradas largas.
- El rendimiento en lenguas distintas de las 13 cubiertas no está garantizado.
- Riesgo de alucinación en términos desconocidos o en entradas ambiguas, especialmente en pinyin difuso y en intercambios de teclas adyacentes.
- La licencia apache-2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen3.5-4B y las condiciones de la aplicación UnimeType.
- La información sobre sesgos conocidos no está disponible en la documentación proporcionada.
- Las cifras de latencia proceden de mediciones en Apple Silicon con MLX; el rendimiento en otras plataformas puede diferir.

## Enlaces

- [Hugging Face: UnimeType/Transliteration-3.0-4B-GGUF](https://huggingface.co/UnimeType/Transliteration-3.0-4B-GGUF)
- [Modelo base: Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- [Repositorio GitHub del toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3](https://github.com/UnimeType/transliteration)
- [Playground interactivo en Hugging Face Spaces](https://huggingface.co/spaces/UnimeType/Transliteration-Playground)
- [Descarga de la aplicación de teclado UnimeType](https://unimetype.com/download?utm_source=huggingface&utm_medium=referral&utm_campaign=transliteration_3_0)
- [Sitio web de UnimeType](https://unimetype.com/?utm_source=huggingface&utm_medium=referral&utm_campaign=transliteration_3_0)
- [Variante 0.8B GGUF](https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-GGUF)
- [Variante 2B GGUF](https://huggingface.co/UnimeType/Transliteration-3.0-2B-GGUF)
- [Variante 9B GGUF](https://huggingface.co/UnimeType/Transliteration-3.0-9B-GGUF)
- [Variante 4B en safetensors BF16](https://huggingface.co/UnimeType/Transliteration-3.0-4B-Safetensors)
- [Variante 4B en MLX 6-bit](https://huggingface.co/UnimeType/Transliteration-3.0-4B)
