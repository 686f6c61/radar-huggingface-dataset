# strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4

## Resumen

Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4 es una cuantizacion en formato GGUF (Q4_K) del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0, publicada por el usuario strangelab y optimizada para su uso con el runtime audio.cpp, con especial atencion a Apple Silicon (Metal en chips M4). El modelo base pertenece a Cohere Labs y esta disenado para transcripcion de audio multilingue en 14 idiomas, incluyendo espanol, ingles, frances, aleman, japones, coreano, chino, arabe, griego, italiano, neerlandes, polaco, portugues y vietnamita.

La relevancia de esta variante radica en que reduce el peso del modelo a aproximadamente 1,245 GB (un 47,4 % menos que la version Q8_0 de 2B), manteniendo una tasa de error de palabras (WER) practicamente identica en las pruebas del autor (6,85 % frente al 6,95 % del Q8_0). Esto permite ejecutar transcripcion de voz de alta calidad de forma local y offline en hardware de consumo, incluyendo portatiles con Apple Silicon, sin depender de APIs en la nube.

El repositorio ocupa 1,2 GB y la licencia es Apache 2.0, lo que facilita su integracion en productos comerciales. La model card incluye evaluaciones detalladas en MLS/VoxPopuli, FLEURS vietnamita, grabaciones de reuniones en ingles y clips de videojuegos en japones, con metricas de WER, alineamiento temporal y comportamiento en casos de repeticiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de transcripcion de voz; cuantizacion GGUF para audio.cpp) |
| Parametros totales | no disponible (la model card menciona "2B" como referencia del modelo base en Q8_0) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (unico archivo publicado en este repo) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (audio.cpp) |

Datos adicionales: tamano del archivo Q4_K = 1.245.481.824 bytes (aproximadamente 1,16 GiB); reduccion del 47,4 % respecto al Q8_0 de 2B; tamano total del repositorio 1,2 GB.

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0 en la informacion proporcionada (no se especifica si es un encoder-decoder tipo Whisper, un modelo conformer o una arquitectura hibrida). Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La informacion disponible se centra en el proceso de cuantizacion y su evaluacion: el autor ha generado una version Q4_K compatible con audio.cpp 0.9.8, optimizada para Apple Silicon con Metal. La model card documenta pruebas especificas de comportamiento, como la tendencia del modelo a producir repeticiones en grabaciones largas en japones (con runs de hasta 511 caracteres "ハ" en modo por defecto) y una estrategia de reintento con cinco beams y fragmentos de 15 segundos que elimina esas repeticiones (run de 0). Tambien se documenta soporte de alineamiento forzado con texto suministrado para obtener marcas temporales a nivel de palabra.

## Capacidades

