# SDIDSA/lyric-studio-models

## Resumen

Lyric Studio models es una coleccion de cuatro artefactos de audio publicados por SDIDSA en Hugging Face, pensados para ejecutarse en el dispositivo (on-device) dentro de la aplicacion Android Lyric Studio. El repositorio no contiene un modelo de lenguaje, sino dos modelos de separacion de fuentes vocales (formato ONNX y TFLite) y dos variantes de un modelo de alineamiento forzado de letras derivado de wav2vec2. La app descarga estos ficheros en el primer uso y verifica su tamano y su hash SHA-256 antes de cargarlos.

El modelo de separacion se basa en UVR-MDX-NET `UVR_MDXNET_9482` del proyecto Ultimate Vocal Remover, opera a 44,1 kHz en estereo y procesa la senal en fragmentos de 6 segundos. El modelo de sincronizacion parte de `facebook/wav2vec2-base-960h` y produce, para cada ventana de 20 ms de voz aislada, probabilidades por letra que permiten alinear la letra escrita con el audio.

La relevancia practica esta en el despliegue movil: las conversiones a TFLite con delegado GPU (LiteRT) permiten ejecutar separacion y alineamiento sin conexion, con pesos de 16 bits y salvaguardas numericas explicitas para evitar desbordamientos en la convolucion posicional agrupada. El repositorio ocupa 0,9 GB y se distribuye bajo licencia MIT, aunque los componentes derivados conservan las licencias de sus fuentes (MIT para el modelo vocal, Apache-2.0 para wav2vec2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MDX-Net (separacion de fuentes) y wav2vec2-base (alineamiento forzado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventanas de audio de 6 s (separacion) y 30 s (alineamiento) |
| Tipos de cuantizacion | FP32 (ONNX), INT8 (sync_int8.onnx), FP16 con pesos de 16 bits (TFLite) |
| Idiomas soportados | no disponible (el alineamiento hereda el comportamiento de wav2vec2-base-960h, entrenado sobre ingles) |
| Licencia | MIT (repositorio); modelo vocal MIT; modelo de sincronizacion Apache-2.0 |
| Formato de pesos | ONNX y TFLite (LiteRT) |

## Arquitectura y entrenamiento

El componente de separacion es una red MDX-Net (familia UVR-MDX-NET) que trabaja sobre espectrogramas estereo a 44,1 kHz y devuelve la pista vocal aislada. La variante ONNX se ejecuta en CPU con ONNX Runtime; la variante TFLite se obtuvo con onnx2tf y declara entradas `[1, 4, 2048, 256]` y salidas `[1, 2048, 256, 4]`, lo que refleja el formato de tensor esperado por el delegado GPU de LiteRT.

El componente de sincronizacion deriva de `facebook/wav2vec2-base-960h`, un transformer convolucional auto-supervisado. La version TFLite acepta una ventana normalizada de 30 s (`[1, 480000]`) y emite logits `[1, 1499, 32]` (una prediccion cada 20 ms sobre 32 clases de caracteres). La conversion con LiteRT Torch introduce dos modificaciones tecnicas: la convolucion posicional agrupada se divide en convoluciones simples y los calculos de atencion y normalizacion se reordenan para que la aritmetica de 16 bits no desborde, manteniendo resultados equivalentes a precision completa. No se documentan volumenes de datos de entrenamiento ni procesos de RLHF o DPO, ya que ambos modelos son derivados de artefactos preexistentes.

## Capacidades

- Separacion de voces e instrumental en pistas musicales estereo a 44,1 kHz.
- Procesamiento por fragmentos de 6 segundos, adecuado para streaming o procesado por bloques en movil.
- Alineamiento forzado de letras: probabilidades por caracter para cada tramo de 20 ms de audio vocal.
- Ejecucion on-device: ONNX Runtime en CPU y LiteRT GPU delegate en telefonos.
- Verificacion de integridad de los ficheros mediante tamano y SHA-256 antes de la inferencia.
- Funcionamiento sin conexion una vez descargados los modelos.
- No soporta tool calling, agentes, vision ni generacion de texto: no es un modelo de lenguaje.

## Casos de uso

- Karaoke sincronizado en Android: la app aislaria la voz con `vocals_mdx9482` y alinearia la letra con `sync_wav2vec2`, resaltando cada linea en el instante correspondiente sin depender de la nube.
- Correccion manual de letras desincronizadas: las probabilidades por caracter de `sync_int8.onnx` permiten detectar y recolocar lineas cuyo timestamp estimado no coincide con la energia vocal.
- Transcripcion asistida de canciones: la pista vocal aislada sirve como entrada limpia para un ASR posterior, reduciendo el ruido instrumental.
- Remezclas y practica musical: extraer la pista vocal para practicar sobre la instrumental o generar versiones a cappella en el propio dispositivo.
- Edicion de video en movil: alinear subtitulos con la musica de fondo usando la separacion vocal y el alineador en un unico pipeline local.
- Investigacion en alineamiento fonetico: el par ONNX/TFLite permite comparar precision CPU frente a GPU movil sobre el mismo modelo base.
- Aplicaciones de accesibilidad: mostrar la letra sincronizada a personas con dificultades auditivas sin enviar audio a servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta equivalencia funcional entre la version TFLite de 16 bits y la de precision completa para el modelo de sincronizacion, sin cifras de error de alineamiento ni de calidad de separacion (SDR, SI-SNR).

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo vocal ONNX esta pensado para CPU y el TFLite para GPU integrada movil.
- GPU recomendadas: no hay recomendaciones de GPU de escritorio; el objetivo es el delegado GPU de LiteRT en telefonos Android.
- Cabe en GPU de consumo: si, en el sentido de que esta disenado para GPUs integradas de movil; no se documenta su comportamiento en RTX o A100.
- Opciones de despliegue: ONNX Runtime (CPU) para los ficheros `.onnx`; LiteRT GPU delegate para los `.tflite`.
- Latencia y throughput: no disponibles. El procesamiento por bloques de 6 s y ventanas de 30 s sugiere una orientacion a tiempo real o cuasi real, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lyric Studio models (este repo) | MDX-Net + wav2vec2 | no disponible | 6 s / 30 s | MIT + Apache-2.0 | Hugging Face, 125 descargas |
| UVR-MDX-NET (Ultimate Vocal Remover) | Separacion vocal | no disponible | por bloques | MIT (segun el mirror) | Repositorio UVR y mirrors |
| facebook/wav2vec2-base-960h | ASR / alineamiento | 95 M (aproximado, no confirmado en la informacion) | audio variable | Apache-2.0 | Hugging Face |
| Demucs (Meta) | Separacion de fuentes | no disponible en esta ficha | por bloques | MIT | Repositorio oficial |

La comparativa se limita a la categoria funcional: este repositorio no aporta pesos nuevos, sino conversiones y empaquetado movil de modelos existentes.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite prompts conversacionales.
- El alineamiento hereda el sesgo linguistico de wav2vec2-base-960h, entrenado principalmente en ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La separacion vocal puede degradarse en mezclas muy densas, coros superpuestos o grabaciones de baja calidad; no se aportan metricas de calidad.
- Riesgo de alucinacion en el sentido de alineamientos erroneos: el modelo puede asignar probabilidad alta a caracteres incorrectos en pasajes instrumentales o ruidosos.
- La licencia MIT del repositorio no sustituye las licencias de los componentes derivados: el modelo vocal mantiene la de UVR/MDX-Net y el de sincronizacion la Apache-2.0 de wav2vec2. Verificar atribucion antes de uso comercial.
- La app verifica tamano y SHA-256, pero el repositorio no publica esos valores en la model card; un despliegue propio debe generarlos.
- No hay garantias de soporte ni mantenimiento: el repositorio tiene 0 likes y una unica actualizacion el mismo dia de su creacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SDIDSA/lyric-studio-models
- Mirror de recursos UVR: https://huggingface.co/Politrees/UVR_resources
- Modelo base de sincronizacion: https://huggingface.co/facebook/wav2vec2-base-960h
