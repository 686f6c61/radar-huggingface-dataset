# Privoid-ai/Qwen3-ASR-Enhanced-0.6B-transcribe.cpp-GGUF

## Resumen

Qwen3-ASR-Enhanced-0.6B-transcribe.cpp-GGUF es una coleccion de pesos en formato GGUF del modelo de reconocimiento automatico del habla hynt/Qwen3-ASR-Enhanced-0.6B, una version ajustada de Qwen3-ASR-0.6B. La publica el usuario Privoid-ai y esta empaquetada especificamente para transcribe.cpp, el runtime de transcripcion de handy-computer, no para llama.cpp. El modelo resuelve un problema concreto y molesto del ASR: la generacion de texto inventado en silencios, pausas y ruido de fondo, algo frecuente en dictado y reunion.

La propuesta de valor es el despliegue local y sin conexion: transcripcion de voz a texto en 30 idiomas directamente en el equipo del usuario, sin enviar audio a servidores externos. El modelo base ronda los 0,78 mil millones de pesos, con lo que cabe en GPU de consumo e incluso en CPU, y la cuantizacion reduce los ficheros hasta 645 MB (Q5_K_M) frente a 1.571 MB en BF16.

Es relevante ahora porque el autor documenta mejoras medidas: en clips sin habla con el idioma fijado manualmente, el modelo original llegaba a escribir texto en hasta el 100 % de los clips de silencio, mientras que esta version lo hace en el 0 % (1 % en ruido de sonidos reales). Estamos, por tanto, ante una alternativa practica para aplicaciones de dictado, transcripcion de reuniones y pipelines de audio offline que priorizan la privacidad y la precision en tramos sin voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo del habla; la model card no detalla la arquitectura interna) |
| Parametros totales | 782.452.240 (dato del Hub) |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M (GGUF) |
| Idiomas soportados | vi, en, zh, ja, ko, th, id, hi, ar, ru, es, fr, de, pt, it, tr y multilingue (30 idiomas segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para transcribe.cpp) |
| Modelo base | hynt/Qwen3-ASR-Enhanced-0.6B (relacion: quantized) |
| Libreria | transcribe.cpp |
| Pipeline | automatic-speech-recognition |
| Tamano del repo | 4,3 GB |

## Arquitectura y entrenamiento

Los pesos publicados son cuantizaciones GGUF de hynt/Qwen3-ASR-Enhanced-0.6B, una version ajustada de Qwen3-ASR-0.6B. La model card no detalla la arquitectura interna (bloques, mecanismo de atencion, encoder de audio) ni el proceso de cuantizacion empleado; solo indica la existencia de cuatro variantes documentadas: BF16 (1.571 MB), Q8_0 (850 MB), Q6_K (690 MB) y Q5_K_M (645 MB).

La caracteristica tecnica diferencial es el comportamiento ante audio sin voz. Segun las mediciones del autor, en conjuntos de clips sin habla con el idioma fijado manualmente, el Qwen3-ASR-0.6B original genera texto en el 100 % de los clips de silencio, el 100 % con siseo tenue, el 95 % con ruido suave, el 90 % con ruido medio, el 70 % con ruido fuerte y el 89 % con sonidos reales; el modelo Enhanced baja a 0 % en todos estos casos salvo un 1 % en sonidos reales. Emitiendo sin fijar idioma (deteccion automatica), el modelo original escribe texto en el 2,2 % de estos clips frente al 0 % del Enhanced; la mayor parte del texto generado por el original era la palabra "The". La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens, la base de datos ni si hubo etapas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en multiples idiomas, con audio de entrada normalizado a 16 kHz mono.
- Salida de transcripcion con deteccion automatica de idioma o idioma fijado manualmente mediante el parametro `language`.
- Manejo robusto de silencios y pausas: la model card cita explicitamente aplicaciones de dictado, reuniones y audio con pausas largas.
- Cobertura multilingue amplia: la model card afirma 30 idiomas, con codigos listados para vietnamita, ingles, chino, japones, coreano, tailandes, indonesio, hindi, arabe, ruso, espanol, frances, aleman, portugues, italiano y turco.
- Ejecucion local y sin conexion ("offline, on-device").
- Integracion con transcribe.cpp via Python (`transcribe-cpp`, numpy, huggingface_hub) y JavaScript (`transcribe-cpp` en Node.js 22 o superior).
- Soporte de lectura de video/audio diverso mediante ffmpeg como preprocesador.

## Casos de uso

- Dictado personal offline: ejecutar el modelo en el equipo del usuario con el fichero Q8_0 (850 MB) para dictar en castellano o cualquiera de los idiomas cubiertos sin enviar audio a la nube; la baja tasa de texto inventado en silencio es adecuada para pausas naturales del dictado.
- Transcripcion de reuniones: procesar grabaciones de reunion con pausas largas mediante `session.run()` sobre audio de 16 kHz mono, reduciendo la generacion de frases fantasmas en los tramos entre intervenciones.
- Atencion al cliente con grabaciones locales: transcribir llamadas o mensajes de voz guardados en el proprio sistema del cliente sin salida de datos, manteniendo Privacidad por diseno ("your recordings never leave it").
- Integracion en aplicaciones de escritorio: importar el GGUF en apps construidas sobre transcribe.cpp, que aceptan ficheros GGUF para transcripcion local.
- Pipelines en Node.js/JavaScript: usar el paquete `transcribe-cpp` para transcripciones en procesos backend o escritorio con Node 22+, leyendo audio o video mediante ffmpeg.
- Investigacion en ASR multilingue: contrastar resultados con el modelo base para evaluar el efecto del ajuste en tareas de deteccion de voz y ruido de fondo.
- Procesamiento por lotes de entrevistas y podcasts: automatizar transcripciones de ficheros `meeting.mp3`, `interview.wav` y similares con un bucle en Python sobre `session.run(load_audio(path))`.
- Despliegue en entornos con recursos limitados: usar Q5_K_M (645 MB) o Q6_K (690 MB) cuando el espacio en disco o memoria sea reducido.

