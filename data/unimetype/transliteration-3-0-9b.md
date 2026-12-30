# UnimeType/Transliteration-3.0-9B

## Resumen

UnimeType Transliteration 3.0 9B es un modelo de generacion de texto especializado en transliteracion para metodos de entrada (IME), desarrollado por UnimeType y afinado desde Qwen/Qwen3.5-9B en BF16 sin cuantizar. Su proposito es convertir texto romanizado o ASCII en escritura nativa para 12 idiomas y 13 modos de salida (pinyin chino, romaji japones en variantes natural y kana, hinglish hindi, arabizi arabe, ruso, griego, vietnamita, espanol, frances, portugues, aleman e italiano), preservando terminos en ingles insertados, menciones @, URL, fragmentos de codigo, rutas de fichero, numeros y saltos de linea.

El modelo se distribuye en esta variante como pesos MLX de 6 bits (7,3 GB en el repositorio), lo que lo orienta a inferencia local en Apple Silicon. Pertenece a la familia oficial 3.0 junto con las tallas 0.8B, 2B y 4B, disponibles en MLX 6-bit, BF16 safetensors y GGUF (Q4_K_M y Q8_0). La model card indica que esta version ha quedado superada por las 3.4-4B y 3.5-zh, por lo que se mantiene publica solo por compatibilidad hacia atras: la 3.0-9B alcanzo el 43,9 % en pinyin continuo sin espacios, por encima del 29,3 % reportado para DeepSeek V4.1 Flash.

Su relevancia practica reside en sustituir/dinamizar conmutaciones de teclado: se mantiene una distribucion ASCII (atajos de una tecla en Figma o Blender, comandos LaTeX, WASD en juegos, terminal/IDE) y se translitera bajo demanda. El resto de datos de conversacion generica, contexto o rendimiento no esta detallado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, afinado desde Qwen/Qwen3.5-9B (detalles internos de la arquitectura base no disponibles) |
| Parametros totales | 9B (segun el nombre del modelo; recuento de parametros sin verificar) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit (MLX) en este repositorio; en la familia tambien BF16 y GGUF Q4_K_M/Q8_0 |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Motor de inferencia | mlx |
| Tamano del repositorio | 7,3 GB |
| Fecha de creacion | 2026-12-09 |
| Ultima actualizacion | 2026-12-29 |

## Arquitectura y entrenamiento

Arquitectura transformer heredada de Qwen/Qwen3.5-9B, afinada con SFT bajo el esquema que la model card denomina "4-Way Capability-First Anti-Crutch Hybrid". El entrenamiento se reparte en cuatro representaciones equilibradas: un 47,5 % de entrada romanizada sin caracteres hanzi (formato "bare"), un formato deterministico de segmentacion silabica ("seg"), un 24,2 % de latices ruidosos o contradictorios para forzar la correccion por contexto y un 28,3 % de latices bigrama limpios ("lattice"). El protocolo de conversacion es `unimetype-convert-short-v3`, con 0 tokens de prompt de sistema, soporte standalone y soporte opcional de lattice de palabras bigrama.

El objetivo del diseno es que el modelo funcione sin diccionario externo y recupere errores tipicos de pinyin aproximado (in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, u/ü) y transposiciones de teclas adyacentes (por ejemplo `zhegn` a 正, `kaung` a 框, `xign` a 性, `naincha` a 奶茶). Cuando se usa junto al cliente de escritorio de UnimeType, un lattice bigrama local de 0,3 ms aporta entre 13 y 16 puntos porcentuales de recall de homofonos, y el modelo puede anular candidatos del lattice misleading mediante el contexto circundante. No se detallan en la informacion disponible los volumenes totales de datos de entrenamiento, la composicion completa del dataset ni si hubo RLHF/DPO.

## Capacidades

