# SABAROsk/Drama3-Small-ASMR-GGUF

## Resumen

Drama3-Small-ASMR es un modelo de síntesis de voz (text-to-speech) en japonés derivado de Fish Audio Drama 3, en su variante pequeña para japonés, al que se le ha aplicado un ajuste fino (finetune) mediante diferencias de pesos para orientar la voz hacia un susurro femenino cercano, de estilo ASMR. Lo publica el usuario SABAROsk en Hugging Face y se distribuye exclusivamente como pesos en formato GGUF, sin incluir el runtime ni las herramientas de generación y masterización del autor.

El modelo parte del checkpoint StudioYebisu-ship-it/Drama-3-Japanese-speech-cpp-gguf, un GGUF cuantizado de la versión pequeña japonesa de Drama 3, y le añade un delta entrenado sobre las últimas capas del modelo de lenguaje y sobre las proyecciones del decodificador de audio. El resultado es un fichero de 11.095.434.592 bytes (10,33 GiB) con precisión mixta: 120 tensores IQ3_XXS, 235 Q8_0, 394 F16 y 631 F32, sobre un total de 1.380 tensores.

Es relevante porque demuestra que es posible especializar un TTS japonés de tamaño pequeño hacia un estilo vocal muy concreto (susurro ASMR) modificando solo 116 proyecciones y manteniendo el resto de los pesos del modelo base, con un coste de VRAM que cabe en una GPU de consumo medio-alto. La licencia es la Fish Audio Community License 1.0, no una licencia de código abierto estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Fish Audio Drama 3 (variante pequeña japonesa); mezcla de expertos en las capas del modelo de lenguaje más decodificador de audio, según los tensores IQ3_XXS enrutados presentes en el GGUF |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base emplea enrutamiento por expertos, pero no se publica el recuento de parámetros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta en un único GGUF: IQ3_XXS (120 tensores), Q8_0 (235), F16 (394), F32 (631); el sufijo `-f16` del nombre alude al tipo de guardado de las 116 proyecciones actualizadas, no a la precisión global |
| Idiomas soportados | Japonés (ja) |
| Licencia | Fish Audio Community License 1.0 |
| Formato de pesos | GGUF (`model/drama3-small-asmr-f16.gguf`, 11.095.434.592 B, SHA-256 `7840d511299749300d2e17d852a41e99882bddef2010ea3be94cfea121208556`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del GGUF japonés pequeño de Drama 3. El autor actualiza 116 proyecciones: parte de las últimas ocho capas del modelo de lenguaje y las proyecciones del decodificador de audio. En el modelo base esas proyecciones estaban guardadas como Q8_0 (104 tensores) y F32 (12); tras el ajuste pasan a F16. Los pesos de los expertos seleccionados por enrutamiento se mantienen en IQ3_XXS, idénticos al modelo base. El fichero resultante pesa 1,06 GiB más que el base (9,28 GiB), y la comprobación del autor confirma que la cabecera del GGUF coincide con el desglose de tipos y que la posición del último byte de los tensores cuadra con el tamaño declarado.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí se indica que el material de entrenamiento consta de 90 textos y que, al comparar las 12 frases originales de la evaluación con esos 90 textos, no se encontró solapamiento. El objetivo del ajuste es que el modelo lea texto japonés con una voz femenina susurrada, cercana al oído, sin incluir el runtime ni las herramientas de generación y masterización del autor.

## Capacidades

- Síntesis de voz en japonés a partir de texto plano, con salida de audio.
- Estilo vocal especializado: susurro femenino cercano, orientado a contenido ASMR.
- Generación con referencia de voz opcional: el autor recomienda pasar un ancla de voz (un audio corto generado por el propio modelo) para mantener la coherencia tímbrica a lo largo de un guion; en sus pruebas, el uso del ancla redujo las terminaciones cortadas confirmadas por el clasificador automático (3/96 frente a 10/96 del modelo base).
- Lectura de guiones de varias líneas manteniendo una misma voz entre líneas cuando se proporciona el ancla.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada (reconocimiento) ni multilingüismo: el modelo es exclusivamente TTS japonés.
- No se menciona un modo de razonamiento ni etiquetas think en la model card.

## Casos de uso

- Producción de contenido ASMR en japonés: el modelo genera directamente lecturas susurradas de guiones, lo que permite crear pistas de audio para canales de relajación, meditación o susurros sin grabación humana, con un coste de inferencia que cabe en una GPU de 16 GB.
- Audiolibros y ficción sonora en japonés: con el ancla de voz se mantiene el mismo timbre a lo largo de un guion de varias líneas, lo que facilita narrar capítulos completos con coherencia vocal.
- Doblaje y localización de contenido japonés: sustitución de voces en vídeos o podcasts por una voz susurrada sintética, útil para versiones alternativas o contenido de nicho.
- Prototipado rápido de personajes de voz: al ser un GGUF de 10,33 GiB, se puede desplegar en local para iterar sobre guiones y estilos antes de invertir en grabaciones profesionales.
- Contenido de relajación y mindfulness: generación de pistas largas de susurros en japonés para aplicaciones de meditación o sueño, aprovechando el estilo vocal especializado del ajuste.
- Investigación en TTS y ajuste fino: sirve como caso de estudio de especialización de un TTS pequeño mediante deltas en proyecciones concretas, con métricas de degradación (tasas de colapso) publicadas por el autor.
- Generación de material de entrenamiento sintético para ASR japonés: las muestras susurradas pueden usarse para aumentar datasets de reconocimiento de voz en condiciones de baja energía, aunque con las cautelas sobre calidad que se indican más abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MOS, WER, MMLU, etc.) en la información disponible. El autor sí publica mediciones propias de velocidad, VRAM y tasa de colapso realizadas el 2026-12-04 en una Tesla T4 de Colab (15.360 MiB de VRAM, driver 580.82.07) con `audio.cpp` v0.9.6 (CUDA).

