# UnimeType/Transliteration-2.0-9B

## Resumen

UnimeType Transliteration 2.0 9B (v2.6) es un modelo de generacion de texto especializado en transliteracion para metodos de entrada (IME), desarrollado por UnimeType y afinado a partir de Qwen/Qwen3.5-9B. Su proposito es convertir texto romanizado o escrito en ASCII (pinyin, romaji, hinglish, arabizi, cyrillic, greeklish, vietnamita, etc.) a la escritura nativa de 12 idiomas (13 modos de salida), manteniendo intactos terminos en ingles, URLs, rutas de ficheros, numeros y saltos de linea.

El modelo se distribuye en formato MLX cuantizado a 6 bits (7,3 GB de repositorio) para ejecucion local en Apple Silicon, con variantes oficiales en BF16 Safetensors y GGUF Q4_K_M/Q8_0 en otros repositorios de la misma familia. La version v2.6 introduce el protocolo `unimetype-convert-short-v3` con prompt de sistema vacio (0 tokens de prefijo) y recuperacion de erratas por teclas adyacentes.

Es relevante ahora porque el autor lo marca como version superada ("superseded"): recomienda migrar a Transliteration-3.4-4B para los 12 idiomas y a Transliteration-3.5-zh-4B/9B para chino e ingles. Este repositorio se conserva por compatibilidad y reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.5-9B; arquitectura concreta no detallada en la model card) |
| Parametros totales | 9B (segun el nombre del modelo; recuento de parametros sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit (MLX, este repo); BF16 Safetensors y GGUF Q4_K_M/Q8_0 en repositorios hermanos |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (6-bit); BF16 safetensors y GGUF en variantes separadas |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3.5-9B, tomado en BF16 sin cuantizar como base y posteriormente cuantizado a 6 bits en formato MLX. La model card no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, capas) ni el volumen o composicion del dataset de entrenamiento; unicamente menciona la version de dataset `dataset_v5.1` y el protocolo `unimetype-convert-short-v3`.

La innovacion tecnica principal es el protocolo de conversion: un mensaje de usuario en JSON compacto de una sola linea con prompt de sistema vacio (0 tokens de sobrecoste) y compatibilidad total con clientes de Transliteration-2.0. La v2.6 anade recuperacion de erratas tipicas de tecleo rapido por teclas adyacentes (por ejemplo, `shujuuk` a 数据库, `yanchanghiu` a 演唱会, `yanuhuo` a 验货), respeto de glosarios dinamicos y preservacion de fragmentos no convertibles (terminos en ingles, `@handles`, URLs, codigo, rutas, numeros y saltos de linea). No se documenta si hubo RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Transliteracion determinista de entrada romanizada o ASCII a escritura nativa en 12 idiomas: chino (pinyin), japones (romaji, modos `natural` y `kana`), hindi (hinglish), arabe (arabizi), ruso, griego, vietnamita, espanol, frances, portugues, aleman e italiano.
- Preservacion de terminos en ingles, `@handles`, URLs, fragmentos de codigo, rutas de ficheros, numeros y saltos de linea dentro del texto convertido.
- Recuperacion de erratas por teclas adyacentes ("blind-typing typo recovery") y reparacion de pinyin difuso.
- Precision de glosario: respeta glosarios dinamicos definidos por el usuario.
- Protocolo de prompt compacto con 0 tokens de sistema y compatibilidad drop-in con clientes de Transliteration-2.0.
- Generacion de texto conversacional (pipeline `text-generation`), orientada a la tarea de IME.
- No se documentan capacidades de tool calling, vision, audio, modo de razonamiento ni uso como agente multi-paso.

## Casos de uso

- Teclado IME de escritorio en macOS, Windows y Linux: el modelo convierte texto romanizado en el lugar del cursor a la escritura nativa, permitiendo mantener una distribucion ASCII para atajos de una tecla (Figma, Blender), comandos LaTeX en Overleaf o controles WASD en juegos sin cambiar de teclado.
- Escritura multilingue en aplicaciones de mensajeria (Slack, Mail, WhatsApp, WeChat, LINE): el usuario escribe en pinyin, romaji o hinglish y el modelo genera el texto nativo, manteniendo intactos los enlaces y menciones `@handle` que aparezcan en el mensaje.
- Integracion en flujos de terminal e IDE: la preservacion de codigo, rutas de ficheros y numeros permite convertir comentarios o cadenas de texto sin romper comandos ni identificadores.
- Recuperacion de erratas en tecleo rapido: la v2.6 corrige transposiciones de teclas adyacentes (`shujuuk` a 数据库, `yanchanghiu` a 演唱会), util para usuarios que escriben rapido en pinyin o romaji.
- Evaluacion local y reproducibilidad: el repositorio incluye un toolkit de inferencia local (Ollama, LM Studio, `mlx-lm`, `llama.cpp`) y la suite `Smoke-60` para validar el comportamiento en Apple Silicon.
- Aplicaciones moviles y navegador: la familia incluye una variante de 0,8B para WASM en navegador y movil, y el modelo 9B puede usarse como referencia de maxima precision offline en equipos con suficiente memoria.
- Demostracion interactiva: el Space Transliteration-Playground permite inspeccionar presets multi-clausula y ejecutar inferencia WebAssembly en el navegador.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados del tier 9B en la version v2.6:

