# UnimeType/Transliteration-2.0-0.8B

## Resumen

UnimeType Transliteration 2.0 0.8B (v2.6) es un modelo especializado en transliteración para motores de entrada (IME) que funciona en local. Lo desarrolla UnimeType y se obtiene mediante ajuste fino del modelo base Qwen/Qwen3.5-0.8B en precisión BF16 sin cuantizar. Su función es convertir texto romanizado o escrito en ASCII a la escritura nativa de 12 idiomas (13 modos de salida), manteniendo intactos los términos en inglés insertados, las menciones con arroba, las URL, los fragmentos de código, las rutas de archivo, los números y los saltos de línea.

El modelo resuelve un problema muy concreto: el usuario quiere mantener una distribución de teclado ASCII limpia para atajos de una sola tecla (Figma, Blender, WASD en juegos, comandos LaTeX, terminal) y, al mismo tiempo, poder escribir en chino, japonés, hindi, árabe, ruso, griego, vietnamita o lenguas latinas sin cambiar de teclado ni a mitad de frase. La versión v2.6 amplía la cobertura de 4 a 12 idiomas, elimina el prompt de sistema (0 tokens de prefijo) y añade recuperación de erratas por teclas adyacentes.

Arquitectura transformer heredada de Qwen3.5, con 752.393.024 parámetros reales según safetensors y un repositorio de 1,9 GB en formato MLX de 6 bits. Está pensado para inferencia en dispositivo (Apple Silicon, WebAssembly en navegador, móvil) y se distribuye bajo licencia Apache 2.0. Existe una versión 3.0 posterior que el autor recomienda para nuevos despliegues; este repositorio se conserva por reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, familia qwen3_5) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit (este repo); BF16 Safetensors y GGUF Q4_K_M / Q8_0 en repos hermanos |
| Idiomas soportados | 12 idiomas / 13 modos: chino (pinyin), japones (romaji natural y kana), hindi (hinglish), arabe (arabizi), ruso, griego, vietnamita, espanol, frances, portugues, aleman, italiano; metadatos de HF declaran en, zh, ja, hi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX 6-bit); variantes BF16 y GGUF en repos separados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B sin cuantizar en BF16 y se ajusta de forma supervisada para una tarea determinista de transliteración. No se documenta en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de la referencia a `dataset_v5.1` y al protocolo `unimetype-convert-short-v3`. No se menciona uso de RLHF ni de DPO.

La innovación principal es de protocolo e ingeniería de inferencia más que de arquitectura: el modelo consume un mensaje de usuario en JSON compacto de una sola línea con prompt de sistema vacío (0 tokens de prefijo), lo que reduce la latencia de prefill. La plantilla de chat incluye de forma incondicional las etiquetas think vacías en `chat_template.jinja` (en MLX, Safetensors y GGUF), de modo que LM Studio, `mlx-lm` y `llama.cpp` emiten el texto convertido desde el primer token sin latencia de razonamiento. La versión v2.6 añade recuperación de transposiciones de teclas adyacentes propias de escritura rápida, respeto de un léxico dinámico (contactos, marcas) sin secuestro homófono falsos positivos, y emisión limpia de `UNIMETYPE_NO_ALTERNATIVE` cuando se agotan las alternativas de reconversión en conjunto cerrado.

## Capacidades

- Transliteración determinista de entrada romanizada o ASCII a escritura nativa en 12 idiomas y 13 modos de salida.
- Preservación de términos en inglés insertados, menciones con arroba, URL, fragmentos de código, rutas de archivo, números y saltos de línea.
- Recuperación de erratas por teclas adyacentes en escritura ciega (por ejemplo, transposiciones típicas de mecanografía rápida).
- Respeto de un léxico dinámico para entradas de contactos y marcas, evitando sustituciones homófonas no deseadas.
- Reconversión en conjunto cerrado con señal explícita de agotamiento (`UNIMETYPE_NO_ALTERNATIVE`).
- Plantilla de chat no pensante con etiquetas think vacías, para salida inmediata en el primer token.
- Compatibilidad drop-in con todos los clientes de `Transliteration-2.0`.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso; el modelo está especializado en una única tarea.

## Casos de uso