| Métrica (T4, audio.cpp v0.9.6) | GGUF distribuido | Modelo base |
|---|---|---|
| Tiempo de arranque (mediana [rango]) | 47,801 s [47,546–48,057] (2 medidas) | 44,556 s [43,051–46,060] (2 medidas) |
| Pico de VRAM al arrancar | 9.675 MiB | 8.593 MiB |
| Pico de VRAM durante la petición | 12.167 MiB | 11.013 MiB |
| RTFx, sin referencia, texto normal | 0,685 [0,529–0,760] (24) | 0,727 [0,600–0,844] (24) |
| RTFx, sin referencia, texto con «…» inicial | 0,707 [0,586–0,768] (24) | 0,713 [0,474–0,819] (24) |
| RTFx, con ancla de voz, texto normal | 0,474 [0,250–0,614] (24) | 0,502 [0,233–0,650] (24) |
| RTFx, con ancla de voz, texto con «…» inicial | 0,513 [0,308–0,650] (23) | 0,515 [0,137–0,664] (24) |

RTFx se define como duración del audio dividida entre el tiempo desde el envío de la petición HTTP hasta la recepción completa del cuerpo de la respuesta; un valor inferior a 1 indica que la generación es más lenta que el tiempo real. Las respuestas no son en streaming, por lo que no se midió el tiempo hasta el primer audio.

Tasas de colapso (192 generaciones: 12 textos × con y sin «…» inicial × seeds 17 y 53; transcripción con faster-whisper 1.2.1 y large-v3-turbo):

| Modelo | Referencia | Texto | Colapsos confirmados | Sin audio | Casi silencio | Límite alcanzado | Corte confirmado | Corte dudoso |
|---|---|---|---:|---:|---:|---:|---:|---:|
| GGUF distribuido | Ninguna | Normal | 4/24 | 0/24 | 3/24 | 0/24 | 1/24 | 2/24 |
| GGUF distribuido | Ninguna | «…» inicial | 4/24 | 0/24 | 3/24 | 0/24 | 1/24 | 4/24 |
| GGUF distribuido | Ancla de voz | Normal | 2/24 | 0/24 | 1/24 | 0/24 | 1/24 | 2/24 |
| GGUF distribuido | Ancla de voz | «…» inicial | 4/24 | 1/24 | 2/24 | 1/24 | 0/24 | 2/24 |
| Base | Ninguna | Normal | 1/24 | 0/24 | 0/24 | 0/24 | 1/24 | 2/24 |
| Base | Ninguna | «…» inicial | 4/24 | 0/24 | 2/24 | 0/24 | 2/24 | 1/24 |
| Base | Ancla de voz | Normal | 2/24 | 0/24 | 0/24 | 0/24 | 2/24 | 2/24 |
| Base | Ancla de voz | «…» inicial | 8/24 | 0/24 | 3/24 | 0/24 | 5/24 | 1/24 |

El total de colapsos confirmados fue de 14/96 en el GGUF distribuido y 15/96 en el base, sin diferencia estadísticamente apreciable según el autor. El ruido de banda ancha quedó sin clasificar y su frecuencia no se puede deducir de la tabla. El límite de generación fue de 350 frames. El autor advierte que la sensibilidad y especificidad reales del clasificador automático de colapso no están verificadas.

## Requisitos de hardware

