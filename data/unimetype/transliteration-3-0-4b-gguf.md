# UnimeType/Transliteration-3.0-4B-GGUF

## Resumen

UnimeType Transliteration 3.0 4B es un modelo de transliteracion orientado a motores de entrada (IME) que convierte texto escrito en alfabeto latino o ASCII a la escritura nativa de 12 idiomas, entre ellos pinyin chino, romaji japones, hinglish, arabizi, cirilico ruso, griego, vietnamita, espanol, frances, portugues, aleman e italiano, con 13 modos de salida. Lo desarrolla UnimeType y esta afinado a partir de Qwen/Qwen3.5-4B en BF16 sin cuantizar, con 4.205.751.296 parametros. Esta distribuido en formato GGUF (Q4_K_M y Q8_0) bajo licencia Apache 2.0.

El modelo resuelve un problema concreto de los teclados actuales: mantener una distribucion ASCII limpia para atajos de una tecla, comandos LaTeX, controles WASD o flujos de terminal, y convertir solo cuando el usuario quiere escritura nativa, en el mismo lugar, sin cambiar de teclado ni de aplicacion. La version 3.0 introduce un entrenamiento SFT hibrido de cuatro vias con enfoque de capacidad primero y protocolo `unimetype-convert-short-v3` de 0 tokens de prompt de sistema, que admite entrada desnuda, segmentada por silabas y, opcionalmente, una red de bigramas.

La relevancia inmediata de esta ficha es que la publicacion ha sido marcada por el propio autor como superseded: se conserva por compatibilidad hacia atras, y recomienda migrar a Transliteration-3.4-4B-GGUF para los 12 idiomas (74,0 % de exactitud, con la mitad de RAM que 3.0-9B) o a Transliteration-3.5-zh-4B-GGUF y Transliteration-3.5-zh-9B-GGUF para chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia de transformers derivada de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4-bit k-quant) y Q8_0 (8-bit casi sin perdida) |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (en el repositorio); BF16 safetensors y MLX 6-bit en repositorios hermanos |

Otros datos del repositorio: tamano de 7,2 GB, libreria `gguf`, pipeline `text-generation`, 1.522 descargas, 0 likes, creado el 9 de diciembre de 2026 y actualizado el 29 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B sin cuantizar en BF16 y se afina mediante SFT hibrido con un esquema de representacion equilibrado en cuatro vias: un 47,5 % de casos "bare" sin caracteres hanzi o con segmentacion silabica determinista (`seg`), un 24,2 % de casos con red de bigramas ruidosa o en conflicto que exige override, y un 28,3 % con red de bigramas limpia. Este equilibrio busca que el modelo funcione de forma autonoma, sin diccionario externo, al tiempo que aprovecha la red opcional cuando el cliente la proporciona.

Las innovaciones tecnicas declaradas son el protocolo `unimetype-convert-short-v3`, que reduce a cero los tokens de prompt de sistema y admite entrada desnuda o segmentada por silabas, y la recuperacion nativa de pinyin difuso (`in/ing`, `en/eng`, `an/ang`, `zh/z`, `ch/c`, `sh/s`, `n/l`, `ü/u`) junto con la correccion de transposiciones de teclas adyacentes (`zhegn` a 正, `kaung` a 框, `xign` a 性, `naincha` a 奶茶). No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Transliteracion determinista en 12 idiomas y 13 modos de salida: pinyin chino, romaji japones en modo `natural` y `kana`, hinglish hindi, arabizi arabe, ruso, griego, vietnamita, espanol, frances, portugues, aleman e italiano.
- Soporte de los dos formatos de entrada: texto bare (sin segmentar) y texto segmentado por silabas, con red opcional de bigramas a nivel de palabra.
- Preservacion de elementos en linea: terminos en ingles, `@handles`, URL, fragmentos de codigo, rutas de fichero, numeros y saltos de linea.
- Recuperacion de errores tipograficos y de pinyin difuso sin diccionario externo.
- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- No se declara soporte de tool calling, function calling ni razonamiento multi-paso; tampoco capacidades de vision o audio.

## Casos de uso

- Escritura multilingue en aplicaciones de mensajeria: el usuario mantiene una distribucion ASCII y convierte in situ en WhatsApp, Slack, WeChat o LINE cuando necesita script nativo, con tiempos de P50 de 173 ms en Apple Silicon M5 Pro (MLX 6-bit).
- Flujos de terminal e IDE: los atajos y comandos permanecen en ASCII y la transliteracion se invoca solo sobre el texto destinado al idioma nativo, evitando conflictos de Keybindings.
- Edicion de comandos LaTeX en Overleaf: la preservacion de code spans y rutas de fichero permite transliterar el cuerpo del documento sin alterar sintaxis ni nombres de archivo.
- Atajos de una tecla en herramientas creativas: Figma, Blender y juegos con WASD siguen recibiendo ASCII sin interceptacion, lo que evita reasignar atajos por cambio de idioma.
- Entrada en dispositivos con recursos limitados: con Q4_K_M el modelo ocupa aproximadamente 2,7 a 3,5 GB de RAM, apto para portatiles y runtimes WebAssembly.
- Despliegue local sin conexion en escritorio: con Q8_0 en LM Studio, llama.cpp u Ollama se obtiene la fidelidad maxima de cuantizacion, con 81,0 % de exactitud en la suite ciega de 648 casos (BF16) y 80,7 % en MLX 6-bit.
- Conversion de pinyin continuo sin espacios: alcanza 41,5 % en Holdout-Unspaced 41 (3.0-4B), por encima de DeepSeek V4.1 Flash en la comparacion publicada por el autor (29,3 %).

