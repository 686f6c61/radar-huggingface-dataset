# pakutoma/jasmine-yomi-2b

## Resumen

jasmine-yomi-2b es un modelo especializado en la conversion de grafemas a fonemas (G2P) para japones, desarrollado por el usuario pakutoma. Su tarea concreta es recibir texto japones con mezcla de kanji, hiragana y katakana y devolver la lectura contextual en hiragana de cada caracter, resolviendo el problema de la ambiguedad de lectura de los kanji (un mismo kanji puede tener lectura on'yomi, kun'yomi o lecturas irregulares segun el contexto). Es un fine-tuning completo de Qwen/Qwen3.5-2B, un transformer decoder-only de 24 capas y 2.390 millones de parametros totales segun los pesos en safetensors.

El modelo forma parte de la familia jasmine-yomi, que incluye variantes de 0,75B, 1,88B y 4,21B parametros, todas construidas sobre la misma receta de entrenamiento. La relevancia actual radica en que la lectura de kanji es un cuello de botella clasico en pipelines de sintesis de voz (TTS), generacion de furigana, indexacion de texto japones y procesamiento linguistico en general, y este modelo ofrece una precision de caracter del 99,05% en el benchmark JKYB-Parakeet con solo 2B de parametros, lo que permite despliegue en hardware modesto.

La licencia es Apache-2.0, lo que facilita su uso comercial. El modelo no emplea plantilla de chat: se le pasa el texto crudo seguido del token especial `<sep>` y genera hasta `<|im_end|>`. Los pesos estan en bfloat16 y existe una version GGUF (BF16, Q8_0, Q4_K_M) para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer decoder-only, text-only, 24 capas, hidden_size=2048) |
| Parametros totales | 2.390.384.448 (2,39B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ejemplos de uso con max_model_len=2048 en vLLM) |
| Tipos de cuantizacion | BF16 (original), GGUF BF16, Q8_0 y Q4_K_M |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16), GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Qwen/Qwen3.5-2B, con 24 capas y dimension oculta de 2048, en configuracion text-only. Se ha realizado un full fine-tuning (SFT completo, actualizacion de todos los parametros) con `max_pair_tokens=512` y sin truncamiento, partiendo de los pesos del modelo base. No se trata de un MoE ni de una arquitectura hibrida: es un transformer denso convencional.

Los datos de entrenamiento provienen de dos fuentes: pakutoma/reazonspeech-v2-reading (derivado de ReazonSpeech v2) y CC-100. Las anotaciones de lectura (las etiquetas de entrenamiento) fueron generadas con tres modelos docentes: DeepSeek-V4-Flash-0731 (MIT), Qwen3.8-27B (Apache-2.0) y Gemma 4 31B (Apache-2.0). La innovacion tecnica destacable no esta en la arquitectura sino en el protocolo de inferencia: se prescinde de la plantilla de chat y se usa un token separador `<sep>` (ID 248077) concatenado directamente al texto de entrada, sin token BOS, con parada en `<|im_end|>` (ID 248046) y decodificacion greedy. El modelo tambien expande palabras en ingles y numerales a hiragana, y conserva la puntuacion basica `。、！？`.

## Capacidades

- Conversion contextual de kanji a lectura en hiragana (G2P japones), distinguiendo on'yomi, kun'yomi y lecturas de la tabla apendice del joyo kanji.
- Generacion de furigana y anotaciones de lectura para texto japones.
- Expansion de palabras en alfabeto latino y de numerales (incluidos kanji numericos) a hiragana.
- Preservacion de las particulas `は` y `へ` tal como estan escritas (no las convierte a `わ`/`え`), manteniendo la grafia original.
- Conservacion del simbolo de vocal larga `ー`.
- Mantenimiento de la puntuacion basica y omision de otros simbolos en la salida.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de tarea unica.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al japones; no se documenta soporte de otros idiomas.

## Casos de uso

- Sintesis de voz (TTS) en japones: el modelo convierte el texto de entrada en la secuencia de hiragana que necesita el front-end fonetico de un sistema TTS, resolviendo las lecturas ambiguas de kanji antes de la sintesis. Su precision del 99,05% reduce los errores de pronunciacion en produccion.
- Generacion de furigana para editoriales y publicaciones digitales: se puede ejecutar el modelo sobre parrafos completos para anadir ruby (furigana) automaticamente, con la ventaja de que respeta la grafia de las particulas y la puntuacion original.
- Indexacion y busqueda de texto japones: convertir documentos a su lectura en hiragana permite construir indices foneticos para busqueda por sonido o para normalizar variantes de lectura en motores de busqueda internos.
- Preprocesado en pipelines de NLP japones: la salida en hiragana sirve como representacion fonetica para tareas posteriores como alineamiento fonetico, transliteracion o analisis morfologico.
- Accesibilidad y lectores de pantalla: integrado en un lector que necesite pronunciar texto japones, el modelo proporciona la lectura correcta de nombres propios y terminos con kanji poco frecuentes, donde los diccionarios estaticos fallan.
- Anotacion de corpus y creacion de datasets: el modelo puede usarse para etiquetar grandes volumenes de texto japones con lecturas, alimentando el entrenamiento de otros sistemas o la construccion de diccionarios de pronunciacion.
- Verificacion de lecturas en herramientas de aprendizaje de japones: comprobar la lectura de frases de ejemplo y generar material didactico con furigana automatico.

## Benchmarks y rendimiento

Evaluacion sobre JKYB-Parakeet (Parakeet-Inc/joyo-kanji-yomi-benchmark-parakeet), 13.536 frases, jkyb-eval 0.2.0, comando g2p, decodificacion greedy:

