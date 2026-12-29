# qnaug/Hojo-TTS-Light-V2-Vietnamese-Tiny

## Resumen

Hojo-TTS-Light-V2-Vietnamese-Tiny es una version cuantizada del modelo de sintesis de voz Hojo-TTS-Light-V2-Vietnamese, desarrollado por el usuario qnaug y publicado en Hugging Face. Se trata de un sistema de text-to-speech (TTS) con clonacion de voz zero-shot: es capaz de imitar la voz de un hablante a partir de unos pocos segundos de audio de referencia, sin necesidad de transcripcion del audio de muestra. El modelo lee texto en vietnamita, vietnamita con palabras en ingles e ingles, y genera audio a 24 kHz.

La relevancia de esta version Tiny radica en la compresion extrema: reduce el paquete original de 968 MB a 98,2 MB (aproximadamente 10 veces menos) almacenando los pesos a una media de 3,3 bits por peso, sin reentrenar ninguna red. El modelo emplea 235 millones de pesos efectivos repartidos en seis modulos (modelo de lenguaje, muestreador de frames, decoder de audio, encoder de audio, encoder de voz y reconocedor) y conserva una calidad muy cercana a la del paquete grande en terminos de WER y similitud de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS multi-modulo (LM + muestreador de frames + decoder de audio + encoder de audio + encoder de voz + reconocedor) |
| Parametros totales | 285 M en el paquete grande; 235 M de pesos conservados en el paquete Tiny |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (sintesis por frase; la referencia de voz se trunca a 8 segundos) |
| Tipos de cuantizacion | Cuantizacion empaquetada a ~3,3 bits por peso (rango 2,2 a 4,0 bits segun modulo); en ejecucion, 16 bits en GPU, 32 bits en CPU, con `hojo_rt` en 8 bits |
| Idiomas soportados | Vietnamita (vi) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo no es un transformer monolito, sino un pipeline de sintesis compuesto por seis subredes segun la tabla de tamano de la model card: un modelo de lenguaje con su tabla de tokens (86,8 M en el paquete grande, 76,7 M conservados), un muestreador de frames (73,6 M / 66,3 M), un decoder de audio (23,0 M / 23,0 M), un encoder de audio (42,6 M / 10,3 M), un encoder de voz (26,2 M / 26,2 M) y un reconocedor (32,8 M / 32,8 M). El paquete Tiny aplica cuantizacion empaquetada independiente por modulo, con bits por peso distintos: 3,5 para el LM, 3,3 para el muestreador, 4,0 para el decoder, 2,4 para el encoder de audio, 3,9 para el encoder de voz y 2,2 para el reconocedor.

No se reentreno ninguna red para producir la version Tiny: las redes son las mismas y solo se almacenan los pesos de forma comprimida (el redondeo convirtio unos 50 M de pesos en ceros). Para la generacion, el modelo usa un esquema de multiples lecturas con ruido distinto y verificacion cruzada: por defecto lee cada frase tres veces (nueve en frases de hasta ocho palabras en vietnamita o con palabras extranjeras), un reconocedor comprueba cada lectura contra el texto y el encoder de voz la compara con la referencia, y se devuelve una de las lecturas. El parametro `readings=1` reduce la latencia a costa de mas errores. El modelo tambien normaliza automaticamente numeros, fechas y unidades de medida a texto hablado en vietnamita.

## Capacidades

- Sintesis de voz a 24 kHz con clonacion zero-shot a partir de unos segundos de audio de referencia, sin transcripcion de la muestra.
- Lectura de texto en vietnamita, vietnamita con palabras en ingles e ingles.
- Normalizacion de numeros, fechas y unidades de medida a texto hablado.
- Voz por defecto sintetica incluida en el paquete, para uso sin referencia.
- Procesamiento por lotes de textos y referencias mediante `generate`.
- Generacion multi-lectura con verificacion automatica (reconocedor ASR + encoder de voz) para seleccionar la lectura mas fiable.
- Dos motores de inferencia: `hojo_tiny` (PyTorch puro) y `hojo_rt` (motor optimizado, requiere GPU NVIDIA o CPU con `g++` AVX2 / ARMv8.2).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente de sintesis de voz.

## Casos de uso