## Benchmarks y rendimiento

| Prueba | Transliteration-3.0-4B | Transliteration-2.0-4B | Transliteration-3.0-0.8B | DeepSeek V4.1 Flash |
|---|---|---|---|---|
| Suite ciega de 648 casos (BF16) | 81,0 % | 65,0 % | 70,7 % | no disponible |
| Suite ciega de 648 casos (MLX 6-bit) | 80,7 % | no disponible | no disponible | no disponible |
| Holdout-Unspaced 41 | 41,5 % | no disponible | no disponible | 29,3 % |

Metadatos adicionales declarados por el autor: P50 de 173 ms en 4B sobre M5 Pro con MLX 6-bit (0,8B: 67 ms; 2B: 106 ms; 9B: 471 ms), y mejoras de +16 puntos porcentuales del 4B frente a la version 2.0. No se publican resultados de MMLU, HumanEval ni GSM8K al tratarse de un modelo especializado en transliteracion.

## Requisitos de hardware

- VRAM o RAM estimada: aproximadamente 2,7 a 3,5 GB para el tier 4B (Q4_K_M y Q8_0), segun la tabla del autor.
- Cabe con holgura en GPU de consumo: RTX 4090, tarjetas de 8 GB o superiores, Apple Silicon con MLX 6-bit (referencia medida en M5 Pro) y portatiles de gama media.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (existen Modelfiles en el repositorio de GitHub), MLX 6-bit en Apple Silicon y vLLM para BF16 safetensors.
- Latencia: P50 de 173 ms en M5 Pro (MLX 6-bit, 4B); 67 ms en 0,8B, 106 ms en 2B y 471 ms en 9B.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas o modos | Exactitud (suite 648) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Transliteration-3.0-4B (GGUF) | 4,21 B | 12 idiomas / 13 modos | 81,0 % | Apache 2.0 | GGUF, safetensors, MLX |
| Transliteration-2.0-4B | no disponible | 12 idiomas | 65,0 % | no disponible | repositorio anterior |
| Transliteration-3.0-0.8B | 0,8 B | 12 idiomas / 13 modos | 70,7 % | Apache 2.0 | GGUF, safetensors, MLX |
| Transliteration-3.0-9B | 9 B | 12 idiomas / 13 modos | 43,9 % en Holdout-Unspaced 41 | Apache 2.0 | GGUF, safetensors, MLX |
| Transliteration-3.4-4B | 4 B | 12 idiomas | 74,0 % (segun el autor) | no disponible | GGUF (sucesor recomendado) |

Nota: el autor recomienda 3.4-4B para los 12 idiomas y 3.5-zh-4B o 3.5-zh-9B para chino e ingles. No se dispone de modelos comparables de otros fabricantes con igual configuracion de IME en la informacion proporcionada.

## Limitaciones y advertencias

- Publicacion obsoleta (superseded): se mantiene publica solo por compatibilidad hacia atras; el propio autor dirigia a 3.4-4B y 3.5-zh para nuevas integraciones.
- Exactitud no perfecta: el 81,0 % de la suite ciega implica cerca de 1 de cada 5 casos con errores; en pinyin continuo sin espacios el resultado cae al 41,5 %.
- Riesgo de alucinacion en terminos ambiguos: al operar sin diccionario externo, la resolucion de pinyin difuso y de transposiciones puede producir caracteres validos pero no deseados.
- Longitud de contexto no documentada: no se especifica el limite de contexto, lo que obliga a validar empiricamente entradas largas antes de produccion.
- Dependencia de la red de bigramas para maximizar calidad: los clientes de UnimeType la explotan, mientras que los usuarios independientes solo disponen del modo autonomo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se detallan las condiciones de redistribucion de los datos de entrenamiento del modelo base Qwen/Qwen3.5-4B.
- El repositorio tiene 0 likes, por lo que no existe validacion comunitaria independiente de los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-3.0-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Sucesor recomendado (12 idiomas): https://huggingface.co/UnimeType/Transliteration-3.4-4B-GGUF
- Sucesor chino rapido: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-GGUF
- Sucesor chino flagship: https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-GGUF
- Repositorio GitHub con toolkit y Modelfiles: https://github.com/UnimeType/transliteration
- Playground interactivo (Space): https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Sitio del producto: https://unimetype.com/
- Descarga de la aplicacion de teclado: https://unimetype.com/download
