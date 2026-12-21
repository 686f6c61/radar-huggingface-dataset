# spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-3.35bpw

## Resumen

Muse-Glimmer-1.5-30B-EXL3-KFC-3.35bpw es una cuantizacion de 3,35 bits por peso (bpw) del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario spiritbuun. Emplea la tecnica EXL3-KFC (Kronecker-Fisher Calibrated EXL3), que combina Block-LDLQ bidireccional con asignacion fraccional de bits por tensor guiada por KLD directo, calibracion KL de RMSNorm y un lm_head calibrado a 6 bits. El resultado es un checkpoint de 14,28 GB en disco que ocupa 13,30 GiB de VRAM para el modelo de texto completo.

El modelo base es un transformer de 30.000 millones de parametros con un decodificador de texto de 52 capas (39 de atencion con ventana deslizante y 13 de atencion global), lo que sugiere soporte de contexto muy largo; la model card menciona preparacion para 1M de contexto con TurboQuant KV en el motor buun-llama-cpp. Incluye ademas capacidad de vision mediante proyectores multimodales opcionales empaquetados en el mismo repositorio.

Su relevancia radica en que demuestra que una cuantizacion agresiva de 3,35 bpw puede caber en una GPU de 24 GB (RTX 3090/4090) con margen para cache KV de contexto largo, vision y decodificacion especulativa, manteniendo una fidelidad medida por KLD (0,005726 de mediana) que supera a cuantizaciones EXL3 y GGUF de mayor tamano en el estudio comparativo del autor sobre 34 modelos y 11 familias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con decodificador de 52 capas (39 de atencion con ventana deslizante + 13 de atencion global); soporte multimodal mediante proyectores de vision |
| Parametros totales | 30B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; la model card indica "1M-context ready" con TurboQuant KV en buun-llama-cpp |
| Tipos de cuantizacion | EXL3 `mul1` con `K` mixto por tensor: 2,5 / 3,0 / 3,5 / 4,0 / 5,0 / 6,0 bits (19×2,5, 95×3,0, 141×3,5, 57×4,0, 64×5,0, 40×6,0); `lm_head` a 6 bits (`hK6`); `embed_tokens` en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors EXL3 (libreria exllamav3); el repo incluye tambien proyectores de vision en GGUF (`mmproj-Q8_0`, `mmproj-Q4_K_M`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento (PTQ) del modelo meta-models/Muse-Glimmer-1.5-30B, no un modelo entrenado desde cero. La arquitectura subyacente es un transformer de 52 capas con atencion mixta: 39 capas de atencion con ventana deslizante y 13 capas de atencion global, combinacion habitual para extender el contexto efectivo sin coste cuadratico en todas las capas. El decodificador de texto se complementa con proyectores de vision opcionales (`mmproj`), lo que confirma capacidad multimodal en el modelo base.

La innovacion tecnica reside en el metodo de cuantizacion EXL3-KFC: Block-LDLQ bidireccional con informacion de Kronecker-Fisher, asignacion fraccional de bits por tensor guiada por KLD directo (permitiendo valores `K` medios como 2,5 y 3,5), calibracion KL de RMSNorm con plegado `svh` sin bytes extra y un `lm_head` calibrado a 6 bits. El autor reporta que la evaluacion se realizo sobre un conjunto retenido de 286.580 tokens en 7 dominios (`sealed_140`) mas una evaluacion de contexto largo post-2048 (`sealed_long_8k`, 86.002 tokens). No se dispone de informacion sobre los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Capacidad de vision mediante los proyectores multimodales incluidos en el repositorio (`mmproj-Q8_0.gguf` de 1,91 GiB o `mmproj-Q4_K_M.gguf` de 1,20 GiB).
- Contexto largo: la model card indica preparacion para 1M de contexto con TurboQuant KV en buun-llama-cpp, con evaluacion especifica en el rango post-2048 tokens.
- Decodificacion especulativa mediante un drafter DFlash-2 externo (`Muse-Glimmer-1.5-30B-DFlash-Q2_K_smart.gguf`, 1,33 GiB).
- Compatibilidad con motores EXL3 que soporten Muse Glimmer 1.5 y pesos `mul1` de medio bit (buun-llama-cpp, ExLlamaV3, llamAmpere, REXL3).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en GPU de 24 GB: el modelo completo de texto ocupa 13,30 GiB, dejando aproximadamente 10 GiB para cache KV, lo que permite mantener conversaciones multi-turno con contexto muy largo en una RTX 3090 o 4090 sin depender de la nube.
- Analisis de documentos extensos: con preparacion para contexto de hasta 1M tokens (TurboQuant KV), es adecuado para resumir o consultar contratos, informes tecnicos o bases de codigo completas en una sola pasada.
- Procesamiento de imagenes con vision: cargando el proyector `mmproj-Q8_0.gguf` (1,91 GiB adicionales), el modelo puede describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas tecnicos, todo en local.
- Generacion de codigo asistida con decodificacion especulativa: combinado con el drafter DFlash-2 (1,33 GiB), reduce la latencia de generacion en tareas de autocompletado o generacion de funciones, util en entornos de desarrollo con requisitos de privacidad.
- Despliegue en servidor de inferencia ligero: el motor buun-llama-cpp expone un servidor compatible con la API de llama-server (`llama-server -ngl 99 -fa on`), lo que facilita integrarlo como backend de una aplicacion web o pipeline interno.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible para investigadores que comparan metodos PTQ (EXL3, EXL3-SC, FITQ, REXL3, GGUF) usando las metricas KLD, Conf Flip y High-Margin Flip reportadas por el autor.
- Prototipado de agentes con contexto largo: aunque no se documenta tool calling, la ventana de contexto extendida y el soporte de decodificacion especulativa lo hacen util para prototipos de razonamiento multi-paso sobre documentos largos.

## Benchmarks y rendimiento

Los datos disponibles son metricas de fidelidad de cuantizacion (KLD y tasas de cambio de prediccion) frente al modelo base, no benchmarks de tareas (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

| Metrica | 3,35 bpw (este repo) | 4,35 bpw | 5,10 bpw |
|---|---|---|---|
| VRAM GPU nucleo | 13,30 GiB | 16,23 GiB | 18,42 GiB |
| Tamano en disco | 14,28 GB | 17,43 GB | 19,78 GB |
| Med KLD (sealed_140) | 0,005726 | 0,001541 | 0,000642 |
| Mean KLD (sealed_140) | 0,02559 | 0,00671 | 0,00291 |
| Conf Flip | 2,278% | 0,610% | 0,221% |
| High-Margin Flip | 0,254% | 0,029% | 0,011% |
| Long 8k Med KLD | 0,005056 | 0,001368 | 0,000586 |

Comparativas reportadas por el autor para la variante de 3,35 bpw (13,30 GiB):

| Modelo comparado | VRAM | Med KLD | Mejora de EXL3-KFC-3.35 |
|---|---|---|---|
| Honkware-EXL3-3.5 | 13,71 GiB | 0,007134 | 20% menor KLD |
| aktor-EXL3-3.5 | no disponible | 0,007684 | 25% menor KLD |
| KoMix-EXL3-3.5 | no disponible | 0,008014 | 29% menor KLD |
| FITQ-3.5bpw | 12,77 GiB | 0,014930 | 2,61× menor KLD |

## Requisitos de hardware

- VRAM para inferencia: 13,30 GiB para el modelo de texto completo (decodificador de 52 capas + `lm_head` hK6 + `embed_tokens` BF16). Con vision Q8_0 se anaden 1,91 GiB; con DFlash-2 Q2_K_smart, 1,33 GiB adicionales.
- GPU recomendadas: RTX 3090 o RTX 4090 de 24 GB, donde cabe el modelo completo con contexto de 1M, vision 8-bit y DFlash-2 segun la model card. GPUs de datacenter (A100, H100) sobran en VRAM pero no son necesarias.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB; en tarjetas de 16 GB no cabe el modelo completo con el margen indicado.
- Opciones de despliegue: buun-llama-cpp (recomendado, con soporte nativo de Muse Glimmer 1.5 y pesos `mul1` de medio bit), ExLlamaV3, llamAmpere, REXL3. No se menciona soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que la decodificacion especulativa con DFlash-2 es una opcion para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | VRAM nucleo | Med KLD | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-EXL3-KFC-3.35bpw | 30B | EXL3-KFC 3,35 bpw | 13,30 GiB | 0,005726 | Apache 2.0 |
| Muse-Glimmer-1.5-30B-EXL3-KFC-5.10bpw | 30B | EXL3-KFC 5,10 bpw | 18,42 GiB | 0,000642 | Apache 2.0 |
| Honkware-EXL3-3.5 | 30B | EXL3 3,5 bpw | 13,71 GiB | 0,007134 | no disponible |
| FITQ-3.5bpw | 30B | FITQ 3,5 bpw | 12,77 GiB | 0,014930 | no disponible |
| Bartowski Q6_K | 30B | GGUF Q6_K | ~16,7 GiB (3,39 GiB mas que el 5,10 bpw) | no disponible | no disponible |

La comparativa se limita a cuantizaciones del mismo modelo base Muse-Glimmer-1.5-30B; no se dispone de datos de modelos de otras familias con los que comparar directamente.

## Limitaciones y advertencias

- Es una cuantizacion de 3,35 bpw: la perdida de fidelidad frente al modelo base es medible (Med KLD 0,005726, Conf Flip 2,278%), notablemente mayor que en las variantes de 4,35 y 5,10 bpw. Para tareas sensibles a la precision conviene evaluar la variante superior.
- Compatibilidad de motor restringida: requiere motores EXL3 que soporten Muse Glimmer 1.5 y pesos `mul1` de medio bit; no funciona en vLLM, Ollama ni llama.cpp estandar segun la informacion disponible.
- La model card no documenta sesgos, riesgo de alucinacion ni limitaciones idiomaticas del modelo base.
- El recuento de parametros (30B) procede del nombre del modelo y no esta verificado por el autor del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero deben verificarse las condiciones del modelo base meta-models/Muse-Glimmer-1.5-30B, cuya licencia propia no se detalla en la informacion disponible.
- El soporte de tool calling, agentes y multilingue no esta confirmado; conviene validarlo antes de usarlo en produccion para esas funciones.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-3.35bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante 4,35 bpw: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-4.35bpw
- Variante 5,10 bpw: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-5.10bpw
- Drafter DFlash-2 (decodificacion especulativa): https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-DFlash-GGUF
- Motor buun-llama-cpp: https://github.com/spiritbuun/buun-llama-cpp