- Teclado de entrada universal en escritorio: el usuario mantiene una distribución ASCII para atajos de una sola tecla en Figma, Blender o juegos (WASD) y convierte en el sitio el texto romanizado a escritura nativa solo cuando lo necesita, sin cambiar de teclado ni a mitad de frase.
- Flujos de terminal e IDE: al preservar rutas de archivo, fragmentos de código y números, el modelo permite escribir comandos y código en ASCII y transliterar únicamente el texto natural dirigido a documentación o comentarios.
- Mensajería multilingüe en Slack, Mail, WhatsApp, WeChat o LINE: con 12 idiomas y 13 modos en un solo modelo de 0,8B, se puede cambiar entre conversaciones en distintos idiomas sin instalar teclados adicionales.
- Entrada en móvil y navegador: el tamaño reducido (repo de 1,9 GB en 6 bits, aproximadamente 0,5-0,7 GB de huella según el autor) y la variante WebAssembly permiten inferencia en dispositivo en iOS, Android y ChromeOS, sin conexión.
- Escritura de pinyin, romaji, hinglish y arabizi: cubre los cuatro sistemas de romanización más habituales para chino, japonés, hindi y árabe, con modos natural y kana para japonés.
- Recuperación de erratas en mecanografía rápida: la reparación de teclas adyacentes corrige transposiciones reales (por ejemplo, `shujuuk` a 数据库 o `yanchanghiu` a 演唱会) sin exigir al usuario reescribir la entrada.
- Integración en aplicaciones de terceros: el protocolo JSON compacto y el prompt de sistema vacío facilitan el despliegue en `mlx-lm`, `llama.cpp`, LM Studio, Ollama y vLLM con un contrato de entrada estable.

## Benchmarks y rendimiento

La model card reporta resultados del tier 9B, no del 0.8B, por lo que no se dispone de cifras propias de este checkpoint. Se reproducen a título de contexto del family, indicando el tier:

| Suite | Tier 9B (strict accuracy) | Referencia cloud |
|---|---|---|
| Suite v4 alineada (708 casos) | 92,09 % | DeepSeek V4.1 Flash: +1,27 pp por debajo, con prompt de sistema de producción de ~2.800 tokens |
| Core-5 | 90,94 % | +0,64 pp por encima del cloud |
| Dogfood-30 | 76,7 % | iguala al cloud |
| OOD-Unseen-20 (reparación de sonda) | 90,0 % (18/20) | no disponible |

Para el checkpoint 0.8B no se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5-0,7 GB de huella para el tier 0.8B según el autor; el repo MLX 6-bit ocupa 1,9 GB en disco.
- GPU recomendadas: no se especifican; el foco del autor es Apple Silicon (MLX) y CPU/navegador vía WebAssembly y `llama.cpp`.
- Cabe en GPU de consumo: sí, por tamaño; cualquier GPU con al menos 1-2 GB de memoria libre puede alojar la variante GGUF Q4_K_M o el MLX 6-bit. No se detallan modelos concretos (RTX 4090, etc.) en la información disponible.
- Opciones de despliegue: `mlx-lm` (Apple Silicon), `llama.cpp`, LM Studio, Ollama (con Modelfiles incluidos en el repositorio de GitHub), vLLM con la variante BF16 Safetensors, y WebAssembly en navegador.
- Latencia y throughput: no disponibles. El diseño busca minimizar latencia mediante prompt de sistema vacío y plantilla no pensante, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 2.0 0.8B | 752 M | no disponible | Transliteracion IME, 12 idiomas | Apache 2.0 | HF (MLX, BF16, GGUF) |
| UnimeType Transliteration 3.0 0.8B | no disponible | no disponible | Sucesor, 12 idiomas, hasta +16 pp de precision ciega | no disponible | HF |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | LLM generalista | no disponible | HF |

No se dispone de datos de benchmarks del 0.8B que permitan una comparación cuantitativa con alternativas; la comparación con la versión 3.0 se basa únicamente en la afirmación del autor sobre mejoras de precisión.

## Limitaciones y advertencias

- Modelo de tarea única: está especializado en transliteración IME; no es adecuado para generación de texto general, razonamiento, código ni matemáticas.
- Repositorio preservado por reproducibilidad: el autor recomienda migrar a Transliteration 3.0 para nuevos despliegues; no se garantizan actualizaciones.
- Idiomas: los metadatos de Hugging Face declaran solo en, zh, ja, hi, ar, mientras que la model card amplía a 12 idiomas; conviene validar el comportamiento real en ruso, griego, vietnamita y lenguas latinas antes de producción.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en entradas largas o conversaciones multi-turno extensas.
- Riesgo de sustitución homófona no deseada pese al léxico dinámico; la señal `UNIMETYPE_NO_ALTERNATIVE` ayuda a detectar el agotamiento de alternativas, pero no cubre todos los casos.
- Sin datos publicados de sesgos, alucinación o robustez fuera de las suites internas del autor.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5 conviene revisar los términos del modelo base.
- El rendimiento reportado en benchmarks corresponde al tier 9B, no al 0.8B; no extrapolar cifras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B
- Variante BF16 Safetensors: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B-Safetensors
- Variante GGUF: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B-GGUF
- Tier 4B (MLX): https://huggingface.co/UnimeType/Transliteration-2.0-4B
- Tier 9B (MLX): https://huggingface.co/UnimeType/Transliteration-2.0-9B
- Sucesor 3.0: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B
- Coleccion 3.0: https://huggingface.co/collections/UnimeType/unimetype-transliteration-30-6b195ff092b85e9a6d3a7a80
- Repositorio GitHub (toolkit, Ollama, especificacion short-v3): https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Aplicacion de teclado: https://unimetype.com/download
- Metodologia de evaluacion: https://unimetype.com/blog/how-we-evaluate-transliteration-models
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