- VRAM medida en inferencia con `audio.cpp` v0.9.6 en CUDA: pico de 12.167 MiB durante la petición en una T4 (15.360 MiB), y 9.675 MiB en el arranque. El propio autor indica que son valores observados, no mínimos garantizados.
- GPU recomendadas: Tesla T4 (16 GB) validada por el autor; por el uso de VRAM, encajan también RTX 4080/4090 (16–24 GB), L4 (24 GB), A10G (24 GB) y A100/H100 si se busca mayor throughput. No se han publicado mediciones en estas GPU.
- GPU de consumo: cabe en tarjetas de 16 GB o más. En tarjetas de 12 GB el pico medido de 12,2 GB deja poco margen y no está verificado; en 8 GB no cabe con esta cuantización.
- Opciones de despliegue: el autor valida `audio.cpp` v0.9.6 en modo servidor con backend CUDA. No se documentan otros runtimes (llama.cpp, Ollama, vLLM, TGI) para este GGUF; dado que el modelo incluye decodificador de audio, no es un GGUF estándar de llama.cpp.
- Latencia y throughput: RTFx mediano de 0,685 sin ancla y 0,474 con ancla en T4, es decir, entre un 46 % y un 69 % de la velocidad en tiempo real. El arranque tarda unos 48 s. No se midió TTFA por usar respuestas sin streaming.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Drama3-Small-ASMR-GGUF | no disponible | no disponible | ja | Fish Audio Community License 1.0 | GGUF (precisión mixta) | Ajuste fino de estilo ASMR; 12,2 GB de VRAM en T4; RTFx ≈ 0,69 sin ancla |
| Drama-3-Japanese-speech-cpp-gguf (base) | no disponible | no disponible | ja | Fish Audio Community License 1.0 (según el modelo derivado) | GGUF | 9,28 GiB; RTFx ≈ 0,73; 15/96 colapsos confirmados en la evaluación del autor |
| Fish Audio Drama 3 (original) | no disponible | no disponible | multilingüe según el producto original | Fish Audio Community License 1.0 | no disponible en esta información | Modelo comercial de Fish Audio del que derivan ambos GGUF; no se dispone de especificaciones verificadas en la información proporcionada |

No se dispone de datos de benchmarks comparativos con otras familias TTS (XTTS, StyleTTS 2, Bark, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Solo japonés: no hay soporte multilingüe documentado; el texto de entrada debe ser japonés.
- Tasa de colapso no despreciable: entre 1/24 y 8/24 generaciones con colapso confirmado según configuración, incluyendo casos de casi silencio, cortes confirmados y límite de frames alcanzado. El propio autor señala que el clasificador automático no está validado en sensibilidad y especificidad.
- El estilo ASMR no se evaluó mediante escucha en la medición de colapso; la calidad subjetiva del susurro no está cuantificada.
- Licencia restrictiva: Fish Audio Community License 1.0 no es una licencia de código abierto; el uso comercial está sujeto a los términos del fichero LICENSE incluido, que no se detallan en la información disponible. Es imprescindible revisarlos antes de un despliegue en producción.
- El repositorio contiene solo pesos: no incluye runtime, herramientas de generación ni utilidades de masterización; hay que aportar el stack de inferencia (audio.cpp) por separado.
- El sufijo `-f16` puede inducir a error: no indica que todo el modelo esté en F16, sino solo las 116 proyecciones actualizadas; el resto mantiene IQ3_XXS, Q8_0 y F32.
- Riesgo de alucinación y artefactos acústicos: ruido de banda ancha sin clasificar en la evaluación, cortes dudosos (hasta 4/24 en algunas configuraciones) y posible pérdida de contenido al final de las frases.
- VRAM ajustada en GPUs de 12 GB y arranque lento (~48 s), poco adecuado para servicios con requisitos estrictos de latencia o de arranque en frío.
- Sin datos publicados sobre sesgos vocales, contexto máximo ni comportamiento fuera del dominio de susurro; el ajuste puede degradar otros estilos de locución del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SABAROsk/Drama3-Small-ASMR-GGUF
- Modelo base: https://huggingface.co/StudioYebisu-ship-it/Drama-3-Japanese-speech-cpp-gguf
- Licencia Fish Audio Community License 1.0: https://huggingface.co/SABAROsk/Drama3-Small-ASMR-GGUF/blob/main/LICENSE
- Muestras de audio del autor (rutas relativas al repo): `samples/before_01.flac` a `samples/before_05.flac`, `samples/after_01.flac` a `samples/after_05.flac`, `samples/script_default.flac`, `samples/script_voice_none.flac`, `samples/voice_anchor.flac`
- Runtime empleado en las mediciones: `audio.cpp` v0.9.6 (no se proporciona URL en la información disponible)
- Fish Audio (producto Drama 3): no se proporciona URL en la información disponible
