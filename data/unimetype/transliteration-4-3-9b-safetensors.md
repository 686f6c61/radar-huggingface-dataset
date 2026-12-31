# UnimeType/Transliteration-4.3-9B-Safetensors

## Resumen

UnimeType Transliteration 4.3 9B Safetensors es un modelo de generacion de texto especializado en transliteracion para metodos de entrada (IME), desarrollado por UnimeType como ajuste fino del modelo base Qwen/Qwen3.5-9B en BF16 sin cuantizar. Su tarea consiste en convertir texto escrito en alfabeto latino o ASCII (pinyin, romaji, hinglish, arabizi, greeklish, etc.) a la escritura nativa de 12 idiomas y 13 modos de salida, preservando elementos en linea como terminos en ingles, handles, URL, fragmentos de codigo, rutas de fichero, numeros y saltos de linea.

El modelo resuelve un problema concreto de usabilidad: permitir una sola distribucion de teclado ASCII para todos los idiomas sin cambiar de teclado entre aplicaciones, manteniendo compatibilidad con atajos de una tecla en Figma o Blender, comandos LaTeX en Overleaf, controles WASD en juegos y flujos de terminal o IDE. Con 8.953.803.264 parametros y licencia Apache 2.0, esta pensado para inferencia local en escritorio.

La relevancia de esta publicacion concreta es limitada: la propia model card la marca como version reemplazada (v3.0) y redirige a lanzamientos posteriores. Los metadatos de parametros y tamano de repositorio apuntan a una revision mas nueva que la descrita en el texto del README, que documenta la familia 3.0 y no la 4.3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only), basada en Qwen/Qwen3.5-9B (tipo `qwen3_5_text` en los metadatos de Hugging Face) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio; los pesos se distribuyen en BF16 safetensors. La familia 3.0 publica variantes MLX 6-bit y GGUF Q4_K_M y Q8_0 en repositorios separados |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), libreria transformers |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura propiamente dicha en la informacion proporcionada, salvo que el modelo deriva de Qwen/Qwen3.5-9B mediante ajuste fino. El README describe un entrenamiento SFT ("4-Way Capability-First Anti-Crutch Hybrid SFT") con un reparto equilibrado de cuatro representaciones: 47,5 % de entrada pinyin sin hanzi y segmentacion silabica determinista ("seg"), 24,2 % de lattice ruidoso o conflictivo para forzar la correccion mediante contexto y 28,3 % de lattice bigram limpio. El protocolo de inferencia se denomina `unimetype-convert-short-v3` y funciona sin tokens de system prompt, de forma autonoma o con soporte opcional de un lattice de palabras bigram.