| Metrica | jasmine-yomi-2b |
|---|---:|
| Accuracy (exacta) | 99,05% (13.407 / 13.536) |
| Relaxed Accuracy | 99,10% |
| Target Kana-CER (raw / @1) | 0,89% / 0,80% |
| Sentence Kana-CER | 3,16% |
| on_yomi (7.056 casos) | 99,22% |
| kun_yomi (6.108 casos) | 98,92% |
| joyo_appendix_reading (372 casos) | 97,85% |

Nota del autor: el Sentence Kana-CER incluye la diferencia de que el benchmark escribe las particulas `は`/`へ` como `ワ`/`エ`, mientras que el modelo las mantiene como `は`/`へ`.

Comparativa dentro de la familia jasmine-yomi (mismo benchmark):

| Modelo | Base | Parametros | Accuracy | Relaxed Acc | Target CER (raw / @1) |
|---|---|---:|---:|---:|---:|
| jasmine-yomi-0.8b | Qwen3.5-0.8B | 0,75B | 99,01% | 99,06% | 1,03% / 0,89% |
| jasmine-yomi-2b | Qwen3.5-2B | 1,88B | 99,05% | 99,10% | 0,89% / 0,80% |
| jasmine-yomi-4b | Qwen3.5-4B | 4,21B | 99,29% | 99,33% | 0,70% / 0,61% |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,8 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica unos 6-8 GB.
- Cuantizacion Q8_0 (GGUF): aproximadamente 2,5-3 GB de VRAM.
- Cuantizacion Q4_K_M (GGUF): aproximadamente 1,5-2 GB de VRAM.
- GPU recomendadas: A100 o H100 para despliegues de alto throughput; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bfloat16 sin problemas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16 (RTX 3060 8GB, RTX 4060 Ti, RTX 4070 y superiores); en Q4_K_M cabe en GPUs de 4 GB o incluso en CPU via llama.cpp.
- Opciones de despliegue: transformers (ejemplo oficial con AutoModelForCausalLM), vLLM (ejemplo oficial con max_model_len=2048 y stop_token_ids), llama.cpp mediante los GGUF publicados; Ollama y TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponible. El autor no publica mediciones; con 2,39B de parametros y decodificacion greedy de hasta 384 tokens nuevos, se espera una latencia baja en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---:|---|---|---|---|
| jasmine-yomi-2b | 2,39B | no disponible | Apache-2.0 | G2P japones (fine-tuning de Qwen3.5-2B) | HF, GGUF, vLLM, transformers |
| jasmine-yomi-0.8b | 0,75B | no disponible | Apache-2.0 | G2P japones | HF, GGUF |
| jasmine-yomi-4b | 4,21B | no disponible | Apache-2.0 | G2P japones | HF, GGUF |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | no disponible en la informacion | LLM generalista | HF |

No se dispone de informacion sobre otros modelos G2P japoneses comparables (por ejemplo, basados en BERT o en reglas) en la documentacion proporcionada; la comparativa se limita a la propia familia jasmine-yomi y al modelo base.

## Limitaciones y advertencias

- Modelo de tarea unica: no es un LLM conversacional; no soporta chat, tool calling ni razonamiento general. Usarlo fuera de la tarea G2P producira resultados no validos.
- Protocolo de inferencia estricto: requiere concatenar `<sep>` (ID 248077) sin BOS y detener en `<|im_end|>` (ID 248046). Omitir este protocolo degrada la salida.
- Solo japones: no se documenta soporte de otros idiomas ni de texto mixto con alfabetos no japoneses mas alla de la expansion de palabras en alfabeto latino.
- Riesgo de alucinacion en lecturas de nombres propios, kanji raros o terminos tecnicos fuera del joyo kanji; la precision cae al 97,85% en la tabla apendice y no hay datos para kanji fuera de las listas evaluadas.
- Diferencia de convencion con el benchmark: el modelo mantiene `は`/`へ` como grafia, lo que infla el Sentence Kana-CER (3,16%) frente a metricas por objetivo; tenerlo en cuenta al comparar con otros sistemas.
- Las lecturas de entrenamiento fueron generadas por modelos docentes (DeepSeek-V4-Flash, Qwen3.8-27B, Gemma 4 31B), por lo que los errores sistematicos de esos docentes pueden haberse heredado.
- Longitud de contexto no documentada; los ejemplos usan 2048 tokens en vLLM y `max_pair_tokens=512` en entrenamiento, por lo que entradas muy largas pueden degradar la calidad.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de origen (ReazonSpeech v2 y CC-100) si se redistribuye el modelo o datos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pakutoma/jasmine-yomi-2b
- Version GGUF: https://huggingface.co/pakutoma/jasmine-yomi-2b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/pakutoma/reazonspeech-v2-reading
- Dataset CC-100: https://huggingface.co/datasets/statmt/cc100
- Benchmark JKYB-Parakeet: https://huggingface.co/datasets/Parakeet-Inc/joyo-kanji-yomi-benchmark-parakeet
- Variante 0.8B: https://huggingface.co/pakutoma/jasmine-yomi-0.8b
- Variante 0.8B GGUF: https://huggingface.co/pakutoma/jasmine-yomi-0.8b-GGUF
- Variante 4B: https://huggingface.co/pakutoma/jasmine-yomi-4b
- Variante 4B GGUF: https://huggingface.co/pakutoma/jasmine-yomi-4b-GGUF
- Modelo docente DeepSeek-V4-Flash-0731: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Modelo docente Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo docente Gemma 4 31B: https://huggingface.co/google/gemma-4-31B-it
- Perfil del autor: https://huggingface.co/pakutoma
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
