# spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-3.35bpw

## Resumen

Muse-Glimmer-1.5-30B-EXL3-KFC-3.35bpw es una cuantizacion de alta fidelidad en formato EXL3 del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario de Hugging Face spiritbuun. La tecnica empleada, denominada EXL3-KFC (Kronecker-Fisher Calibrated EXL3), combina Block-LDLQ de dos lados con una asignacion de bits fraccionaria por tensor guiada por KLD directo, lo que permite comprimir el modelo a 3,35 bits por peso (bpw) manteniendo una divergencia KL muy baja respecto al modelo original.

El checkpoint ocupa unos 14,28 GB en disco y requiere aproximadamente 13,30 GiB de VRAM para el nucleo del decodificador de texto, lo que lo hace desplegable en una unica GPU de 24 GB (RTX 3090/4090) con margen para cache KV de contexto largo. Incluye ademas una torre de vision cuantizada a 6,0 bpw embebida en los safetensors (1,35 GiB), y es compatible con decodificacion especulativa mediante el drafter DFlash-2.

Su relevancia radica en que ofrece una alternativa de cuantizacion de 3 bits con menor perdida de calidad que cuantizaciones EXL3 y GGUF de tamano y VRAM comparables, segun los datos del autor, facilitando el despliegue local de un modelo de 30B en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 52 capas de decodificador de texto (39 de atencion sliding-window y 13 de atencion global); torre de vision embebida |
| Parametros totales | 30B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | No especificada de forma explicita; el autor indica soporte de contexto de hasta 1M con TurboQuant KV en buun-llama-cpp |
| Tipos de cuantizacion | EXL3 con mezcla fraccionaria de K por tensor: K en {2,5; 3,0; 3,5; 4,0; 5,0; 6,0} (19x2,5, 95x3,0, 141x3,5, 57x4,0, 64x5,0, 40x6,0), lm_head a 6 bits (hK6), embed_tokens en BF16, torre de vision a 6,0 bpw; bpw medio 3,35 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3); repo de 19,9 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de 30B con 52 capas de decodificador de texto, de las cuales 39 usan atencion sliding-window y 13 atencion global, una configuracion hibrida de patrones de atencion habitual en modelos orientados a contexto largo. Esta publicacion es una cuantizacion post-entrenamiento (PTQ) del base, realizada con EXL3-KFC: Block-LDLQ de dos lados basado en Kronecker-Fisher, asignacion de bits fraccionaria por tensor guiada por KLD directo con valores K de 2,5 a 6,0, calibracion KL de RMSNorm de flujo cero, y un `lm_head` calibrado de 6 bits. Los embeddings `embed_tokens` se mantienen en BF16 (2,50 GiB).

El autor incluye una torre de vision cuantizada a 6,0 bpw (uniforme, K=6) directamente en los safetensors como `model-vision-exl3.safetensors` (1,35 GiB), con `processor_config.json`, lo que permite soporte multimodal sin un fichero `mmproj` separado. El checkpoint usa tensores trellis EXL3 estandar `mul1` con K mixto por tensor, incluidos valores semienteros (2,5 y 3,5), por lo que requiere motores EXL3 que soporten Muse Glimmer 1.5 y pesos `mul1` de medio bit. No se dispone de informacion sobre los datos de entrenamiento originales del modelo base ni sobre procesos de RLHF/DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Capacidades multimodales: soporte de vision mediante la torre de vision EXL3 embebida (6,0 bpw), compatible con buun-llama-cpp (argumento `--mmproj` sin valor) y ExLlamaV3.
- Contexto largo: el autor indica preparacion para contexto de hasta 1M con TurboQuant KV en buun-llama-cpp, con evaluacion post-2048 tokens (`sealed_long_8k`).
- Decodificacion especulativa: soporte opcional con el drafter DFlash-2 (`Muse-Glimmer-1.5-30B-DFlash-Q2_K_smart.gguf`, 1,33 GiB) en buun-llama-cpp mediante `--spec-type draft-dflash`.
- Integracion en servidores compatibles con EXL3/llamAmpere/REXL3 con soporte de Glimmer 1.5 y medio bit.
- Razonamiento, codigo, matematicas, tool calling y capacidades de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPU de consumo: el nucleo del modelo ocupa 13,30 GiB de VRAM, por lo que cabe en una RTX 3090 o RTX 4090 de 24 GB con espacio para cache KV; adecuado para desarrolladores que quieren ejecutar un 30B en local sin GPU profesional.
- Asistentes conversacionales de contexto largo: la arquitectura con atencion sliding-window y global, junto a la preparacion para contexto de hasta 1M con TurboQuant KV, permite mantener conversaciones extensas o procesar documentos largos en una sola sesion.
- Aplicaciones multimodales: la torre de vision embebida permite analizar imagenes junto a texto (descripcion de imagenes, preguntas sobre capturas) sin ficheros mmproj adicionales en buun-llama-cpp o ExLlamaV3.
- Servidores de inferencia autoalojados: gracias a la compatibilidad con llama-server de buun-llama-cpp (`-ngl 99 -fa on --host 0.0.0.0 --port 8080`), puede exponerse como API HTTP compatible con clientes de chat.
- Aceleracion con decodificacion especulativa: combinado con el drafter DFlash-2 (1,33 GiB) se reduce la latencia de generacion en entornos con presupuesto de VRAM ajustado a 24 GB.
- Evaluacion de calidad de cuantizaciones: el checkpoint sirve como referencia practica para investigadores que comparan tecnicas PTQ (EXL3-KFC frente a EXL3 estandar o GGUF) con metricas KLD y VRAM, con datos publicados en 34 modelos y 11 familias.
- Prototipado en investigacion sin GPU de datacenter: al requerir solo 24 GB, permite experimentar con un 30B en estaciones de trabajo academicas.

