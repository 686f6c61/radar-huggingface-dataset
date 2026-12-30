# UnimeType/Transliteration-3.0-4B

## Resumen
UnimeType Transliteration 3.0 4B es un modelo de generacion de texto especializado en transliteracion para metodos de entrada (IME), desarrollado por UnimeType y afinado a partir de Qwen/Qwen3.5-4B en BF16 sin cuantizar. Su funcion es convertir texto romanizado o escrito en ASCII (pinyin, romaji, hinglish, arabizi, cirilico, griego, vietnamita y lenguas latinas) a la escritura nativa correspondiente, manteniendo intactos terminos en ingles intercalados, handles, URL, fragmentos de codigo, rutas de fichero, numeros y saltos de linea.

El modelo cubre 12 idiomas con 13 modos de salida y se distribuye en la libreria MLX con cuantizacion de 6 bits, orientado a ejecucion local en Apple Silicon. La release v3.0 introduje un protocolo de conversion (`unimetype-convert-short-v3`) sin tokens de system prompt, con soporte opcional de una red de palabras bigram (word-lattice), y se publica bajo licencia Apache 2.0.

Es relevante para desarrolladores que necesitan teclados unificados y privacidad total en inferencia local: el modelo se ejecuta en dispositivo, sin depender de servicios en la nube, y la familia completa abarca tiers de 0.8B, 2B, 4B y 9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (base Qwen/Qwen3.5-4B; libreria MLX, cuantizacion 6-bit) |
| Parametros totales | 4B (indicado en el nombre del modelo; recuento de parametros sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit (MLX); la familia ofrece tambien BF16 Safetensors y GGUF Q4_K_M / Q8_0 en repos hermanos |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX 6-bit; repo de 3.4 GB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B sin cuantizar en BF16 y se afina mediante SFT hibrido con un enfoque que el autor denomina "capability-first anti-crutch". El entrenamiento usa una representacion equilibrada en cuatro vias: un 47.5% de ejemplos "bare" sin hanzi con segmentacion silabica determinista, un 24.2% de ejemplos de lattice ruidoso o conflictivo que fuerzan la correccion por contexto, y un 28.3% de bigram lattice limpio. Esta mezcla busca que el modelo funcione de forma autonoma (con recuperacion de pinyin difuso `in/ing`, `en/eng`, `an/ang`, `zh/z`, `ch/c`, `sh/s`, `n/l`, `ü/u` y de transposiciones de teclas adyacentes como `zhegn` -> 正 o `kaung` -> 框) y, al mismo tiempo, aproveche el lattice bigram opcional de 0.3 ms en clientes de escritorio.

El protocolo `unimetype-convert-short-v3` opera con cero tokens de system prompt y admite entrada independiente o segmentada por silabas, con soporte opcional de word-lattice. No se detalla el numero de tokens de entrenamiento, la composicion completa del dataset ni si se empleo RLHF o DPO; esa informacion no esta disponible en la model card.

## Capacidades
- Transliteracion determinista de texto romanizado a escritura nativa en 12 idiomas, con 13 modos de salida (pinyin chino, romaji japones en modos `natural` y `kana`, hinglish hindi, arabizi arabe, ruso, griego, vietnamita y espanol, frances, portugues, aleman, italiano).
- Preservacion de elementos tecnicos inline: terminos en ingles, `@handles`, URL, fragmentos de codigo, rutas de fichero, numeros y saltos de linea.
- Recuperacion de pinyin difuso sin diccionario externo (variantes `in/ing`, `en/eng`, `an/ang`, `zh/z`, `ch/c`, `sh/s`, `n/l`, `ü/u`) y de errores por transposicion de teclas adyacentes.
- Soporte opcional de bigram word-lattice con override por contexto (captura adicional de 13-16 pp de recall de homofonos en clientes de escritorio).
- Modo conversacional y generacion de texto (pipeline `text-generation`).
- Capacidades multilingues en 13 idiomas.
- No se indican capacidades de tool calling, function calling, agentes, vision ni audio; no disponible.

## Casos de uso
- Teclado unificado de escritorio: el modelo convierte en caliente el texto romanizado dentro de cualquier aplicacion, de modo que el usuario mantiene un layout ASCII limpio para atajos de una tecla en Figma o Blender, comandos LaTeX en Overleaf, controles WASD en juegos y flujos de Terminal/IDE, y solo translitera cuando desea escritura nativa.
- Mensajeria multilingue: en Slack, Mail, WhatsApp, WeChat o LINE, el motor permite alternar entre idiomas sin cambiar de teclado ni de aplicacion; la preservacion de `@handles` y URL evita romper menciones y enlaces al resultado convertido.
- Aplicaciones de privacidad sensibles: al ejecutarse en dispositivo (MLX, sin nube), encaja en entornos donde el contenido del usuario no puede salir del equipo, con latencia P50 de 173 ms en M5 Pro para el tier 4B.
- Procesado por lotes de corpus romanizados: la version BF16 Safetensors puede integrarse en pipelines PyTorch o vLLM para normalizar grandes volumenes de texto pinyin, hinglish o arabizi a escritura nativa.
- Autocompletado y correccion de entrada en editores y notas: el modelo resuelve transposiciones de teclas adyacentes y variantes foneticas difusas, reduciendo la necesidad de un diccionario externo.
- Integracion en apps moviles y web: los tiers inferiores de la familia (0.8B y 2B) cubren movil y WASM en navegador, por lo que el 4B puede actuar como tier de escritorio intermedio en una misma arquitectura de producto.

## Benchmarks y rendimiento
Los datos provienen de la suite ciega de 648 casos sin solapamiento descrita por el autor.

| Prueba | Resultado |
|---|---|
| 3.0-4B (BF16) en suite ciega de 648 casos | 81.0% |
| 3.0-4B (MLX 6-bit) en la misma suite | 80.7% (P50 173 ms en M5 Pro) |
| 2.0-4B (version anterior) | 65.0% (+16 pp de mejora) |
| 3.0-0.8B | 70.7% (supera a 2.0-9B, 68.7%) |
| 3.0-4B en Holdout-Unspaced 41 (pinyin chino sin espacios) | 41.5% |
| 3.0-9B en Holdout-Unspaced 41 | 43.9% |
| DeepSeek V4.1 Flash (referencia en la nube) en Holdout-Unspaced 41 | 29.3% |

No se han publicado resultados de MMLU, HumanEval ni GSM8K; el modelo no se evalua en esas tareas.

## Requisitos de hardware
- Huella de memoria del tier 4B segun el autor: aproximadamente 2.7-3.5 GB.
- Tiempo de respuesta P50 de 173 ms en Apple Silicon M5 Pro con MLX 6-bit.
- El repo MLX 6-bit pesa 3.4 GB, coherente con el rango de memoria indicado.
- Opciones de despliegue: MLX en Apple Silicon (este repo), BF16 Safetensors para PyTorch/vLLM (repo hermano), GGUF Q4_K_M y Q8_0 para llama.cpp, LM Studio y Ollama (repo hermano).
- No cabe en GPU consumer NVIDIA con el formato MLX; para esas plataformas debe usarse la variante BF16 Safetensors o GGUF. No se han publicado cifras de VRAM especificas para GPU NVIDIA ni throughput fuera de Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Rendimiento declarado | Licencia |
|---|---|---|---|---|
| Transliteration-3.0-4B (este) | 4B | MLX 6-bit, BF16, GGUF | 81.0% / 80.7% (MLX 6-bit), 41.5% en pinyin sin espacios | Apache 2.0 |
| Transliteration-3.0-9B | 9B | MLX 6-bit, BF16, GGUF | 43.9% en pinyin sin espacios, P50 471 ms en M5 Pro | Apache 2.0 |
| Transliteration-3.0-2B | 2B | MLX 6-bit, BF16, GGUF | P50 106 ms en M5 Pro | Apache 2.0 |
| Transliteration-3.0-0.8B | 0.8B | MLX 6-bit, BF16, GGUF | 70.7% en suite ciega, P50 67 ms en M5 Pro | Apache 2.0 |
| Transliteration-2.0-4B (anterior) | 4B | no disponible | 65.0% en suite ciega | no disponible |

El autor recomienda migrar a los repos sucesores: Transliteration-3.4-4B (74.0% declarado, con menor consumo de RAM que 3.0-9B) para los 12 idiomas, y Transliteration-3.5-zh-4B (197 ms) o 3.5-zh-9B para chino e ingles.

## Limitaciones y advertencias
- Release marcada como superseded por el autor: se mantiene publica solo por compatibilidad hacia atras; los repos 3.4-4B y 3.5-zh recomiendan su uso en su lugar.
- Cuantizacion 6-bit: la puntuacion en la suite ciega baja ligeramente respecto a BF16 (80.7% frente a 81.0%); el efecto de cuantizacion sobre otros idiomas no se cuantifica en la model card.
- Pinyin chino sin espacios es el caso mas debil: entre 41.5% y 43.9%, muy por debajo del rendimiento en la suite general.
- El modelo es una utilidad de transliteracion afinada sobre un modelo base de proposito general; no se documentan capacidades de razonamiento, codigo o matemeticas, y su uso fuera de la translitacion no esta evaluado.
- No se documentan sesgos por idioma ni tasas de alucinacion; en un motor de transliteracion, el riesgo principal es la conversion incorrecta de caracteres o la alteracion de fragmentos tecnicos, mitigada en parte por la preservacion de URL, codigo y rutas.
- El repo de este tier solo contiene pesos MLX; para entornos no Apple hay que usar los repos hermanos BF16 o GGUF.
- El recuento de parametros aparece sin verificar segun los metadatos de Hugging Face; no se debe inferir el tamano de los pesos ni la VRAM a partir de ese dato.
- La licencia Apache 2.0 permite uso comercial, pero la documentacion no detalla condiciones adicionales de atribucion.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/UnimeType/Transliteration-3.0-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Toolkit de inferencia local, Modelfiles de Ollama y especificacion short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Aplicacion de teclado UnimeType: https://unimetype.com/download
- Repos hermanos: https://huggingface.co/UnimeType/Transliteration-3.0-4B-Safetensors · https://huggingface.co/UnimeType/Transliteration-3.0-4B-GGUF · https://huggingface.co/UnimeType/Transliteration-3.0-9B · https://huggingface.co/UnimeType/Transliteration-3.0-2B · https://huggingface.co/UnimeType/Transliteration-3.0-0.8B
- Repos sucesores recomendados por el autor: https://huggingface.co/UnimeType/Transliteration-3.4-4B · https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B · https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B
