# spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-4.35bpw

## Resumen

Muse-Glimmer-1.5-30B-EXL3-KFC-4.35bpw es una cuantizacion de alta fidelidad del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario spiritbuun bajo el formato EXL3-KFC (*Kronecker-Fisher Calibrated EXL3*). El modelo combina una asignacion mixta de bits por tensor (K ∈ {4, 5, 6}, con bitrates enteros puros y multiplicador `mul1`), calibracion KL con Block-LDLQ de dos lados basada en Kronecker-Fisher, calibracion de RMSNorm y `svh`, y un `lm_head` calibrado de 6 bits. El resultado es un checkpoint de 4,35 bits por peso (bpw) que ocupa 17,43 GB en disco y 16,23 GiB de VRAM para el nucleo del modelo de texto, disenado para caber en una GPU de 24 GB con margen para cache KV de contexto largo.

El modelo base tiene 30.000 millones de parametros nominales y una arquitectura de decoder de 52 capas (39 de atencion de ventana deslizante y 13 de atencion global), con `embed_tokens` en BF16 (2,50 GiB) y `lm_head` calibrado a 6 bits (0,94 GiB). Ademas, el repo incluye una torre de vision embebida en EXL3 de 6,0 bpw (`model-vision-exl3.safetensors`, 1,35 GiB), lo que permite soporte multimodal directamente sin ficheros `mmproj` externos.

Su relevancia radica en que el autor lo situa en la frontera de Pareto entre 34 modelos cuantizados de 11 familias: reduce el KLD mediano un 20-45% frente a cuantizaciones EXL3/EXL3-SC del mismo tamano y un 2,2-2,6x frente a FITQ y REXL3, superando cuantizaciones GGUF que requieren 1,3-3,4 GiB mas de VRAM. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (52 capas: 39 de atencion de ventana deslizante + 13 de atencion global); todavia en el modelo base, cuantizado a EXL3 |
| Parametros totales | 30B nominales (modelo base; recuento de parametros sin verificar en el repo segun la nota del autor) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M de contexto con TurboQuant KV en buun-llama-cpp; evaluacion de contexto largo post-2048 (`sealed_long_8k`, 86.002 tokens) |
| Tipos de cuantizacion | EXL3 mixed-K con bitrates enteros K ∈ {4,0, 5,0, 6,0} (204 tensores x 4,0; 105 x 5,0; 107 x 6,0), `mul1`; media efectiva 4,35 bpw; `lm_head` calibrado a K=6; `embed_tokens` en BF16; torre de vision EXL3 uniforme a 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3 / exllamav3); tambien compatible con GGUF de drafter DFlash-2 para decodificacion especulativa |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento (PTQ) del modelo meta-models/Muse-Glimmer-1.5-30B. La arquitectura base es un decoder transformer de 52 capas con atencion hibrida: 39 capas de atencion de ventana deslizante y 13 capas de atencion global. Sobre esa base, EXL3-KFC aplica una metodologia de cuantizacion que combina Block-LDLQ con estructura Kronecker-Fisher de dos lados, asignacion fraccionaria mixta de bits por tensor guiada por KLD directo (con K enteros puros 4, 5 y 6 y multiplicador `mul1`), calibracion KL de RMSNorm y `svh` con plegado sin sobrecarga de bytes, y un `lm_head` de 6 bits calibrado (`hK6`).

No hay informacion disponible sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste instruccional. Tampoco se detallan innovaciones de inferencia propias del modelo base aparte de las mencionadas en el repo: compatibilidad con decodificacion especulativa mediante el drafter DFlash-2, soporte de cache KV TurboQuant en buun-llama-cpp y la torre de vision EXL3 embebida. Los tensores son 100% EXL3 estandar y funcionan nativamente en ExLlamaV3, buun-llama-cpp, llamAmpere y REXL3.

## Capacidades