## Benchmarks y rendimiento

No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible. El autor publica metricas de fidelidad de cuantizacion (divergencia KL y tasa de volteo de confianza) frente al modelo original, evaluadas sobre `sealed_140` (286.580 tokens, 7 dominios) y `sealed_long_8k` (86.002 tokens post-2048).

| Metrica | 3.35 bpw (este repo) | 4.35 bpw | 5.10 bpw |
|---|---:|---:|---:|
| VRAM core GPU | 13,30 GiB | 16,23 GiB | 18,42 GiB |
| Tamano en disco | 14,28 GB | 17,43 GB | 19,78 GB |
| Med KLD | 0,005726 | 0,001541 | 0,000642 |
| Mean KLD | 0,02559 | 0,00671 | 0,00291 |
| Conf Flip | 2,278 % | 0,610 % | 0,221 % |
| High-Margin Flip | 0,254 % | 0,029 % | 0,011 % |
| Long 8k Med KLD | 0,005056 | 0,001368 | 0,000586 |

Comparaciones publicadas por el autor para el nivel 3,35 bpw (Med KLD): frente a Honkware-EXL3-3.5 (13,71 GiB, 0,007134) mejora un 20 %; frente a aktor-EXL3-3.5 (0,007684), un 25 %; frente a KoMix-EXL3-3.5 (0,008014), un 29 %. El autor afirma mejoras de 2,2-2,6x frente a FITQ y REXL3, y que el nivel 5,10 bpw supera a Bartowski Q6_K usando 3,39 GiB menos de VRAM. Estas cifras proceden exclusivamente de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM de inferencia: 13,30 GiB para el nucleo de texto (decodificador de 52 capas + lm_head hK6 + embed_tokens BF16); 14,65 GiB si se carga la torre de vision embebida (+1,35 GiB); adicionalmente 1,33 GiB si se usa el drafter DFlash-2.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para el nivel 3,35 bpw con margen para cache KV; el autor indica que los tres niveles (3,35, 4,35 y 5,10 bpw) caben en 24 GB.
- Cabe en GPU de consumo: si, en RTX 3090/4090 de 24 GB. No hay datos sobre GPUs de 16 GB para este nivel.
- Opciones de despliegue: buun-llama-cpp (llama-server), ExLlamaV3, y builds de llamAmpere o REXL3 con soporte de Glimmer 1.5 y pesos `mul1` de medio bit. No se indica soporte de vLLM, llama.cpp estandar, Ollama o TGI.
- Latencia y throughput: no disponibles; se ofrece decodificacion especulativa opcional con DFlash-2 y cache KV de contexto largo con TurboQuant KV.

## Comparativa con modelos similares

| Modelo | Tamano / bpw | VRAM core | Med KLD | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Muse-Glimmer-1.5-30B-EXL3-KFC-3.35bpw | 30B, 3,35 bpw | 13,30 GiB | 0,005726 | Apache 2.0 | Hugging Face (spiritbuun) |
| Honkware-EXL3-3.5 | 30B, ~3,5 bpw | 13,71 GiB | 0,007134 | no disponible | no disponible |
| aktor-EXL3-3.5 | 30B, ~3,5 bpw | no disponible | 0,007684 | no disponible | no disponible |
| KoMix-EXL3-3.5 | 30B, ~3,5 bpw | no disponible | 0,008014 | no disponible | no disponible |

Los datos de los comparables provienen de la model card del autor; el resto de detalles (parametros, contexto, licencia, disponibilidad) no estan en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere motores EXL3 especificos con soporte de Muse Glimmer 1.5 y pesos `mul1` de medio bit (buun-llama-cpp, ExLlamaV3, builds de llamAmpere/REXL3); no es directamente utilizable en llama.cpp estandar, Ollama ni vLLM segun la informacion disponible.
- Los datos de calidad (KLD, tasas de volteo, comparativas) son autodeclarados por el autor y no han sido verificados de forma independiente.
- El recuento de parametros (30B) proviene del nombre del modelo y esta sin verificar.
- El numero de idiomas y el rendimiento por idioma no estan disponibles.
- La cuantizacion a 3,35 bpw introduce perdida de fidelidad: 2,278 % de volteo de confianza y 0,254 % en tokens de alto margen, valores notablemente superiores al nivel de 4,35 bpw (0,610 % y 0,029 %); para tareas sensibles a errores puede convenir el nivel de 4,35 o 5,10 bpw si el presupuesto de VRAM lo permite.
- No se indica si el modelo base tiene sesgos conocidos, riesgos de alucinacion documentados o restricciones adicionales de uso.
- La licencia Apache 2.0 cubre el checkpoint; no se dispone de informacion sobre las condiciones de uso del modelo base original.
- El contexto de 1M depende de TurboQuant KV en buun-llama-cpp y no de una capacidad verificada del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-3.35bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Nivel 4,35 bpw: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-4.35bpw
- Nivel 5,10 bpw: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-5.10bpw
- Drafter DFlash-2: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-DFlash-GGUF
- Motor buun-llama-cpp: https://github.com/spiritbuun/buun-llama-cpp
