# UnimeType/Transliteration-2.0-9B-GGUF

## Resumen

UnimeType Transliteration 2.0 9B (v2.6) es un motor de transliteración para métodos de entrada (IME) afinado a partir de Qwen/Qwen3.5-9B en BF16 sin cuantizar. Lo desarrolla UnimeType y su función es convertir texto escrito en ASCII o en romanización (pinyin, romaji, hinglish, arabizi, etc.) a la escritura nativa de 12 idiomas, sin necesidad de cambiar de teclado ni de distribución. Está pensado para ejecutarse en local, de forma determinista, sobre el propio dispositivo del usuario.

La versión v2.6 amplía la cobertura de 4 idiomas (chino, japonés, hindi, árabe) a 12 idiomas y 13 modos de salida, con un prompt de sistema vacío y un mensaje de usuario en JSON compacto de una sola línea. El modelo conserva intactos los términos en inglés insertados, las menciones con arroba, las URL, los fragmentos de código, las rutas de fichero, los números y los saltos de línea.

Este repositorio contiene únicamente los pesos en formato GGUF (Q4_K_M y Q8_0) del modelo de 9B, con 8.953.803.264 parámetros. La relevancia actual radica en que ofrece una alternativa offline a los servicios en la nube para corrección y conversión de entrada en tiempo real, con una precisión estricta declarada del 92,09 % en un conjunto de 708 casos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3.5-9B) |
| Parámetros totales | 8.953.803.264 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (4-bit k-quant) y Q8_0 (8-bit casi sin pérdida) |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); el modelo base también se distribuye en MLX 6-bit y BF16 safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer decoder-only de aproximadamente 9.000 millones de parámetros, y se afina para una tarea concreta de transliteración determinista. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque sí indica que la versión v2.6 se apoya en el conjunto de datos `dataset_v5.1` y en el protocolo `unimetype-convert-short-v3`, con cero tokens de prompt de sistema y compatibilidad total con los clientes de Transliteration-2.0.

La innovación principal no está en la arquitectura, sino en el protocolo de entrada y en el comportamiento: una única línea JSON compacta como mensaje de usuario, prompt de sistema vacío, preservación de elementos no lingüísticos (URL, código, rutas, números, saltos de línea) y recuperación de erratas por teclas adyacentes en escritura a ciegas (por ejemplo, `shujuuk` a 数据库 o `yanchanghiu` a 演唱会). También admite un léxico dinámico de contactos y marcas sin falsos positivos por homófonos, y emite la señal `UNIMETYPE_NO_ALTERNATIVE` cuando se agotan las alternativas de reconversión de conjunto cerrado. No se documenta el uso de RLHF o DPO en la información disponible.

## Capacidades

