# sorryhyun/stem-fission-v1-large-int8-gptq

## Resumen

Stem Fission v1-Large int8 GPTQ (ConvRot) es una adaptacion no oficial de los separadores de fuentes musicales de `facebook/stem-fission` (`v1-Large`, revision `ae009a93ae9a4eeecc05568b55ce9f13056ca335`) creada por sorryhyun. El paquete cuantiza en int8 mediante GPTQ 144 capas lineales (`qkv`, `fc1` y `fc2` de los 48 bloques transformer) de los tres separadores upstream (vocals, drums y bass), lo que representa 138M de los 194M parametros de cada separador.

El problema que aborda es el coste computacional y de memoria de la separacion de fuentes musicales en inferencia: el modelo original separa stems (voz, bateria, bajo y "other") a partir de audio, y esta version busca acelerar la inferencia en W8A8 sin degradar demasiado la fidelidad respecto al modelo en fp16. No contiene todos los pesos: las bias, el resto de pesos de los separadores, el encoder de audio y el modelo de dereverb siguen residiendo en los checkpoints originales, de modo que no sustituye al modelo base sino que se combina con el.

Es relevante ahora como ejemplo practico de cuantizacion con rotaciones Hadamard (ConvRot): los pesos se rotan con una Hadamard regular de tamano 256 aplicada por grupos de 256 canales de entrada, y las activaciones deben rotarse de forma coherente antes del matmul. La licencia es MIT, igual que los pesos de Stem Fission liberados por Meta, pero la adaptacion es no oficial y no cuenta con el respaldo de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de separacion de fuentes (upstream `facebook/stem-fission`); el archivo solo contiene lineales transformer cuantizados |
| Parametros totales | 138M cuantizados en este archivo de los 194M parametros de cada separador (tres separadores: vocals, drums, bass) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 int8 GPTQ (act-order, block size 128, damping 0.01), pesos con escala por canal de salida y rotacion Hadamard de 256 aplicada por grupos de 256 canales de entrada |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`stem_fission_v1_large_int8_gptq.safetensors`) |

Otras especificaciones relevantes: las claves siguen el patron `{stem}.{i}.{axis}.qkv.weight`, `{stem}.{i}.{axis}.fc1.weight` y `{stem}.{i}.{axis}.fc2.weight`, con `{stem}` en `vocals`, `drums`, `bass`; `{i}` de 0 a 7; y `{axis}` en `time` o `band`. Las formas son `qkv.weight` [1536, 512], `fc1.weight` [2048, 512] y `fc2.weight` [512, 2048], todas en int8, con una escala `_scale` en float32 de forma [out]. El peso real se reconstruye como `weight * weight_scale[:, None]`.

## Arquitectura y entrenamiento

El modelo base es un sistema de separacion de fuentes musicales de Meta, con tres separadores independientes (vocals, drums, bass) basados en una arquitectura transformer con lineales de atencion y feed-forward organizados en bloques por eje temporal y de banda. Esta adaptacion cuantiza unicamente las lineas `qkv`, `fc1` y `fc2` de 48 bloques transformer (144 lineas en total). Las lineas `out` de las atenciones se dejan fuera porque en int8 no ahorraban tiempo.

La cuantizacion sigue un procedimiento GPTQ (act-order, block size 128, damping 0.01) realizado en el espacio rotado. La rotacion es una Hadamard regular de tamano 256 de la libreria `sorryhyun/comfy-kitchen` (`0.2.43+anima.5`), aplicada por grupos de 256 canales de entrada; las activaciones se rotan como `x h` por grupo antes del matmul. La escala por fila se mantiene en `absmax / 127` de round-to-nearest, de modo que solo cambian las decisiones de redondeo. La calibracion uso 30 segmentos de 8 segundos de 5 canciones procesadas por la via fp16 con una pasada de refinamiento (configuracion `medium` de upstream); los Hessians no fueron secuenciales y se recogieron en una sola pasada sin int8.