La innovacion destacada es la capacidad de recuperacion de errores tipograficos tipicos de pinyin sin diccionario externo (confusiones `in/ing`, `en/eng`, `an/ang`, `zh/z`, `ch/c`, `sh/s`, `n/l`, `ü/u`) y de transposiciones de teclas adyacentes, con ejemplos como `zhegn` a 正, `kaung` a 框, `xign` a 性 o `naincha` a 奶茶. Los clientes de escritorio de UnimeType aprovechan ademas un lattice bigram local de 0,3 ms para aumentar el recall de homofonos entre 13 y 16 puntos porcentuales. No se especifican en la informacion disponible el volumen de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Transliteracion romanizada a escritura nativa en 12 idiomas y 13 modos: pinyin chino, romaji japones (modo `natural` y modo `kana`), hinglish hindi, arabizi arabe, ruso, griego, vietnamita, espanol, frances, portugues, aleman e italiano.
- Preservacion de elementos en linea en ingles, menciones `@handles`, URL, fragmentos de codigo, rutas de fichero, numeros y saltos de linea.
- Modo de ejecucion sin tokens de system prompt, con soporte opcional de lattice bigram.
- Funcionamiento determinista orientado a inferencia local en el dispositivo.
- Recuperacion de fuzzy pinyin y de transposiciones de teclas adyacentes sin diccionario externo.
- Salida conversacional en los mismos idiomas, segun las etiquetas del repositorio.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Entrada de texto multilingue en escritorio: el usuario escribe en ASCII con un teclado latino y el modelo convierte el texto a pinyin, romaji, arabizi o cirilico bajo demanda, manteniendo los atajos de tecla unica en aplicaciones como Figma o Blender.
- Chat multilingue entre aplicaciones: en clientes como Slack, Mail, WhatsApp, WeChat o LINE se puede alternar entre idiomas sin cambiar de distribucion de teclado, convirtiendo solo el fragmento deseado.
- Redaccion de documentos tecnicos en LaTeX: los comandos LaTeX en Overleaf se preservan como codigo en linea mientras el texto en lenguaje natural se translitera, gracias a la proteccion de fragmentos de codigo.
- Navegacion y desarrollo en terminal o IDE: las rutas de fichero, numeros y expresiones se mantienen intactos porque el modelo esta entrenado para no alterar esos formatos.
- Integracion en un framework de teclado de terceros: el modelo se puede invocar via transformers, vLLM, llama.cpp, Ollama o LM Studio, lo que permite incorporarlo como motor de conversion en IME personalizados.
- Comunicacion en arabe y hindi romanizados: usuarios que escriben arabizi o hinglish pueden obtener la escritura nativa sin instalar teclados adicionales.
- Entornos sin conectividad: al ser un modelo local con licencia Apache 2.0, la conversion funciona sin enviar texto a servicios en la nube, adecuado para contenido sensible.
- Uso en juegos y aplicaciones con controles WASD: no hace falta cambiar de layout durante la partida porque la tecla permanece en ASCII y la conversion se invoca solo cuando se necesita.

## Benchmarks y rendimiento

La informacion proporcionada corresponde a la familia 3.0, no a esta version 4.3. Los datos disponibles son los siguientes:

| Suite | Modelo | Resultado |
|---|---|---|
| Suite ciega de 648 casos, sin solapamiento | Transliteration-3.0-4B | 81,0 % (MLX 6-bit: 80,7 %) |
| Suite ciega de 648 casos, sin solapamiento | Transliteration-2.0-4B | 65,0 % |
| Suite ciega de 648 casos, sin solapamiento | Transliteration-3.0-0.8B | 70,7 % |
| Suite ciega de 648 casos, sin solapamiento | Transliteration-2.0-9B | 68,7 % |
| Holdout-Unspaced 41 (pinyin continuo sin espacios) | Transliteration-3.0-9B | 43,9 % |
| Holdout-Unspaced 41 | Transliteration-3.0-4B | 41,5 % |
| Holdout-Unspaced 41 | DeepSeek V4.1 Flash (nube) | 29,3 % |
| Suite de 12 idiomas | Transliteration-3.4-4B | 74,0 % |
| Latencia P50 en Apple Silicon M5 Pro | 3.0-9B | 471 ms |
| Latencia P50 en Apple Silicon M5 Pro | 3.0-4B | 173 ms |
| Latencia P50 en Apple Silicon M5 Pro | 3.0-2B | 106 ms |
| Latencia P50 en Apple Silicon M5 Pro | 3.0-0.8B | 67 ms |

