# UnimeType/Transliteration-3.0-9B-Safetensors

## Resumen

UnimeType Transliteration 3.0 9B es un modelo de generacion de texto especializado en transliteracion para metodos de entrada (IME), desarrollado por UnimeType y afinado a partir de Qwen/Qwen3.5-9B en precision BF16 sin cuantizar. Su funcion es convertir texto romanizado o escrito en ASCII (pinyin, romaji, hinglish, arabizi, cirilico romanizado, greeklish, vietnamita y texto sin acentos en lenguas latinas) a la escritura nativa correspondiente, preservando terminos en ingles, menciones @, URL, fragmentos de codigo, rutas de archivo, numeros y saltos de linea.

El modelo cubre 12 idiomas y 13 modos de salida, con 8.953.803.264 parametros y licencia Apache 2.0. Es relevante porque permite mantener una unica distribucion de teclado ASCII (util para atajos en Figma o Blender, comandos LaTeX, controles WASD o flujos de terminal) y convertir el texto en el sitio solo cuando se desea el alfabeto nativo, todo en local y sin depender de la nube.

La model card marca este release como superseded: recomienda actualizar a Transliteration-3.4-4B-Safetensors para los 12 idiomas (74,0 % de acierto con la mitad de RAM) y a las variantes 3.5-zh-4B y 3.5-zh-9B para chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de solo texto (familia Qwen3.5, tag qwen3_5_text) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 safetensors (este repo); GGUF Q4_K_M y Q8_0; MLX 6-bit en repos hermanos |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 17,9 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3.5-9B, un transformer de solo texto de 9B parametros. El ajuste se realizo con SFT hibrido denominado en la model card "4-Way Capability-First Anti-Crutch Hybrid SFT", bajo el protocolo de conversion `unimetype-convert-short-v3`, que no consume tokens de system prompt y admite entrada directa o segmentada por silabas, con soporte opcional de una red de palabras bigram (word lattice).

El entrenamiento equilibra cuatro representaciones: 47,5 % de entrada sin caracteres Han (bare) o dividida deterministicamente por silabas ("seg"), 24,2 % de lattice ruidoso o contradictorio que el modelo debe sobreescribir, y 28,3 % de lattice bigram limpio. El objetivo es que el modelo funcione de forma autonoma (recuperando errores tipicos de pinyin difuso como in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, u con dieresis, y transposiciones de teclas adyacentes como "zhegn", "kaung", "xign" o "naincha") y que, cuando existe un diccionario bigram local de 0,3 ms, aproveche su recall de homofonos y sea capaz de descartar candidatos erroneos por contexto.

## Capacidades

- Transliteracion determinista de romanizacion a escritura nativa en 12 idiomas: pinyin chino, romaji japones (modos natural y kana), hinglish hindi, arabizi arabe, ruso, griego, vietnamita, espanol, frances, portugues, aleman e italiano.
- Preservacion de elementos inline: terminos en ingles, @handles, URL, fragmentos de codigo, rutas de archivo, numeros y saltos de linea.
- Recuperacion de pinyin difuso y de errores de teclas adyacentes sin diccionario externo.
- Soporte opcional de word lattice bigram para aumentar el recall de homofonos y corregir candidatos por contexto.
- Modo conversacional (tag "conversational") y generacion de texto general heredada del modelo base.
- No se documentan tool calling, function calling, capacidades de agente, vision ni audio en la informacion disponible.

## Casos de uso

- Metodo de entrada de escritorio: integrado en el cliente UnimeType (macOS, Windows, Linux, iOS, Android y ChromeOS) para convertir en el sitio texto romanizado a chino, japones, hindi, arabe, ruso, griego o vietnamita sin cambiar de teclado.
- Edicion y diseno con atajos de una tecla: mantener distribucion ASCII para atajos en Figma o Blender y convertir solo el texto que se escribe en el documento cuando se necesita el alfabeto nativo.
- Flujos de terminal e IDE: escribir comandos y rutas en ASCII y transliterar unicamente comentarios o cadenas, gracias a la preservacion de rutas de archivo, codigo y numeros.
- Mensajeria multilingue: alternar entre Slack, Mail, WhatsApp, WeChat o LINE sin cambiar de distribucion, convirtiendo cada mensaje al alfabeto destino.
- Documentacion tecnica con LaTeX en Overleaf: los comandos LaTeX permanecen intactos mientras el texto en prosa se translitera al idioma nativo.
- Inferencia local en portatil o sobremesa: despliegue con Ollama, LM Studio o llama.cpp usando las variantes GGUF Q4_K_M o Q8_0 del mismo tier 9B, sin conexion a la nube.
- Evaluacion de calidad de transliteracion: uso como referencia en suites de prueba de pinyin continuo sin espacios, donde la model card reporta 43,9 % frente al 29,3 % de DeepSeek V4.1 Flash.

## Benchmarks y rendimiento

