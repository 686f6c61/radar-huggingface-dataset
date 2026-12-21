# spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-5.10bpw

## Resumen

Muse-Glimmer-1.5-30B-EXL3-KFC-5.10bpw es una cuantizacion EXL3 de alta fidelidad del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario spiritbuun. Se trata de un checkpoint de 5,10 bits por peso (bpw) que emplea una tecnica propia denominada EXL3-KFC (Kronecker-Fisher Calibrated EXL3), combinando Block-LDLQ con una asignacion mixta por tensor de bitrates enteros K en {4, 5, 6} (33 tensores a 4,0 bpw, 207 a 5,0 bpw y 176 a 6,0 bpw) mas un lm_head calibrado a 6 bits.

El modelo base es un transformer de 52 capas de decodificador de texto (39 de atencion sliding-window y 13 de atencion global), lo que sugiere una arquitectura de contexto largo. El checkpoint ocupa 19,78 GB en disco y requiere 18,42 GiB de VRAM para el nucleo de texto, por lo que cabe en una unica GPU de 24 GB con margen para cache KV extensa. La relevancia de esta publicacion radica en que, segun el autor, reduce la divergencia KL mediana entre un 20 % y un 45 % frente a cuantizaciones EXL3/EXL3-SC del mismo tamano y supera a cuantizaciones GGUF Q6_K con 3,4 GiB menos de VRAM.

La licencia es Apache 2.0, lo que permite uso comercial, y el formato de pesos es safetensors con trellis EXL3, ejecutable en motores compatibles como ExLlamaV3, buun-llama-cpp, llamAmpere o REXL3. El repositorio incluye ademas dos proyectores de vision opcionales en GGUF (Q8_0 y Q4_K_M) y existe un drafter DFlash-2 separado para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas (39 sliding-window + 13 global), cuantizacion EXL3-KFC con trellis mul1 |
| Parametros totales | 30B (segun nombre del modelo base; no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (menciona "1M-context ready" con TurboQuant KV) |
| Tipos de cuantizacion | EXL3 5,10 bpw con asignacion mixta K en {4, 5, 6}; lm_head calibrado a K=6; proyectores de vision GGUF Q8_0 y Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (EXL3 trellis), proyectores mmproj en GGUF |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento (PTQ) del modelo meta-models/Muse-Glimmer-1.5-30B. La arquitectura subyacente es un transformer de 52 capas de decodificador de texto con atencion hibrida: 39 capas de atencion sliding-window y 13 capas de atencion global, lo que permite manejar contextos largos con coste reducido en la mayoria de capas. El embed_tokens se mantiene en BF16 (2,50 GiB) y el lm_head se calibra a 6 bits (0,94 GiB).

La innovacion tecnica principal es el metodo EXL3-KFC: Block-LDLQ de dos lados con Kronecker-Fisher, asignacion fraccional mixta de bits por tensor guiada por KLD directo, calibracion KL con svh fold-aware y RMSNorm, y lm_head calibrado a 6 bits (hK6). Todos los tensores usan el formato estandar de enteros EXL3 mul1, lo que garantiza compatibilidad con cualquier motor que soporte Muse Glimmer 1.5. No se dispone de informacion sobre datos de entrenamiento del modelo base, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline text-generation).
- Razonamiento y generacion de codigo (capacidades inferidas del modelo base, no detalladas en la informacion).
- Vision: el repositorio incluye dos proyectores mmproj opcionales (Q8_0 de 1,91 GiB y Q4_K_M de 1,20 GiB) que habilitan entrada multimodal de imagenes.
- Contexto largo: arquitectura con atencion sliding-window/global y soporte declarado de hasta 1M de contexto con TurboQuant KV en buun-llama-cpp.
- Decodificacion especulativa: compatible con el drafter DFlash-2 (Q2_K_smart, 1,33 GiB) publicado en un repositorio separado.
- Compatibilidad con motores: ExLlamaV3, buun-llama-cpp, llamAmpere y REXL3.
- No se menciona soporte explicito de tool calling, function calling ni agentes en la informacion disponible.

## Casos de uso

- Despliegue en una unica GPU de 24 GB: el nucleo de texto ocupa 18,42 GiB, lo que permite servir un modelo de 30B en hardware consumer de gama alta (RTX 3090, RTX 4090, RTX A5000) con margen para cache KV extensa y contexto largo.
- Asistentes conversacionales de contexto largo: la combinacion de 39 capas sliding-window con 13 globales y el soporte de TurboQuant KV permite mantener conversaciones multi-turno con ventanas de hasta 1M de tokens en el motor buun-llama-cpp.
- Aplicaciones multimodales ligeras: añadiendo el proyector mmproj Q8_0 (1,91 GiB) o Q4_K_M (1,20 GiB) se habilita entrada de imagenes para tareas de descripcion, VQA o extraccion de informacion de documentos.
- Inferencia acelerada con decodificacion especulativa: el drafter DFlash-2 (1,33 GiB) permite reducir latencia en generacion autoregresiva, util en servicios interactivos con requisitos de tiempo real.
- Evaluacion de fidelidad de cuantizacion: el checkpoint sirve como referencia para comparar tecnicas PTQ, dado que el autor publica metricas KLD, flip de confianza y flip de alto margen frente a 34 modelos de 11 familias.
- Produccion con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales, adecuado para integracion en productos propietarios.
- Servidor local de codigo o texto con llama-server: el quickstart del autor muestra despliegue directo con `llama-server -ngl 99 -fa on`, util para entornos de desarrollo sin acceso a la nube.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (KLD y flip de confianza) sobre un conjunto de evaluacion de 286.580 tokens en 7 dominios (`sealed_140`) y 86.002 tokens de contexto largo post-2048 (`sealed_long_8k`). No se publican benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Median KLD (`sealed_140`) | 0,000642 |
| Mean KLD (`sealed_140`) | 0,00291 |
| Conf Flip | 0,221 % |
| High-Margin Flip | 0,011 % |
| Long 8k Median KLD | 0,000586 |
| VRAM nucleo GPU | 18,42 GiB |
| Tamano en disco | 19,78 GB |

