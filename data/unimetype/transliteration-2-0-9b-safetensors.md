# UnimeType/Transliteration-2.0-9B-Safetensors

## Resumen

UnimeType Transliteration 2.0 9B (v2.6) es un modelo de transliteración de entrada finetuneado a partir de Qwen3.5-9B en BF16 sin cuantizar, desarrollado por UnimeType para funcionar como motor de método de entrada (IME) sin conexión. Su función es convertir texto romanizado o escrito en ASCII a la escritura nativa de 12 idiomas (chino Pinyin, japonés Romaji, hindi Hinglish, árabe Arabizi, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano), manteniendo intactos los términos en inglés, menciones con @, URLs, código, rutas de fichero y números.

Con 8.953.803.264 parámetros (~8,95B), el modelo se distribuye en safetensors BF16 con licencia Apache 2.0 y una interfaz conversacional compacta que elimina la necesidad de system prompt (0 tokens de prefijo). Su relevancia radica en que ofrece una alternativa local y determinista a modelos en la nube para teclados multilingües: el autor reporta 92,09 % de precisión estricta en una suite de 708 casos, por delante de DeepSeek V4.1 Flash con un system prompt de ~2.800 tokens.

Es importante señalar que este repositorio está marcado como versión superada (superseded): el autor recomienda migrar a Transliteration-3.4-4B para los 12 idiomas y a Transliteration-3.5-zh-4B/9B para chino e inglés, aunque se mantiene público por compatibilidad y reproducibilidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, finetune de Qwen/Qwen3.5-9B; tipo declarado en tags: qwen3_5_text) |
| Parámetros totales | 8.953.803.264 (~8,95B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (safetensors, este repo); GGUF Q4_K_M y Q8_0; MLX 6-bit en repos hermanos |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 17,9 GB de repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B sin cuantizar en BF16 y se ajusta (finetune) como motor de transliteración determinista. La arquitectura subyacente es de tipo Qwen3.5 (transformer), con el tag qwen3_5_text como identificador de arquitectura en el Hub. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se emplearon técnicas de RLHF o DPO.

La innovación técnica destacable es el protocolo de conversación "unimetype-convert-short-v3", que utiliza un mensaje de usuario en JSON compacto de una sola línea con system prompt vacío (0 tokens de prefijo) y es 100 % compatible con todos los clientes de Transliteration-2.0. La versión v2.6 se entrenó sobre el dataset v5.1 y añade reparación de errores tipográficos por teclas adyacentes durante la escritura a ciegas, además de precisión en glosarios.

## Capacidades

- Transliteración de Pinyin chino, Romaji japonés (modos natural y kana), Hinglish hindi, Arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.
- 12 idiomas con 13 modos de salida en un único modelo.
- Preservación de contenido inline: términos en inglés, @handles, URLs, fragmentos de código, rutas de fichero, números y saltos de línea.
- Reparación de erratas por teclas adyacentes (blind-typing typo recovery) y recuperación de Pinyin difuso.
- Interfaz conversacional mediante JSON de una línea sin system prompt (0 tokens de prefijo).
- Motor determinista orientado a inferencia local sin conexión.
- No se documentan capacidades de tool calling, agentes, visión, audio ni matemáticas; el uso declarado es exclusivamente de generación de texto para transliteración.

## Casos de uso

- Teclado virtuoso multilingüe en escritorio: integrar el modelo como motor IME en macOS, Windows, Linux o ChromeOS para convertir texto romanizado a escritura nativa in situ, manteniendo una disposición ASCII limpia para atajos de una tecla en Figma o Blender.
- Redacción de mensajes en aplicaciones de chat: transliteración en WhatsApp, WeChat, LINE o Slack sin cambiar de teclado ni de disposición entre aplicaciones o a mitad de frase.
- Edición de LaTeX en Overleaf: mantener comandos LaTeX en ASCII y convertir solo el texto romano a la escritura nativa, gracias a la preservación de fragmentos de código y rutas.
- Desarrollo y terminal: preservar rutas de fichero, números y fragmentos de código en IDE o terminal mientras se escribe texto en el idioma nativo.
- Recuperación de erratas al escribir a ciegas: la versión v2.6 corrige pulsaciones en teclas adyacentes y Pinyin difuso, útil en entornos donde no se visualiza la salida antes de confirmar.
- Despliegue de teclados en móvil o navegador: el autor publica una familia 0.8B/4B/9B y una demo con inferencia WebAssembly en el navegador, con el 9B orientado a máxima precisión sin conexión.
- Evaluación offline de calidad de transliteración: ejecutar la suite Smoke-60 local incluida en el toolkit del autor para validar despliegues antes de producción.

## Benchmarks y rendimiento

| Prueba | Resultado | Referencia comparada |
|---|---|---|
| Suite v4 alineada (708 casos), precisión estricta | 92,09 % | DeepSeek V4.1 Flash con system prompt de ~2.800 tokens: -1,27 pp |
| Core-5 | 90,94 % | Nube: -0,64 pp |
| Dogfood-30 | 76,7 % | Nube: igual precisión |
| OOD-Unseen-20 (reparación de probe) | 90,0 % (18/20) | No disponible |
| Latencia | No disponible (el modelo de 4B zh de la serie 3.5 reporta 197 ms) | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM en BF16: el repositorio ocupa 17,9 GB en safetensors, por lo que la inferencia en BF16 requiere del orden de 18 GB de memoria.
- Familias cuantizadas del mismo modelo: GGUF Q4_K_M y Q8_0, y MLX 6-bit en Apple Silicon; el autor indica ~5,6–7,4 GB para el tier 9B en estas variantes.
- GPU recomendadas: no se detallan GPU concretas; el tier 9B en cuantizado (~5,6–7,4 GB) cabe en GPUs de consumo con 8 GB o más y en Apple Silicon con MLX 6-bit. El tier 0.8B (~0,5–0,7 GB) cubre móvil y WebAssembly.
- Opciones de despliegue: transformers, vLLM, llama.cpp, LM Studio, Ollama (con Modelfiles incluidos), mlx-lm en Apple Silicon y WebAssembly en el navegador.
- Latencia y throughput: no disponibles para este 9B concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| Transliteration-2.0-9B (este) | ~8,95B | No disponible | 92,09 % (suite v4, 708 casos) | Apache 2.0 |
| Transliteration-3.0-9B | 9B | No disponible | Hasta +16 pp sobre la serie 2.0 según el autor | No disponible en la información |
| Transliteration-3.4-4B | 4B | No disponible | 74,0 % en 12 idiomas, mitad de RAM, 0 dañados | No disponible en la información |
| Transliteration-3.5-zh-9B | 9B | No disponible | Flagship chino+inglés, superior según el autor a DeepSeek V4.1 Flash en nube | No disponible en la información |
| DeepSeek V4.1 Flash | No disponible | No disponible | 90,82 % implícito en suite v4 (-1,27 pp) | No disponible |

## Limitaciones y advertencias

- Repositorio superado: el autor recomienda migrar a la serie 3.x (3.4-4B y 3.5-zh-4B/9B) y se conserva solo por compatibilidad y reproducibilidad.
- Especialización estrecha: solo genera transliteraciones para su tarea; no se documentan capacidades generales de razonamiento, código o matemáticas.
- Riesgo de alucinación en términos fuera de su glosario o en entradas ambiguas no medido con benchmarks estándar.
- No se detalla la longitud de contexto, lo que limita la planificación para documentos largos.
- Se desconoce la composición del dataset de entrenamiento y si existen sesgos por idioma.
- Licencia Apache 2.0 permite uso comercial, pero la calidad de los modelos de la serie 2.0 puede quedar por debajo de la serie 3.x según las métricas del autor.
- Los datos de precisión provienen de pruebas internas del autor (suite v4, Core-5, Dogfood-30, OOD-Unseen-20), no de benchmarks independientes.

## Enlaces

- Hugging Face: https://huggingface.co/UnimeType/Transliteration-2.0-9B-Safetensors
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repo GitHub con toolkit, Modelfiles y Spec short-v3: https://github.com/UnimeType/transliteration
- Space de demo interactiva: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Guía de evaluación y LM Studio: https://unimetype.com/blog/how-we-evaluate-transliteration-models
- Descarga de la app de teclado: https://unimetype.com/download
- Colección Transliteration 3.0: https://huggingface.co/collections/UnimeType/unimetype-transliteration-30-6b195ff092b85e9a6d3a7a80
- Versión recomendada 12 idiomas: https://huggingface.co/UnimeType/Transliteration-3.4-4B-Safetensors
- Versión recomendada zh+en (4B): https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-Safetensors
- Versión recomendada zh+en (9B): https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-Safetensors
- Serie 3.0-9B: https://huggingface.co/UnimeType/Transliteration-3.0-9B-Safetensors
- Tier 0.8B (MLX/BF16/GGUF): https://huggingface.co/UnimeType/Transliteration-2.0-0.8B
- Tier 4B (MLX/BF16/GGUF): https://huggingface.co/UnimeType/Transliteration-2.0-4B
- Tier 9B GGUF: https://huggingface.co/UnimeType/Transliteration-2.0-9B-GGUF
