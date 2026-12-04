# yours-research/Sona-1

## Resumen

Sona-1 v3 es un modelo de síntesis de voz (text-to-speech) neuronal diseñado para ejecutarse íntegramente en el navegador mediante WebAssembly y ONNX Runtime Web, sin necesidad de servidor ni GPU. Lo desarrolla el equipo yours-research y deriva del modelo base kyutai/pocket-tts, sobre el que aplica un proceso de cuantización y empaquetado propio (formato VPACK1) que reduce el peso del paquete a 71,95 MiB. Su relevancia radica en que demuestra que un TTS neuronal de calidad razonable puede convivir con otras cargas en una sola pestaña del navegador en CPU, con latencias de primer audio por debajo de los 100 ms.

La versión v3 incorpora ocho voces pregrabadas bajo licencia CC-BY-4.0, un runtime dual (DualVoiceRuntime v6) que permite cambiar de voz en caliente con evicción determinista de memoria, y un chunker de texto en streaming que protege abreviaturas, decimales, URLs y Markdown. El modelo está pensado para aplicaciones web interactivas de baja latencia, como asistentes conversacionales o lectores de contenido, donde no es viable enviar audio a un servidor.

La arquitectura subyacente es la del modelo base kyutai/pocket-tts, un sistema de TTS neuronal con decoder Mimi y flow matching, del que no se detallan en la información disponible el número de parámetros ni la composición exacta del dataset de entrenamiento. El modelo solo declara soporte para inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS neuronal derivada de kyutai/pocket-tts (decoder Mimi + flow matching, según nombres de artefactos) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de prompt de voz de hasta 87 frames) |
| Tipos de cuantización | NF4-u16 (packed) e INT8 |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | VPACK1 (contenedor propio sobre ONNX; pesos NF4-u16 e INT8) |

## Arquitectura y entrenamiento

El modelo se distribuye como un paquete de 71,95 MiB (73,99 MiB en frío con la voz por defecto) compuesto por tres artefactos VPACK1: un decoder Mimi cuantizado a INT8 (`mimi_decoder_int8_weights_ext.vpack`, 10,14 MiB) con estados podados de 56 a 15 y un anillo KV circular de 384 tokens; un módulo principal flow-LM (`flow_lm_main_fastload_nf4_noslice_dynkv.vpack`, 51,79 MiB) con pesos NF4-u16 desempaquetados en el cliente hacia MatMulInteger SIMD de WASM y KV dinámico; y un módulo de flow (`flow_lm_flow_nf4u16.vpack`, 6,17 MiB) pre-fusionado offline con ORT_ENABLE_EXTENDED, reduciendo nodos de 364 a 232 sin diferencias numéricas.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La innovación técnica destacable no está en el entrenamiento sino en el despliegue: empaquetado VPACK1 con poda de estados, pre-fusión de grafos ONNX offline, pre-dimensionado de la memoria WASM a 312 MiB para eliminar los grows geométricos, chunker de texto en streaming con crossfades de 7 ms y cancelación por AbortSignal en menos de 1,5 ms.

## Capacidades

- Síntesis de voz en streaming a partir de texto, ejecutada localmente en una pestaña de navegador sobre CPU WebAssembly.
- Ocho voces pregrabadas incluidas (cosette_compact, fantine_compact, jean_compact, alba_compact, librittsr_84, librittsr_1188, hifitts_9017, hifitts_6097), todas bajo CC-BY-4.0.
- Cambio de voz en caliente con evicción determinista de memoria (38,26 ms de media, 60,01 MiB liberados por cambio).
- Chunking de texto en streaming que protege abreviaturas (Dr., Prof., e.g., i.e., vs.), decimales, URLs, moneda, fechas y Markdown.
- Cancelación mid-stream mediante AbortSignal (barge-in) en 0,6–1,5 ms.
- Co-residencia con Verba-1 v3 dentro de DualVoiceRuntime v6 en una única pestaña.
- Soporte de reproducción segura en un solo hilo con colchón de jitter de 48 ms en AudioWorklet.
- No se declaran capacidades de tool calling, agentes, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Asistentes conversacionales en navegador: el modelo permite sintetizar respuestas de forma local con TTFA por cláusula de 73–114 ms, evitando el envío de texto a un servidor y reduciendo la latencia percibida en diálogos multi-turno.
- Lectores de contenido web y accesibilidad: integrado en una extensión o página, puede narrar artículos largos en streaming con el chunker protegiendo abreviaturas, decimales y enlaces, sin coste de servidor.
- Aplicaciones educativas interactivas: ocho voces distintas permiten asignar personajes o narradores diferentes en una misma sesión, con cambio de voz en caliente de 38 ms sin fugas de memoria.
- Demos y prototipos sin infraestructura: al caber en 312 MiB de memoria WASM y no requerir GPU, se puede desplegar como recurso estático en cualquier CDN y ejecutar en portátiles modestos.
- Sistemas de barge-in en interfaces de voz: la cancelación por AbortSignal en menos de 1,5 ms permite interrumpir la locución del asistente cuando el usuario empieza a hablar, requisito habitual en interfaces de voz full-duplex.
- Juguetes y experiencias web con voz: el paquete de 71,95 MiB y la licencia CC-BY-4.0 permiten incorporar voz sintética a juegos o webs interactivas sin depender de APIs de terceros.
- Co-residencia con otros modelos de voz: DualVoiceRuntime v6 permite alternar Sona-1 v3 y Verba-1 v3 en la misma pestaña con un suelo de memoria WASM fijo de 312 MiB, útil para comparar o combinar motores TTS.

