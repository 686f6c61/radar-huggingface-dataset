# spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-5.10bpw

## Resumen

Muse-Glimmer-1.5-30B-EXL3-KFC-5.10bpw es una cuantizacion EXL3 de alta fidelidad del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario spiritbuun. Se trata de un checkpoint cuantizado a 5,10 bits por peso (bpw) mediante la tecnica EXL3-KFC (Kronecker-Fisher Calibrated EXL3), que combina Block-LDLQ bidireccional con asignacion fraccionaria mixta de bits por tensor (K en {4,0, 5,0, 6,0}) y calibracion por divergencia KL.

El modelo base es un transformer de 52 capas en el decodificador de texto (39 de atencion de ventana deslizante y 13 de atencion global) con soporte de contexto largo, que alcanza hasta 1M de tokens con KV cache TurboQuant en el motor buun-llama-cpp. La ficha corresponde a la variante de mayor fidelidad de una triada de cuantizaciones (3,35 bpw, 4,35 bpw y 5,10 bpw), disenada para caber en una sola GPU de 24 GB con margen para cache KV extensa.

Su relevancia actual radica en que el autor reporta que esta cuantizacion de 5,10 bpw supera en fidelidad (menor KLD) a cuantizaciones GGUF Q6_K que ocupan 3,39 GiB mas de VRAM, y mejora un 40% el KLD mediano frente a EXL3 convencionales de 5,0 bpw, lo que permite ejecutar un modelo de 30B con soporte multimodal y contexto de 1M en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decodificador de texto de 52 capas: 39 de ventana deslizante + 13 de atencion global) con torre de vision integrada; familia muse_glimmer |
| Parametros totales | 30B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | Hasta 1M de tokens con KV cache TurboQuant en buun-llama-cpp; evaluado hasta 8k en sealed_long_8k |
| Tipos de cuantizacion | EXL3-KFC 5,10 bpw: mezcla de K en {4,0, 5,0, 6,0} (33x4,0, 207x5,0, 176x6,0), lm_head calibrado a K=6, embed_tokens en BF16, torre de vision EXL3 uniforme a 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3); tamano del repo 25,4 GB |

## Arquitectura y entrenamiento

El modelo base emplea un decodificador transformer de 52 capas, con atencion hibrida entre ventana deslizante (39 capas) y atencion global (13 capas), lo que reduce el coste computacional y de memoria en contextos largos sin perder acceso global a informacion distante. Incluye una torre de vision separada que en este checkpoint se integra como safetensors EXL3 uniforme a K=6 (1,35 GiB) dentro del directorio del modelo, habilitando entrada multimodal sin archivos mmproj externos.

El proceso de cuantizacion EXL3-KFC aplica Block-LDLQ bidireccional con correccion Kronecker-Fisher, seguido de asignacion directa de bits por tensor mediante fracciones de K calibradas por KLD (divergencia Kullback-Leibler), pliegue cero-bytes de svh, calibracion de normalizacion RMS por KL y un lm_head calibrado en 6 bits. Los pesos resultantes son tensores EXL3 estandar `mul1` con K entero {4,5,6}, compatibles de forma nativa con ExLlamaV3, buun-llama-cpp, llamAmpere y REXL3. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional con pipeline text-generation.
- Procesamiento multimodal: la torre de vision integrada (6,0 bpw EXL3) permite entrada de imagenes en buun-llama-cpp (con `--mmproj`) y ExLlamaV3.
- Contexto largo: soporta hasta 1M de tokens con KV cache TurboQuant; evaluado en contexto post-2048 en sealed_long_8k.
- Decodificacion especulativa opcional mediante el drafter DFlash-2 (archivo GGUF Q2_K_smart de 1,33 GiB) para acelerar la generacion.
- Cuantizacion de alta fidelidad: KLD mediano de 0,000642 frente a la version en precision completa, con tasa de cambio de confianza del 0,221%.
- Compatibilidad con multiples motores EXL3 (buun-llama-cpp, ExLlamaV3, llamAmpere, REXL3).
- Soporte de tool calling, agentes, codigo y matematicas: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal en hardware de consumo: con 18,42 GiB de VRAM para el nucleo de texto y 1,35 GiB adicionales para la torre de vision, el modelo cabe en una GPU de 24 GB como la RTX 4090, permitiendo desplegar un asistente que procesa imagenes y texto en local.
- Analisis de documentos extensos: con soporte de contexto de hasta 1M de tokens usando KV cache TurboQuant, el modelo puede resumir o responder preguntas sobre libros, contratos o codigos completos en una sola pasada sin fragmentacion.
- Generacion de codigo asistida en local: al tratarse de un checkpoint compatible con motores EXL3 y decodificacion especulativa DFlash-2, puede integrarse en flujos de trabajo de desarrollo para autocompletado y revision de codigo con menor VRAM que un Q6_K.
- Procesamiento de imagenes tecnicas: la torre de vision integrada permite describir diagramas, capturas de pantalla o fotografias de documentos directamente desde buun-llama-cpp con `--mmproj`, sin archivos mmproj separados.
- Servidor de inferencia autoalojado: mediante llama-server de buun-llama-cpp (`-ngl 99 -fa on`) se puede exponer una API local compatible con clientes OpenAI, util para equipos que no quieren depender de servicios en la nube.
- Evaluacion de cuantizaciones y experimentos de investigacion: al publicarse una triada de bpw (3,35 / 4,35 / 5,10) con metricas KLD y flip detalladas, es util como referencia para comparar tecnicas de cuantizacion post-entrenamiento.
- Despliegue con presupuesto de memoria ajustado: la variante de 5,10 bpw iguala o supera a GGUF Q6_K con 3,39 GiB menos de VRAM, lo que permite liberar memoria para cache KV mas grande o para el drafter especulativo.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre `sealed_140` (286.580 tokens, 7 dominios) y `sealed_long_8k` (86.002 tokens, contexto post-2048) en una evaluacion de 34 modelos y 11 familias:

