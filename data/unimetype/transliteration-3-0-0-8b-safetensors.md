# UnimeType/Transliteration-3.0-0.8B-Safetensors

## Resumen

UnimeType Transliteration 3.0 0.8B es un modelo de transliteracion orientado a motores de entrada (IME) que convierte texto romanizado o escrito en ASCII a la escritura nativa de 12 idiomas, incluyendo pinyin chino, romaji japones, hinglish hindi, arabizi arabe, cirilico ruso, griego, vietnamita, espanol, frances, portugues, aleman e italiano. Lo desarrolla UnimeType y se presenta como un motor determinista que funciona en dispositivo, pensado para sustituir el cambio manual de teclados por una unica distribucion ASCII que se convierte en el lugar solo cuando el usuario lo desea.

El modelo es un fine-tune del Qwen/Qwen3.5-0.8B en BF16 sin cuantizar, con 752.393.024 parametros reales y un repositorio de 1,5 GB en formato safetensors. Su proposito es resolver la friccion de escribir en multiples alfabetos dentro de aplicaciones de productividad, editores de codigo, terminales y mensajeria, preservando terminos en ingles, menciones, URLs, rutas de fichero y numeros sin alterarlos.

La version 3.0 introduce una arquitectura de entrenamiento "capability-first anti-crutch" con representacion balanceada en cuatro vias, soporte opcional de lattice de bigramas y una plantilla de chat sin modo de razonamiento que elimina la latencia de CoT. La familia completa incluye variantes de 0.8B, 2B, 4B y 9B, distribuidas en MLX 6-bit, BF16 safetensors y GGUF Q4_K_M/Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-0.8B), con plantilla de chat no-thinking |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repo), MLX 6-bit, GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); tambien MLX y GGUF en repos separados |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Protocolo de inferencia | unimetype-convert-short-v3 (0 tokens de system prompt) |
| Modos de salida | 13 (incluye romaji natural y kana) |
| Tamano del repositorio | 1,5 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer decoder-only, y se ajusta mediante SFT hibrido con una representacion de cuatro vias: un 47,5% de ejemplos con entrada romanizada sin hanzi (bare) o con segmentacion silabica determinista ("seg"), un 24,2% de ejemplos con lattice ruidoso o conflictivo que el modelo debe sobrescribir segun el contexto, y un 28,3% de ejemplos con lattice de bigramas limpio. Este diseno permite que el modelo funcione de forma autonoma, sin diccionario externo, recuperando errores tipicos de pinyin difuso (in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, u/ü) y swaps de teclas adyacentes (por ejemplo, "zhegn" a 正 o "kaung" a 框), mientras que los clientes de escritorio de UnimeType pueden aportar un lattice local de bigramas de 0,3 ms para mejorar la recuperacion de homofonos entre 13 y 16 puntos porcentuales.

El entrenamiento incluye datos bilingues tecnicos autenticos de entornos de desarrollo y trabajo, contexto circundante bidireccional (formato "before ... after" y comas iniciales), un lexicon personal con refuerzo de aciertos y resistencia a distractores, y reconversion cerrada cinco veces con salidas rechazadas. La plantilla de chat incorpora las etiquetas think vacias directamente en chat_template.jinja, de modo que el modelo emite texto convertido desde el primer token sin latencia de cadena de pensamiento. El protocolo usa cero tokens de system prompt.

## Capacidades

- Transliteracion de pinyin chino a hanzi, incluyendo pinyin continuo sin espacios y recuperacion de errores tipograficos y de teclas adyacentes.
- Conversion de romaji japones en dos modos: natural y kana.
- Transliteracion de hinglish hindi, arabizi arabe, cirilico ruso, griego (greeklish) y vietnamita.
- Conversion de texto romanizado a espanol, frances, portugues, aleman e italiano con sus diacriticos y caracteres propios.
- Preservacion de terminos en ingles inline, menciones @handles, URLs, fragmentos de codigo, rutas de fichero, numeros y saltos de linea.
- Soporte de contexto circundante bidireccional para desambiguar homofonos.
- Soporte de lexicon personal con hits positivos y resistencia a distractores.
- Reconversion cerrada con lista de salidas rechazadas.
- Modo no-thinking integrado en la plantilla, sin latencia de CoT.
- Inferencia determinista en dispositivo, sin dependencia de red.
- No se menciona soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Escritura multilingue en aplicaciones de mensajeria: el usuario mantiene una distribucion ASCII unica y convierte pinyin, romaji o arabizi a escritura nativa en el mismo campo de texto de Slack, WhatsApp, WeChat o LINE, sin cambiar de teclado ni de aplicacion.
- Edicion de codigo y terminal: al preservar fragmentos de codigo, rutas de fichero, URLs y numeros, el modelo permite escribir comandos y variables en ASCII sin que la transliteracion los altere, lo que encaja en flujos de IDE y terminal.
- Atajos de teclado en herramientas creativas: en Figma, Blender o juegos con controles WASD, la distribucion ASCII se mantiene limpia y la conversion solo se activa cuando el usuario la solicita, evitando conflictos con atajos de una sola tecla.
- Redaccion de documentacion tecnica bilingue: el modelo conserva terminos en ingles inline y aplica diacriticos correctos en espanol, frances, portugues, aleman o italiano, util para documentacion de producto con code-switching frecuente.
- Entrada de texto en movil y navegador: con un footprint de 0,6 a 0,8 GB y despliegue WASM o en dispositivo, es adecuado para teclados moviles y aplicaciones web que necesitan transliteracion sin conexion.
- Comunicacion en idiomas de escritura no latina para equipos distribuidos: la recuperacion de pinyin difuso y la conversion de cirilico, griego y vietnamita permiten a usuarios no nativos escribir en la escritura local sin dominar el teclado nativo.
- Procesamiento por lotes de texto romanizado: al ser un modelo de generacion de texto con protocolo corto, puede integrarse en pipelines que normalizan entradas romanizadas a escritura nativa antes de indexar o analizar contenido.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y de la suite ciega de 648 casos sin solapamiento del autor.