El objetivo de cuantizacion es el operador `int8_linear` de `sorryhyun/comfy-kitchen` `0.2.43+anima.5`, con pesos por canal de salida y activaciones rotadas y cuantizadas por token en tiempo de ejecucion. La model card no detalla el entrenamiento original del modelo base (tokens, composicion del dataset ni uso de RLHF/DPO), por lo que esos datos quedan como no disponibles.

## Capacidades

- Separacion de fuentes musicales en cuatro stems: vocals, drums, bass y "other".
- Procesamiento de audio en bloques de 8 segundos, con una pasada de refinamiento del flujo de separacion.
- Combinacion con el modelo base `facebook/stem-fission`: este archivo aporta solo las lineas cuantizadas, mientras que bias, resto de pesos, encoder de audio y dereverb provienen de los checkpoints originales.
- Ejecucion acelerada en W8A8 en GPU con FlashAttention y compilacion, con reduccion del tiempo de inferencia respecto a fp16.
- No incorpora capacidades de texto, vision, tool calling ni agentes: es exclusivamente un pipeline `audio-to-audio`.
- El modelo de dereverb no esta cuantizado y se usa tal cual comes del modelo base.

## Casos de uso

- Produccion musical y karaoke: separar la voz del acompanamiento para generar pistas instrumentales o vocales a partir de mezclas estandar, usando el separador de vocals cuantizado para reducir latencia en procesamiento por lotes.
- Remezcla y remasterizacion: extraer bateria, bajo y "other" por separado para aplicar EQ, compresion o reedicion independiente por stem antes de recomponer la mezcla.
- Herramientas de DJ y mashups: obtencion de stems en tiempo casi real sobre GPU consumer para mezclar acapellas con pistas instrumentales en aplicaciones interactivas.
- Analisis musical e investigacion: transcripcion asistida y estudios de composicion que requieren isolamentos por instrumento, aprovechando la reduccion de memoria y tiempo de inferencia del modelo int8.
- Sistemas de audio en produccion con restricciones de VRAM: despliegue en servidores con GPU de gama media donde el modelo fp16 completo no cabe con holgura, combinando este archivo con los pesos restantes del modelo base.
- Educacion y prototipado: referencia practica de cuantizacion GPTQ con rotaciones Hadamard (ConvRot) para desarrolladores que quieran aplicar la tecnica a sus propios modelos de audio.

## Benchmarks y rendimiento

La model card reporta la SNR de los stems frente a una pasada en fp32 (media y peor caso) sobre 34 segmentos de 8 segundos de 7 canciones, con una pasada de refinamiento y sin solapamiento con las secciones de calibracion. Esta metrica mide la distancia respecto al modelo sin cuantizar, no la calidad de separacion.

| Variante | Vocals (media / peor) | Drums (media / peor) | Bass (media / peor) | Other (media / peor) |
|---|---|---|---|---|
| fp16, sin int8 | 64.1 / 54.0 | 64.6 / 50.5 | 62.0 / 29.8 | 57.7 / 37.6 |
| W8A8, pesos round-to-nearest | 46.4 / 41.7 | 49.2 / 34.6 | 47.4 / 33.1 | 42.2 / 24.5 |
| W8A8, pesos GPTQ de esta ficha | 50.6 / 47.2 | 52.0 / 39.8 | 49.9 / 24.5 | 45.3 / 27.6 |

GPTQ mejora en 3.08 ± 0.26 dB respecto a round-to-nearest (media de los stems; 32 de 34 segmentos mejores). Dos de las siete canciones no se usaron para calibracion: una gana 2.90 ± 0.28 dB y la otra 1.43 ± 1.66 dB sobre cinco segmentos cada una. El peor segmento de bajo corresponde a tunnico punto donde GPTQ es claramente peor (24.5 dB), aunque incluso en fp16 la diferencia con fp32 es de unos 30 dB.

Velocidad en una RTX 5070 Ti, compilado y con FlashAttention: aproximadamente 0.93 s para un bloque de 8 s de los tres separadores, frente a unos 1.24 s en fp16. El pico de VRAM apenas cambia.

## Requisitos de hardware