| Metrica | EXL3-KFC-3.35bpw | EXL3-KFC-4.35bpw | EXL3-KFC-5.10bpw (este repo) |
|---|---|---|---|
| VRAM nucleo GPU | 13,30 GiB | 16,23 GiB | 18,42 GiB |
| Tamano en disco | 14,28 GB | 17,43 GB | 19,78 GB |
| KLD mediano (sealed_140) | 0,005726 | 0,001541 | **0,000642** |
| KLD medio (sealed_140) | 0,02559 | 0,00671 | **0,00291** |
| Conf Flip | 2,278% | 0,610% | **0,221%** |
| High-Margin Flip | 0,254% | 0,029% | **0,011%** |
| KLD mediano long 8k | 0,005056 | 0,001368 | **0,000586** |

Comparaciones citadas por el autor:

| Modelo | VRAM | KLD mediano | Diferencia frente a EXL3-KFC-5.10 |
|---|---|---|---|
| EXL3-KFC-5.10 (este) | 18,42 GiB | 0,000642 | referencia |
| Honkware-EXL3-5.0 | 18,11 GiB | 0,001073 | +40% KLD |
| Bartowski Q6_K | 21,81 GiB (3,39 GiB mas) | no disponible | peor que EXL3-KFC-5.10 segun el autor |
| SAGE-REXL3-4.38 | 16,28 GiB | 0,003644 | 2,36x KLD frente a KFC-4.35 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores son de fidelidad de cuantizacion (KLD y tasas de flip), no de capacidad de tarea.

## Requisitos de hardware

- VRAM para inferencia: 18,42 GiB para el nucleo de texto (decodificador de 52 capas + lm_head hK6 + embed_tokens BF16); 1,35 GiB adicionales si se activa la torre de vision (`--mmproj`); cache KV adicional segun longitud de contexto (1M listo con TurboQuant KV en buun-llama-cpp).
- GPU recomendadas: cualquier GPU con 24 GB o mas, como RTX 4090, RTX 3090, A10, L4 (con margen justo), A100 40/80 GB, H100.
- Cabe en GPU de consumo: si, en RTX 4090 / RTX 3090 (24 GB) con margen para KV cache; no cabe en GPUs de 16 GB o menos.
- Opciones de despliegue: buun-llama-cpp (llama-server, `-ngl 99 -fa on`), ExLlamaV3, llamAmpere, REXL3; decodificacion especulativa con DFlash-2 GGUF Q2_K_smart (1,33 GiB) via `--spec-type draft-dflash`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXL3-KFC-5.10bpw (este repo) | 30B (no verificado) | hasta 1M con TurboQuant; evaluado a 8k | KLD mediano 0,000642; 18,42 GiB VRAM | Apache 2.0 | Hugging Face, EXL3 |
| EXL3-KFC-4.35bpw (mismo autor) | 30B | igual | KLD mediano 0,001541; 16,23 GiB | Apache 2.0 | Hugging Face, EXL3 |
| EXL3-KFC-3.35bpw (mismo autor) | 30B | igual | KLD mediano 0,005726; 13,30 GiB | Apache 2.0 | Hugging Face, EXL3 |
| Honkware-EXL3-5.0 | 30B | no disponible | KLD mediano 0,001073; 18,11 GiB | no disponible | Hugging Face, EXL3 |
| Bartowski Q6_K | 30B | no disponible | peor que KFC-5.10 segun autor; 3,39 GiB mas de VRAM | no disponible | GGUF |

## Limitaciones y advertencias

- El recuento de parametros de 30B procede del nombre del modelo y no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir del nombre.
- Es un modelo cuantizado: la fidelidad es muy alta (KLD mediano 0,000642) pero no identica al modelo base en BF16; se reporta una tasa de flip de confianza del 0,221% y de flip de alto margen del 0,011% respecto al original.
- Los benchmarks publicados miden solo fidelidad de cuantizacion (KLD, flip rates), no capacidades de tarea (MMLU, HumanEval, etc.); no hay datos de rendimiento en tareas reales.
- El campo de idiomas no esta disponible; no se puede garantizar soporte multilingue ni calidad en castellano sin evaluacion propia.
- Requiere motores EXL3 especificos (ExLlamaV3, buun-llama-cpp, llamAmpere, REXL3); no es directamente compatible con llama.cpp estandar ni con Ollama sin conversion.
- La licencia Apache 2.0 del checkpoint cubre los pesos cuantizados; se recomienda verificar la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B antes de uso comercial.
- La torre de vision solo se carga si se pasa `--mmproj` (buun-llama-cpp) o en ExLlamaV3; omitirla no consume VRAM pero elimina la capacidad multimodal.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones de seguridad ni de sesgos en la informacion disponible.
- El contexto de 1M depende de KV cache TurboQuant en buun-llama-cpp; en otros motores la longitud efectiva puede ser menor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-5.10bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Tier 3,35 bpw: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-3.35bpw
- Tier 4,35 bpw: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-4.35bpw
- Drafter DFlash-2 (GGUF): https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-DFlash-GGUF
- Repositorio buun-llama-cpp: https://github.com/spiritbuun/buun-llama-cpp
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Repositorio llamAmpere: https://github.com/JakeATX/llamAmpere
- Repositorio REXL3: https://github.com/REXL3/REXL3
