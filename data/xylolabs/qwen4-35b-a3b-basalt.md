# Xylolabs/Qwen4-35B-A3B-Basalt

## Resumen

Qwen4-35B-A3B-Basalt es un empaquetado cuantizado en un unico fichero (formato Basalt v8) del modelo Qwen/Qwen4-35B-A3B, publicado por Xylolabs. El modelo base es un transformer hibrido de atencion lineal y atencion dispersa con arquitectura MoE (35B parametros totales, A3B indica aproximadamente 3B activos por token), disenado por Qwen para inferencia eficiente y escenarios agenticos de largo horizonte. Basalt agrupa en un solo paquete las proyecciones densas en INT8, las hyper-connections en FP8, la tabla de n-gram por embeddings en `IQ4_NL`, el codificador de vision, el modulo de prediccion multi-token (MTP) y el drafter DFlash 2 de RadixArk.

El objetivo del empaquetado es ofrecer una distribucion lista para servir en GPU NVIDIA Blackwell (`sm_120`/`sm_121`, como GB10 de DGX Spark) mediante el motor `basalt`, con soporte de decodificacion especulativa y cuantizacion KV en NVFP4. Es relevante ahora porque el modelo base declara una ventana de contexto nativa de 1.000.000 de tokens y un diseno de cache reducido que facilita despliegues locales de modelos MoE grandes en hardware de consumo o estaciones compactas.

El repositorio ocupa 120,4 GB e incluye variantes apiladas de distintos anchos de bit (NVFP4, STQ de 4, 3 y 2,25 bpw), con metricas de divergencia KL frente a BF16 exac

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida de atencion lineal y atencion dispersa, MoE con n-gram embeddings; multimodal imagen-texto a texto |
| Parametros totales | 35B (derivados de la nomenclatura del modelo base) |
| Parametros activos | Aproximadamente 3B (sufijo A3B de la nomenclatura) |
| Longitud de contexto | 1.000.000 de tokens nativos segun la model card del modelo base |
| Tipos de cuantizacion | NVFP4; STQ a 4, 3 y 2,25 bpw; INT8 en proyecciones densas; FP8 en hyper-connections; tabla n-gram en IQ4_NL; KV cache NVFP4 (opcion `--kv nvfp4`) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0, con atribucion en NOTICE; coincide con la del modelo base |
| Formato de pesos | Packs `.basalt` v8 de un solo fichero; existen tambien GGUF, GSQ-RCO, NVFP4, MLX-4bit, Sushi-STQ y Strata |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea la arquitectura Qwen4, que combina mecanismos de atencion lineal y atencion dispersa para reducir el coste computacional y el tamano de cache en secuencias largas, lo que permite la ventana nativa de 1.000.000 de tokens. Ademas incorpora n-gram embeddings para mejorar la calidad sin aumentar el calculo ni la memoria de acelerador. Como modelo MoE, activa una fraccion pequena de sus 35B parametros por token (del orden de 3B), lo que explica su foco en eficiencia de inferencia. La pipeline declarada es `image-text-to-text`, por lo que incluye codificador de vision.

Sobre el entrenamiento del modelo base no se detallan en la informacion proporcionada el numero de tokens, la composicion del dataset ni el uso concreto de RLHF o DPO. Si se indica que Qwen4-Max fue dentro de la misma serie y que el modulo MTP se actualizo el 2026/12/07 para mejorar la velocidad de generacion sin cambiar los pesos principales. El empaquetado Basalt anade componentes de inferencia: decodificador especulativo MTP, drafter DFlash 2 de RadixArk, tabla n-gram cuantizada y cache KV en NVFP4. Las metricas de precision se evaluan como divergencia KL de los expertos enrutados frente a log-probabilidades exactas BF16 en WikiText-2, chat y texto reservado.

## Capacidades

