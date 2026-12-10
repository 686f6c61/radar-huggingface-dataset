# Tical94/Qwen4-35B-A3B-LookAtMyQuant-14.7GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-14.7GB es una compresion post-entrenamiento del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario Tical94 (atribuida en la model card a shinmegamiboson) mediante la herramienta LookAtMyQuant, un compilador de cuantizacion que no requiere reentrenamiento ni ajuste fino. El objetivo es reducir el peso del modelo original de 69,0 GB de pesos transformer (111,0 GB contando la tabla n-gram de 160 millones de filas y el embedding de entrada) hasta 14,7 GB en memoria y 21,69 GB en disco, haciendolo viable en equipos con 16-24 GB de VRAM o Macs de 24 GB de memoria unificada.

El modelo base es un MoE de 35B parametros con 3B activos y arquitectura hibrida: 40 capas, de las cuales 30 son Gated DeltaNet y 10 son de atencion dispersa, con 256 expertos enrutados por capa. La compresion emplea una planificacion de precision mixta guiada por sensibilidad sobre trellis y Lloyd-Max, asignando tasas de bits individuales a proyecciones densas, expertos enrutados y cubos de embedding y n-gram.

La relevancia de esta ficha radica en que demuestra que una cuantizacion agresiva (de 69 GB a 14,7 GB, aproximadamente 4,7x) puede mantener una precision combinada del 88,59% en una suite de razonamiento largo de 263 items, superando al GGUF UD-Q2_K_XL de Unsloth (87,45%) con menos memoria y menos disco. La ficha describe las especificaciones, el metodo, las capacidades heredadas del modelo base y las limitaciones practicas de esta publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas (30 Gated DeltaNet + 10 de atencion dispersa), 256 expertos enrutados por capa |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta trellis y Lloyd-Max con asignacion de bits por bloque (rtr1-rtr4, lm4-lm8); pesos comprimidos a 14,7 GB en memoria |
| Idiomas soportados | en (segun la model card y los tags) |
| Licencia | no disponible |
| Formato de pesos | Formato propio del runtime LookAtMyQuant (no safetensors ni GGUF estandar) |
| Tamano en disco | 21,69 GB (incluye tablas n-gram e embedding de 7,07 GB) |
| Memoria en inferencia | 14,7 GB |
| Divergencia KL (0-16K) | 0,0495 nats por token frente al original de 16 bits |
| Libreria | trellis |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y 3B activos por token. Su arquitectura combina 30 capas Gated DeltaNet (un mecanismo de estado recurrente lineal) con 10 capas de atencion dispersa, y cada capa contiene 256 expertos enrutados. Esta mezcla busca reducir el coste computacional del contexto largo manteniendo capacidad de modelado. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la publicacion original de Qwen y no se reproducen en esta ficha.

La innovacion de esta publicacion es el metodo de compresion: LookAtMyQuant aplica un planificador de precision mixta guiado por sensibilidad que asigna tasas de bits individuales a cada bloque de pesos (proyecciones densas, expertos enrutados, embedding de entrada, cabeza de salida y la tabla n-gram de 160 millones de filas). La cuantizacion usa trellis y Lloyd-Max sobre los pesos, sin reentrenamiento. Ademas, la tabla n-gram v2 en disco (7,07 GB, contada sobre 100 millones de tokens) se usa para recuperacion factual con 0 MB de RAM adicional. El resultado es un modelo que conserva el modo de razonamiento del original (thinking con presupuesto de 14.336 tokens en la evaluacion) y que puede acelerarse con un drafter especulativo de 4 bits de 51,9 MB.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) y presupuesto de tokens de razonamiento configurable.
- Razonamiento matematico simbolico: resuelve problemas de competicion (AIME, MATH-500) y sistemas de ecuaciones lineales.
- Razonamiento cientifico de nivel graduado (GPQA Diamond).
- Auditoria y seguimiento multi-hop sobre contextos largos (8K-32K tokens en la evaluacion).
- Recuperacion factual asistida por tabla n-gram en disco, con dos presupuestos (v2) para PopQA y SimpleQA.
- Decodificacion especulativa sin perdida mediante un drafter de 4 bits de 51,9 MB (1,87 tokens por paso de verificacion).
- Ejecucion en Apple Silicon (MLX/Metal) y NVIDIA CUDA con el mismo runtime.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun la model card.