## Benchmarks y rendimiento

Los resultados publicados por el autor miden tasa de error por palabra (WER) y tasa de texto inventado, comparando las variantes de cuantizacion del modelo Enhanced:

| Version | WER global | Aleman | Ingles | Espanol | Vietnamita | Texto inventado (idioma detectado) | Texto inventado (fijado a ingles) |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 | 7,2 % | 7,1 % | 6,0 % | 5,6 % | 9,5 % | 0,0 % | 1,1 % |
| Q8_0 | 7,3 % | 7,4 % | 6,1 % | 5,6 % | 9,5 % | 0,0 % | 0,6 % |
| Q6_K | 7,3 % | 7,0 % | 6,9 % | 5,5 % | 9,3 % | 0,0 % | 1,1 % |
| Q5_K_M | 7,1 % | 7,1 % | 6,5 % | 5,9 % | 8,4 % | 0,0 % | 0,6 % |

Adicionalmente, el autor compara el modelo Enhanced contra Qwen3-ASR-0.6B original en clips sin habla con idioma fijado a ingles: el original genera texto en silencio en el 100 % de los clips, 100 % con siseo tenue, 95 % con ruido suave, 90 % con ruido medio, 70 % con ruido fuerte y 89 % con sonidos reales; el Enhanced, 0 % en todos salvo 1 % en sonidos reales. En deteccion automatica de idioma, el original genera texto en el 2,2 % de esos clips y el Enhanced en el 0 %.

## Requisitos de hardware

- VRAM/tamano en disco: BF16 1.571 MB, Q8_0 850 MB, Q6_K 690 MB, Q5_K_M 645 MB. Con margen, cualquier GPU con 2 GB o mas de VRAM deberia poder cargar la version cuantizada; no se han publicado cifras oficiales de VRAM en la informacion disponible.
- GPU recomendadas: no disponible en la model card; el modelo, por tamano, es apto para GPU de consumo como RTX 4090 o RTX 3060 en cuanto a espacio, aunque la informacion no lo confirma.
- Cabe en GPU de consumo: si, por tamano de pesos (apestado en la model card), aunque sin datos de rendimiento oficiales.
- Opciones de despliegue: transcribe.cpp (runtime nativo de Python y JavaScript), con ffmpeg como dependencia para leer audio y video. Para llama.cpp hay otra publicacion del mismo autor: Privoid-ai/Qwen3-ASR-Enhanced-0.6B-GGUF.
- Latencia y throughput estimados: no disponible.
- Preprocesado: requiere audio a 16 kHz mono, normalmente via ffmpeg (`-ac 1 -ar 16000`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Qwen3-ASR-Enhanced-0.6B (este modelo, GGUF) | 782 M | No disponible | WER global 7,1-7,3 % en cuantizaciones; 0 % de texto inventado en clip sin habla con idioma detectado | Apache-2.0 | Hugging Face (Privoid-ai) |
| Qwen3-ASR-0.6B original | 0,6 B (aprox.) | No disponible | Texto inventado en silencio hasta 100 % con idioma fijado; 2,2 % con deteccion automatica | No disponible | Disponible como modelo base referenciado |
| hynt/Qwen3-ASR-Enhanced-0.6B (modelo base sin cuantizar) | No disponible | No disponible | Sirve de referencia BF16 para las cuantizaciones publicadas (WER global 7,2 %) | No disponible | Hugging Face (hynt) |
| Privoid-ai/Qwen3-ASR-Enhanced-0.6B-GGUF (formato llama.cpp) | 782 M | No disponible | No disponible | Apache-2.0 | Hugging Face (Privoid-ai) |

No hay mas alternativas documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- No apto para llama.cpp: estos ficheros estan pensados para transcribe.cpp y aplicaciones basadas en el; para llama.cpp hay una publicacion separada del mismo autor.
- Los resultados de cuantizacion se presentan solo para aleman, ingles, espanol y vietnamita; no hay detalle por idioma para el resto de los 30 declarados.
- La model card advierte de que no se han probado todas las aplicaciones de escritorio basadas en transcribe.cpp; la compatibilidad con cada una debe verificarse.
- Requiere ffmpeg instalado para leer audio o video.
- La model card no documenta sesgos, alucinaciones fuera de audio sin voz, ni limitaciones de contexto o de idioma, por lo que no esta disponible esa informacion.
- La licencia Apache-2.0 permite uso comercial; no obstante, no hay informacion sobre la licencia del modelo base hynt/Qwen3-ASR-Enhanced-0.6B, lo que conviene verificar antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y se creo y actualizo el 2026-12-31, por lo que puede tratarse de una publicacion reciente y sin validacion externa.
- Los resultados publicados por el autor (tasas de error e invencion de texto) no proceden de una evaluacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Privoid-ai/Qwen3-ASR-Enhanced-0.6B-transcribe.cpp-GGUF
- Modelo base: https://huggingface.co/hynt/Qwen3-ASR-Enhanced-0.6B
- Version GGUF para llama.cpp: https://huggingface.co/Privoid-ai/Qwen3-ASR-Enhanced-0.6B-GGUF
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Sitio de Privoid: https://privoid.ai
- ffmpeg (dependencia de lectura de audio): https://ffmpeg.org/download.html
