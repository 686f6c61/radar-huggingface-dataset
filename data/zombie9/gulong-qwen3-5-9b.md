# zombie9/gulong-qwen3.5-9b

## Resumen

Gulong Qwen3.5-9B es un ajuste fino mediante QLoRA del modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario zombie9 como proyecto personal de aprendizaje. Su objetivo es reproducir el estilo literario del novelista chino Gu Long (古龙): frases cortas, parrafos de una sola oracion, avance mediante dialogo, aforismos sentenciosos y escenarios recurrentes como tabernas, espadachines y vino envenenado. No es un modelo de proposito general ni un asistente conversacional, sino un modelo de continuacion de texto (raw completion) especializado en un unico registro estilistico.

El modelo resuelve un problema muy concreto: que un LLM generico derive hacia un tono moderno, coloquial o de comentario literario cuando se le pide escribir en el estilo de Gu Long. Con aproximadamente 1,45 millones de caracteres de corpus (seis novelas completas mas fragmentos tempranos) y dos fases de entrenamiento incremental, el autor documenta que la continuacion se mantiene en registro durante al menos 300 tokens.

Tecnicamente es un adaptador LoRA de rango 16 (unos 29,09 millones de parametros entrenables, el 0,31 % de la base de 8.953.803.264 parametros) sobre un transformer denso de ~9B, distribuido junto con dos cuantizaciones GGUF del modelo fusionado. La licencia declarada es Apache 2.0, heredada de la base segun el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-9B) con adaptador LoRA; el autor referencia el cargador `AutoModelForImageTextToText`, lo que sugiere que la base conserva torre visual |
| Parametros totales | 8.953.803.264 (base); adaptador LoRA ~29,09 millones entrenables (0,31 %) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la longitud de secuencia usada en entrenamiento fue 1024 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M (5,63 GB) y Q8_0 (9,53 GB); entrenamiento en 4-bit NF4 con doble cuantizacion y computo en bf16 |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, ~111 MB), GGUF (Q4_K_M y Q8_0) |

## Arquitectura y entrenamiento

La base es un transformer denso Qwen3.5-9B. El ajuste se realizo con QLoRA: la base se cuantiza a 4-bit NF4 con doble cuantizacion y computo en bf16, y solo se entrenan los adaptadores. La configuracion LoRA es rango 16, alpha 32 (escala 2,0), dropout 0, con modulos objetivo q/k/v/o y gate/up/down de las proyecciones del modelo de lenguaje, excluyendo explicitamente la torre visual. El entrenamiento es de tipo causal LM puro en modo continuacion, sin pares pregunta-respuesta, sin formato de instrucciones y sin plantilla de chat; secuencia de 1024 tokens, batch 1 con acumulacion de gradiente 4, learning rate 2e-5 y scheduler cosine.

El corpus son textos originales de Gu Long: las novelas completas *陆小凤传奇*, *离别钩*, *英雄无泪*, *大人物*, *陆小凤系列·幽灵山庄* y *武林外史*, mas extractos tempranos de *萧十一郎*, *陆小凤* y *白玉老虎*. La limpieza elimina marcas de sitios web, titulos de capitulo, firmas de OCR y marcadores de fin de libro, conservando parrafos y poemas internos; el texto se corta en bloques de ~800 caracteres respetando limites de parrafo, se baraja con semilla 42 y se divide 90/10 entrenamiento/validacion. El entrenamiento fue en dos fases: v6 con ~440.000 caracteres durante 3 epocas (384 pasos) y v7 continuando desde el adaptador v6 con ~1,04 millones de caracteres adicionales (sin solapamiento) durante 2 epocas (600 pasos), con loss final de ~2,64. El autor senala dos lecciones: entrenar solo con prosa narrativa (el ensayo y la critica literaria desvian el estilo) y que el volumen de corpus es el primer cuello de botella (con 70.000 caracteres el modelo solo memorizaba).

## Capacidades

- Continuacion de texto narrativo en estilo Gu Long: frases cortas, parrafos de una linea, progresion por dialogo y aforismos.
- Generacion de escenas con imagenes recurrentes del genero (tabernas, espadachines, vino envenenado, noche y lluvia).
- Coherencia de registro estilistico durante al menos 300 tokens con el prompt adecuado, segun la model card.
- Generacion de dialogo multi-turno dentro de la ficcion (intercambios entre personajes), no como asistente.
- No soporta tool calling ni function calling: no se entreno con formato de instrucciones.
- No soporta modo agente ni razonamiento multi-paso.
- No soporta vision en la practica: aunque la base tenga torre visual, el adaptador excluye esos modulos y el entrenamiento fue solo de texto.
- Capacidad multilingue limitada al chino; no se documento comportamiento en otros idiomas.