## Casos de uso

- Razonamiento matematico en produccion: el modelo resuelve problemas de competicion y calculo simbolico con un 80% en AIME 2024+2025 y un 98,51% en MATH-500 nivel 5, por lo que es adecuado para tutoria automatica o verificacion de soluciones paso a paso.
- Asistencia cientifica y tecnica: con un 75% en GPQA Diamond, puede emplearse como primer filtro en preguntas de fisica, quimica y biologia de nivel avanzado, derivando a un modelo mayor cuando la confianza sea baja.
- Auditoria de documentos largos: las capas Gated DeltaNet y la ventana de 8K-32K permiten seguir cadenas de referencias y contradicciones en informes extensos (98,61% en la prueba multi-hop de 72 items).
- Despliegue en portatiles de 24 GB: al ocupar 14,7 GB en memoria, cabe en Macs con memoria unificada de 24 GB y en GPUs NVIDIA de 16-24 GB, lo que habilita asistentes locales de razonamiento sin conexion.
- Recuperacion factual en dominios con entidades raras: la tabla n-gram v2 en disco mejora PopQA de entidades raras hasta el 26,7%, util para sistemas de preguntas y respuestas sobre bases de conocimiento especializadas.
- Servicio de inferencia de baja latencia con drafter: en Apple M5 Max, el drafter eleva la decodificacion de 64,7 a 78,4 tokens/s con salida greedy identica, adecuado para chat interactivo local.
- Prototipado de agentes con razonamiento largo: el presupuesto de 14.336 tokens de pensamiento permite cadenas de planificacion extensas antes de emitir una respuesta, util en pipelines de analisis que requieren trazabilidad del razonamiento.

## Benchmarks y rendimiento

Evaluacion sobre la suite de razonamiento largo sin recortes de 263 items (reasoning_effort high, presupuesto de pensamiento de 14.336 tokens, mismos prompt token IDs y correccion simbolica en todos los modelos):

| Benchmark | Esta build (14,7 GB) | Unsloth UD-Q2_K_XL (16,16 GB) | Original 16 bits (69,0 GB) |
|---|---:|---:|---:|
| AIME 2024 + 2025 (60 problemas, % acierto) | 80,00% | 78,33% | 78,33% |
| MATH-500 nivel 5 (67 problemas, % acierto) | 98,51% | 100,00% | 97,01% |
| GPQA Diamond (64 problemas, % acierto) | 75,00% | 70,31% | 71,88% |
| Auditoria multi-hop 8K-32K (72 items, % acierto) | 98,61% | 98,61% | 98,61% |
| Puntuacion combinada 263 items | 88,59% | 87,45% | 87,07% |

Velocidad de decodificacion en un solo flujo (bs=1, suma de kernels medidos por capa, no throughput de servidor):

| Hardware | Decodificacion simple (tokens/s) | Con drafter de 4 bits (tokens/s) |
|---|---:|---:|
| NVIDIA H100 80 GB (CUDA) | 162,7 | 145,1 |
| Apple M5 Max (Metal/MLX) | 64,7 | 78,4 |

Otros datos de la model card: recuperacion factual en 300 items reservados de PopQA + SimpleQA del 29,0% (PopQA de entidades raras 26,7%, frente a 29,7% y 26,7% del BF16 de 16 bits), y divergencia KL de 0,0495 nats/token frente al original en trazas de 0-16K tokens.

## Requisitos de hardware

