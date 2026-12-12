# UnimeType/Transliteration-4.3-0.8B

## Resumen

UnimeType Transliteration 4.3 0.8B es un modelo de transliteración determinista disenado para funcionar como motor de método de entrada (IME) en local, es decir, sobre el propio dispositivo del usuario. Lo desarrolla UnimeType y deriva por ajuste fino del modelo base Qwen/Qwen3.5-0.8B en precision BF16 sin cuantizar. Su proposito es convertir texto escrito en ASCII o en romanizacion (pinyin, romaji, hinglish, arabizi, etc.) a la escritura nativa correspondiente, abarcando 12 idiomas y 13 modos de salida.

La relevancia del modelo radica en su enfoque de teclado unico: el usuario mantiene una disposicion ASCII limpia para atajos de una tecla, comandos LaTeX, controles de juegos o flujos de terminal, y solo convierte a escritura nativa cuando lo necesita. Con 752.393.024 parametros reales y un tamano de repositorio de 0.6 GB, esta pensado para ejecucion en el borde (edge), movil y navegador via WASM.

El modelo se distribuye en formato MLX de 6 bits para Apple Silicon, con variantes adicionales de la familia (0.8B, 2B, 4B, 9B) en BF16 Safetensors y GGUF. La version 3.0 introduce una arquitectura de entrenamiento "capability-first anti-crutch" que permite funcionar de forma autonoma o con una red de bigramas opcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-0.8B) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit (este repo); GGUF Q4_K_M y Q8_0 en variantes; BF16 Safetensors |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX 6-bit) |

## Arquitectura y entrenamiento

El modelo es un transformer derivado de Qwen3.5-0.8B, ajustado mediante SFT (supervised fine-tuning) con un esquema de representacion balanceado en cuatro vias: un 47.5% de casos "bare" sin hanzi y segmentacion silabica determinista, un 24.2% de casos con lattice ruidoso o conflictivo para forzar la resistencia a candidatos erroneos, y un 28.3% de casos con lattice de bigramas limpio. Este diseno "capability-first anti-crutch" permite que el modelo funcione de forma autonoma sin diccionario externo, recuperando pinyin difuso nativo (in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, u/u) y correccion de teclas adyacentes intercambiadas (zhegn a 正, kaung a 框, xign a 性, naincha a 奶茶).

El entrenamiento incluye datos de code-switching real de desarrolladores y entornos laborales, contexto bidireccional circundante (leading-comma y "before ... after"), un lexicon personal con hits positivos y resistencia a distractores, y reconversion cerrada 5x. La plantilla de chat integra las etiquetas think vacias directamente en chat_template.jinja, de modo que el modelo emite texto convertido desde el primer token sin latencia de cadena de pensamiento. El protocolo es unimetype-convert-short-v3, con 0 tokens de system-prompt.

## Capacidades

- Transliteracion determinista de texto romanizado a escritura nativa en 12 idiomas y 13 modos de salida.
- Conversion de pinyin chino, romaji japones (modos natural y kana), hinglish hindi, arabizi arabe, ruso, griego, vietnamita, espanol, frances, portugues, aleman e italiano.
- Preservacion de terminos en ingles inline, @handles, URLs, fragmentos de codigo, rutas de archivo, numeros y saltos de linea.
- Recuperacion de pinyin difuso nativo sin diccionario externo (variantes in/ing, en/eng, an/ang, etc.).
- Correccion de teclas adyacentes intercambiadas (por ejemplo zhegn a 正).
- Soporte opcional de lattice de bigramas para mejorar la recuperacion de homofonos (+13-16 pp en clientes de escritorio UnimeType).
- Contexto circundante bidireccional y lexicon personal con resistencia a distractores.
- Reconversion cerrada 5x con salidas rechazadas.
- Plantilla no-thinking con 0 latencia de CoT: emite texto en el primer token.
- Capacidades multilingues en 13 idiomas declarados.

## Casos de uso