## Casos de uso

- Generacion de ficcion wuxia: dado un arranque con atmosfera (noche, lluvia, taberna), el modelo continua la escena manteniendo el estilo; es su funcion principal y la unica validada por el autor.
- Prototipado de dialogos para guion o novela grafica: sirve para producir intercambios breves entre personajes con tension y remate sentencioso, utiles como borrador para un guionista humano.
- Estilizacion de textos existentes: reescribir parrafos narrativos propios en registro Gu Long, usando el modelo como continuador tras un preambulo que fije el tono.
- Experimentacion literaria y educativa: estudiar como un LoRA de rango 16 captura un estilo autoral concreto, util en docencia sobre ajuste fino y en investigacion sobre estilometria generativa.
- Generacion de contenido para juegos de rol o narrativa interactiva: producir descripciones de escena y replicas de PNJ en un registro coherente, siempre con supervision humana y sin formato de chat.
- Creacion de datasets sinteticos de estilo: generar continuaciones etiquetadas como imitacion para entrenar o evaluar otros clasificadores de estilo, dejando claro que no son texto original.
- Demostracion de despliegue GGUF en local: con Q4_K_M (5,63 GB) se puede ejecutar en un portatil con GPU de consumo para pruebas de generacion creativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta una validacion cualitativa: con el arranque «夜，雨。酒楼里只剩一盏灯…» y parametros temperature 0,8, top_p 0,95, el modelo Q4_K_M genera una escena de confrontacion por vino envenenado sin salirse del registro durante 300 tokens, mientras que la base sin ajustar deriva a lenguaje coloquial moderno con encabezados Markdown. No hay datos de MMLU, HumanEval, GSM8K ni de perplexidad sobre el conjunto de validacion.

## Requisitos de hardware

- VRAM estimada: ~6 GB para GGUF Q4_K_M (5,63 GB de pesos mas overhead de contexto); ~10-11 GB para Q8_0 (9,53 GB de pesos); el adaptador LoRA sobre base en 4-bit NF4 requiere aproximadamente 8-10 GB.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_M y Q8_0; A100 o H100 solo si se busca throughput alto con muchos usuarios, innecesario para este caso de uso.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q4_K_M y 12 GB o mas para Q8_0.
- Opciones de despliegue: llama.cpp (binario `llama-completion`), LM Studio, Ollama para los GGUF; transformers + peft + bitsandbytes para el adaptador LoRA.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un modelo de ~9B en cuantizacion 4-bit, la generacion en GPU de consumo es viable token a token, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gulong Qwen3.5-9B (este) | ~8,95B (LoRA 29M) | No disponible | Estilo literario Gu Long, solo chino | Apache 2.0 | Hugging Face (adaptador + GGUF) |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible | Modelo generalista multimodal | Segun repositorio oficial | Hugging Face |
| LoRA de estilo genericos (p. ej. adaptadores de autor publicados en HF) | Variable (tipicamente <1 % de la base) | Heredado de la base | Imitacion de un autor concreto | Variable | Hugging Face |

No se dispone de datos de rendimiento comparado (benchmarks) entre este modelo y alternativas; la comparacion se limita a parametros, enfoque y licencia. No se conocen en la informacion proporcionada otros LoRA publicos especificos del estilo Gu Long para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo de continuacion, no de instrucciones: aplicar una plantilla de chat o formular preguntas produce derivas hacia el tono de la base; no debe usarse como asistente.
- Solo chino: no se documento calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion y de mezcla de textos: al entrenarse sobre novelas concretas, puede reproducir fragmentos memorizados; el autor advierte que el texto generado no es original de Gu Long y no debe difundirse como si lo fuera.
- Sesgos del corpus: refleja los roles de genero, violencia y estereotipos propios de la novela wuxia de la epoca; no es apto para produccion editorial sin revision.
- Volumen de datos limitado: ~1,45 millones de caracteres y loss final de ~2,64 indican ajuste estilistico, no conocimiento factual fiable.
- Contexto de entrenamiento corto (1024 tokens): no se garantiza coherencia en continuaciones largas ni con prompts extensos.
- Licencia: Apache 2.0 declarada por el autor, pero este remite a la licencia del repositorio oficial de Qwen3.5-9B; conviene verificar esa licencia antes de un uso comercial.
- Proyecto personal con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa ni mantenimiento garantizado.
- La torre visual de la base queda fuera del ajuste; no debe esperarse comportamiento multimodal fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zombie9/gulong-qwen3.5-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