No se han publicado resultados de benchmarks especificos del modelo 4.3 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repo ocupa 17,9 GB, por lo que se necesitan aproximadamente 18 GB de memoria en BF16. La model card indica para la version 3.0-9B un consumo de 5,7 a 7,5 GB en MLX 6-bit o GGUF cuantizado.
- GPU recomendadas: A100, H100 o H200 para BF16; GPU consumer de 24 GB como la RTX 4090 para BF16 con margen; tarjetas de 8 a 12 GB solo con cuantizacion GGUF Q4_K_M o Q8_0.
- Cabe en GPU consumer con cuantizacion Q4_K_M o Q8_0, y en Apple Silicon via MLX 6-bit (5,7 a 7,5 GB).
- Opciones de despliegue: transformers con safetensors, vLLM, llama.cpp, LM Studio y Ollama (la model card enlaza un kit de inferencia local y Modelfiles de Ollama en GitHub).
- Latencia: P50 de 471 ms en apple Silicon M5 Pro para la version 3.0-9B en MLX 6-bit. No se dispone de datos de throughput para esta version 4.3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 4.3 9B Safetensors | 8,95B | no disponible | no disponible para 4.3; la familia 3.0-9B alcanza 43,9 % en Holdout-Unspaced 41 | Apache 2.0 | Hugging Face |
| UnimeType Transliteration 3.0 9B Safetensors | 9B | no disponible | 43,9 % en Holdout-Unspaced 41; P50 471 ms en M5 Pro | Apache 2.0 | Hugging Face |
| UnimeType Transliteration 3.4 4B Safetensors | 4B | no disponible | 74,0 % en suite de 12 idiomas, 0 casos danados, mitad de RAM que 3.0-9B | Apache 2.0 | Hugging Face |
| DeepSeek V4.1 Flash (nube) | no disponible | no disponible | 29,3 % en Holdout-Unspaced 41 | no disponible | servicio en la nube |

La propia model card recomienda migrar a Transliteration-3.4-4B para los 12 idiomas y a las variantes zh de la familia 3.5 para chino e ingles.

## Limitaciones y advertencias

- Version reemplazada: la model card declara explicitamente este lanzamiento como superseded (v3.0) y recomienda versiones posteriores para los 12 idiomas y para chino e ingles.
- No hay datos de benchmarks especificos de la version 4.3; solo se dispone de cifras de la familia 3.0.
- El modelo esta especializado en transliteracion, no es un asistente general de proposito general; el uso fuera de esa tarea puede degradar la calidad de salida.
- La longitud de contexto no esta documentada, por lo que no se puede garantizar el comportamiento en entradas largas.
- No se documentan mecanismos de RLHF ni filtros de seguridad; el riesgo de alucinacion en casos ambiguos de homofonos es relevante en pinyin sin espacios, donde el propio modelo reporta un 43,9 % en la suite Holdout-Unspaced 41.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B puede tener condiciones propias que conviene revisar.
- Al ser un derivado de un modelo de 9B, el coste de despliegue en BF16 es alto para un IME; se debe cuantizar para uso en escritorio.
- Los datos de latencia disponibles corresponden a Apple Silicon M5 Pro con MLX 6-bit y no necesariamente se trasladan a GPU o CPU x86.

## Enlaces

- Hugging Face: https://huggingface.co/UnimeType/Transliteration-4.3-9B-Safetensors
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Toolkit de inferencia local y especificacion short-v3 (GitHub): https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicacion de teclado UnimeType: https://unimetype.com/download
- Web de UnimeType: https://unimetype.com
- Version recomendada para 12 idiomas (Transliteration-3.4-4B-Safetensors): https://huggingface.co/UnimeType/Transliteration-3.4-4B-Safetensors
- Version recomendada para chino e ingles (Transliteration-3.5-zh-4B-Safetensors): https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-Safetensors
- Version recomendada para chino e ingles (Transliteration-3.5-zh-9B-Safetensors): https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-Safetensors
- Familia 3.0 9B en MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-3.0-9B
- Familia 3.0 9B en GGUF: https://huggingface.co/UnimeType/Transliteration-3.0-9B-GGUF
- Familia 3.0 4B en safetensors: https://huggingface.co/UnimeType/Transliteration-3.0-4B-Safetensors
- Familia 3.0 2B en safetensors: https://huggingface.co/UnimeType/Transliteration-3.0-2B-Safetensors
- Familia 3.0 0.8B en safetensors: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-Safetensors