- Teclado unico multiidioma en escritorio: el usuario mantiene una disposicion ASCII para atajos de una tecla en Figma o Blender, comandos LaTeX en Overleaf o controles WASD en juegos, y convierte a escritura nativa solo cuando lo necesita, sin cambiar de teclado entre aplicaciones.
- Entrada de texto en movil y navegador: con un tamano de 0.6-0.8 GB y cuantizacion MLX 6-bit, el modelo cabe en dispositivos de borde y puede ejecutarse via WASM en el navegador, ofreciendo transliteracion sin conexion.
- Mensajeria multiplataforma: conversion in-place de texto romanizado en Slack, Mail, WhatsApp, WeChat o LINE, preservando @handles, URLs y terminos en ingles inline.
- Flujos de terminal e IDE: al conservar rutas de archivo, fragmentos de codigo y numeros, el modelo permite escribir comandos y luego convertir solo el texto natural sin romper la sintaxis.
- Escritura en chino con pinyin difuso: recuperacion nativa de variantes in/ing, en/eng, an/ang y correccion de teclas adyacentes sin necesidad de diccionario externo, util para usuarios con tecleo impreciso.
- Entrada en arabe con arabizi o hindi con hinglish: usuarios que escriben en alfabeto latino pueden obtener la escritura nativa correspondiente de forma determinista.
- Procesamiento por lotes de normalizacion de texto: integracion en pipelines que necesiten convertir grandes volumenes de texto romanizado a escritura nativa con bajo coste computacional.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado |
|---|---|---|
| Suite ciega de 648 casos (zero-overlap) | Transliteration-3.0-4B | 81.0% |
| Suite ciega de 648 casos (zero-overlap) | Transliteration-3.0-4B (MLX 6-bit) | 80.7% (P50 173 ms) |
| Suite ciega de 648 casos (zero-overlap) | Transliteration-2.0-4B | 65.0% |
| Suite ciega de 648 casos (zero-overlap) | Transliteration-3.0-0.8B | 70.7% |
| Suite ciega de 648 casos (zero-overlap) | Transliteration-2.0-9B | 68.7% |
| Holdout-Unspaced 41 (pinyin continuo sin espacios) | Transliteration-3.0-9B | 43.9% |
| Holdout-Unspaced 41 (pinyin continuo sin espacios) | Transliteration-3.0-4B | 41.5% |
| Holdout-Unspaced 41 (pinyin continuo sin espacios) | DeepSeek V4.1 Flash (cloud) | 29.3% |

Los datos de benchmarks corresponden a la familia 3.0; no se han publicado resultados especificos para la version 4.3 en la informacion disponible. La latencia P50 de 67 ms corresponde al tier 0.8B en MLX 6-bit sobre Apple M5 Pro.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0.6-0.8 GB para el tier 0.8B en MLX 6-bit.
- GPU recomendadas: Apple Silicon (MLX) para este repositorio; las variantes BF16 Safetensors permiten ejecucion en GPU NVIDIA (A100, H100, RTX 4090) via PyTorch o vLLM.
- Cabe en GPU de consumo: si, el tier 0.8B en 6-bit o GGUF Q4_K_M cabe en cualquier GPU consumer moderna e incluso en dispositivos moviles y navegador via WASM.
- Opciones de despliegue: MLX (este repo), llama.cpp, LM Studio, Ollama (con Modelfiles disponibles en el repositorio GitHub), vLLM y PyTorch con las variantes BF16 Safetensors.
- Latencia y throughput: P50 de 67 ms para el tier 0.8B en MLX 6-bit sobre Apple M5 Pro; P50 de 106 ms para 2B, 173 ms para 4B y 471 ms para 9B en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (suite ciega) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 4.3 0.8B | 752 M | no disponible | no disponible (familia 3.0: 70.7% en 0.8B) | Apache 2.0 | MLX 6-bit, GGUF, BF16 |
| UnimeType Transliteration 3.0 4B | no disponible | no disponible | 81.0% | Apache 2.0 | MLX 6-bit, GGUF, BF16 |
| UnimeType Transliteration 3.0 9B | no disponible | no disponible | 43.9% en Holdout-Unspaced 41 | Apache 2.0 | MLX 6-bit, GGUF, BF16 |
| DeepSeek V4.1 Flash (cloud) | no disponible | no disponible | 29.3% en Holdout-Unspaced 41 | no disponible | API cloud |

No se dispone de comparativas con modelos de transliteracion de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado datos de sesgo para este modelo; al derivar de Qwen3.5-0.8B, puede heredar sesgos del modelo base.
- Riesgo de alucinacion en transliteraciones ambiguas, especialmente en pinyin continuo sin espacios, donde el mejor resultado de la familia es del 43.9%.
- La longitud de contexto no esta documentada en la informacion disponible, lo que limita la planificacion de cargas con entradas largas.
- El modelo esta optimizado para transliteracion determinista de entrada corta (protocolo short-v3), no para generacion de texto abierto ni razonamiento general.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3.5-0.8B.
- El repositorio principal esta en formato MLX 6-bit, orientado a Apple Silicon; para otros entornos hay que recurrir a las variantes BF16 o GGUF.
- La version 4.3 no cuenta con benchmarks publicados propios; los datos de rendimiento disponibles corresponden a la familia 3.0.
- El modelo tiene solo 21 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/UnimeType/Transliteration-4.3-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio GitHub (toolkit, Ollama Modelfiles y especificacion short-v3): https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicacion UnimeType Keyboard: https://unimetype.com/download
- Sitio web de UnimeType: https://unimetype.com/
- Variante BF16 Safetensors: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-Safetensors
- Variante GGUF: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-GGUF
