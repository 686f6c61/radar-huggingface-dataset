# UnimeType/Transliteration-2.0-9B-Safetensors

## Resumen

UnimeType Transliteration 2.0 9B (v2.6) es un modelo de lenguaje especializado en transliteración para motores de entrada (IME, *input method engine*) que funciona en local. Lo desarrolla UnimeType y se obtiene mediante *fine-tuning* del modelo base Qwen/Qwen3.5-9B en precisión BF16 sin cuantizar. Su función es convertir texto romanizado o escrito en ASCII (pinyin, romaji, hinglish, arabizi, greeklish, etc.) a escritura nativa en 12 idiomas y 13 modos de salida, preservando intactos términos en inglés, menciones `@`, URLs, fragmentos de código, rutas de fichero, números y saltos de línea.

El modelo resuelve un problema muy concreto: el cambio constante de teclado entre aplicaciones y a mitad de frase. Mantiene una disposición ASCII limpia para atajos de una tecla en Figma o Blender, comandos LaTeX en Overleaf, controles WASD en juegos y flujos de terminal o IDE, y convierte el texto romanizado *in situ* solo cuando el usuario quiere escritura nativa. Está pensado como motor determinista de teclado, no como asistente conversacional general.

La versión v2.6 amplía la cobertura de 4 idiomas (chino, japonés, hindi y árabe) a 12, usa un protocolo compacto JSON de una sola línea (`unimetype-convert-short-v3`) con prompt de sistema vacío (0 tokens de prefijo) y añade recuperación de erratas por teclas adyacentes en escritura a ciegas. Cuenta con 8.953.803.264 parámetros y se distribuye bajo licencia Apache 2.0 en formato safetensors BF16, además de variantes MLX y GGUF (Q4_K_M y Q8_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-9B; familia qwen3_5_text) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repo); GGUF Q4_K_M y Q8_0; MLX 6-bit (variantes oficiales) |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en repos separados |

Otros datos: pipeline `text-generation`, librería `transformers`, tamaño del repositorio 17,9 GB, modelo base Qwen/Qwen3.5-9B (finetune), creado el 2026-11-14 y actualizado el 2026-12-09, 94 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer decoder-only, y se ajusta mediante *fine-tuning* supervisado sobre el conjunto `dataset_v5.1`, que cubre 12 idiomas y 13 modos (incluido el modo `reconvert` de conjunto cerrado con emisión de `UNIMETYPE_NO_ALTERNATIVE` cuando se agotan las alternativas). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

Entre las innovaciones técnicas destacables: el protocolo `unimetype-convert-short-v3` usa un mensaje de usuario JSON compacto de una línea y un prompt de sistema vacío, eliminando el coste de prefijo (0 tokens de sistema) y garantizando compatibilidad directa con clientes de Transliteration-2.0. La plantilla de chat es de tipo *no-thinking* incondicional: incorpora las etiquetas think vacías en `chat_template.jinja` para que el modelo emita el texto convertido desde el primer token, sin latencia de razonamiento, en MLX, safetensors y GGUF. También incorpora recuperación de erratas por transposición de teclas adyacentes (por ejemplo, `shujuuk` → 数据库, `yanchanghiu` → 演唱会) y respeto de un léxico dinámico (`lexicon`) de contactos y marcas sin secuestro homófono falsos positivos.

## Capacidades

- Transliteración determinista de entrada romanizada o ASCII a escritura nativa en 12 idiomas: pinyin chino, romaji japonés (modos `natural` y `kana`), hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.
- Preservación de entidades en línea: términos en inglés, `@handles`, URLs, fragmentos de código, rutas de fichero, números y saltos de línea quedan sin modificar.
- Recuperación de erratas de escritura a ciegas por teclas adyacentes (transposiciones típicas de tecleo rápido).
- Precisión de glosario mediante léxico dinámico (`lexicon`) para contactos y marcas.
- Modo `reconvert` de conjunto cerrado con emisión explícita de `UNIMETYPE_NO_ALTERNATIVE` al agotar alternativas.
- Plantilla de chat no-thinking: salida en el primer token, sin latencia de razonamiento.
- Soporte multilingüe de 12 idiomas de origen y salida.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Teclado IME de escritorio multiplataforma: integrado en la aplicación UnimeType para macOS, Windows, Linux, iOS, Android y ChromeOS, convierte pinyin, romaji o hinglish a escritura nativa sin cambiar de teclado entre aplicaciones ni a mitad de frase.
- Flujos de terminal e IDE: al mantener una disposición ASCII limpia, permite escribir comandos, rutas y código sin conflicto y transliterar solo el texto natural cuando se necesita, preservando rutas y números.
- Atajos de una tecla en herramientas creativas: en Figma o Blender los atajos de una sola tecla siguen funcionando porque el diseño ASCII se conserva; la conversión se aplica únicamente al texto que el usuario decide convertir.
- Composición LaTeX en Overleaf: los comandos LaTeX y fragmentos de código se mantienen intactos mientras el texto romanizado se convierte a escritura nativa, útil para autores que redactan en varios idiomas.
- Mensajería multilingüe (Slack, Mail, WhatsApp, WeChat, LINE): conversión en el lugar de texto romanizado con respeto de menciones `@`, URLs y saltos de línea, adecuada para conversaciones multiidioma.
- Corrección de erratas en tecleo rápido: la recuperación de transposiciones de teclas adyacentes reduce errores en escritura a ciegas sin necesidad de revisar manualmente cada palabra.
- Inferencia en navegador y en dispositivo: la variante 0.8B con WebAssembly y las variantes MLX/GGUF permiten ejecución local sin conexión; el tier 9B ofrece la máxima precisión offline (supera a la nube en Core-5 según el autor).

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (suite `v4` alineada de 708 casos, Core-5, Dogfood-30 y OOD-Unseen-20):