- VRAM estimada: el archivo cuantizado ocupa unos 0.1 GB; el modelo completo requiere ademas las bias, el resto de pesos, el encoder de audio y el dereverb del modelo base, no cuantizados. La model card no da una cifra concreta de VRAM total.
- GPU recomendadas: los tiempos reportados se han medido en una RTX 5070 Ti con compilacion y FlashAttention; por el tamano de los separadores (194M parametros cada uno, 138M cuantizados) cabe con holgura en GPU consumer de gama media y alta.
- Caber en GPU consumer: si; el punto de partida del autor es una RTX 5070 Ti. No se reportan pruebas en GPU mas pequenas.
- Opciones de despliegue: el operador objetivo es `int8_linear` de `sorryhyun/comfy-kitchen` `0.2.43+anima.5`, que implicita la carga del archivo dentro de ese ecosistema; la model card no menciona vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: unos 0.93 s por bloque de 8 s para los tres separadores en int8 frente a unos 1.24 s en fp16 sobre RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Licencia | Calidad (SNR media frente a fp32, vocals / drums / bass / other) |
|---|---|---|---|---|
| Stem Fission v1-Large fp16 (modelo base) | 194M por separador | fp16 | MIT | 64.1 / 64.6 / 62.0 / 57.7 |
| Stem Fission v1-Large W8A8 round-to-nearest | 194M por separador | W8A8 int8 RTN | MIT | 46.4 / 49.2 / 47.4 / 42.2 |
| Esta ficha (W8A8 GPTQ ConvRot) | 138M cuantizados de 194M por separador | W8A8 int8 GPTQ + Hadamard | MIT (adaptacion no oficial) | 50.6 / 52.0 / 49.9 / 45.3 |
| Otros modelos de separacion de fuentes | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a variantes del propio modelo base porque la informacion disponibles no incluye datos de modelos de separacion de referencia alternativos. No se dispone de resultados de benchmarks externos (como SDR en datasets publicos de separacion de fuentes) para comparar con otros sistemas.

## Limitaciones y advertencias

- Es una adaptacion no oficial y no cuenta con el respaldo ni la aprobacion de Meta.
- No es un modelo autocontenido: sin el resto de pesos del modelo base `facebook/stem-fission` (bias, lineas `out`, encoder de audio, dereverb) no puede ejecutarse.
- La SNR reportada mide la fidelidad respecto al modelo sin cuantizar, no la calidad de separacion frente a audio de referencia; no sustituye una evaluacion con SDR.
- El peor caso de bajo (24.5 dB) es claramente inferior al de round-to-nearest y al de fp16; conviene validar el caso de uso antes de desplegarlo en produccion con material similar.
- El espesor y la calidad pueden degradarse en canciones fuera de la distribucion de calibracion (dos canciones de prueba no se usaron en calibracion y mostraron ganancias variables).
- El modelo de dereverb no esta cuantizado, por lo que el ahorro de tiempo no necesariamente escala con el pipeline completo que lo incluya.
- La integracion con `sorryhyun/comfy-kitchen` fija una dependencia con version concreta (`0.2.43+anima.5`) y exige aplicar correcamente la rotacion Hadamard a las activaciones; un uso incorrecto de las claves o escalas produce resultados incorrectos.
- Licencia MIT: permite uso comercial, pero al derivar del modelo base conviene revisar las condiciones de las dependencias upstream (encoder de audio derivado de PupuM2D).
- No hay datos sobre sesgos, idiomas ni limitaciones de contexto porque el modelo es de audio y la model card no los documenta.

## Enlaces

- Hugging Face de esta ficha: https://huggingface.co/sorryhyun/stem-fission-v1-large-int8-gptq
- Modelo base: https://huggingface.co/facebook/stem-fission
- Retosiduales de proprios stem-fission: https://huggingface.co/facebook/stem-fission
- Repositorio comfy-kitchen (operador y rotacion Hadamard): https://github.com/sorryhyun/comfy-kitchen
- Referencia upstream de PupuM2D (encoder de audio): no disponible
- Paper o blog de Stem Fission: no disponible