- Audiolibros y lectura de prensa en vietnamita: el modelo normaliza fechas y numeros automaticamente y las lecturas multiples con verificacion ASR reducen los errores de pronunciacion en frases largas, algo critico en narracion de texto continuo.
- Clonacion de voz para doblaje y locuciones: a partir de 8 segundos de referencia (tamano maximo usado por `generate`) se replica una voz concreta, con una similitud media de 73,2 en las cinco pruebas vietnamitas frente a 73,5 del paquete grande.
- Asistentes de voz en vietnamita para aplicaciones moviles o edge: el paquete de 98 MB puede cargarse en dispositivos con poca memoria y ejecutar en CPU mediante `hojo_rt`.
- Generacion masiva de avisos y notificaciones: en una Tesla T4, `hojo_rt` procesa 160 frases (625 s de audio) en 33 s frente a 96 s de `hojo_tiny`, lo que permite pipelines de audio a demanda por lotes.
- Contenido educativo y e-learning con terminos medicos y palabras en ingles: el modelo cubre explicitamente frases vietnamitas con terminos medicos (WER 3,33%) y con palabras inglesas cotidianas (WER 1,64%).
- Integracion en pipelines TTS multilingues (vi/en): permite generar la misma locucion en vietnamita e ingles con la misma voz de referencia, con WER medio de 2,05% y 1,19% en los dos conjuntos de ingles.
- Prototipado e investigacion sobre cuantizacion de TTS: al mantener las redes intactas y solo comprimir pesos, sirve para estudiar el impacto de la cuantizacion a ~3,3 bits por peso con verificacion ASR.

## Benchmarks y rendimiento

Las medidas son del autor, obtenidas con las herramientas del Open TTS Leaderboard (Qwen3-ASR-1.7B para WER y WavLM-Large con ECAPA-TDNN para similitud de voz), y no son resultados oficiales del leaderboard:

| Conjunto de prueba | Frases | WER paquete grande | WER paquete Tiny | SIM paquete grande | SIM paquete Tiny |
|---|---:|---:|---:|---:|---:|
| Vietnamita, voces de referencia sinteticas | 200 | 1,23% | 1,15% | 84,3 | 83,9 |
| Vietnamita, voces de referencia humanas | 72 | 1,99% | 1,81% | 76,5 | 76,3 |
| Vietnamita, frases cortas (2 a 8 palabras) | 30 | 0,00% | 1,16% | 57,8 | 57,9 |
| Vietnamita con palabras inglesas cotidianas | 60 | 1,68% | 1,64% | 71,0 | 70,7 |
| Vietnamita con terminos medicos | 60 | 3,21% | 3,33% | 77,7 | 77,4 |
| Ingles, conjunto 1 | 48 | 1,95% | 2,05% | 59,3 | 58,9 |
| Ingles, conjunto 2 | 141 | 1,21% | 1,19% | 57,1 | 56,5 |
| Media de los 5 conjuntos vietnamitas | 422 | 1,62% | 1,82% | 73,5 | 73,2 |

Diferencia respecto al paquete grande: +0,20 puntos de WER en vietnamita (IC 95%: -0,08 a +0,49) y +0,04 en ingles (IC 95%: -0,05 a +0,16); similitud de voz de -0,4 (IC 95%: -0,5 a -0,2); naturalidad segun UTMOSv2 de +0,02 sobre una escala de 1 a 5 (IC 95%: +0,01 a +0,03). Whisper large-v3, un segundo reconocedor no implicado en la comprobacion previa, da -0,17 puntos en vietnamita y +0,07 en ingles. En el conjunto de desarrollo de 1.039 frases, el WER medio de `hojo_tiny` es 2,00% en vietnamita y 1,51% en ingles; el de `hojo_rt`, 2,20% y 1,54%.

## Requisitos de hardware