| Benchmark | Resultado | Comparación indicada por el autor |
|---|---|---|
| Suite `v4` alineada (708 casos), precisión estricta | 92,09 % | +1,27 pp frente a DeepSeek V4.1 Flash (con prompt de sistema de producción de ~2.800 tokens) |
| Core-5 | 90,94 % | +0,64 pp frente a la nube |
| Dogfood-30 | 76,7 % | iguala la precisión de la nube |
| OOD-Unseen-20 (reparación de sonda) | 90,0 % (18/20) | no disponible |

No se han publicado en la información disponible resultados de benchmarks estándar de propósito general (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada en BF16 (este repo): en torno a 18 GB solo para pesos, más overhead de activaciones y KV cache; requiere GPU con al menos 24 GB para inferencia cómoda.
- Variantes cuantizadas: GGUF Q4_K_M y Q8_0 en repos separados; el autor cifra el tier 9B en ~5,6–7,4 GB, lo que permite ejecución en GPU de consumo.
- GPU recomendadas: A100 o H100 para BF16 en producción; RTX 4090 (24 GB) para BF16 ajustado; GPUs de consumo con 8–12 GB para las variantes GGUF cuantizadas.
- Cabe en GPU de consumo: sí, mediante GGUF Q4_K_M/Q8_0 o MLX 6-bit; el tier 9B está pensado para escritorio.
- Opciones de despliegue: transformers, vLLM, llama.cpp, LM Studio, Ollama (Modelfiles oficiales), mlx-lm en Apple Silicon y WebAssembly en navegador (tier 0.8B).
- Latencia y throughput: no se publican cifras concretas; el diseño no-thinking emite el texto convertido desde el primer token, eliminando la latencia de tokens de razonamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 2.0 9B (v2.6) | ~8,95 B | no disponible | Transliteración IME, 12 idiomas / 13 modos | Apache 2.0 | HF (safetensors, GGUF, MLX) |
| UnimeType Transliteration 2.0 4B | ~4 B (tier) | no disponible | Transliteración IME, mismo protocolo | Apache 2.0 | HF (safetensors, GGUF, MLX) |
| UnimeType Transliteration 2.0 0.8B | ~0,8 B (tier) | no disponible | Transliteración IME, móvil y WASM | Apache 2.0 | HF (safetensors, GGUF, MLX) |
| Qwen3.5-9B (modelo base) | ~9 B | no disponible | LLM generalista | no disponible en la información | HF |

El autor indica que el tier 9B supera a DeepSeek V4.1 Flash en la suite `v4` y en Core-5; no se dispone de comparativas con otros motores IME especializados.

## Limitaciones y advertencias

- Modelo especializado: no es un asistente conversacional general; su uso previsto es la transliteración determinista dentro de un IME.
- No se documentan en la información disponible sesgos conocidos ni evaluaciones de sesgo.
- Riesgo de alucinación en entradas fuera de distribución: el autor reporta 90,0 % (18/20) en OOD-Unseen-20, lo que implica fallos en casos no vistos.
- Restricciones de contexto e idioma: no se publica la longitud de contexto; la cobertura se limita a los 12 idiomas y 13 modos declarados.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B, cuya licencia no se detalla en la información disponible.
- Repositorio preservado por reproducibilidad: el autor recomienda migrar a Transliteration 3.0 (0.8B/2B/4B/9B), con hasta +16 pp de precisión a ciegas y recuperación de pinyin difuso y erratas.
- Dependencia de la plantilla de chat no-thinking: alterar `chat_template.jinja` puede reintroducir latencia de razonamiento o romper el formato de salida.
- El modo `reconvert` es de conjunto cerrado y puede devolver `UNIMETYPE_NO_ALTERNATIVE`, lo que exige gestionar ese caso en la integración.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UnimeType/Transliteration-2.0-9B-Safetensors
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3 (GitHub): https://github.com/UnimeType/transliteration
- Playground interactivo (Space): https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado UnimeType: https://unimetype.com/download
- Metodología de evaluación y guía de LM Studio: https://unimetype.com/blog/how-we-evaluate-transliteration-models
- Sitio del autor: https://unimetype.com
- Colección Transliteration 3.0: https://huggingface.co/collections/UnimeType/unimetype-transliteration-30-6b195ff092b85e9a6d3a7a80
- Transliteration 3.0 9B: https://huggingface.co/UnimeType/Transliteration-3.0-9B-Safetensors
- Variante 0.8B: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B
- Variante 0.8B safetensors: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B-Safetensors
- Variante 0.8B GGUF: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B-GGUF
- Variante 4B: https://huggingface.co/UnimeType/Transliteration-2.0-4B
- Variante 4B safetensors: https://huggingface.co/UnimeType/Transliteration-2.0-4B-Safetensors
- Variante 4B GGUF: https://huggingface.co/UnimeType/Transliteration-2.0-4B-GGUF
- Variante 9B MLX: https://huggingface.co/UnimeType/Transliteration-2.0-9B
- Variante 9B GGUF: https://huggingface.co/UnimeType/Transliteration-2.0-9B-GGUF