| Benchmark | Resultado | Comparativa |
|---|---|---|
| Suite `v4`-aligned (708 casos), precision estricta | 92,09% | +1,27 pp frente a DeepSeek V4.1 Flash (con prompt de sistema de ~2.800 tokens) |
| Core-5 | 90,94% | +0,64 pp frente a cloud |
| Dogfood-30 | 76,7% | Igual que cloud |
| OOD-Unseen-20 (reparacion de probe) | 90,0% (18/20) | No disponible comparativa |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 5,6-7,4 GB para el tier 9B segun la model card (repo de 7,3 GB en MLX 6-bit).
- GPU recomendadas: Apple Silicon (MLX 6-bit, formato nativo de este repo); para BF16 Safetensors se requiere GPU con capacidad suficiente para un modelo de 9B en BF16; GGUF Q4_K_M/Q8_0 para CPU o GPU via `llama.cpp`.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM usando GGUF Q4_K_M o MLX 6-bit; el tier 4B ocupa ~2,6-3,5 GB y el 0,8B ~0,5-0,7 GB.
- Opciones de despliegue: `mlx-lm` (Apple Silicon), `llama.cpp`, Ollama, LM Studio, y PyTorch/vLLM con la variante BF16 Safetensors. El repositorio GitHub del autor incluye lanzadores de un comando para Ollama, LM Studio, `mlx-lm` y `llama.cpp`.
- Latencia y throughput: no disponibles para este tier; la model card menciona 197 ms para Transliteration-3.5-zh-4B, pero no para el 9B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration-2.0-9B (este) | 9B | no disponible | 92,09% suite v4; 90,94% Core-5 | apache-2.0 | HF (MLX, Safetensors, GGUF) |
| UnimeType Transliteration-3.4-4B | 4B | no disponible | 74,0% (12 idiomas, 0 danados) | no disponible en la informacion | HF |
| UnimeType Transliteration-3.5-zh-9B | 9B | no disponible | Flagship; supera a DeepSeek V4.1 Flash en chino | no disponible en la informacion | HF |
| DeepSeek V4.1 Flash (cloud) | no disponible | no disponible | Referencia cloud; el 9B le supera en suite v4 y Core-5 | no disponible | API cloud |

La model card indica que Transliteration-3.4-4B supera a 3.0-9B con la mitad de RAM, y que Transliteration-3.5-zh-9B es el modelo insignia para chino e ingles.

## Limitaciones y advertencias

- Version superada: el autor recomienda migrar a Transliteration-3.4-4B (12 idiomas) o Transliteration-3.5-zh-4B/9B (chino e ingles); este repositorio se mantiene por compatibilidad y reproducibilidad.
- Solo se distribuye en formato MLX 6-bit en este repositorio; para otros entornos hay que usar los repositorios hermanos de Safetensors o GGUF.
- La model card no documenta sesgos conocidos, tasa de alucinacion ni limitaciones de contexto; al ser un modelo de transliteracion determinista, el riesgo principal es la conversion incorrecta de terminos ambiguos o fuera de dominio.
- El recuento de parametros no esta verificado y no se debe inferir tamano de pesos ni VRAM a partir de el.
- No se documentan capacidades de tool calling, agentes, vision ni audio; no debe usarse como modelo generalista.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-9B.
- El soporte de 12 idiomas no implica calidad uniforme; los benchmarks reportados se centran en chino, japones, hindi y arabe (Core-5) y en la suite v4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-2.0-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Toolkit de inferencia local y especificacion short-v3 (GitHub): https://github.com/UnimeType/transliteration
- Playground interactivo (Space): https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Aplicacion de teclado UnimeType: https://unimetype.com/download
- Metodologia de evaluacion y guia de LM Studio: https://unimetype.com/blog/how-we-evaluate-transliteration-models
- Coleccion Transliteration 3.0: https://huggingface.co/collections/UnimeType/unimetype-transliteration-30-6b195ff092b85e9a6d3a7a80
- Transliteration-3.4-4B: https://huggingface.co/UnimeType/Transliteration-3.4-4B
- Transliteration-3.5-zh-4B: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B
- Transliteration-3.5-zh-9B: https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B
- Transliteration-3.0-9B: https://huggingface.co/UnimeType/Transliteration-3.0-9B
- Variante BF16 Safetensors: https://huggingface.co/UnimeType/Transliteration-2.0-9B-Safetensors
- Variante GGUF: https://huggingface.co/UnimeType/Transliteration-2.0-9B-GGUF
- Tier 4B MLX: https://huggingface.co/UnimeType/Transliteration-2.0-4B
- Tier 0.8B MLX: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B
