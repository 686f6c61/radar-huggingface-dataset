# robinkrystufek/gemma-4-E4B-it-INT8-PLE-G5

## Resumen

Gemma 4 E4B IT INT8 PLE G5 es un paquete de inferencia cuantizado en INT8 del modelo Gemma 4 E4B IT de Google DeepMind, empaquetado por robinkrystufek para ejecutarse en la TPU del SoC Google Tensor G5 presente en dispositivos Pixel. No se trata de un modelo nuevo entrenado desde cero, sino de una distribucion optimizada del modelo base oficial, con pesos recompilados, tablas de busqueda y programas nativos para el runtime LiteRT-LM en Android arm64.

El paquete incluye dos variantes: una optimizada para el runtime companion del autor (bloques de prefill de 128 tokens, cache local cronologica de 640 slots para prefill y 576 para decode, soporte de chat con rolling window) y una compatible con el runtime upstream LiteRT-LM v0.20.2 con contexto fijo de 4096 tokens. Ambas usan los codigos INT8 firmados y las escalas FP32 de la proyeccion de embeddings por capa (PLE) compartida de Google.

Su relevancia radica en que demuestra inferencia de un modelo de la familia Gemma 4 en hardware movil de consumo, con decodificacion especulativa de tres tokens fijos (MTP) y ventana de atencion local de 512 posiciones sobre 4096 globales, alcanzando velocidades de decodificacion de hasta 15,57 tok/s en la TPU del Tensor G5 en pruebas con el runtime optimizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4 E4B), cuantizado INT8, con atencion local de 512 tokens y ventana global de 4096 |
| Parametros totales | no disponible (modelo base denominado E4B; el artefacto pesa 4,62 GB en la variante optimizada y 5,34 GB en la compatible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 posiciones globales; ventana de atencion local de 512 tokens; cache local de 640 slots (prefill) y 576 slots (decode) en la variante optimizada |
| Tipos de cuantizacion | INT8 con escalas FP32 en la proyeccion PLE; pesos empaquetados en formato .litertlm |
| Idiomas soportados | no disponible (la model card no detalla cobertura linguistica; el modelo base es Gemma 4, multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | .litertlm (LiteRT-LM), con programas nativos compilados para Android arm64 |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E4B IT de Google DeepMind, un transformer denso con atencion local de 512 tokens sobre una ventana global de 4096 posiciones. Este paquete no entrena el modelo: toma los pesos oficiales, los cuantiza a INT8 con los codigos firmados y escalas FP32 de la proyeccion de embeddings por capa (PLE) de Google, y los recompila para el runtime LiteRT-LM en la TPU del Tensor G5 mediante la libreria de despacho `libLiteRtDispatch_GoogleTensor.so`.

La innovacion tecnica principal es la decodificacion especulativa con prediccion multi-token (MTP) de tres tokens fijos, que acelera la generacion en la TPU. La variante optimizada emplea prefill en bloques de 128 tokens, cache local cronologico y soporte de rolling chat que reutiliza prefijos exactos de prompt y puede expulsar turnos completos antiguos. La variante compatible con upstream usa contexto fijo de 4096 tokens y el binario `litert_lm_advanced_main` compilado desde LiteRT-LM v0.20.2. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto en ingles en las pruebas documentadas (prompts de logica, termodinamica y prosa).
- Decodificacion greedy y decodificacion especulativa MTP de tres tokens fijos.
- Chat multi-turno con rolling window en la variante optimizada, con reutilizacion de prefijos y expulsion de turnos antiguos.
- Inferencia en dispositivo (on-device) en Android arm64 sobre TPU Tensor G5.
- Soporte de contexto de hasta 4096 tokens (variante compatible) y gestion de cache local en la variante optimizada.
- No se documentan en la informacion disponible capacidades de tool calling, vision, audio ni modo thinking explicitas para este paquete.

## Casos de uso

- Asistentes de texto on-device en Pixel: el paquete se ejecuta en la TPU del Tensor G5 con latencias de primer token de 0,31 a 0,42 s, adecuado para respuestas conversacionales sin conexion a la nube.
- Chat multi-turno con memoria rodante: la variante optimizada permite conversaciones de seis turnos reutilizando prefijos exactos, con tiempos medianos de finalizacion de 4,85 a 8,14 s en contexto.
- Procesamiento de texto local con privacidad: al ejecutarse en el dispositivo, los prompts no salen del telefono, util para notas, resumenes o correos personales.
- Pruebas de rendimiento de hardware movil: sirve como banco de pruebas para comparar la TPU del Tensor G5 frente a GPU OpenCL y frente a AICore Full Preview en tareas de generacion.
- Investigacion en cuantizacion INT8 y decodificacion especulativa: el paquete documenta paridad firmada entre modos de decodificacion (prompt, IDs de salida, cache, logits iniciales y digests de condicionamiento), lo que facilita estudios de reproducibilidad.
- Desarrollo de aplicaciones Android con LiteRT-LM: la variante compatible con upstream v0.20.2 permite integrar el modelo en pipelines existentes basados en el runtime oficial de Google.
- Evaluacion de calidad en tareas de razonamiento: la model card documenta un fixture de logica sin solucion, util para medir la tasa de deteccion de contradicciones del modelo.

## Benchmarks y rendimiento

Resultados en Pixel 10 Pro (Android 17, build CP3A.261005.005), medianas de tres conversaciones nuevas por prompt. Cada celda es decode tok/s / prefill o tasa de entrada tok/s / primer token o texto en segundos.

| Stack | Logica | Termodinamica | Prosa |
|---|---:|---:|---:|
| Tensor G5 TPU (runtime optimizado) | 15,57 / 680 / 0,39 | 12,14 / 529 / 0,42 | 10,69 / 567 / 0,42 |
| Tensor G5 TPU (compatible stock) | 11,28 / 540 / 0,31 | 7,37 / 455 / 0,36 | 7,83 / 496 / 0,36 |
| AICore Full Preview | 20,80 / ~547 / 0,76 | 16,55 / ~608 / 0,63 | 16,99 / ~632 / 0,99 |
| Referencia stock GPU | 13,02 / 226 / 0,62 | 8,90 / 195 / 0,65 | 8,95 / 213 / 0,65 |

En el panel de chat rodante de seis turnos del runtime optimizado, la mediana del primer texto no vacio fue de 1,52 a 1,54 s para respuestas en contexto y de 4,75 a 4,77 s cuando el runtime expulsaba un turno antiguo. La mediana de tiempo de finalizacion fue de 8,14 / 4,85 s en contexto y 11,41 / 8,67 s tras la expulsion, para greedy y MTP de tres tokens respectivamente. No se publican resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Dispositivo: telefono con SoC Google Tensor G5 (probado en Pixel 10 Pro con Android 17 build CP3A.261005.005).
- Almacenamiento: 4,62 GB para la variante optimizada y 5,34 GB para la compatible stock.
- Runtime: LiteRT-LM con la libreria de despacho `libLiteRtDispatch_GoogleTensor.so` y ejecutor Android arm64; la variante optimizada requiere el runtime companion del autor.
- No esta pensado para GPU de escritorio ni consumer: el artefacto es especifico de la TPU del Tensor G5 y no se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; decodificacion de 7,37 a 15,57 tok/s y prefill de 455 a 680 tok/s segun variante y prompt.
- ADB y Python 3.11+ en el host para el smoke test; se requiere autorizacion de depuracion USB en el telefono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decode tok/s (Logica) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Gemma 4 E4B IT INT8 PLE G5 (optimizado) | no disponible (E4B) | 4096 | 15,57 | Apache 2.0 | Hugging Face (este repo) |
| Gemma 4 E4B IT INT8 PLE G5 (stock) | no disponible (E4B) | 4096 | 11,28 | Apache 2.0 | Hugging Face (este repo) |
| Gemma 4 E4B IT litert-lm (referencia stock GPU) | no disponible (E4B) | no disponible | 13,02 | Apache 2.0 | litert-community en Hugging Face |
| AICore Full Preview (servicio) | no disponible | no disponible | 20,80 | propietaria (servicio Google) | integrado en Android |

## Limitaciones y advertencias

- El paquete es especifico del SoC Tensor G5 y del runtime LiteRT-LM; no es portable a otras GPU o TPU sin recompilacion.
- La variante compatible stock usa contexto fijo de 4096 tokens y no soporta rolling chat con expulsion de turnos.
- La model card advierte de que los paneles de evaluacion cubren una muestra pequena de texto en ingles y un solo modelo de Pixel; los resultados no son extrapolables a otros idiomas ni dispositivos.
- El fixture de logica no tiene solucion y ninguna de las completaciones muestreadas identifico correctamente la contradiccion, lo que sugiere limitaciones en razonamiento deductivo.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible; al derivar de Gemma 4, hereda los sesgos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede estar sujeto a terminos adicionales de Google que conviene revisar.
- El repo no tiene descargas ni likes y fue creado en diciembre de 2026; es un artefacto de autor individual, no una distribucion oficial de Google.
- La cobertura de idiomas no esta documentada; las pruebas se limitan a ingles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/robinkrystufek/gemma-4-E4B-it-INT8-PLE-G5
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Referencia stock litert-community: https://huggingface.co/litert-community/gemma-4-E4B-it-litert-lm/blob/main/gemma-4-E4B-it.litertlm
- Companion runtime (GitHub): https://github.com/robinkrystufek/tensor-g5-companion
- Release del companion: https://github.com/robinkrystufek/tensor-g5-companion/releases/tag/v0.1.0
- Release LiteRT-LM JNI: https://github.com/robinkrystufek/litert-lm-tensor-g5/releases/tag/v0.20.2-g5.1
- Fuente upstream LiteRT-LM v0.20.2: https://github.com/google-ai-edge/LiteRT-LM/tree/v0.20.2
- Configuracion NPU de LiteRT-LM: https://developers.google.com/edge/litert/next/litert_lm_npu