- Transcripcion automatica del habla (ASR) en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Ejecucion local y offline mediante audio.cpp, sin dependencia de servicios en la nube.
- Optimizacion para Apple Silicon (Metal), con pruebas realizadas en Apple M4.
- Alineamiento forzado con texto suministrado para obtener marcas temporales a nivel de palabra (evaluado en 67 clips en ingles, 536 palabras y 1072 fronteras).
- Transcripcion de audio mono mezclado de dos microfonos (evaluado en HCRC Map Task con 24 clips de 24 segundos).
- Estrategia de reintento documentada para mitigar repeticiones en japones (cinco beams y fragmentos de 15 segundos).
- No se menciona soporte de tool calling, agentes, vision, audio de salida ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones locales en portatiles Apple Silicon: el modelo Q4_K procesa clips de 24 segundos con mezcla de dos microfonos (HCRC Map Task) y permite generar actas offline sin enviar audio a terceros, gracias a su tamano de 1,2 GB y su ejecucion en Metal.
- Subtitulado y transcripcion de contenido en espanol, frances, aleman e ingles: la evaluacion en MLS y VoxPopuli (108 clips, 3008 palabras) con un WER del 6,85 % lo hace adecuado para generar subtitulos en produccion de video con revision humana minima.
- Alineamiento temporal de transcripciones existentes: el soporte de alineamiento forzado con texto suministrado permite obtener marcas de tiempo por palabra (735 de 1072 fronteras dentro de 50 ms en las pruebas del autor), util para sincronizar subtitulos o indexar audio.
- Transcripcion de contenido en vietnamita: en FLEURS vi_vn el modelo obtiene un WER del 3,25 % y 2,88 % en dos muestras de 50 clips, lo que lo hace viable para mercados de habla vietnamita donde escasean opciones locales.
- Procesamiento de audio de videojuegos en japones: aunque el modo por defecto produce repeticiones, la estrategia documentada de reintento con cinco beams y fragmentos de 15 segundos reduce las repeticiones a cero en el clip de 709 segundos evaluado, haciendo factible la transcripcion de gameplays.
- Integracion en pipelines de audio.cpp para aplicaciones de escritorio: al ser un GGUF nativo de audio.cpp 0.9.8, se puede incrustar en herramientas CLI o apps de escritorio para dictado, notas de voz y transcripcion de podcasts en equipos de consumo.
- Transcripcion multilingue en entornos sin conectividad: el modelo cubre 14 idiomas y funciona completamente offline, adecuado para periodismo de campo, investigacion etnografica o entornos con restricciones de privacidad.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Prueba | Metrica | Valor |
|---|---|---|
| MLS + VoxPopuli (108 clips, 3008 palabras, FR/EN/DE/ES) en audio.cpp 0.9.8 M4 Metal | WER Q4_K | 6,85 % |
| MLS + VoxPopuli (misma prueba) | WER 2B Q8_0 | 6,95 % |
| MLS + VoxPopuli | Clips con palabras normalizadas identicas al Q8_0 | 102 de 108 |
| MLS + VoxPopuli | Clips con menos ediciones que Q8_0 | 3 |
| MLS + VoxPopuli | Clips con mas ediciones que Q8_0 | 1 |
| MLS + VoxPopuli | Mediana de segundos por clip (Q4_K) | 1,15 s |
| MLS + VoxPopuli | Mediana de segundos por clip (Q8_0) | 1,163 s |
| Japones, gameplay 119 s (issue 674) | Ocurrencias de dos expresiones, modo por defecto | 449 |
| Japones, gameplay 119 s | Ocurrencias con cinco beams y chunks de 15 s | 25 |
| Japones, gameplay 119 s | Coincidencias con cinco pasajes reportados, modo por defecto | 0 de 5 |
| Japones, gameplay 119 s | Coincidencias con cinco pasajes reportados, reintento | 5 de 5 |
| Japones, grabacion 709 s (issue 668, M4 Metal) | Run mas largo de "ハ" por defecto | 511 |
| Japones, grabacion 709 s | Run mas largo de "ハ" con reintento | 0 |
| Alineamiento forzado en ingles (67 clips, 536 palabras, 1072 fronteras, M4 CPU) | Fronteras dentro de 50 ms | 735 de 1072 |
| Alineamiento forzado en ingles | Fronteras con error > 200 ms o ausentes | 47 de 1072 |
| HCRC Map Task, mezcla de dos microfonos (24 clips de 24 s, 1753 palabras, M4 Metal) | Palabras coincidentes Q4_K | 1433 de 1753 |
| HCRC Map Task | Palabras coincidentes Q8_0 completo | 1434 de 1753 |
| HCRC Map Task | Palabras coincidentes Nano Q8 | 1406 de 1753 |
| HCRC Map Task | Palabras no coincidentes en salida Q4_K | 219 |
| HCRC Map Task | Palabras de respuesta corta coincidentes Q4_K | 113 de 188 |
| HCRC Map Task | Palabras cortas solapadas coincidentes Q4_K | 33 de 86 |
| FLEURS vi_vn, muestra 1 (50 clips, 1444 palabras) | WER Q4_K | 3,25 % |
| FLEURS vi_vn, muestra 2 (50 clips, 1424 palabras) | WER Q4_K | 2,88 % |

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,2 GB para los pesos Q4_K, mas overhead del runtime; en Apple Silicon se recomienda al menos 8 GB de memoria unificada para margen.
- GPU recomendadas: Apple Silicon (M4 con Metal, segun las pruebas del autor); no se documentan pruebas en GPU NVIDIA o AMD.
- Cabe en hardware de consumo: si, en cualquier Mac con chip de la serie M; el tamano de 1,2 GB permite ejecutarlo incluso en equipos con 8 GB de RAM.
- Opciones de despliegue: audio.cpp 0.9.8 (runtime especifico para este formato); no se menciona compatibilidad con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: mediana de 1,15 s por clip en la prueba MLS/VoxPopuli (clips de duracion no especificada) en Apple M4 Metal; el Q8_0 de 2B obtiene 1,163 s por clip, practicamente identico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (MLS/VoxPopuli, referencia del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere-Transcribe-2.0 Q4_K (este) | ~2B (base) | no disponible | 6,85 % | Apache 2.0 | GGUF, audio.cpp |
| Cohere-Transcribe-2.0 Q8_0 (2B) | ~2B | no disponible | 6,95 % | Apache 2.0 | GGUF, audio.cpp |
| Nano Q8 (mencionado en la model card) | no disponible | no disponible | no disponible (en HCRC Map Task: 1406 de 1753 palabras coincidentes frente a 1433 del Q4_K) | no disponible | no disponible |

No se dispone de datos comparativos con otros modelos ASR como Whisper o Parakeet en la informacion proporcionada.

## Limitaciones y advertencias

- En grabaciones largas en japones, el modo por defecto puede producir repeticiones masivas (hasta 511 caracteres "ハ" consecutivos en un clip de 709 s); es necesario aplicar la estrategia de reintento con cinco beams y fragmentos de 15 segundos.
- En el clip de gameplay japones de 119 s, el modo por defecto no recupera ninguno de los cinco pasajes de referencia (0 de 5), mientras que el reintento recupera los cinco (5 de 5): la calidad depende criticamente de la configuracion de decodificacion.
- En la mezcla de dos microfonos (HCRC Map Task), el modelo pierde 320 de 1753 palabras (coinciden 1433) y solo captura 113 de 188 palabras de respuesta corta y 33 de 86 palabras cortas solapadas, lo que indica dificultades con dialogos solapados.
- El alineamiento temporal tiene 47 de 1072 fronteras con error superior a 200 ms o ausentes, y 337 fronteras fuera de la ventana de 50 ms.
- El solapamiento de entrenamiento con los conjuntos de evaluacion es desconocido en varias pruebas (asi lo indica el autor), por lo que los WER podrian estar optimistas.
- Los resultados de benchmark estan declarados por el autor y marcados como no verificados (verified: false).
- El modelo esta cuantizado a Q4_K; no se ofrecen otras precisiones en este repositorio.
- La arquitectura, el contexto maximo de audio y los datos de entrenamiento no estan documentados en la informacion disponible, lo que dificulta evaluar su comportamiento fuera de los escenarios probados.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base CohereLabs/cohere-transcribe-2.0 en su repositorio original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Seccion de reintento en japones: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4#retry-japanese-speech-when-the-transcript-repeats
- Seccion de marcas temporales en ingles: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4#word-timestamps-for-an-english-transcript
- Seccion de transcripcion con dos microfonos: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4#local-meeting-transcription-with-two-microphones
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
