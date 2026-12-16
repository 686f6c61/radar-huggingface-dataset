# Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit

## Resumen

Qwen3-4B-Instruct-2507-MLX-3bit es una cuantizacion de 3 bits en formato MLX affine del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicada por Xylolabs. El modelo base es un transformer causal de 4.000 millones de parametros (3.600 millones sin embeddings) con 36 capas, atencion GQA (32 cabezas de consulta y 8 de clave/valor) y una ventana de contexto nativa de 262.144 tokens. Esta version cuantizada ocupa 2,039 GB (4,05 bits por peso) y esta pensada para entornos con memoria limitada sobre Apple Silicon.

La relevancia de esta ficha radica en que combina las mejoras de la revision 2507 del modelo Instruct (sin modo de razonamiento explicito) con una compresion agresiva mediante OBS/GPTQ que mantiene una fidelidad razonable frente al BF16 original. El modelo base destaca en conocimiento, razonamiento, codigo y alineacion para su tamano, y esta cuantizacion permite ejecutarlo en portatiles y equipos de escritorio con GPU integrada de Apple.

Al ser una cuantizacion de terceros, la ficha debe leerse junto con la del modelo original: las capacidades y limitaciones del modelo base se heredan, mientras que la perdida de precision introducida por la cuantizacion a 3 bits es el factor diferencial que hay que evaluar antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), atencion GQA con 32 cabezas Q y 8 KV, 36 capas |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 3-bit MLX affine (OBS/GPTQ), grupo de 64; capas sensibles en mixto 4-bit/3-bit, embeddings y LM head en 6-bit, RMSNorm en BF16 |
| Idiomas soportados | No disponibles en la ficha de la cuantizacion; el modelo base declara mejoras en cobertura multilingue de cola larga |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX, `model.safetensors`), 2,039 GB, 4,05 bits por peso |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer causal denso de la familia Qwen3 en su variante Instruct-2507, que corresponde al modo no-thinking: no genera bloques de razonamiento con etiquetas think y no requiere el parametro `enable_thinking=False`. La arquitectura emplea atencion con query/key-value agrupada (GQA) con 32 cabezas de consulta y 8 de clave/valor, 36 capas y 262.144 tokens de contexto nativo. El modelo base fue entrenado en dos fases (pretraining y post-training) por Alibaba Qwen; la model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, aunque si menciona mejoras en seguimiento de instrucciones, razonamiento logico, comprension de texto, matematicas, ciencia, codigo y uso de herramientas, asi como en alineacion con preferencias del usuario.

La cuantizacion de Xylolabs aplica un esquema de precision mixta con OBS/GPTQ sobre el checkpoint BF16 fijado en el commit `cdbee75f17c0`. Las proyecciones MLP (gate, up y down) se cuantizan a 3 bits affine con grupo de 64; las capas de atencion y las capas sensibles tempranas y tardias usan una mezcla de 4 y 3 bits; los embeddings y el LM head (compartidos) se mantienen en 6 bits; y los RMSNorm permanecen en BF16. El resultado pesa 2,039 GB con 4,05 bits por peso, por debajo del umbral de 4,5 bits por peso que el propio autor marca como zona de uso para memoria limitada.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones en modo no-thinking.
- Razonamiento logico y resolucion de problemas de matematicas y ciencia (el modelo base reporta mejoras notables en AIME25, HMMT25 y ZebraLogic).
- Generacion y comprension de codigo en multiples lenguajes, con soporte de tool calling segun el modelo base.
- Comprension de contexto largo: hasta 262.144 tokens nativos, lo que habilita tareas de resumen, recuperacion y analisis sobre documentos extensos.
- Capacidades multilingues mejoradas respecto a versiones previas del modelo base, aunque la ficha de la cuantizacion no enumera los idiomas concretos.
- Uso en agentes y razonamiento multi-paso, heredado del modelo base (la model card upstream incluye evaluacion de agente BFCL-v3, aunque el valor queda truncado).
- No dispone de modo de razonamiento explicito ni de vision o audio: es un modelo exclusivamente de texto.

## Casos de uso

- Asistente local en portatiles Apple Silicon: el modelo cabe en 2,039 GB de pesos, por lo que puede ejecutarse con `mlx-lm` en equipos con 8 GB de memoria unificada, ofreciendo un asistente conversacional sin conexion.
- Procesamiento de documentos largos en local: con 262.144 tokens de contexto, se puede usar para resumir contratos, informes o transcripciones extensas en un equipo de escritorio, evitando el envio de datos a la nube.
- Generacion de codigo asistida en el editor: el modelo base obtiene 35,1 en LiveCodeBench v6 y 76,8 en MultiPL-E, por lo que es adecuado para autocompletado y explicacion de codigo en entornos de desarrollo locales.
- Chatbot de atencion al cliente con contexto largo: la ventana de 262.144 tokens permite mantener historiales extensos de conversacion y documentacion de producto sin truncar.
- Prototipado de agentes con tool calling: el modelo base declara mejoras en uso de herramientas, y la cuantizacion permite iterar en local antes de desplegar en infraestructura mayor.
- Educacion y tutoria en matematicas: las mejoras del modelo base en AIME25 (47,4) y HMMT25 (31,0) lo hacen util para explicar problemas paso a paso, siempre que se acepte la perdida de precision de la cuantizacion.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye metricas de divergencia KL y acuerdo top-1 frente al BF16, lo que lo convierte en un caso de estudio para investigadores que comparan esquemas OBS/GPTQ.

## Benchmarks y rendimiento