- Generacion de texto conversacional y en modo pipeline `text-generation`.
- Razonamiento y conversaciones multi-turno con contexto largo (hasta 1M con TurboQuant KV en buun-llama-cpp).
- Multimodalidad: la torre de vision EXL3 embebida (`model-vision-exl3.safetensors`, 1,35 GiB) permite entrada de imagenes en buun-llama-cpp (con `--mmproj`) y en ExLlamaV3.
- Decodificacion especulativa opcional con el drafter DFlash-2 (fichero GGUF Q2_K smart de 1,33 GiB en un repo separado).
- Compatibilidad con servidor tipo OpenAI (`llama-server`) con cuantizacion en GPU (`-ngl 99`) y flash attention (`-fa on`).
- Soporte de cuantizacion hibrida por tensor que preserva `embed_tokens` en BF16 y un `lm_head` a 6 bits para reducir degradacion.
- No hay datos disponibles sobre tool calling, function calling, agentes o modo de razonamiento explicito.

## Casos de uso

- Servicio de chat conversacional en GPU de 24 GB: el nucleo del modelo ocupa 16,23 GiB, dejando margen para cache KV y contexto largo; encaja en una RTX 3090/4090 o A5000 sin trocear el modelo entre GPUs.
- Asistentes de contexto largo: la evaluacion post-2048 (86.002 tokens en `sealed_long_8k`) y el soporte hasta 1M de contexto con TurboQuant KV lo hacen util para analisis de documentos extensos y conversaciones persistentes.
- Aplicaciones multimodales: la torre de vision EXL3 embebida permite describir imagenes, responder preguntas sobre figuras o extraer informacion de capturas sin descargar ficheros `mmproj` separados.
- Inferencia de baja latencia con decodificacion especulativa: combinando el modelo con el drafter DFlash-2 Q2_K (1,33 GiB) se acelera la generacion en entornos donde la latencia por token es critica.
- Despliegue en entornos con presupuesto de VRAM ajustado: la variante de 4,35 bpw llega a 16,23 GiB, mientras que la de 3,35 bpw baja a 13,30 GiB, permitiendo elegir el equilibrio fidelidad/memoria segun la GPU disponible.
- Evaluacion comparativa de cuantizaciones: al publicarse con metricas KLD sobre 286.580 tokens en 7 dominios y 34 modelos, sirve como referencia reproducible para comparar estrategias EXL3 frente a GGUF y FITQ.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a metricas de fidelidad de cuantizacion (KLD y tasas de flip), no a benchmarks de capacidades tipo MMLU o HumanEval.

| Metrica | Valor (4.35 bpw) |
|---|---|
| Median KLD (`sealed_140`, 286.580 tokens) | 0,001541 |
| Mean KLD | 0,00671 |
| Confidence flip | 0,610% |
| High-margin flip | 0,029% |
| Long 8k Median KLD (`sealed_long_8k`, 86.002 tokens) | 0,001368 |
| VRAM nucleo GPU | 16,23 GiB |
| Tamano en disco | 17,43 GB |

Comparaciones publicadas por el autor:

| Modelo | VRAM nucleo | Median KLD | Relacion con EXL3-KFC-4.35 |
|---|---:|---:|---|
| EXL3-KFC-4.35 (este) | 16,23 GiB | 0,001541 | — |
| Honkware-EXL3-4.5 | 16,64 GiB | 0,002346 | 34% peor KLD y +0,41 GiB |
| SAGE-REXL3-4.38 | 16,28 GiB | 0,003644 | 2,36x peor KLD |
| EXL3-KFC-3.35 | 13,30 GiB | 0,005726 | Variante de menor precision del mismo autor |
| EXL3-KFC-5.10 | 18,42 GiB | 0,000642 | Variante de mayor precision del mismo autor |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16,23 GiB para el nucleo de texto (`52 capas + lm_head hK6 + embed_tokens BF16`); el repo ocupa 17,43 GB en disco.
- Vision: +1,35 GiB opcionales al cargar la torre EXL3 embebida con `--mmproj`; 0 MiB si se omite.
- Drafter DFlash-2: +1,33 GiB adicionales si se usa decodificacion especulativa con `Muse-Glimmer-1.5-30B-DFlash-Q2_K_smart.gguf`.
- GPU recomendadas: disenado para una sola GPU de 24 GB (RTX 3090, RTX 4090, A5000, L4 con margen ajustado). Con la variante de 3,35 bpw (13,30 GiB) puede entrar en GPUs de 16 GB con contexto corto.
- Cabe en GPU consumer de 24 GB y, segun la variante, en GPUs de 16 GB; el modelo base de 30B completo no cabe en GPUs de 8-12 GB a esta precision.
- Opciones de despliegue: ExLlamaV3, buun-llama-cpp (servidor `llama-server` con `-ngl 99 -fa on`), llamAmpere y REXL3. No esta pensado para llama.cpp, Ollama ni TGI en este formato (aunque existe un drafter GGUF complementario).
- Contexto: hasta 1M con TurboQuant KV en buun-llama-cpp; el resto de motores depende de su implementacion de cache KV.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Precision | VRAM nucleo | Median KLD | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| EXL3-KFC-4.35 (este) | 4,35 bpw | 16,23 GiB | 0,001541 | Apache 2.0 | Hugging Face (repo spiritbuun) |
| EXL3-KFC-3.35 | 3,35 bpw | 13,30 GiB | 0,005726 | Apache 2.0 | Hugging Face (repo spiritbuun) |
| EXL3-KFC-5.10 | 5,10 bpw | 18,42 GiB | 0,000642 | Apache 2.0 | Hugging Face (repo spiritbuun) |
| Honkware-EXL3-4.5 | ~4,5 bpw | 16,64 GiB | 0,002346 | no disponible | no disponible en la informacion |
| SAGE-REXL3-4.38 | ~4,38 bpw | 16,28 GiB | 0,003644 | no disponible | no disponible en la informacion |

Las comparaciones se limitan a cuantizaciones del mismo modelo base; no se dispone de datos de benchmarks de capacidades que permitan comparar con modelos alternativos de 30B.

## Limitaciones y advertencias

- El modelo es una cuantizacion: el KLD mediano de 0,001541 y la tasa de flip de alta confianza de 0,029% implican una degradacion pequena pero no nula frente al modelo base en BF16; la variante de 3,35 bpw degrada bastante mas (0,005726).
- La model card advierte de que el recuento de parametros no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir del numero de parametros, sino de las cifras publicadas por el autor.
- Al no haber informacion sobre el dataset de entrenamiento del modelo base, no se pueden evaluar sesgos conocidos ni el equilibrio de idiomas; los idiomas soportados figuran como no disponibles.
- Existe riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion.
- La dependencia del formato EXL3 limita los motores compatibles: no es directamente ejecutable en llama.cpp, Ollama o TGI. El soporte multimodal y el contexto de 1M requieren buun-llama-cpp o ExLlamaV3.
- Aunque la licencia del repo es Apache 2.0, los terminos del modelo base pueden imponer condiciones adicionales que no se detallan en la informacion disponible; conviene revisar la licencia de meta-models/Muse-Glimmer-1.5-30B antes de uso comercial.
- La decodificacion especulativa con DFlash-2 anade 1,33 GiB de VRAM y requiere un repo separado; sin el drafter no aplica.
- La cuantizacion de la torre de vision a 6,0 bpw uniforme puede introducir degradacion especifica en tareas visuales no evaluada en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-4.35bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante 3,35 bpw: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-3.35bpw
- Variante 5,10 bpw: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-5.10bpw
- Drafter DFlash-2 GGUF: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-DFlash-GGUF
- buun-llama-cpp: https://github.com/spiritbuun/buun-llama-cpp
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- llamAmpere: https://github.com/JakeATX/llamAmpere
- REXL3: https://github.com/REXL3/REXL3