| Benchmark | Modelo | Resultado |
|---|---|---|
| Suite ciega 648 casos (zero-overlap) | Transliteration-3.0-4B | 81,0% |
| Suite ciega 648 casos (MLX 6-bit, P50 173 ms) | Transliteration-3.0-4B | 80,7% |
| Suite ciega 648 casos | Transliteration-3.0-0.8B | 70,7% |
| Suite ciega 648 casos | Transliteration-2.0-4B | 65,0% |
| Suite ciega 648 casos | Transliteration-2.0-9B | 68,7% |
| Holdout-Unspaced 41 (pinyin continuo) | Transliteration-3.0-9B | 43,9% |
| Holdout-Unspaced 41 (pinyin continuo) | Transliteration-3.0-4B | 41,5% |
| Holdout-Unspaced 41 (pinyin continuo) | DeepSeek V4.1 Flash (cloud) | 29,3% |

Latencia P50 en Apple M5 Pro segun la model card: 67 ms para 0.8B, 106 ms para 2B, 173 ms para 4B y 471 ms para 9B. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en BF16 para el modelo completo; entre 0,6 y 0,8 GB en MLX 6-bit o GGUF Q4_K_M segun la model card.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM libre para BF16; Apple Silicon con MLX para las variantes 6-bit; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en RTX 3060, RTX 4060, RTX 4090 y similares, asi como en portatiles con GPU integrada y en moviles mediante WASM.
- Opciones de despliegue: transformers, vLLM, llama.cpp, LM Studio, Ollama (con Modelfiles publicados en el repositorio de GitHub) y MLX en Apple Silicon.
- Latencia: P50 de 67 ms en M5 Pro para 0.8B con MLX 6-bit; el resto de tiers escala hasta 471 ms en 9B. No se dispone de datos de throughput para BF16 en GPU dedicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 3.0 0.8B | 752 M | no disponible | Transliteracion IME 12 idiomas | apache-2.0 | HF (safetensors, MLX, GGUF) |
| UnimeType Transliteration 3.0 2B | no disponible | no disponible | Transliteracion IME 12 idiomas | apache-2.0 | HF (safetensors, MLX, GGUF) |
| UnimeType Transliteration 3.0 4B | no disponible | no disponible | Transliteracion IME 12 idiomas | apache-2.0 | HF (safetensors, MLX, GGUF) |
| UnimeType Transliteration 3.0 9B | no disponible | no disponible | Transliteracion IME 12 idiomas | apache-2.0 | HF (safetensors, MLX, GGUF) |

No se dispone de informacion sobre modelos de terceros comparables en la misma categoria de transliteracion IME en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en transliteracion; no es un modelo generalista y no se han publicado resultados en benchmarks como MMLU, HumanEval o GSM8K.
- La suite de evaluacion es propia del autor (648 casos) y puede no reflejar el rendimiento en dominios o variantes dialectales no cubiertas.
- El rendimiento en pinyin continuo sin espacios es bajo en terminos absolutos (43,9% en el tier 9B), por lo que la entrada sin segmentacion silabica sigue siendo un caso dificil.
- El modelo puede alucinar conversiones en entradas ambiguas o muy alejadas de la distribucion de entrenamiento; se recomienda validacion en produccion para textos criticos.
- La preservacion de codigo, URLs y rutas depende del entrenamiento y no de un parser determinista, por lo que conviene verificar en pipelines automatizados.
- No se documentan sesgos especificos ni evaluaciones de seguridad o toxicidad en la informacion disponible.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B puede tener condiciones adicionales que conviene revisar antes de desplegar.
- La longitud de contexto no esta documentada, lo que limita la planificacion de cargas con entradas largas.
- El modelo esta disenado para inferencia en dispositivo; el uso en servidor con vLLM es posible pero no es el escenario principal documentado.

## Enlaces

- Hugging Face (safetensors BF16): https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-Safetensors
- Hugging Face (MLX 6-bit): https://huggingface.co/UnimeType/Transliteration-3.0-0.8B
- Hugging Face (GGUF Q4_K_M y Q8_0): https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-GGUF
- Repositorio GitHub con toolkit de inferencia local, Modelfiles de Ollama y especificacion short-v3: https://github.com/UnimeType/transliteration
- Space de playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicacion de teclado UnimeType: https://unimetype.com/download
- Sitio web de UnimeType: https://unimetype.com/
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