La model card de la cuantizacion publica metricas de fidelidad frente al modelo BF16 original (divergencia KL, menor es mejor; acuerdo top-1, mayor es mejor):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,274 | 0,000614 | 98,63 | 0,000708 | 98,69 | 0,000567 | 98,96 | 7/7 |
| Xylolabs MLX 6-bit | 3,366 | 0,002537 | 97,09 | 0,002420 | 97,57 | 0,002365 | 97,41 | 7/7 |
| Xylolabs MLX 4-bit | 2,318 | 0,061853 | 87,95 | 0,051801 | 88,94 | 0,055271 | 88,92 | 7/7 |
| Xylolabs MLX 3-bit | 2,039 | 0,115213 | 85,83 | 0,116386 | 85,57 | 0,104573 | 86,02 | 6/7 |

El modelo base, sin cuantizar, reporta los siguientes resultados frente a GPT-4.1-nano y Qwen3-30B-A3B Non-Thinking (extracto):

| Benchmark | GPT-4.1-nano-2025-04-14 | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---:|---:|---:|---:|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | 63,0 |
| LiveCodeBench v6 (25.02-25.05) | 31,5 | 29,0 | 26,4 | 35,1 |
| MultiPL-E | 76,3 | 74,6 | 66,6 | 76,8 |
| Aider-Polyglot | 9,8 | 24,4 | 13,8 | 12,9 |
| IFEval | 74,5 | 83,7 | 81,2 | 83,4 |
| Arena-Hard v2 | 15,9 | 24,8 | 9,5 | 43,4 |
| Creative Writing v3 | 72,7 | 68,1 | 53,6 | 83,5 |
| WritingBench | 66,9 | 72,2 | 68,5 | 83,4 |
| BFCL-v3 | 53,0 | 58,6 | 57,6 | (valor truncado en la model card) |

Estos resultados corresponden al modelo base en BF16; no se han publicado evaluaciones de los benchmarks anteriores ejecutadas directamente sobre la version cuantizada a 3 bits. La unica medida de degradacion disponible es la tabla de KL y acuerdo top-1 frente al BF16, que indica una caida de aproximadamente 12 a 14 puntos porcentuales en acuerdo top-1 respecto al modelo original.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 2,039 GB de pesos en 3 bits, mas overhead de KV cache y activaciones. Con contexto corto, cabe en equipos con 8 GB de memoria unificada; con contexto muy largo (cientos de miles de tokens) el KV cache crece de forma significativa y puede requerir 16 GB o mas.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3 y M4). No es compatible de forma nativa con CUDA; para GPU NVIDIA o AMD habria que usar el modelo base en otro formato (GGUF, safetensors) y recuantizarlo.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 8 GB o superior. No aplica a RTX 4090, A100 o H100 en su formato MLX actual.
- Opciones de despliegue: `mlx-lm` (libreria oficial de MLX) mediante `mlx_lm.generate` o scripts de chat; tambien puede integrarse en aplicaciones Python que usen MLX. No es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin conversion previa a otro formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependeran del chip Apple Silicon concreto, la longitud de contexto y el tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit | 4,0B | 262.144 | MLX safetensors 3-bit | Apache 2.0 | 2,039 GB, 85,6-86,0 % top-1 frente a BF16 |
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit | 4,0B | 262.144 | MLX safetensors 4-bit | Apache 2.0 | 2,318 GB, 87,9-88,9 % top-1; mejor fidelidad con +0,28 GB |
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit | 4,0B | 262.144 | MLX safetensors 8-bit | Apache 2.0 | 4,274 GB, 98,6-99,0 % top-1; practicamente sin perdida |
| Qwen/Qwen3-4B-Instruct-2507 (BF16) | 4,0B | 262.144 | Safetensors BF16 | Apache 2.0 | Modelo de referencia, sin cuantizar |

No se han proporcionado datos de modelos comparables de otros autores en la informacion disponible. La comparativa mas directa es con las otras cuantizaciones del mismo autor y con el modelo base BF16.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una perdida medible de fidelidad: el acuerdo top-1 frente al BF16 cae a 85,57-86,02 % y la divergencia KL sube a 0,104-0,116, muy por encima de la version de 4 bits (0,051-0,062). El propio autor la etiqueta como "below 4.5 bits per weight: for memory-limited use".
- El answer check de 6/7 indica que una de las siete respuestas de control falla en la version de 3 bits, frente a 7/7 en las versiones de 4, 6 y 8 bits.
- Riesgo de alucinacion: heredado del modelo base y potencialmente agravado por la cuantizacion, especialmente en tareas de conocimiento factual y matematicas.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al ser un modelo entrenado por Alibaba Qwen, cabe esperar los sesgos habituales de los corpus web multilingues.
- Limitaciones de contexto e idioma: aunque el contexto nativo es de 262.144 tokens, el KV cache a esa longitud puede exceder la memoria de equipos de gama baja. La lista concreta de idiomas soportados no esta disponible en la ficha de la cuantizacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene revisar la licencia del modelo base por si hubiera terminos adicionales.
- Caveat de produccion: el formato MLX solo es utilizable en Apple Silicon. Para desplegar en servidores con GPU NVIDIA o en la nube sera necesario usar el modelo base en otro formato o recuantizarlo.
- El modelo no dispone de modo de razonamiento explicito ni de capacidades multimodales; no debe esperarse generacion de bloques think ni procesamiento de imagenes o audio.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Cuantizacion MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit
- Cuantizacion MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit
- Cuantizacion MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit
- Repositorio de codigo de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
