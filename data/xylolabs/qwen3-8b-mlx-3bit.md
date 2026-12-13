# Xylolabs/Qwen3-8B-MLX-3bit

## Resumen

Qwen3-8B-MLX-3bit es una cuantizacion en formato MLX affine de 3 bits del modelo Qwen/Qwen3-8B, publicada por Xylolabs. El objetivo es permitir la ejecucion del modelo base en equipos Apple Silicon con memoria unificada limitada, reduciendo el peso de los pesos de 16 GB en BF16 a 4,419 GB (4,32 bits por peso) sin recurrir a una cuantizacion round-to-nearest ingenua, sino empleando una tecnica de cuantizacion post-entrenamiento basada en el algoritmo OBS (Optimal Brain Surgeon) con Hessiano completo en dos pasadas y reconstruccion por bloques.

El modelo base Qwen3-8B, desarrollado por el equipo Qwen de Alibaba, es un transformer denso de 8.190 millones de parametros (6,95 mil millones sin embeddings), 36 capas y atencion con GQA (32 cabezas de query, 8 de key/value). Soporta un contexto nativo de 32.768 tokens, ampliable a 131.072 mediante YaRN, y destaca por su capacidad de alternar entre modo thinking (razonamiento explicito) y modo no-thinking dentro del mismo modelo, ademas de un soporte declarado de mas de 100 idiomas.

Esta variante cuantizada es relevante porque demuestra que un modelo de 8B puede caber y ejecutarse en portatiles Apple Silicon con 8-16 GB de memoria unificada, a costa de una perdida de fidelidad medible (KL de 0,115 frente al BF16 en WikiText-2, con un 86,42 % de acuerdo top-1). Es una opcion practica para prototipado local y despliegue en el borde, no para produccion de alta precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA (32 Q / 8 KV) |
| Parametros totales | 8.190.735.360 (8,19B); 6,95B sin embeddings |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | MLX affine 3-bit (pesos principales), mixta 4/3-bit en atencion, 6-bit en embeddings y LM head, group size 64; BF16 en RMSNorms |
| Idiomas soportados | no disponible en la model card de la cuantizacion; el modelo base declara mas de 100 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), un unico `model.safetensors`, 4,419 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer causal denso con 36 capas, normalizacion RMSNorm, atencion con grouped-query attention (32 cabezas de query y 8 de key/value) y embeddings de tokens de gran tamano (la diferencia entre los 8,19B totales y los 6,95B no-embedding es de aproximadamente 1,24B de parametros, coherente con un vocabulario amplio). El modelo base fue entrenado en dos fases, preentrenamiento y post-entrenamiento, e incorpora en un unico conjunto de pesos la capacidad de conmutar entre modo thinking y no-thinking, lo que en la practica se controla mediante etiquetas think en el prompt de chat.

La cuantizacion de Xylolabs no modifica la arquitectura, sino los pesos. Se aplica un esquema de precision mixta: las proyecciones MLP (gate/up/down_proj) se cuantizan a 3 bits affine con group size 64; las capas de atencion y las capas tempranas y tardias sensibles se mantienen en 4/3 bits mixtos; los embeddings de tokens y el LM head se conservan a 6 bits; y las RMSNorms permanecen en BF16. El metodo de cuantizacion es Full-Hessian 2-pass OBS con reconstruccion por bloques, una variante de cuantizacion post-entrenamiento con correccion de error basada en la curvatura de la loss, que busca minimizar la divergencia respecto al modelo original en lugar de minimizar el error cuadratico de los pesos. No se documenta en la informacion disponible ningun reentrenamiento, destilacion ni ajuste fino adicional sobre la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno, con alineacion orientada a preferencias humanas (escritura creativa, role-play, seguimiento de instrucciones).
- Razonamiento explicito en modo thinking: matematicas, logica de sentido comun y generacion de codigo con cadena de razonamiento.
- Modo no-thinking para dialogo general de baja latencia, conmutables dentro del mismo modelo mediante etiquetas think.
- Tool calling / function calling en ambos modos, con integracion de herramientas externas.
- Capacidades de agente y razonamiento multi-paso, orientadas a tareas complejas con planificacion.
- Multilingue: el modelo base declara soporte de mas de 100 idiomas y dialectos, con instrucciones y traduccion multilingue.
- Generacion de codigo en multiples lenguajes de programacion.
- No dispone de vision, audio ni otras modalidades: es un modelo exclusivamente de texto.

## Casos de uso