- Generacion de texto multimodal: entrada de imagen y texto a texto, gracias al codificador de vision incluido en el paquete.
- Razonamiento y contexto largo: ventana nativa de hasta 1.000.000 de tokens con cache reducida por la atencion lineal/dispersa.
- Capacidades agenticas de largo horizonte, segun el enfoque de la serie Qwen4 para flujos de trabajo de conocimiento.
- Decodificacion especulativa integrada mediante MTP y el drafter DFlash 2, que eleva el throughput frente a la generacion simple.
- Ejecucion optimizada en GPU Blackwell con proyecciones densas INT8 y hyper-connections FP8.
- Soporte oficial de despliegue en Hugging Face Transformers, vLLM, SGLang y TokenSpeed para el modelo base; el formato Basalt se sirve con el motor `basalt`.
- No se confirma en la informacion disponible el soporte de tool calling, multi-step reasoning explicito ni capacidades de audio.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar contratos, informes o expedientes de cientos de miles de tokens junto con capturas y diagramas, aprovechando la ventana de 1.000.000 de tokens y el codificador de vision.
- Asistentes agenticos sobre repositorios grandes: al mantener contexto largo y activar pocos parametros por token, permite iterar sobre codebases completos en estaciones locales con GPU Blackwell.
- Servicio de inferencia en DGX Spark o equipos GB10: los paquetes NVFP4 y STQ de 2,25 a 4 bpw caben en memoria reducida; la model card reporta 64,1-66,1 tok/s en generacion simple y 104,9-112,1 tok/s con DFlash 2.
- Procesamiento por lotes de texto con requisitos de memoria ajustados: las variantes STQ de 2,25 bpw (25,35 GB) y 3 bpw (28,37 GB) permiten desplegar el modelo en GPUs con 24-32 GB de VRAM, aceptando mayor divergencia KL.
- Chat multimodal en produccion: la pipeline image-text-to-text sirve para atencion al cliente con imagenes adjuntas, clasificacion visual acompanada de explicacion textual o extraccion de datos de capturas.
- Evaluacion y comparacion de cuantizaciones: las metricas KL publicadas por fichero (Wiki, chat y texto reservado) sirven para elegir el equilibrio entre tamano y fidelidad en un pipeline de despliegue propio.
- Integracion en pipelines con decodificacion especulativa: el drafter DFlash 2 y MTP incluidos permiten acelerar la generacion en tareas interactivas sin cambiar el modelo principal.

## Benchmarks y rendimiento

La model card publica metricas de divergencia KL de los expertos enrutados frente a BF16 exacto, no benchmarks academicos como MMLU o HumanEval.

| Fichero | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Respuestas |
|---|---:|---:|---:|---:|---:|---:|
| `Qwen4-35B-A3B-NVFP4.basalt` | 34,25 GB | 0,065372 | 0,027413 | 0,074712 | 0,055832 | 7/7 |
| `Qwen4-35B-A3B-STQ-4bpw.basalt` | 32,40 GB | 0,053673 | 0,025427 | 0,053775 | 0,044292 | 7/7 |
| `Qwen4-35B-A3B-STQ-3bpw.basalt` | 28,37 GB | 0,089854 | 0,042563 | 0,083656 | 0,072025 | 7/7 |
| `Qwen4-35B-A3B-STQ-2.25bpw.basalt` | 25,35 GB | 0,161252 | 0,084552 | 0,146374 | 0,130726 | 7/7 |