Comparativas declaradas por el autor:

| Comparacion | Resultado |
|---|---|
| vs. Honkware-EXL3-5.0 (18,11 GiB) | 40 % mejor en Median KLD (0,000642 vs. 0,001073) |
| vs. aktor-EXL3-5.0 | 45 % mejor (0,001159) |
| vs. EXL3-SC-5.0 (dos variantes) | ~2,0× mejor (0,001266 / 0,001274) |
| vs. Bartowski Q6_K | Mejor con 3,39 GiB menos de VRAM |
| vs. FITQ-4.5bpw (15,70 GiB) | 2,56× mejor en Median KLD |

## Requisitos de hardware

- VRAM de inferencia (nucleo de texto): 18,42 GiB para el decodificador de 52 capas + lm_head hK6 + embed_tokens BF16.
- VRAM adicional para vision: +1,91 GiB con mmproj Q8_0 o +1,20 GiB con mmproj Q4_K_M.
- VRAM adicional para decodificacion especulativa: +1,33 GiB con el drafter DFlash-2 Q2_K_smart.
- GPU recomendadas: cabe en una unica GPU de 24 GB (RTX 3090, RTX 4090, RTX A5000, L4 de 24 GB). Para mayor margen de contexto o vision, se recomienda A100 40/80 GB, H100 o L40S.
- Opciones de despliegue: ExLlamaV3, buun-llama-cpp (llama-server), llamAmpere y REXL3.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Compatibilidad con cuantizaciones alternativas: el autor publica tiers de 3,35 bpw (13,30 GiB) y 4,35 bpw (16,23 GiB) para GPUs de 16 GB o menos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM nucleo | Median KLD | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-EXL3-KFC-5.10bpw (este) | 30B | No disponible | 18,42 GiB | 0,000642 | Apache 2.0 |
| Muse-Glimmer-1.5-30B-EXL3-KFC-4.35bpw | 30B | No disponible | 16,23 GiB | 0,001541 | Apache 2.0 |
| Muse-Glimmer-1.5-30B-EXL3-KFC-3.35bpw | 30B | No disponible | 13,30 GiB | 0,005726 | Apache 2.0 |
| Honkware-EXL3-5.0 | 30B | No disponible | 18,11 GiB | 0,001073 | No disponible |
| aktor-EXL3-5.0 | 30B | No disponible | No disponible | 0,001159 | No disponible |
| EXL3-SC-5.0 | 30B | No disponible | No disponible | 0,001266 / 0,001274 | No disponible |
| FITQ-4.5bpw | 30B | No disponible | 15,70 GiB | 0,014930 | No disponible |
| Bartowski Q6_K (GGUF) | 30B | No disponible | ~21,8 GiB (inferido) | No disponible | No disponible |

## Limitaciones y advertencias

- El recuento de parametros (30B) proviene del nombre del modelo y no esta verificado; el autor advierte explicitamente de no inferir tamano de pesos ni VRAM a partir de el.
- No se dispone de informacion sobre sesgos, datos de entrenamiento, idiomas soportados ni evaluaciones de tareas estandar (MMLU, HumanEval, GSM8K), por lo que el rendimiento real en tareas concretas no esta validado en la informacion disponible.
- Las metricas de calidad publicadas (KLD, flip de confianza) miden fidelidad de cuantizacion respecto al modelo base, no calidad absoluta del modelo.
- El checkpoint requiere motores especificos con soporte EXL3 y Muse Glimmer 1.5 (ExLlamaV3, buun-llama-cpp, llamAmpere, REXL3); no es directamente ejecutable en llama.cpp estandar ni en vLLM sin conversion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base meta-models/Muse-Glimmer-1.5-30B debe verificarse por separado para confirmar compatibilidad de licencias en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El soporte de contexto de 1M depende de TurboQuant KV en buun-llama-cpp; en otros motores el contexto efectivo puede ser menor.
- No se menciona soporte de tool calling ni de agentes, por lo que su uso en pipelines agenticos requeriria validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-5.10bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Tier 3,35 bpw: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-3.35bpw
- Tier 4,35 bpw: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-4.35bpw
- Drafter DFlash-2: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-DFlash-GGUF
- buun-llama-cpp: https://github.com/spiritbuun/buun-llama-cpp
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- llamAmpere: https://github.com/JakeATX/llamAmpere
- REXL3: https://github.com/REXL3/REXL3