- Prototipado local en Mac: ejecutar Qwen3-8B en un MacBook con 16 GB de memoria unificada usando `mlx-lm`, gracias a los 4,419 GB de pesos, para validar prompts y flujos de agente antes de pasar a un despliegue en servidor con el modelo completo.
- Asistente de codigo en el editor: el modelo soporta tool calling y generacion de codigo; con 3 bits la calidad baja respecto a BF16, por lo que encaja en autocompletado y explicacion de fragmentos mas que en generacion de parches criticos.
- Chatbot de atencion al cliente en el borde: conversaciones multi-turno con contexto de hasta 32.768 tokens nativos, desplegable en hardware Apple sin GPU dedicada, adecuado para demos y entornos con requisitos de privacidad donde los datos no salen del dispositivo.
- Razonamiento matematico asistido en modo thinking: resolver problemas paso a paso en local para docencia o analisis exploratorio, aceptando el coste de latencia del razonamiento explicito y la perdida de precision del 3-bit.
- Traduccion y procesamiento multilingue offline: aprovechar el soporte de mas de 100 idiomas del modelo base para pipelines de traduccion en dispositivos Apple aislados de red.
- Evaluacion comparativa de cuantizaciones: usar esta variante junto a las de 4, 6 y 8 bits del mismo autor para medir el impacto de la precision en tareas concretas antes de fijar una configuracion de produccion.
- Generacion de texto y resumenes en local para periodistas o investigadores que trabajan con documentos sensibles y no pueden enviar datos a APIs externas.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son metricas de fidelidad de la cuantizacion frente al modelo BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se presentan a continuacion:

| Cuantizacion | Tamano (GB) | KL WikiText-2 | Top-1 WikiText-2 (%) | KL held-out | Top-1 held-out (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,703 | 0,000602 | 98,82 | 0,000502 | 99,06 | 5/7 |
| Xylolabs MLX 6-bit | 6,655 | 0,002370 | 97,91 | 0,001966 | 98,27 | 6/7 |
| Xylolabs MLX 4-bit | 4,717 | 0,051408 | 89,49 | 0,041108 | 91,87 | 6/7 |
| Xylolabs MLX 3-bit | 4,419 | 0,115225 | 86,42 | 0,096281 | 87,94 | 6/7 |

La metrica "answer check" es una comprobacion cualitativa de 7 preguntas; el autor no detalla el conjunto. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 4,4 GB solo para pesos; con cache KV para contexto largo conviene reservar 6-8 GB. En un Mac con 16 GB de memoria unificada es holgado; en 8 GB es ajustado pero viable con contexto moderado.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y sus variantes Pro/Max/Ultra) mediante MLX. No es un formato pensado para GPU NVIDIA o AMD; para esas plataformas conviene usar GGUF/AWQ/GPTQ del modelo base.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada de 8 GB o superior; el formato MLX no se ejecuta en RTX 4090 ni A100 sin conversion previa.
- Opciones de despliegue: `mlx-lm` (libreria oficial del ecosistema MLX) con `mlx_lm.generate`; tambien es posible cargar los safetensors MLX desde codigo Python con la API de MLX. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion de formato.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dependen fuertemente del chip Apple (banda de memoria) y de la longitud de contexto; el modo thinking incrementa notablemente los tokens generados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-MLX-3bit | 8,19B | 32.768 (131.072 con YaRN) | MLX 3-bit mixta, 4,419 GB | Apache 2.0 | Hugging Face, ecosistema MLX |
| Xylolabs/Qwen3-8B-MLX-4bit | 8,19B | 32.768 (131.072 con YaRN) | MLX 4-bit, 4,717 GB | Apache 2.0 | Hugging Face, ecosistema MLX |
| Qwen/Qwen3-8B (BF16) | 8,19B | 32.768 (131.072 con YaRN) | BF16, ~16 GB | Apache 2.0 | Hugging Face, transformers, vLLM, llama.cpp (via GGUF) |
| Qwen3-8B en GGUF (comunidad) | 8,19B | 32.768 (131.072 con YaRN) | Q4_K_M y otras, ~5 GB | Apache 2.0 | Hugging Face, llama.cpp, Ollama |

La comparativa de rendimiento entre cuantizaciones solo puede hacerse con las metricas de fidelidad del propio autor (tabla anterior); no hay datos de benchmarks de tareas para establecer una comparacion cuantitativa con alternativas de otros formatos.

## Limitaciones y advertencias

- Perdida de fidelidad medible: KL de 0,115 y acuerdo top-1 del 86,42 % frente al BF16 en WikiText-2. Un 13,58 % de tokens distintos implica riesgo elevado de degradacion en tareas sensibles a la precision, como matematicas o generacion de codigo complejo.
- El propio autor etiqueta esta variante como "below 4.5 bits per weight: for memory-limited use", es decir, la recomienda para entornos con memoria limitada, no como sustitucion por defecto del modelo completo.
- Riesgo de alucinacion inherente al modelo base, agravado por la cuantizacion agresiva: no debe usarse como fuente de verdad sin verificacion.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; el modelo base hereda los sesgos de sus datos de entrenamiento.
- Limitaciones de idioma: la model card de la cuantizacion no lista idiomas; el rendimiento multilingue del modelo base puede degradarse de forma desigual tras la cuantizacion a 3 bits.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen3-8B y las condiciones de uso aceptable de Alibaba.
- Compatibilidad: el formato MLX solo se ejecuta en Apple Silicon; no es portable a CUDA sin conversion.
- Contexto: aunque el modelo base soporta 131.072 tokens con YaRN, no se ha validado en esta cuantizacion el comportamiento en contextos muy largos, donde la perdida de precision puede acumularse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper de referencia sobre cuantizacion (arXiv 2309.00071): https://arxiv.org/abs/2309.00071
- Paper de Qwen3 (arXiv 2505.09388): https://arxiv.org/abs/2505.09388
