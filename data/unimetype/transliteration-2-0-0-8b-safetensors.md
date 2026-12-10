# UnimeType/Transliteration-2.0-0.8B-Safetensors

## Resumen

UnimeType Transliteration 2.0 0.8B (v2.6) es un modelo de lenguaje especializado en transliteración para motores de entrada (IME, *input method editor*) que funciona en local. Lo desarrolla UnimeType y deriva de un ajuste fino sobre Qwen/Qwen3.5-0.8B en BF16 sin cuantizar. Su función es convertir texto escrito en alfabeto latino (romanizado o ASCII) al alfabeto nativo de 12 idiomas: pinyin chino, romaji japonés (en modos `natural` y `kana`), hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano. La propuesta es mantener una única distribución de teclado ASCII y convertir el texto en el sitio cuando el usuario lo desee, sin cambiar de teclado entre aplicaciones ni a mitad de frase.

El modelo tiene 752.393.024 parámetros reales (etiquetado comercial como 0.8B) y una arquitectura de transformer decoder-only heredada de Qwen3.5. Se distribuye en formato estándar BF16 safetensors, con variantes GGUF y MLX publicadas por el mismo autor. La versión v2.6 amplía el soporte de 4 idiomas a 12 (13 modos de salida), elimina el *system prompt* (protocolo `unimetype-convert-short-v3` con 0 tokens de prefijo) y añade recuperación de erratas por teclas adyacentes en escritura a ciegas.

Es relevante porque ocupa un nicho poco cubierto: la transliteración determinista y de baja latencia en dispositivo, sin depender de la nube, con preservación de términos en inglés, URLs, rutas de archivo y bloques de código. La licencia Apache 2.0 facilita su integración comercial. El repositorio se conserva por reproducibilidad, ya que el autor ha publicado una versión 3.0 como sucesora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5) |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (este repo); GGUF Q4_K_M y Q8_0; MLX 6-bit (en repos hermanos) |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en repos separados |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 752 millones de parámetros, ajustado por *fine-tuning* supervisado sobre la base Qwen/Qwen3.5-0.8B en BF16 sin cuantizar. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque menciona la versión `dataset_v5.1` y un protocolo de conversación compacto denominado `unimetype-convert-short-v3`, basado en un mensaje de usuario JSON de una sola línea y un *system prompt* vacío. No se documenta el uso de RLHF ni de DPO.

La innovación principal es operativa más que arquitectónica: la plantilla de chat incorpora de forma incondicional las etiquetas think vacías antes de la respuesta del asistente, de modo que el modelo emite el texto convertido desde el primer token sin latencia de razonamiento. El protocolo de entrada compacto elimina el coste de tokens de prefijo, lo que resulta crítico para inferencia en navegador (WebAssembly) y en dispositivos móviles. La versión v2.6 añade recuperación de transposiciones de teclas adyacentes (por ejemplo, `shujuuk` → 数据库) y respeto de un léxico dinámico para contactos y marcas.

## Capacidades

- Transliteración de 12 idiomas con 13 modos de salida: pinyin chino, romaji japonés natural y kana, hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.
- Preservación de elementos no convertibles: términos en inglés, `@handles`, URLs, fragmentos de código, rutas de archivo, números y saltos de línea.
- Recuperación de erratas por teclas adyacentes en escritura a ciegas (transposiciones y pulsaciones erróneas).
- Respeto de un léxico dinámico (`lexicon`) para entradas de contactos y marcas, sin secuestro homófono por falsos positivos.
- Emisión determinista de la señal `UNIMETYPE_NO_ALTERNATIVE` cuando se agotan las alternativas cerradas en modo `reconvert`.
- Modo de chat sin razonamiento (etiquetas think vacías) para respuesta inmediata.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Teclado IME en dispositivo: el modelo convierte romanización a escritura nativa en local, sin conexión, con un peso de unos 0.5–0.7 GB en el tier 0.8B, adecuado para móviles y navegador vía WebAssembly.
- Escritura multilingüe en aplicaciones de mensajería: permite mantener una distribución ASCII y convertir en el sitio al cambiar entre Slack, Mail, WhatsApp, WeChat o LINE, conservando los términos en inglés y los handles.
- Flujos de trabajo con atajos de una tecla: al mantener la distribución ASCII, los atajos de Figma, Blender, Overleaf (comandos LaTeX) y los controles WASD en juegos siguen funcionando sin conflictos.
- Terminal e IDE: la preservación de rutas de archivo, fragmentos de código y URLs evita conversiones indeseadas al escribir comandos o nombres de fichero.
- Corrección de erratas en escritura rápida: la recuperación de transposiciones de teclas adyacentes permite corregir entradas como `yanuhuo` → 验货 sin reescribir la palabra.
- Entrada de contactos y marcas: el léxico dinámico permite fijar la conversión de nombres propios y marcas, evitando homófonos incorrectos en agendas y mensajes.
- Despliegue en producción con latencia mínima: el protocolo sin system prompt y la plantilla sin razonamiento permiten servir la conversión en el primer token con vLLM, llama.cpp, Ollama o LM Studio.

