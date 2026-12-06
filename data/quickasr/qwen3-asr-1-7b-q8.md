# quickasr/Qwen3-ASR-1.7B-q8

## Resumen

Qwen3-ASR-1.7B-q8 es una cuantizacion a int8 del modelo de reconocimiento automatico del habla Qwen/Qwen3-ASR-1.7B, publicada por el usuario quickasr. No es un modelo nuevo ni un fine-tune: es una conversion de los pesos originales al formato propietario `q8-1` del runtime quickasr, un motor de transcripcion en streaming de baja latencia orientado a CPU (con ruta GPU opcional). El objetivo es reducir el consumo de memoria y acelerar la inferencia manteniendo la precision del modelo base.

El modelo conserva los 2.082.092.672 parametros del original y aplica cuantizacion int8 unicamente a las siete matrices lineales de cada capa del decodificador (q, k, v, o, gate, up, down), con una escala f32 por cada 32 pesos. El encoder de audio, los embeddings de tokens y la capa de salida permanecen en bf16 para evitar la degradacion que un int8 en la capa de salida provocaria sobre tokens casi empatados.

Su relevancia practica esta en el binomio latencia/memoria: segun la model card, en un Apple M1 Pro el formato int8 reduce el RSS pico de 7,0 GB a 4,5 GB y el coste de CPU por segundo de audio de 1,76 a 1,49 (chino) y de 2,10 a 1,80 (ingles), sin cambios medibles en la tasa de error. La contrapartida es que los pesos solo cargan en quickasr 0.4.0 o superior: no son compatibles con transformers, vLLM, el paquete `qwen_asr` ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (arquitectura del Qwen3-ASR base; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 2.082.092.672 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (`q8-1`, formato propio de quickasr) en las matrices lineales del decodificador; encoder de audio, embeddings y capa de salida en bf16 |
| Idiomas soportados | no disponible de forma oficial; la model card reporta evaluaciones en chino, ingles y japones |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con metadatos `"quickasr_format":"q8-1"`; no es GGUF ni cargable por transformers/vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR-1.7B es un sistema de reconocimiento del habla de la familia Qwen3, con unos 2,08 mil millones de parametros. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens de audio utilizados ni si hubo etapas de RLHF o DPO; esa informacion corresponde a la model card del modelo original y no se incluye en la informacion proporcionada.

La innovacion tecnica de esta publicacion es el esquema de cuantizacion. Cada una de las siete matrices lineales por capa del decodificador se cuantiza a int8 con una escala f32 compartida por cada bloque de 32 pesos, calculada como `d = max|v| / 127` y `q = round(v / d)`. Se excluyen deliberadamente el encoder de audio, los embeddings de tokens (que actuan tambien como capa de salida) y la propia capa de salida, ya que una salida en int8 invierte la eleccion entre tokens con probabilidades casi empatadas. El resultado es un unico fichero safetensors de 2,8 GB con metadatos que identifican el layout `q8-1`, version 1, sin relacion con el tipo `Q8_1` de ggml. La herramienta `quickasr quantize` permite reproducir la conversion desde el modelo original o desde un fine-tune.

## Capacidades

- Transcripcion de voz a texto (ASR) en modo fichero y en modo streaming con chunks configurables (2 s y 4 s en las evaluaciones publicadas).
- Reconocimiento multilingue: la model card aporta mediciones en chino (AISHELL-1 test), ingles (LibriSpeech test-clean) y japones (66 clips de conversacion).
- Salida con marcas temporales por palabra, necesarias para calcular la latencia mediana entre el fin de una palabra y su primera aparicion en pantalla.
- Integracion con livesub para subtitulos bilingues en tiempo real en directos, videos y llamadas.
- Ejecucion en CPU con ruta BLAS (`make blas`) y ruta GPU opcional documentada en el repositorio.
- No soporta tool calling, function calling, agentes, vision ni audio de entrada mas alla de la propia transcripcion, segun la informacion disponible.

## Casos de uso

- Subtitulado en directo de streams y videollamadas: con chunks de 2 s y una latencia mediana de 1,88-2,15 s en CPU, el modelo encaja en pipelines de captions casi en tiempo real como livesub, donde el retardo de unos dos segundos es aceptable para el espectador.
- Transcripcion por lotes en servidores sin GPU: el formato int8 procesa entre 1,49 y 1,80 segundos de CPU por segundo de audio en un M1 Pro, de modo que un solo nucleo moderno puede transcribir horas de audio en un tiempo comparable al de reproduccion, con un RSS pico de 4,5 GB.
- Despliegue en dispositivos de borde y portatiles: los 2,8 GB del repositorio y los 4,5 GB de RSS permiten ejecutar el modelo en equipos consumer con 8-16 GB de RAM, sin necesidad de acelerador dedicado.
- Generacion de actas y notas de reunion: la transcripcion con marcas temporales por palabra facilita alinear el texto con hablantes y momentos concretos en herramientas de post-procesado.
- Indexacion y busqueda de archivos de audio y video: transcribir grandes volumenes de grabaciones en chino o ingles para alimentar motores de busqueda o sistemas de recuperacion aumentada, con una tasa de error reportada de 1,12 % CER en chino y 2,48 % WER en ingles.
- Prototipado de asistentes de voz: la API de streaming de quickasr permite construir interfaces conversacionales con reconocimiento incremental sin depender de servicios en la nube, util en entornos con requisitos de privacidad.
- Investigacion en ASR de bajo consumo: sirve como referencia reproducible para estudiar el impacto de la cuantizacion int8 selectiva (solo decodificador) frente a bf16 en precision y latencia.

## Benchmarks y rendimiento

Resultados publicados en la model card. Apple M1 Pro, CPU, streaming en tiempo real con chunks de 2 s, 180 s de audio por idioma (AISHELL-1 test para chino, LibriSpeech test-clean para ingles). La metrica de error es CER para chino y WER para ingles; la latencia es la mediana entre el fin de una palabra y su primera aparicion.

| Formato | Error zh / en | CPU s por s de audio (zh / en) | Latencia p50 zh / en | RSS pico |
|---|---|---|---|---|
| bf16 | 1,12 % / 2,48 % | 1,76 / 2,10 | 2,00 / 2,30 s | 7,0 GB |
| int8 | 1,12 % / 2,48 % | 1,49 / 1,80 | 1,88 / 2,15 s | 4,5 GB |

En 66 clips de conversacion en japones con chunks de 4 s, el CER fue del 11,1 % tanto en bf16 como en int8. La model card advierte de que el texto puede diferir ligeramente del modelo original. No se han publicado comparaciones con otros modelos ASR en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 4,5 GB de RSS pico en CPU con int8 (7,0 GB en bf16). En GPU, la model card remite a `docs/performance.md` del repositorio, sin cifras concretas en la informacion proporcionada.
- GPU recomendadas: no disponibles; la ruta principal es CPU con BLAS y existe una ruta GPU opcional sin especificaciones publicadas aqui.
- Cabe en GPU consumer: no disponible el dato de VRAM en GPU; en CPU funciona en equipos con al menos 8 GB de RAM.
- Opciones de despliegue: exclusivamente el runtime quickasr 0.4.0 o superior (binario `quickasr`, con `--stream` para modo streaming). No es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: 1,49-1,80 s de CPU por segundo de audio y latencia p50 de 1,88-2,15 s con chunks de 2 s en un Apple M1 Pro; el rendimiento en otras CPU o en GPU no esta disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-q8 (esta ficha) | 2,08 B | no disponible | safetensors `q8-1` | Apache-2.0 | solo quickasr |
| Qwen/Qwen3-ASR-1.7B (base) | 2,08 B | no disponible | safetensors bf16 | Apache-2.0 | transformers, vLLM, `qwen_asr` |
| whisper-large-v3 | no disponible en la informacion proporcionada | no disponible | safetensors, GGUF | no disponible en la informacion proporcionada | transformers, whisper.cpp, vLLM |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada; la unica comparacion publicada es bf16 frente a int8 del mismo modelo base.

## Limitaciones y advertencias

- Los pesos estan modificados y solo cargan en quickasr 0.4.0 o superior; no funcionan en transformers, vLLM, el paquete `qwen_asr` ni llama.cpp, y no son GGUF.
- El formato `q8-1` es propio de quickasr y no guarda relacion con el tipo `Q8_1` de ggml, lo que impide reutilizar herramientas de cuantizacion del ecosistema ggml.
- La model card advierte de que el texto transcrito puede diferir ligeramente del modelo original, aunque las metricas de error medidas coinciden en las pruebas publicadas.
- Solo hay evaluaciones publicadas en chino, ingles y japones; el soporte real de otros idiomas no esta documentado.
- El CER del 11,1 % en japones con conversacion espontanea es notablemente superior al de las pruebas de lectura, lo que sugiere degradacion en audio conversacional ruidoso.
- Las metricas se obtuvieron en un unico hardware (Apple M1 Pro); el rendimiento en otras CPU y en GPU no esta cuantificado en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados en la model card; al ser una cuantizacion del modelo Qwen, hereda los sesgos del original, no analizados aqui.
- Licencia Apache-2.0, que permite uso comercial, pero la dependencia del runtime quickasr condiciona la viabilidad en produccion.
- Modelo con 100 descargas y 0 likes en el momento de la consulta: ecosistema pequeno y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quickasr/Qwen3-ASR-1.7B-q8
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio quickasr: https://github.com/nexustar/quickasr
- Documentacion del formato int8: https://github.com/nexustar/quickasr/blob/v0.4.0/MODEL.md#int8-models-quickasr-quantize
- Documentacion de rendimiento: https://github.com/nexustar/quickasr/blob/v0.4.0/docs/performance.md
- livesub (subtitulos en tiempo real): https://github.com/nexustar/livesub