Nota de la model card: los expertos enrutados por debajo de 4,5 bits por peso estan pensados para entornos con memoria limitada. En DGX Spark (GB10, `sm_121`), `basalt serve` supero 7/7 comprobaciones greedy en NVFP4, STQ-3bpw y STQ-2.25bpw, con 64,1-66,1 tok/s en generacion simple y 104,9-112,1 tok/s con DFlash 2. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA Blackwell con arquitectura `sm_120`/`sm_121`; la model card menciona DGX Spark (GB10, `sm_121`) como plataforma probada.
- VRAM aproximada segun fichero: 25,35 GB (STQ-2.25bpw), 28,37 GB (STQ-3bpw), 32,40 GB (STQ-4bpw) y 34,25 GB (NVFP4), sin contar overhead de runtime y cache KV.
- En GPU de consumo: las variantes de 2,25 y 3 bpw pueden entrar en tarjetas de 32 GB; en 24 GB el margen es insuficiente para los tamanos de fichero publicados.
- Opciones de despliegue: `basalt serve` con `--kv nvfp4`, `--ple-io direct` o `ram`, y `--vision dynamic`; el modelo base soporta Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Throughput reportado en GB10: 64,1-66,1 tok/s sin especulacion y 104,9-112,1 tok/s con DFlash 2. No se proporciona latencia por token.
- Alternativas en el mismo repositorio de autor para otros formatos: GGUF, GSQ-RCO, NVFP4, MLX-4bit, Sushi-STQ y Strata.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Basalt | 35B totales / ~3B activos | 1.000.000 tokens (modelo base) | KL medio de 0,044 a 0,131 segun fichero; 64-112 tok/s en GB10 | Apache 2.0 | Hugging Face, motor `basalt`, solo Blackwell |
| Qwen/Qwen4-35B-A3B (base) | 35B / ~3B activos | 1.000.000 tokens | No disponible | Apache 2.0 | Transformers, vLLM, SGLang, TokenSpeed |
| Qwen4-35B-A3B-NVFP4 (Xylolabs) | 35B / ~3B activos | 1.000.000 tokens | Mismo fichero NVFP4, KL medio 0,055832 | Apache 2.0 | Formato NVFP4, orientado a Blackwell |
| Qwen4-35B-A3B-GGUF (Xylolabs) | 35B / ~3B activos | 1.000.000 tokens | No disponible | Apache 2.0 | Formato GGUF, portable a CPUs y GPUs variadas |
| Qwen4-Max | Ultra-esparso (flagship) | No disponible | No disponible | No disponible | API y blog de Qwen |

## Limitaciones y advertencias

- Solo funciona en GPU NVIDIA Blackwell (`sm_120`/`sm_121`); no es ejecutable en generaciones anteriores con este formato de paquete.
- Los ficheros STQ por debajo de 4,5 bits por peso degradan la fidelidad: el KL medio sube de 0,044 (4 bpw) a 0,131 (2,25 bpw), un aumento de casi el triple.
- El propio autor advierte de que las variantes de baja precision estan pensadas para entornos con memoria limitada, no como sustitucion general del modelo BF16.
- El repositorio ocupa 120,4 GB, lo que exige espacio de almacenamiento considerable aunque el despliegue estribe en un solo fichero.
- Riesgo de alucinacion: el modelo no implementa mecanismos de grounding verificables; en tareas de contexto muy largo conviene validar respuestas.
- La model card no documenta sesgos conocidos, idiomas soportados ni evaluaciones de seguridad; no hay datos sobre rendimiento fuera del ingles o multilingue.
- Existe un aviso en la propia model card de que el contenido citado se usa como referencia y no como instrucciones; conviene revisar la ficha del modelo base para detalles de entrenamiento.
- Para uso comercial: la licencia es Apache 2.0 con atribucion obligatoria en NOTICE; comprobar tambien la licencia y condiciones del modelo base Qwen4-35B-A3B.
- Los datos de benchmark publicados son metricas KL frente a BF16, no resultados en MMLU, HumanEval o GSM8K, por lo que no permiten comparar directamente con otros modelos.
- El reparto de bit por peso es bajo en los expertos enrutados y puede afectar a tareas sensibles de precision como matematicas o agente con herramientas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia basalt: https://github.com/jesdga95/basalt
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GGUF
- Variante GSQ-RCO: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-NVFP4
- Variante MLX-4bit: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-4bit
- Variante Sushi-STQ: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Variante Strata: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Strata
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud (modelo `qwen4-35b-a3b`): https://www.qwencloud.com/models/qwen4-35b-a3b
- Documentacion de precision y hashes SHA-256 en el repositorio (BENCHMARKS.md y accuracy-by-size.csv): https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Basalt/blob/main/BENCHMARKS.md