## Benchmarks y rendimiento

| Métrica | Resultado | Condiciones |
|---|---|---|
| WER (whisper-base.en) | 2,18% | Suite abierta de 80 prompts (SONA-EXP-018) |
| UTMOS22 | 4,332 | Misma suite |
| WER streaming 60–110 palabras (4T) | 2,29% | SonaStreamingTextChunker a 50 tok/s |
| WER streaming 60–110 palabras (1T) | 2,74% | Igual |
| TTFA por cláusula (4T) | 90,2 ms | 6,4x frente a sin chunking |
| WER corpus 8 voces | 3,57% (media 3,17%, rango 0,00–8,86%) | Chromium 159, 4T WASM |
| TTFA medio 8 voces (4T) | 92,2 ms | RTFx 2,97x |
| Cambio de voz | 38,26 ms de media, 60,01 MiB liberados | 8/8 voces, 0 fugas |
| Barge-in AbortSignal | 0,64–0,98 ms (4T), 0,60–1,46 ms (1T) | 16/16 por debajo de 1,5 ms |
| Deriva de memoria en soak de 20 turnos | +0,00 MiB | 312 MiB WASM, 0 grows |

No se han publicado en la información disponible comparaciones directas con otros modelos TTS de referencia.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU mediante WebAssembly, sin GPU.
- Memoria: suelo de WASM de 312 MiB en DualVoiceRuntime v6; consumo medido de 613,77–684,18 MiB de heap en soaks de 20 turnos según hilo.
- GPU: no requiere GPU; funciona en cualquier CPU moderna con soporte SIMD en WASM.
- Cabe en equipos de consumo: sí, en portátiles y equipos de escritorio estándar; no se especifican requisitos mínimos de CPU.
- Despliegue: ONNX Runtime Web (onnxruntime-web) con WebAssembly y AudioWorklet; el paquete VPACK1 se sirve como recurso estático.
- Latencia y throughput: TTFA por cláusula de 73–114 ms y RTFx de 2,6–3,15x en 4T; en 1T, TTFA de 93,0 ms y RTFx de 2,60x en el soak de 20 turnos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Ejecución local en navegador | Disponibilidad |
|---|---|---|---|---|---|
| Sona-1 v3 | no disponible | no disponible | CC-BY-4.0 | Sí (WASM, CPU) | Hugging Face |
| kyutai/pocket-tts (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Verba-1 v3 | no disponible | no disponible | MIT | Sí (WASM, CPU) | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se declara ni se ha verificado soporte de castellano ni de otros idiomas.
- No se detallan sesgos conocidos del modelo base ni del proceso de cuantización; la evaluación de calidad se limita a WER y UTMOS sobre una suite de 80 prompts.
- La calidad de voz varía notablemente entre voces: el WER va de 0,00% (jean_compact) a 8,86% (hifitts_6097), por lo que la elección de voz afecta a la inteligibilidad.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero conviene verificar la licencia del modelo base kyutai/pocket-tts, que no se especifica en la información disponible.
- El modelo está optimizado para navegador; no se documentan rutas de despliegue en servidor (vLLM, TGI u otras) ni formatos alternativos a VPACK1.
- Los resultados de rendimiento proceden de Chromium 159 y de la suite propia del autor; no hay validación independiente en otros navegadores o plataformas.
- El modelo es exclusivamente TTS: no acepta audio de entrada ni realiza otras tareas.

## Enlaces

- Hugging Face: https://huggingface.co/yours-research/Sona-1
- Modelo base: https://huggingface.co/kyutai/pocket-tts
