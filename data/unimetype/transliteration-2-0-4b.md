# UnimeType/Transliteration-2.0-4B

## Resumen

UnimeType Transliteration 2.0 4B (v2.6) es un modelo de generacion de texto fine-tuneado a partir de Qwen/Qwen3.5-4B por UnimeType, disenado como motor de transliteracion offline para metodos de entrada (IME). Convierte texto escrito en alfabeto latino o ASCII (pinyin, romaji, hinglish, arabizi, greeklish, vietnamita romanizado, etc.) a la escritura nativa correspondiente, cubriendo 12 idiomas y 13 modos de salida sin necesidad de cambiar de teclado.

Su relevancia radica en que resuelve un problema practico de productividad: mantener una distribucion ASCII limpia para atajos de una tecla, comandos LaTeX, controles WASD o terminales, y convertir in-place solo cuando se necesita el script nativo. El modelo se distribuye en formato MLX 6-bit (orientado a Apple Silicon) y emplea el protocolo `unimetype-convert-short-v3`, con prompt de sistema vacio (0 tokens de prefijo) y compatibilidad drop-in con clientes de la familia Transliteration-2.0.

El repositorio corresponde a una release superseded: el autor recomienda migrar a Transliteration-3.4-4B para los 12 idiomas o a Transliteration-3.5-zh-4B / 3.5-zh-9B para chino e ingles. Esta ficha documenta la version 2.0-4B tal como se publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tune de Qwen/Qwen3.5-4B) |
| Parametros totales | 4B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit (este repo); BF16 Safetensors y GGUF Q4_K_M / Q8_0 en repos hermanos |
| Idiomas soportados | 12 idiomas / 13 modos: chino (pinyin), japones (romaji natural y kana), hindi (hinglish), arabe (arabizi), ruso, griego, vietnamita, espanol, frances, portugues, aleman, italiano |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx`; tamano del repo 10.3 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B en BF16 sin cuantizar y se fine-tunea para la tarea especifica de transliteracion determinista de entrada. La arquitectura subyacente es un transformer decoder-only de 4B parametros; el autor no detalla en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El dataset de entrenamiento se identifica como `dataset_v5.1`.

La innovacion principal es el protocolo `unimetype-convert-short-v3`: un mensaje de usuario en JSON compacto de una sola linea con prompt de sistema vacio, lo que elimina el overhead de prefijo y mantiene compatibilidad total con clientes existentes. El modelo preserva intactos terminos en ingles inline, `@handles`, URLs, fragmentos de codigo, rutas de fichero, numeros y saltos de linea. La version v2.6 anade recuperacion de erratas por teclas adyacentes (por ejemplo, `shujuuk` a 数据库, `yanchanghiu` a 演唱会) y precision de glosario con terminos dinamicos.

## Capacidades

- Transliteracion determinista de texto romanizado o ASCII a script nativo en 12 idiomas y 13 modos de salida.
- Chino pinyin, japones romaji en dos modos (natural y kana), hindi hinglish, arabe arabizi, ruso, griego, vietnamita, espanol, frances, portugues, aleman e italiano.
- Preservacion de elementos no transliterables: terminos en ingles inline, `@handles`, URLs, code spans, rutas de fichero, numeros y saltos de linea.
- Recuperacion de erratas de mecanografia rapida por teclas adyacentes (blind-typing typo repair).
- Soporte de glosario dinamico para terminos personalizados.
- Generacion de texto conversacional y modo text-generation (pipeline declarado).
- Multilingue: 12 idiomas de salida, con etiquetas de idioma en la model card para en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Metodo de entrada (IME) de escritorio en macOS Apple Silicon: el modelo se integra via `mlx-lm` para convertir pinyin, romaji o hinglish in-place mientras el usuario mantiene una distribucion ASCII para atajos y comandos. El formato MLX 6-bit encaja con el ecosistema de Apple Silicon.
- Escritura multilingue sin cambiar de teclado: un usuario que alterna entre Slack, Mail, WhatsApp, WeChat o LINE puede escribir en ASCII y convertir solo el fragmento deseado, evitando el cambio de distribucion a mitad de frase.
- Edicion de LaTeX en Overleaf y flujos de terminal/IDE: al mantener ASCII limpio, los comandos LaTeX y las rutas de fichero no se corrompen; el modelo preserva code spans y rutas explicitamente.
- Atajos de una tecla en herramientas creativas (Figma, Blender) y controles WASD en juegos: la distribucion ASCII permanece intacta y la transliteracion se invoca bajo demanda.
- Procesamiento de texto de chat con mezcla de idiomas: el modelo conserva `@handles`, URLs y terminos en ingles inline, adecuado para normalizar mensajes de usuario antes de almacenarlos o analizarlos.
- Correccion de erratas en mecanografia rapida: la recuperacion de transposiciones de teclas adyacentes permite corregir entradas como `shujuuk` o `yanchanghiu` sin intervencion manual, util en clientes de mensajeria.
- Despliegue local en navegador o movil con el tier 0.8B de la misma familia (WASM, ~0.5-0.7 GB) para escenarios donde el 4B no es viable; el 4B actua como tier de escritorio equilibrado (~2.6-3.5 GB).

## Benchmarks y rendimiento

La model card reporta metricas para el tier 9B de la familia, no para este 4B:

| Modelo | Suite | Resultado |
|---|---|---|
| Transliteration-2.0-9B | v4-aligned (708 casos) | 92.09% strict accuracy (+1.27 pp vs DeepSeek V4.1 Flash) |
| Transliteration-2.0-9B | Core-5 | 90.94% (+0.64 pp vs cloud) |
| Transliteration-2.0-9B | Dogfood-30 | 76.7% (empata con cloud) |
| Transliteration-2.0-9B | OOD-Unseen-20 probe repair | 90.0% (18/20) |

No se publican resultados de benchmarks especificos para Transliteration-2.0-4B en la informacion disponible. Tampoco hay datos de MMLU, HumanEval o GSM8K, que no son aplicables a esta tarea.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~2.6-3.5 GB segun la tabla de la familia para el tier 4B (MLX 6-bit en este repo).
- GPU recomendadas: Apple Silicon (MLX 6-bit es el formato nativo de este repo); para BF16 Safetensors, GPU con capacidad para 4B en BF16; para GGUF, CPU o GPU via llama.cpp.
- Cabe en GPU consumer: si, en tarjetas con al menos ~4 GB de VRAM en cuantizacion 6-bit o Q4_K_M; el tier 0.8B (~0.5-0.7 GB) cubre movil y navegador WASM.
- Opciones de despliegue: `mlx-lm` (Apple Silicon), llama.cpp, LM Studio, Ollama (Modelfiles en el repo de GitHub), vLLM con BF16 Safetensors. El autor proporciona lanzadores de un comando y una eval local `Smoke-60`.
- Latencia y throughput: no se reportan para el 4B. Para el tier 3.5-zh-4B se cita 197 ms, pero no es aplicable a este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Transliteration-2.0-4B (este) | 4B | no disponible | no disponible para 4B | Apache 2.0 | MLX 6-bit, BF16, GGUF |
| Transliteration-2.0-9B | 9B | no disponible | 92.09% v4-aligned; 90.94% Core-5 | Apache 2.0 | MLX 6-bit, BF16, GGUF |
| Transliteration-2.0-0.8B | 0.8B | no disponible | no disponible | Apache 2.0 | MLX 6-bit, BF16, GGUF |
| Transliteration-3.4-4B | 4B | no disponible | 74.0% (12 idiomas) | no disponible en la informacion | recomendado como reemplazo |
| Transliteration-3.5-zh-4B | 4B | no disponible | 197 ms (chino+ingles) | no disponible en la informacion | recomendado para zh+en |

La comparativa con modelos de proposito general (Qwen3.5-4B base, DeepSeek V4.1 Flash) no es directa: el modelo base no esta especializado en transliteracion y DeepSeek es un modelo cloud de mayor escala. La model card cita a DeepSeek V4.1 Flash como referencia en la suite v4-aligned para el tier 9B.

## Limitaciones y advertencias

- Release superseded: el autor mantiene el repo por compatibilidad hacia atras y recomienda migrar a Transliteration-3.4-4B o 3.5-zh para uso nuevo.
- No se documentan sesgos conocidos ni tasas de alucinacion especificas; al ser un modelo de transliteracion determinista, el riesgo principal es la transliteracion incorrecta en entradas ambiguas o fuera de distribucion.
- El contexto maximo no se especifica; no se garantiza el comportamiento en entradas muy largas.
- La cobertura de idiomas se limita a los 12 declarados; otros idiomas o scripts no estan soportados.
- El formato principal de este repo es MLX 6-bit, orientado a Apple Silicon; en otras plataformas hay que usar los repos hermanos BF16 o GGUF.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen/Qwen3.5-4B.
- El recuento de parametros no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir de el.
- No se documenta soporte de tool calling ni de agentes; no es adecuado como modelo generalista de razonamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UnimeType/Transliteration-2.0-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Toolkit de inferencia local (GitHub): https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- App de teclado UnimeType: https://unimetype.com/download
- Metodologia de evaluacion: https://unimetype.com/blog/how-we-evaluate-transliteration-models
- Coleccion Transliteration 3.0: https://huggingface.co/collections/UnimeType/unimetype-transliteration-30-6b195ff092b85e9a6d3a7a80
- Reemplazo recomendado 12 idiomas: https://huggingface.co/UnimeType/Transliteration-3.4-4B
- Reemplazo recomendado zh+en (rapido): https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B
- Reemplazo recomendado zh+en (flagship): https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B
- Repos hermanos: https://huggingface.co/UnimeType/Transliteration-2.0-4B-Safetensors , https://huggingface.co/UnimeType/Transliteration-2.0-4B-GGUF , https://huggingface.co/UnimeType/Transliteration-2.0-9B , https://huggingface.co/UnimeType/Transliteration-2.0-0.8B
