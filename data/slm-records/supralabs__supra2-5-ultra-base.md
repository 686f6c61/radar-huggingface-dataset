# SLM-Records/SupraLabs__Supra2.5-Ultra-Base

## Resumen

Supra2.5 Ultra Base es un modelo de lenguaje de tipo decoder causal, de arquitectura transformer y 148,9 millones de parámetros, desarrollado desde cero por SupraLabs. Emplea los bloques de un decodificador compatible con Qwen3 (`Qwen3ForCausalLM`) pero con dimensiones propias y un tokenizador BPE a nivel de byte de 32.000 tokens, de modo que el export se carga con Transformers estándar sin código remoto personalizado.

El modelo se entrenó con un presupuesto de 150.000 millones de tokens sobre una mezcla de texto web en inglés (Ultra-FineWeb y DCLM `dclm_100bt`), contenido educativo sintético (Cosmopedia V2), código (UltraData-Code L2) y matemáticas (UltraData-Math L1), con precisión BF16 y el checkpoint publicado en el paso 273.085. Su contexto es de 2.048 tokens.

Es relevante para quienes trabajan en el segmento de modelos pequeños de menos de 150 millones de parámetros: compite directamente con SmolLM2-135M, SmolLM-135M, MobileLLM-R1-140M y GPT-2, y se distribuye con licencia Apache 2.0 y pesos en safetensors, lo que facilita el ajuste fino y el despliegue en hardware muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal, bloques estilo Qwen3 (`Qwen3ForCausalLM`), 16 capas, anchura oculta 768, FFN 2.688, SwiGLU |
| Parametros totales | 148.864.256 (148,9 M, contando embeddings atados una sola vez) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en FP32; el autor recomienda BF16 en CUDA) |
| Idiomas soportados | Ingles principalmente; el entrenamiento incluye lenguajes de programacion (Python, JavaScript, Java, C++, C#, Go, PHP, Rust, Ruby, Shell, R) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (export FP32; tamanio del repo 0,6 GB) |

Detalle adicional de arquitectura: 12 cabezas de consulta y 4 cabezas de clave/valor con atención de consulta agrupada (GQA), dimension de cabeza 64, codificacion posicional RoPE con theta = 100.000, RMSNorm con epsilon 1e-6 y normalizacion QK por cabeza, embeddings de entrada y salida atados.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 16 capas con anchura oculta de 768 y anchura de feed-forward de 2.688 con activacion SwiGLU. Usa atención de consulta agrupada (12 cabezas Q y 4 cabezas KV, dimension de cabeza 64), RoPE con theta = 100.000, RMSNorm con epsilon 1e-6 y normalizacion QK por cabeza. Los embeddings de entrada y salida estan atados y el vocabulario es de 32.000 tokens mediante un tokenizador BPE a nivel de byte congelado y propio. Pese a reutilizar los componentes de bloque de Qwen3, el modelo se entrenó desde cero, no inicializado desde pesos de Qwen, y se carga mediante Transformers sin `trust_remote_code`.

El presupuesto completo del entrenamiento fue de 150.000 millones de tokens, con esta mezcla: 45 % Ultra-FineWeb en ingles (67,5 B), 25 % DCLM `dclm_100bt` (37,5 B), 10 % Cosmopedia V2 de `smollm-corpus` (15 B), 15 % UltraData-Code L2 (22,5 B) y 5 % UltraData-Math L1 (7,5 B). El optimizador combina Muon2 para las matrices de pesos (learning rate pico 0,02, betas 0,95/0,95, 3 iteraciones Newton-Schulz) con AdamW para embeddings y normalizaciones (learning rate pico 6e-4, minimo 6e-5, betas 0,9/0,95). El planificador es un warm-up de 1.000 millones de tokens seguido de decaimiento coseno, con batch global de 256 secuencias de 2.048 tokens (524.288 tokens por paso), weight decay 0,1 y clipping de gradiente de 1,0. Se emplearon `torch.compile`, RMSNorm nativo y atención cuDNN. El autor no documenta fases de RLHF, DPO o ajuste por instrucciones: es un modelo base.

## Capacidades

- Generacion de texto en ingles por continuacion de prompt (modelo base, sin ajuste conversacional verificado).
- Capacidades de razonamiento y conocimiento general medidas parcialmente en ARC-Easy, ARC-Challenge, PIQA y HellaSwag.
- Aritmetica basica y problemas matematicos de complejidad reducida (evaluado con ArithMark-3).
- Generacion de codigo en lenguajes como Python, JavaScript, Java, C++, C#, Go, PHP, Rust, Ruby, Shell y R, dado que el 15 % del corpus de entrenamiento es codigo.
- Capacidad multilingue limitada: el autor declara el ingles como idioma principal.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, decodificacion especulativa, vision ni audio.
- No se documenta modo de razonamiento ni etiquetas think.
- Carga directa con la API estandar de Transformers (`AutoModelForCausalLM`, `AutoTokenizer`), validada con Transformers 5.20.2 y compatible con text-generation-inference y endpoints compatibles segun las etiquetas del Hub.

## Casos de uso

- Completado de texto y autocompletado en editores: el modelo puede usarse como base para continuacion de prompt en herramientas de escritura o editores de codigo, aprovechando su presupuesto de entrenamiento en codigo y su baja huella de memoria (0,6 GB en FP32, aproximadamente 0,3 GB en BF16).
- Clasificacion y puntuacion de textos mediante perplejidad: al ser un modelo base con licencia Apache 2.0, sirve para calcular probabilidades de secuencia en tareas de filtrado, deduplicacion o evaluacion de calidad de datos dentro de pipelines de curación de datasets.
- Base para ajuste fino (SFT/LoRA) en dominios concretos: con 148,9 M de parámetros cabe en una sola GPU consumer, por lo que es viable especializarlo en tareas como resumen, extraccion de entidades o generacion de respuestas cortas con presupuestos de entrenamiento reducidos.
- Generacion de fragmentos de codigo en autocompletado asistido: el modelo puede completar lineas o funciones cortas en entornos donde no se puede ejecutar un modelo de mayor tamaño, por ejemplo extensiones de IDE o entornos de desarrollo integrados ligeros.
- Educacion y ejercicios aritmeticos elementales: el entrenamiento incluye 7,5 B tokens de matematicas y contenido educativo sintetico, por lo que puede emplearse en generacion de problemas sencillos o explicaciones breves tras un ajuste por instrucciones.
- Prototipado e investigacion de tecnicas de entrenamiento: la model card documenta configuracion completa (Muon2 + AdamW, schedule, batch) y pesos en FP32 exactos, lo que lo hace util como punto de partida reproducible para experimentos de scaling o de tokenizadores alternativos.
- Evaluacion comparativa de modelos pequenos: sus resultados publicados en ARC, PIQA, HellaSwag y ArithMark-3 permiten usarlo como referencia de partida en estudios sobre modelos de 100-170 M de parámetros.
- Inferencia en dispositivos con recursos limitados: al ser denso y pequeno, puede desplegarse en CPU o en GPU integradas para generacion de texto de baja latencia en aplicaciones offline.

## Benchmarks y rendimiento

Puntuacion agregada publicada: **Full INT 25,799087 (25,80) en el paso 273.085**. Los benchmarks comparativos recogidos en la model card son los siguientes:

| Modelo | Parametros | ARC-Easy | ARC-Challenge | PIQA | HellaSwag | ArithMark-3 | INT |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-X3-150M | 149,0 M | 59,64 % | 31,31 % | 71,33 % | 46,16 % | 50,90 % | 33,05 |
| SmolLM2-135M | 135,0 M | 58,63 % | 29,69 % | 68,44 % | 43,22 % | 39,20 % | 27,13 |
| Supra2.5 Ultra (Base) | 148,9 M | 53,70 % | 27,22 % | 69,10 % | 41,96 % | 39,70 % | 25,80 |
| SmolLM-135M | 135,0 M | 56,31 % | 29,01 % | 68,28 % | 42,70 % | 36,80 % | 25,74 |
| MobileLLM-R1-140M-base | 140,0 M | 49,92 % | 24,74 % | 63,22 % | 33,84 % | 65,70 % | 24,64 |
| GPT-X2-125M | 125,0 M | 51,47 % | 27,82 % | 67,30 % | 40,41 % | 37,20 % | 23,36 |
| Supra2-100M-Base | 100,7 M | 47,81 % | 24,83 % | 65,40 % | 35,98 % | 36,90 % | 19,41 |
| OPT-125M | 125,0 M | 40,28 % | 22,70 % | 62,24 % | 31,31 % | 35,20 % | 13,80 |
| GPT-2 | 124,0 M | 39,35 % | 22,35 % | 62,08 % | 31,26 % | 35,70 % | 13,58 |
| Pythia-160M | 162,3 M | 39,65 % | 23,63 % | 61,97 % | 30,27 % | 35,10 % | 13,31 |

La metrica INT no se describe en la informacion disponible, por lo que no se puede detallar su formula. No hay resultados publicados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,6 GB con los pesos en FP32 tal como se publican; aproximadamente 0,3 GB en BF16 o FP16; alrededor de 0,15-0,2 GB con cuantizaciones de 8 bits o 4 bits (estimacion a partir del numero de parametros, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con soporte BF16, desde modelos de gama baja y GPU integradas modernas hasta RTX 3060, RTX 4090, A100 o H100. El modelo es demasiado pequeno para aprovechar accelerators de gran formato, pero funciona en ellos sin problema.
- Cabe en GPU consumer con amplio margen: es viable en GPUs de 4 GB o menos e incluso en CPU; el ejemplo oficial usa BF16 si CUDA lo soporta y FP32 en caso contrario.
- Opciones de despliegue: Transformers (validado con la version 5.20.2), text-generation-inference y endpoints compatibles segun las etiquetas del Hub. Para llama.cpp, Ollama, vLLM o TGI no hay conversion o soporte confirmados en la informacion disponible, aunque la arquitectura Qwen3 subyacente facilitaria dichas conversiones.
- Latencia y throughput: no disponibles. No se han publicado mediciones de tokens por segundo ni de latencia en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | INT / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supra2.5 Ultra Base | 148,9 M | 2.048 | INT 25,80 | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| SmolLM2-135M | 135,0 M | No disponible en esta ficha | INT 27,13 | No disponible en la informacion proporcionada | Hugging Face, ampliamente utilizado |
| SmolLM-135M | 135,0 M | No disponible en esta ficha | INT 25,74 | No disponible en la informacion proporcionada | Hugging Face |
| MobileLLM-R1-140M-base | 140,0 M | No disponible en esta ficha | INT 24,64 (ArithMark-3 65,70 %) | No disponible en la informacion proporcionada | Hugging Face (Meta) |
| GPT-2 | 124,0 M | 1.024 | INT 13,58 | No disponible en la informacion proporcionada | Hugging Face |

Frente a SmolLM2-135M, Supra2.5 Ultra queda por debajo en todos los benchmarks individuales salvo PIQA (69,10 % frente a 68,44 %), pero por encima de SmolLM-135M en INT (25,80 frente a 25,74). Frente a MobileLLM-R1-140M-base, gana en ARC y HellaSwag pero pierde de forma notable en ArithMark-3 (39,70 % frente a 65,70 %), lo que indica menor rendimiento aritmetico relativo. Su ventaja mas clara es la licencia Apache 2.0 explicita.

## Limitaciones y advertencias

- Es un modelo base: no ha recibido ajuste por instrucciones ni alineacion (no se documenta RLHF ni DPO), por lo que no sigue instrucciones de forma fiable y puede producir continuaciones incoherentes o repetitivas.
- Riesgo de alucinacion alto en tareas de conocimiento factual, dado su tamano (148,9 M) y el predominio de texto web en el corpus.
- Contexto muy corto (2.048 tokens): inadecuado para conversaciones largas, documentos extensos o tareas que requieran memoria de trabajo amplia.
- Idioma: el autor declara unicamente ingles como idioma principal; el rendimiento en castellano u otros idiomas no esta evaluado y previsiblemente sera pobre.
- Sesgos: no se documentan analisis de sesgo ni de toxicidad. Al entrenarse sobre datos web (Ultra-FineWeb, DCLM) es esperable la presencia de sesgos y contenido problematico heredados del corpus.
- La licencia del modelo es Apache 2.0, pero las licencias de los datasets de entrenamiento (Ultra-FineWeb, DCLM, smollm-corpus, UltraData-Code, UltraData-Math) son independientes y deben revisarse antes de un uso comercial.
- El modelo tiene un numero muy bajo de descargas y likes en el Hub, y el repositorio se actualizo pocos segundos despues de su creacion; no hay evidencia de validacion independiente por terceros.
- La metrica "INT" y la composicion exacta de ArithMark-3 no estan documentadas en la informacion disponible, lo que complica interpretar los resultados comparativos.
- No se documentan planes de cuantizacion oficiales ni versiones GGUF, de modo que el despliegue en llama.cpp u Ollama requeriria conversion propia y validacion.
- En produccion conviene tratar cualquier salida como borrador y acompanarla de filtros o de un modelo mayor en cascada.

## Enlaces

- Hugging Face (ID de referencia): https://huggingface.co/SLM-Records/SupraLabs__Supra2.5-Ultra-Base
- Repositorio del modelo en SupraLabs: https://huggingface.co/SupraLabs/Supra2.5-Ultra-Base
- SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- SmolLM-135M: https://huggingface.co/HuggingFaceTB/SmolLM-135M
- MobileLLM-R1-140M-base: https://huggingface.co/facebook/MobileLLM-R1-140M-base
- GPT-X3-150M: https://huggingface.co/AxiomicLabs/GPT-X3-150M
- GPT-X2-125M: https://huggingface.co/AxiomicLabs/GPT-X2-125M
- Supra2-100M-Base: https://huggingface.co/SupraLabs/Supra2-100M-Base
- OPT-125M: https://huggingface.co/facebook/opt-125m
- GPT-2: https://huggingface.co/openai-community/gpt2
- Pythia-160M: https://huggingface.co/EleutherAI/pythia-160m
- Datasets citados: openbmb/Ultra-FineWeb, HuggingFaceFW/dclm_100bt, HuggingFaceTB/smollm-corpus, openbmb/UltraData-Code, openbmb/UltraData-Math (todos en Hugging Face)
- No se han encontrado articulos, papers, blogs ni demos adicionales en la informacion proporcionada.