- Transliteración de entrada romanizada a escritura nativa en 12 idiomas y 13 modos de salida: pinyin chino, romaji japonés (modos `natural` y `kana`), hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.
- Preservación de términos en inglés insertados, menciones con arroba, URL, fragmentos de código, rutas de fichero, números y saltos de línea.
- Recuperación de erratas por transposición de teclas adyacentes en escritura a ciegas.
- Soporte de léxico dinámico para entradas de contactos y marcas.
- Reconversión de conjunto cerrado con señal explícita de agotamiento de alternativas.
- Funcionamiento determinista y offline, sin prompt de sistema.
- Compatibilidad con clientes existentes de Transliteration-2.0 (protocolo `unimetype-convert-short-v3`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Escritura multilingüe en el escritorio: el usuario mantiene una distribución ASCII limpia y el modelo convierte in situ el texto romanizado a la escritura nativa cuando lo solicita, sin cambiar de teclado entre aplicaciones.
- Atajos de una sola tecla en herramientas creativas: al preservar el layout ASCII, permite seguir usando atajos de Figma, Blender, controles WASD en juegos y comandos LaTeX en Overleaf sin conflictos con la conversión.
- Mensajería instantánea entre plataformas: convierte entradas en Slack, Mail, WhatsApp, WeChat o LINE conservando arrobas, URL y emojis textuales, lo que facilita conversaciones mixtas inglés-idioma nativo.
- Corrección de erratas en mecanografía rápida: la recuperación de transposiciones de teclas adyacentes permite corregir entradas como `yanuhuo` a 验货 sin reescribir la palabra completa.
- Entornos de terminal e IDE: al no alterar rutas de fichero, fragmentos de código ni números, el modelo puede integrarse en flujos de trabajo de desarrollo donde la entrada romanizada convive con comandos y código.
- Despliegue en dispositivos sin conexión: al distribuirse en GGUF Q4_K_M (aproximadamente 5,6-7,4 GB según la tabla de la model card) puede ejecutarse en portátiles, runtimes móviles y WebAssembly, lo que cubre escenarios de privacidad y baja latencia sin depender de la nube.
- Sustitución de servicios en la nube para IME: con una precisión estricta declarada del 92,09 % en el conjunto de 708 casos, puede reemplazar a modelos en la nube en productos de teclado que requieran coste predecible y funcionamiento local.

## Benchmarks y rendimiento

| Conjunto de evaluación | Resultado | Comparación |
|---|---|---|
| Suite v4 alineada (708 casos), precisión estricta | 92,09 % | +1,27 pp frente a DeepSeek V4.1 Flash (con prompt de sistema de producción de ~2.800 tokens) |
| Core-5 | 90,94 % | +0,64 pp frente a la nube |
| Dogfood-30 | 76,7 % | Igual que la nube |
| OOD-Unseen-20 (reparación de sonda) | 90,0 % (18/20) | No disponible comparación directa |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,6-7,4 GB según la model card, dependiendo de la cuantización (Q4_K_M en el extremo inferior y Q8_0 en el superior).
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cabe en GPU de consumo con 8 GB o más de VRAM en Q4_K_M y requiere 8-12 GB para Q8_0.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM para Q4_K_M.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (con Modelfiles oficiales), Apple Silicon mediante `mlx-lm`, y WebAssembly para inferencia en navegador.
- Latencia y throughput: no disponibles de forma numérica; la model card destaca el equilibrio velocidad/RAM de Q4_K_M para portátiles, móvil y WebAssembly, y la fidelidad de Q8_0 para escritorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 2.0 9B (v2.6) | 8.953.803.264 | no disponible | 92,09 % estricta en suite v4 (708 casos) | Apache 2.0 | GGUF, MLX 6-bit, BF16 safetensors |
| UnimeType Transliteration 2.0 4B | no disponible en esta ficha | no disponible | no disponible | Apache 2.0 | GGUF, MLX 6-bit, BF16 safetensors |
| UnimeType Transliteration 2.0 0.8B | no disponible en esta ficha | no disponible | no disponible | Apache 2.0 | GGUF, MLX 6-bit, BF16 safetensors |
| DeepSeek V4.1 Flash (referencia en la nube) | no disponible | no disponible | 90,82 % implícito (1,27 pp por debajo en suite v4) | no disponible | Servicio en la nube |

La model card también menciona UnimeType Transliteration 3.0 (0.8B/2B/4B/9B) como sucesor con hasta +16 pp de precisión a ciegas y recuperación independiente de pinyin difuso y erratas, pero no se proporcionan sus especificaciones completas en la información disponible.

## Limitaciones y advertencias

- El repositorio corresponde a la versión 2.0 v2.6 y se conserva solo por reproducibilidad; el autor recomienda migrar a Transliteration 3.0 para nuevos despliegues.
- No se documentan sesgos conocidos, pero al ser un modelo afinado sobre Qwen3.5-9B puede heredar sesgos del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible; el diseño determinista y la señal `UNIMETYPE_NO_ALTERNATIVE` mitigan parcialmente la generación de alternativas no válidas en conjuntos cerrados.
- La longitud de contexto no está especificada, lo que limita la planificación de entradas largas.
- La cobertura lingüística se limita a los 12 idiomas declarados; no se garantiza soporte para otras escrituras o romanizaciones.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B y de los datasets empleados.
- La precisión declarada procede de evaluaciones internas del autor (suite v4, Core-5, Dogfood-30, OOD-Unseen-20); no hay verificación independiente en la información disponible.
- El rendimiento en producción puede degradarse con entradas fuera de distribución, mezclas de idiomas no previstas o léxicos muy especializados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UnimeType/Transliteration-2.0-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Versión 3.0 (sucesora): https://huggingface.co/UnimeType/Transliteration-3.0-9B-GGUF
- Colección Transliteration 3.0: https://huggingface.co/collections/UnimeType/unimetype-transliteration-30-6b195ff092b85e9a6d3a7a80
- Toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado: https://unimetype.com/download
- Metodología de evaluación y guía de LM Studio: https://unimetype.com/blog/how-we-evaluate-transliteration-models
- Sitio del autor: https://unimetype.com
- Variante 9B MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-2.0-9B
- Variante 9B BF16 safetensors: https://huggingface.co/UnimeType/Transliteration-2.0-9B-Safetensors
- Variante 4B GGUF: https://huggingface.co/UnimeType/Transliteration-2.0-4B-GGUF
- Variante 0.8B GGUF: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B-GGUF