- Transliteracion a escritura nativa para 12 idiomas y 13 modos de salida: pinyin chino, romaji japones (variantes natural y kana), hinglish hindi, arabizi arabe, ruso, griego, vietnamita, espanol, frances, portugues, aleman e italiano.
- Preservacion de elementos inline en el texto de salida: terminos en ingles, menciones @, URL, fragmentos de codigo, rutas de fichero, numeros y saltos de linea.
- Recuperacion nativa de pinyin difuso sin diccionario: confusiones in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, ü/u y errores de transposicion de teclas adyacentes.
- Soporte opcional de lattice bigrama: acepta candidatos de un lattice limpio y descarta los incorrectos usando el contexto.
- Generacion de texto conversacional y modo chat, segun el pipeline `text-generation` y la etiqueta `conversational`.
- Coherencia bilingue: conserva terminos tecnicos en ingles dentro de frases en otros idiomas.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Escritura multilingue en un solo teclado: el usuario mantiene la distribucion ASCII y el modelo convierte en el sitio la entrada romanizada a pinyin, romaji, arabizi o griego cuando corresponde, evitando cambiar de teclado entre aplicaciones o a mitad de frase.
- Terminal y flujos IDE: al preservar rutas de fichero, comandos y fragmentos de codigo, la transliteracion no rompe instrucciones ni nombres de fichero; encaja en un flujo de trabajo donde el texto ASCII se mezcla con escritura nativa en commits o comentarios.
- Mensajeria multi-aplicacion (Slack, Mail, WhatsApp, WeChat, LINE): el modelo convierte el texto romanizado solo cuando el usuario lo pretende, manteniendo intactas las menciones @ y los enlaces.
- Atajos de una tecla en herramientas creativas (Figma, Blender) o mandos WASD en juegos: al no conmutar de teclado, la entrada ASCII sigue activa para atajos y controles mientras la transliteracion se invoca de forma explicita.
- Composicion de LaTeX en Overleaf: el modelo deja sin alterar los comandos y entornos ASCII y translitera solo el contenido en lenguaje natural, reduciendo errores de conversion.
- Descubrimiento de texto en chino con pinyin continuo sin espacios: el 43,9 % reportado en Holdout-Unspaced 41 y la recuperacion de pinyin difuso lo hacen adecuado para dictado o pegado de pinyin pegado de trazos continuos, donde la mayoria de motores dependen de diccionarios.
- Correccion de erratas por transposicion: ante entradas como `zhegn`, `kaung`, `xign` o `naincha`, el modelo devuelve 正, 框, 性 y 奶茶 sin necesidad de diccionario local.
- Despliegue offline en Apple Silicon: la variante MLX 6-bit cabe en 5,7–7,5 GB de RAM y llega a una mediana de 471 ms en M5 Pro, lo que permite un motor IME local sin conexion y sin coste de API.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados (el resto de benchmarks no esta disponible en la informacion proporcionada):

| Prueba | Modelo | Resultado | Notas |
|---|---|---|---|
| Suite ciega de 648 casos sin solapamiento | Transliteration-3.0-9B | no disponible en la card para este tier | la card cita 80,7 % para el 4B |
| Holdout-Unspaced 41 (pinyin continuo sin espacios) | Transliteration-3.0-9B | 43,9 % | frente a 29,3 % de DeepSeek V4.1 Flash |
| Holdout-Unspaced 41 | Transliteration-3.0-4B | 41,5 % | — |
| Suite ciega de 648 casos | Transliteration-3.0-4B | 81,0 % | MLX 6-bit: 80,7 % a P50 173 ms en M5 Pro |
| Suite ciega de 648 casos | Transliteration-3.0-0.8B | 70,7 % | superior al 2.0-9B (68,7 %) |
| Suite ciega de 648 casos | Transliteration-2.0-4B | 65,0 % | referencia de la version anterior |

Latencia publicada en la familia (M5 Pro): 0.8B P50 67 ms, 2B P50 106 ms, 4B P50 173 ms y 9B P50 471 ms. No se reportan MMLU, HumanEval, GSM8K ni benchmarks de razonamiento genérico.

## Requisitos de hardware