| Prueba | Resultado | Referencia |
|---|---|---|
| Suite ciega de 648 casos sin solapamiento (Transliteration-3.0-4B) | 81,0 % (MLX 6-bit 80,7 %, P50 173 ms) | Transliteration-2.0-4B: 65,0 % |
| Suite ciega de 648 casos (Transliteration-3.0-0.8B) | 70,7 % | Transliteration-2.0-9B: 68,7 % |
| Holdout-Unspaced 41, pinyin chino continuo sin espacios (3.0-9B) | 43,9 % | DeepSeek V4.1 Flash: 29,3 % |
| Holdout-Unspaced 41, pinyin chino continuo sin espacios (3.0-4B) | 41,5 % | no disponible |
| Latencia P50 en Apple M5 Pro (tier 9B, MLX 6-bit) | 471 ms | tier 4B: 173 ms; 2B: 106 ms; 0,8B: 67 ms |
| Memoria en Apple Silicon, tier 9B (MLX 6-bit) | ~5,7-7,5 GB | tier 4B: ~2,7-3,5 GB; 2B: ~1,4-2,1 GB; 0,8B: ~0,6-0,8 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16 safetensors, el repo ocupa 17,9 GB, por lo que se necesita aproximadamente esa cifra de VRAM o memoria unificada; en GGUF Q4_K_M o Q8_0 el consumo baja respecto a BF16, y en MLX 6-bit el tier 9B se situa en ~5,7-7,5 GB.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por tamano, encaja en GPU con 24 GB o mas en BF16 y en GPU de gama media con cuantizacion GGUF.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas usando BF16, y en tarjetas con menos memoria mediante GGUF Q4_K_M o Q8_0; en Apple Silicon con MLX 6-bit cabe en equipos con memoria unificada de 8 GB o mas segun el tier.
- Opciones de despliegue: transformers, vLLM, llama.cpp, LM Studio, Ollama (la model card enlaza Modelfiles en GitHub) y MLX en Apple Silicon.
- Latencia y throughput: P50 de 471 ms en Apple M5 Pro con MLX 6-bit para el tier 9B; no se documenta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration-3.0-9B (este) | 8,95B | no disponible | 43,9 % en Holdout-Unspaced 41; P50 471 ms en M5 Pro (MLX 6-bit) | Apache 2.0 | HF: BF16 safetensors, GGUF Q4_K_M/Q8_0, MLX 6-bit |
| UnimeType Transliteration-3.4-4B | no disponible | no disponible | 74,0 % en la suite de 12 idiomas, 0 casos danados | no disponible | HF safetensors; recomendado por el autor como sustituto |
| UnimeType Transliteration-3.0-4B | no disponible | no disponible | 81,0 % en suite ciega de 648 casos; 41,5 % en Holdout-Unspaced 41; P50 173 ms | Apache 2.0 | HF: BF16 safetensors, GGUF, MLX 6-bit |
| UnimeType Transliteration-3.0-0.8B | no disponible | no disponible | 70,7 % en suite ciega de 648 casos; P50 67 ms | Apache 2.0 | HF: BF16 safetensors, GGUF, MLX 6-bit |
| Qwen/Qwen3.5-9B (modelo base) | 9B | no disponible | no disponible | no disponible | HF |

## Limitaciones y advertencias

- Release superseded: la propia model card recomienda migrar a Transliteration-3.4-4B-Safetensors para los 12 idiomas y a las variantes 3.5-zh-4B o 3.5-zh-9B para chino e ingles.
- El modelo esta especializado en transliteracion; su calidad como generador de texto general depende del modelo base y no se documenta.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- La longitud de contexto no se especifica, lo que limita el diseno de flujos con entradas muy largas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-9B, cuya licencia no se detalla en la informacion disponible.
- El rendimiento reportado se mide en suites propias del autor (648 casos y Holdout-Unspaced 41), no en benchmarks estandar, por lo que la comparacion con otros modelos es limitada.
- El repo pesa 17,9 GB en BF16, lo que exige hardware con memoria suficiente o el uso de cuantizaciones GGUF o MLX.

## Enlaces

- Hugging Face: https://huggingface.co/UnimeType/Transliteration-3.0-9B-Safetensors
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Toolkit de inferencia local y Modelfiles de Ollama: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Aplicacion de teclado UnimeType: https://unimetype.com/download
- Version recomendada para 12 idiomas: https://huggingface.co/UnimeType/Transliteration-3.4-4B-Safetensors
- Version recomendada para chino e ingles (4B): https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-Safetensors
- Version recomendada para chino e ingles (9B): https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-Safetensors
- Variantes del mismo tier: https://huggingface.co/UnimeType/Transliteration-3.0-9B (MLX 6-bit) y https://huggingface.co/UnimeType/Transliteration-3.0-9B-GGUF (GGUF Q4_K_M y Q8_0)