## Benchmarks y rendimiento

La model card reporta resultados del tier 9B de la familia, no del 0.8B, por lo que no se dispone de cifras propias para este repositorio.

| Benchmark | Tier 9B (referencia de familia) | Comparativa indicada |
|---|---|---|
| Suite v4 alineada (708 casos), precisión estricta | 92.09% | +1.27 pp frente a DeepSeek V4.1 Flash con system prompt de ~2.800 tokens |
| Core-5 | 90.94% | +0.64 pp frente a la nube |
| Dogfood-30 | 76.7% | Igual que la nube |
| OOD-Unseen-20 (reparación de sonda) | 90.0% (18/20) | No disponible para el 0.8B |

No se han publicado resultados de benchmarks del 0.8B en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 1,5 GB para los pesos (752 M de parámetros a 2 bytes), más overhead de activaciones y contexto.
- Huella indicada por el autor para el tier 0.8B: ~0.5–0.7 GB en cuantizaciones ligeras (GGUF Q4_K_M, MLX 6-bit).
- Cabe en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y cualquier GPU con 4 GB o más de VRAM; también en Apple Silicon vía MLX.
- Despliegue: vLLM y PyTorch con safetensors BF16; llama.cpp, LM Studio y Ollama con GGUF; `mlx-lm` en Apple Silicon; WebAssembly en navegador.
- Latencia: el autor indica emisión del texto convertido en el primer token, sin latencia de razonamiento, gracias a la plantilla de chat con etiquetas think vacías. No se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 2.0 0.8B | 752 M | No disponible | Transliteración IME, 12 idiomas | Apache 2.0 | HF (safetensors, GGUF, MLX) |
| UnimeType Transliteration 2.0 4B | No disponible | No disponible | Transliteración IME, 12 idiomas | Apache 2.0 | HF (safetensors, GGUF, MLX) |
| UnimeType Transliteration 2.0 9B | No disponible | No disponible | Transliteración IME, 12 idiomas | Apache 2.0 | HF (safetensors, GGUF, MLX) |
| Qwen/Qwen3.5-0.8B (base) | ~0.8 B | No disponible | LLM generalista | No disponible | HF |

No se dispone de datos de benchmarks del 0.8B que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de nicho: está especializado en transliteración y no debe usarse como LLM generalista para razonamiento abierto, código o matemáticas.
- Riesgo de alucinación en la conversión: puede producir homófonos incorrectos en entradas ambiguas; el léxico dinámico y la señal `UNIMETYPE_NO_ALTERNATIVE` mitigan parte del problema, pero no lo eliminan.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.
- Cobertura idiomática: la ficha de Hugging Face lista solo en, zh, ja, hi y ar, mientras que la model card declara 12 idiomas; conviene validar cada par de idioma en producción.
- Longitud de contexto: no documentada, lo que limita la planificación para entradas largas.
- Repositorio conservado por reproducibilidad: el autor recomienda migrar a la versión 3.0, que reporta hasta +16 pp de precisión a ciegas y recuperación de pinyin difuso y erratas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de la base Qwen3.5-0.8B y de los repos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B-Safetensors
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio GitHub con toolkit de inferencia local: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado: https://unimetype.com/download
- Metodología de evaluación y guía de LM Studio: https://unimetype.com/blog/how-we-evaluate-transliteration-models
- Colección de la versión 3.0: https://huggingface.co/collections/UnimeType/unimetype-transliteration-30-6b195ff092b85e9a6d3a7a80
- Sucesor 3.0 0.8B: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-Safetensors
- Variante GGUF: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B-GGUF
- Variante MLX: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B