- VRAM/RAM estimada para esta variante: 5,7–7,5 GB segun la tabla de la familia para el tier 9B en MLX 6-bit.
- Orientacion principal: Apple Silicon con soporte MLX; la mediana publicada para el 9B es de 471 ms P50 en M5 Pro.
- Opciones en GPU NVIDIA/A100/H100: no disponibles en este repositorio; requieren la variante BF16 safetensors, cuyo peso aproximado seria del entorno de 18 GB a 2 bytes por parametro (estimacion, no confirmada en la informacion disponible, que advierte de no inferir tamano de pesos ni VRAM a partir del recuento de parametros).
- Consumer GPU: no se documenta compatibilidad de esta variante MLX con GPU NVIDIA o AMD. La familia ofrece GGUF Q4_K_M y Q8_0 en repositorios separados para llama.cpp, LM Studio y Ollama.
- Plataformas de despliegue documentadas: MLX (esta variante), PyTorch/vLLM con BF16 safetensors y llama.cpp/LM Studio/Ollama con GGUF.
- Latencia y throughput: solo se publica la mediana por peticion en M5 Pro; no se detalla throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el caso de uso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration-3.0-9B | 9B | no disponible | 43,9 % en Holdout-Unspaced 41 (pinyin continuo); P50 471 ms en M5 Pro | apache-2.0 | MLX 6-bit, BF16 safetensors, GGUF |
| UnimeType Transliteration-3.0-4B | 4B | no disponible | 80,7 % en la suite ciega de 648 casos; P50 173 ms | apache-2.0 | MLX 6-bit, BF16, GGUF |
| UnimeType Transliteration-3.0-0.8B | 0,8B | no disponible | 70,7 % en la suite ciega; P50 67 ms | apache-2.0 | MLX 6-bit, BF16, GGUF |
| DeepSeek V4.1 Flash (en la prueba citada) | no disponible | no disponible | 29,3 % en Holdout-Unspaced 41 | no disponible | servicio en la nube |
| Qwen/Qwen3.5-9B (modelo base) | 9B | no disponible | no entrenado especificamente para transliteracion de IME | segun el modelo base | Hugging Face |

## Limitaciones y advertencias

- Version obsoleta: la model card indica que es un lanzamiento superado y recomienda, para los 12 idiomas, la 3.4-4B (74,0 %, con la mitad de RAM y 0 casos danados) y, para chino e ingles, las 3.5-zh-4B y 3.5-zh-9B.
- Rendimiento modesto en ambito pinyin continuo: 43,9 % en el conjunto de prueba mas duro citado, por lo que en entradas sin espacios ni segmentacion se produciran errores de caracter.
- Dependencia de contexto para resolver homofonos: sin el lattice bigrama local, el recall de homofonos es menor (la propia card cuantifica entre 13 y 16 pp adicionales cuando se usa).
- Sesgos y riesgos propios de un modelo afinado: al heredar la base Qwen3.5-9B, puede reproducir sesgos y alucinar terminos en lenguajes naturales no cubiertos por las pruebas. No se publican evaluaciones de seguridad ni de sesgo en la informacion disponible.
- Cobertura linguistica acotada: solo los 13 idiomas listados; otros idiomas o sistemas de escritura no estan soportados.
- Ausencia de datos publicos de contexto, tool calling, agentes y evaluacion generica: no conviene asumir ventanas largas de contexto ni comportamiento fiable en tareas de razonamiento no transliterativo.
- Licencia Apache 2.0 sin restricciones comerciales declaradas en la informacion disponible, pero al ser un modelo derivado de Qwen/Qwen3.5-9B conviene revisar la licencia del modelo base antes de distribuir derivados.
- El repo de 7,3 GB y la cuantizacion de 6 bits requieren MLX; para entornos no Apple hay que acudir a las variantes BF16 o GGUF declaradas en la familia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-3.0-9B
- Tokenizador y toolkit local, Ollama Modelfiles y spec short-v3 (GitHub): https://github.com/UnimeType/transliteration
- Playground interactivo (Hugging Face Space): https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Aplicacion de teclado UnimeType (macOS, Windows, Linux, iOS, Android, ChromeOS): https://unimetype.com/download
- Sitio del proyecto: https://unimetype.com/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Sustituto recomendado para 12 idiomas: https://huggingface.co/UnimeType/Transliteration-3.4-4B
- Sustituto recomendado para chino e ingles: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B y https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B
- Variantes de la familia 3.0: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B, https://huggingface.co/UnimeType/Transliteration-3.0-2B, https://huggingface.co/UnimeType/Transliteration-3.0-4B
- Variantes BF16 y GGUF del tier 9B: https://huggingface.co/UnimeType/Transliteration-3.0-9B-Safetensors y https://huggingface.co/UnimeType/Transliteration-3.0-9B-GGUF