- Memoria en ejecucion: los pesos ocupan 16 bits en GPU y 32 bits en CPU; `hojo_rt` mantiene la mayoria en 8 bits en CPU. Con 235 M de pesos conservados, la inferencia completa cabe en cualquier GPU de gama media y en CPUs modernas.
- GPU probadas por el autor: Tesla T4 (160 frases, 625 s de audio, en 96 s con `hojo_tiny` y 33 s con `hojo_rt`, con 32 frases por llamada).
- CPU probadas por el autor: ARM Neoverse-N1 y x86 Xeon, siempre sobre Linux; `hojo_rt` requiere `g++` y ARMv8.2 o x86 con AVX2.
- Cabe holgadamente en GPU de consumo (RTX 3090, RTX 4090, RTX 4060) y en muchas GPU integradas o Apple Silicon mediante ejecucion en CPU.
- Opciones de despliegue: `hojo_tiny` (PyTorch puro con torch, torchaudio, sentencepiece, safetensors, soundfile y huggingface_hub) y `hojo_rt` (motor optimizado con la misma API). No hay soporte nativo de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje, sino un pipeline TTS con modulos propios.
- Latencia y throughput: en T4 con `hojo_rt`, 160 frases (625 s de audio) generadas en 33 s, lo que da una velocidad cercana a 19 veces tiempo real con multiples lecturas; con `readings=1` la generacion es mas rapida pero mas propensa a errores.
- El mismo seed produce lecturas distintas en `hojo_tiny` y `hojo_rt`, por lo que conviene fijar el motor en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / referencia | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hojo-TTS-Light-V2-Vietnamese-Tiny (este) | 235 M conservados (empaquetado a 3,3 bits, 98,2 MB) | Referencia de voz hasta 8 s; sintesis por frase | vi, en | Apache 2.0 | Hugging Face |
| Hojo-TTS-Light-V2-Vietnamese (base) | 285 M (968 MB) | Referencia de voz hasta 8 s; sintesis por frase | vi, en | Apache 2.0 | Hugging Face |
| Otros modelos TTS zero-shot en vietnamita | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de terceros en la informacion proporcionada para establecer una comparativa con modelos de la misma categoria; la unica comparacion cuantitativa disponible es frente al paquete grande de la misma familia, resumida en la seccion de benchmarks.

## Limitaciones y advertencias

- La cuantizacion empeora el rendimiento en frases cortas de vietnamita (2 a 8 palabras): WER medio de 1,16% frente a 0,00% del paquete grande.
- El redondeo de la cuantizacion convirtio aproximadamente 50 M de pesos en ceros, lo que reduce la capacidad efectiva frente al modelo base.
- El parametro que muestra la pagina del Hub (95,9 M) cuenta bytes empaquetados, no pesos reales: no debe usarse como referencia de tamano.
- El modelo sintetiza por frase y no gestiona contextos largos de discurso; la coherencia prosodica mas alla de una frase no esta garantizada.
- Las pruebas de similitud de voz con frases cortas arrojan valores bajos (57,8 en el paquete grande), por lo que la clonacion es menos fiable en locuciones muy breves.
- El mecanismo de lectura multiple y verificacion depende de un reconocedor interno (32,8 M) cuantizado a 2,2 bits, que puede descartar lecturas correctas en casos ambiguos.
- `hojo_tiny` y `hojo_rt` producen resultados distintos para el mismo seed; no son intercambiables en pipelines con tests deterministas.
- `hojo_rt` no esta probado en Windows ni macOS segun la model card; el autor solo reporta ejecucion en Linux.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias: al ser un modelo cuantizado a partir de un modelo base, los sesgos prosodicos y de pronunciacion del modelo original se heredan sin cambios.
- No hay datos de sesgos por acento o genero en la informacion disponible; las voces de referencia humanas presentan peor WER (1,81%) que las sinteticas (1,15%), lo que sugiere sensibilidad a la calidad de la referencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qnaug/Hojo-TTS-Light-V2-Vietnamese-Tiny
- Modelo base: https://huggingface.co/qnaug/Hojo-TTS-Light-V2-Vietnamese
- Descripcion del motor `hojo_rt`: https://huggingface.co/qnaug/Hojo-TTS-Light-V2-Vietnamese/blob/main/hojo_rt/README.md
- Open TTS Leaderboard: https://github.com/huggingface/open-tts-leaderboard
- UTMOSv2: https://github.com/sarulab-speech/UTMOSv2
- Referencia arXiv 2210.17323: https://arxiv.org/abs/2210.17323
- Referencia arXiv 2505.22988: https://arxiv.org/abs/2505.22988
