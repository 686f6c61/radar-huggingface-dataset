# UnimeType/Transliteration-2.0-0.8B

## Resumen

UnimeType Transliteration 2.0 0.8B (v2.6) es un modelo de generación de texto especializado en transliteración para métodos de entrada (IME), desarrollado por UnimeType. Está afinado a partir de la versión BF16 sin cuantizar de Qwen/Qwen3.5-0.8B y se distribuye en formato MLX de 6 bits, pensado para inferencia local en Apple Silicon. Su función es convertir texto romanizado o escrito en ASCII a la escritura nativa de 12 idiomas (13 modos de salida), manteniendo intactos términos en inglés, handles, URL, fragmentos de código, rutas de archivo, números y saltos de línea.

El modelo resuelve un problema concreto de escritura multilingüe: permitir una única disposición de teclado ASCII sin cambiar de teclado entre aplicaciones ni a mitad de frase, y transliterar solo cuando el usuario lo solicita. La versión 2.6 amplía de 4 a 12 idiomas y elimina el prompt de sistema (0 tokens de prefijo), con un protocolo compacto de mensaje de usuario en JSON de una línea.

Es relevante porque ofrece una alternativa offline y determinista a servicios en la nube para transliteración, con una huella de memoria estimada por el autor en torno a 0,5-0,7 GB para el tier de 0,8B. No obstante, la model card marca este repositorio como una release superada: el autor recomienda migrar a Transliteration-3.4-4B para 12 idiomas o a Transliteration-3.5-zh-4B/9B para chino e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.5-0.8B); detalles internos no disponibles |
| Parametros totales | 0.8B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit (este repo); el autor publica además BF16 Safetensors y GGUF Q4_K_M y Q8_0 en repos separados |
| Idiomas soportados | 12 idiomas / 13 modos: chino (pinyin), japonés (romaji natural y kana), hindi (hinglish), árabe (arabizi), ruso, griego, vietnamita, español, francés, portugués, alemán e italiano; los metadatos de idioma de HF listan en, zh, ja, hi, ar |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (safetensors); el autor ofrece BF16 Safetensors y GGUF en repos adicionales |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3.5-0.8B, una arquitectura transformer de 0,8B parámetros. La model card no detalla la composición del dataset de entrenamiento ni el número de tokens utilizados, pero sí identifica el dataset como `dataset_v5.1` y el protocolo de conversión como `unimetype-convert-short-v3`, con prompt de sistema vacío y compatibilidad total con los clientes de Transliteration-2.0.

La tarea está formulada como generación de texto conversacional con un mensaje de usuario en JSON compacto de una línea. El modelo aplica transliteración determinista sobre texto romanizado o ASCII y preserva elementos no transliterables (términos en inglés, `@handles`, URL, código, rutas, números y saltos de línea). La versión v2.6 añade recuperación de erratas por teclas adyacentes en escritura a ciegas. No se dispone de información sobre el uso de RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Transliteración de texto romanizado o ASCII a escritura nativa en 12 idiomas y 13 modos de salida.
- Modos específicos: pinyin para chino; romaji en variante natural y kana para japonés; hinglish para hindi; arabizi para árabe; y transliteración para ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.
- Preservación de términos en inglés, `@handles`, URL, fragmentos de código, rutas de archivo, números y saltos de línea.
- Recuperación de erratas por teclas adyacentes en escritura a ciegas (blind-typing typo recovery).
- Funcionamiento sin prompt de sistema (0 tokens de prefijo) mediante protocolo de mensaje JSON de una línea.
- Generación de texto conversacional según el pipeline declarado (text-generation).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Escritura multilingüe en escritorio: el usuario mantiene una disposición ASCII única y solicita la transliteración al texto nativo solo cuando la necesita, evitando cambiar de teclado entre aplicaciones.
- Integración en métodos de entrada (IME) personalizados: el modelo actúa como motor de conversión en un teclado propio, con protocolo JSON de una línea y sin prompt de sistema, lo que reduce la latencia de cada conversión.
- Edición de código y LaTeX: al preservar fragmentos de código, rutas y números, permite transliterar texto en editores como Overleaf o IDE sin dañar comandos ni identificadores.
- Mensajería multilingüe: conversión de texto romanizado en chats (Slack, Mail, WhatsApp, WeChat, LINE) manteniendo handles y URL intactos.
- Inferencia local en Apple Silicon: el formato MLX 6-bit y la huella estimada de 0,5-0,7 GB lo hacen adecuado para portátiles y equipos de sobremesa con Apple Silicon.
- Despliegue en navegador mediante WebAssembly: el autor lo incluye en el rango de tier ultra-ligero para entornos WASM, útil en aplicaciones web sin backend.
- Recuperación de erratas en escritura rápida: la corrección de teclas adyacentes ayuda en dictado rápido o escritura a ciegas sobre teclados físicos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks para el modelo de 0,8B. Sí publica cifras del tier 9B de la misma familia, que no deben atribuirse a este modelo:

| Modelo | Suite | Resultado |
|---|---|---|
| Transliteration-2.0-9B | Suite v4 alineada (708 casos), precisión estricta | 92,09% (+1,27 pp frente a DeepSeek V4.1 Flash) |
| Transliteration-2.0-9B | Core-5 | 90,94% (+0,64 pp frente a nube) |
| Transliteration-2.0-9B | Dogfood-30 | 76,7% |
| Transliteration-2.0-9B | OOD-Unseen-20 (reparación de probe) | 90,0% (18/20) |

Para el modelo de 0,8B: no se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el autor indica aproximadamente 0,5-0,7 GB para el tier de 0,8B; el tamaño del repo es de 1,9 GB.
- GPU recomendadas: no se especifican; el formato MLX 6-bit está orientado a Apple Silicon.
- GPU de consumo: por la huella estimada, cabe en equipos con Apple Silicon y, en principio, en GPUs de consumo con memoria suficiente, aunque no hay cifras oficiales de VRAM para CUDA.
- Opciones de despliegue: `mlx-lm` en Apple Silicon; el autor publica además BF16 Safetensors (compatible con PyTorch/vLLM) y GGUF Q4_K_M y Q8_0 (compatible con llama.cpp, LM Studio y Ollama), con Modelfiles y lanzadores en el repositorio de GitHub.
- Latencia y throughput: no disponibles para el modelo de 0,8B; la model card menciona 197 ms para Transliteration-3.5-zh-4B, que no es este modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Transliteration-2.0-0.8B (este) | 0.8B | no disponible | no disponible | apache-2.0 | MLX 6-bit, BF16, GGUF |
| Transliteration-2.0-4B | 4B | no disponible | no disponible | no disponible en la información | MLX 6-bit, BF16, GGUF |
| Transliteration-2.0-9B | 9B | no disponible | 92,09% en suite v4 (708 casos) | no disponible en la información | MLX 6-bit, BF16, GGUF |
| Transliteration-3.4-4B | 4B | no disponible | 74,0% (según aviso de la model card) | no disponible en la información | recomendado por el autor para 12 idiomas |
| Transliteration-3.5-zh-9B | 9B | no disponible | el autor indica que supera a DeepSeek V4.1 Flash | no disponible en la información | recomendado para chino e inglés |

La model card señala que Transliteration-3.4-4B supera a Transliteration-3.0-9B con la mitad de RAM y 0 casos dañados, y que Transliteration-3.5-zh-4B ofrece 197 ms de latencia. No se dispone de comparativas con modelos de transliteración de otros autores.

## Limitaciones y advertencias

- Release superada: el autor mantiene el repositorio por compatibilidad hacia atrás y recomienda migrar a Transliteration-3.4-4B (12 idiomas) o a Transliteration-3.5-zh-4B/9B (chino e inglés).
- El recuento de parámetros de 0.8B no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No se han publicado benchmarks específicos del tier 0,8B; el rendimiento real frente a los tiers 4B y 9B es desconocido.
- No se documenta la longitud de contexto soportada, lo que limita su uso en entradas largas.
- Los metadatos de idioma de Hugging Face solo listan en, zh, ja, hi y ar, aunque la model card declara 12 idiomas; la cobertura real de los idiomas adicionales no está verificada con métricas.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos; al ser un fine-tune de un modelo base de 0,8B, puede producir salidas incorrectas en entradas ambiguas o fuera de distribución.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-0.8B puede tener condiciones propias que conviene revisar.
- El formato principal es MLX 6-bit, orientado a Apple Silicon; en otros entornos debe usarse la variante BF16 o GGUF publicada por el autor.
- La tarea es determinista y acotada a transliteración; no debe esperarse razonamiento general, tool calling ni capacidades de agente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante BF16 Safetensors: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B-Safetensors
- Variante GGUF: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B-GGUF
- Tier 4B: https://huggingface.co/UnimeType/Transliteration-2.0-4B
- Tier 9B: https://huggingface.co/UnimeType/Transliteration-2.0-9B
- Release recomendada 12 idiomas: https://huggingface.co/UnimeType/Transliteration-3.4-4B
- Release recomendada chino e inglés: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B
- Release recomendada chino e inglés (flagship): https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B
- Tier ultra-ligero: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B
- Colección Transliteration 3.0: https://huggingface.co/collections/UnimeType/unimetype-transliteration-30-6b195ff092b85e9a6d3a7a80
- Repositorio GitHub: https://github.com/UnimeType/transliteration
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Aplicación de teclado: https://unimetype.com/download
- Metodología de evaluación: https://unimetype.com/blog/how-we-evaluate-transliteration-models
- Sitio del autor: https://unimetype.com/