- VRAM/RAM estimada: 14,7 GB en memoria para inferencia; 21,69 GB en disco (incluye tablas n-gram e embedding de 7,07 GB).
- GPUs recomendadas: NVIDIA H100 80 GB medida a 162,7 tokens/s; el rango objetivo declarado es de 16-24 GB de VRAM en NVIDIA (por ejemplo, RTX 4090 de 24 GB o A5000 de 24 GB).
- Apple Silicon: Macs con 24 GB de memoria unificada; medido en M5 Max a 64,7 tokens/s (78,4 con drafter).
- Cabe en GPU de consumo: si, en tarjetas de 16-24 GB, siempre que se use el runtime LookAtMyQuant.
- Opciones de despliegue: runtime LookAtMyQuant (MLX para Apple Silicon y CUDA para NVIDIA), con API de linea de comandos `lamq generate` y API de Python (`runtime_mlx.Runtime` y `runtime_cuda`). No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es propio.
- Latencia y throughput: 162,7 tokens/s en H100 y 64,7 tokens/s en M5 Max en decodificacion simple; el drafter acelera Apple Silicon 1,21x pero reduce el rendimiento en H100 a 145,1 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Memoria | Disco | Puntuacion 263 items | Divergencia KL | Licencia |
|---|---|---:|---:|---:|---:|---|
| Esta build (14,7 GB) | 35B MoE / 3B activos | 14,7 GB | 21,69 GB | 88,59% | 0,0495 | no disponible |
| LookAtMyQuant 19,1 GB | 35B MoE / 3B activos | 19,1 GB | 26,13 GB | 90,11% | 0,0206 | no disponible |
| LookAtMyQuant 11,4 GB | 35B MoE / 3B activos | 11,4 GB | 18,45 GB | 85,17% | 0,0922 | no disponible |
| Unsloth UD-Q2_K_XL (GGUF) | 35B MoE / 3B activos | 16,16 GB | 27,67 GB | 87,45% | no disponible | no disponible |
| Original 16 bits | 35B MoE / 3B activos | 69,0 GB | no disponible | 87,07% | 0 (referencia) | no disponible |

La build de 14,7 GB ocupa un punto intermedio entre la de 19,1 GB (mas precisa, 90,11%) y la de 11,4 GB (mas ligera, 85,17%), y supera en precision al GGUF de Unsloth con 1,46 GB menos de memoria y 5,98 GB menos de disco. La comparativa con modelos de otros fabricantes del mismo tamano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar la licencia del modelo base Qwen4-35B-A3B antes de desplegarlo en produccion.
- Solo ingles: la model card declara unicamente el idioma en; el rendimiento en castellano no esta evaluado.
- Dependencia de un runtime propio: los pesos no estan en safetensors ni GGUF, por lo que no funcionan con vLLM, llama.cpp, Ollama ni TGI; es necesario instalar LookAtMyQuant desde GitHub.
- Perdida de precision medible: divergencia KL de 0,0495 nats/token frente al original y ligeras caidas en MATH-500 nivel 5 (98,51% frente a 97,01% del original, aunque por debajo del 100% de Unsloth) y en PopQA de entidades raras (26,7% frente a 29,7% del BF16).
- Riesgo de alucinacion: la recuperacion factual en PopQA + SimpleQA es del 29,0%, por lo que no es fiable como fuente de datos sin verificacion externa.
- Longitud de contexto: no disponible en la informacion proporcionada; los benchmarks cubren hasta 32K tokens, pero no se confirma el maximo soportado.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-09; no hay garantia de mantenimiento ni de soporte de la comunidad.
- El drafter especulativo acelera Apple Silicon pero ralentiza H100 (145,1 frente a 162,7 tokens/s); conviene medir antes de activarlo en servidores.
- La model card atribuye la publicacion a shinmegamiboson mientras que el repositorio aparece bajo Tical94; conviene verificar la procedencia antes de usar los pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tical94/Qwen4-35B-A3B-LookAtMyQuant-14.7GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- Build de 19,1 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-19.1GB
- Build de 11,4 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.4GB
- Build dividida de 5,3-13,5 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB
- Build movil dividida de 3,5-10,6 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB
- Drafter especulativo de 4 bits: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
