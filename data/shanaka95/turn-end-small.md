# shanaka95/turn-end-small

## Resumen

turn-end-small es un clasificador de audio en formato ONNX de 3,69 millones de pesos (4,15 MB) desarrollado por shanaka95, derivado del modelo p99lab/turn-1-mini. Su tarea es la deteccion de fin de turno (end-of-turn) en conversaciones habladas: escucha a un unico hablante en ventanas de 20 ms sin mirar hacia delante y predice si la persona ha terminado de hablar, de modo que un asistente de voz sepa cuando debe responder.

El modelo esta pensado para ejecutarse en el dispositivo, incluido el navegador, gracias a su tamano reducido y a su empaquetado en ONNX. Soporta pausas de pensamiento, muletillas ("mmm", "uh") y ruido de fondo sin disparar falsos positivos. Esta entrenado principalmente con ingles asiatico (Singapur) y otros acentos, y se distribuye bajo licencia Apache-2.0.

Su relevancia actual radica en que sustituye heuristicas simples de silencio (como esperar 1,8 s) por un modelo ligero que reduce los falsos positivos en pausas internas, un problema critico en agentes de voz en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Primeras 4 capas de turn-1-mini con una GRU pequena para memoria extendida |
| Parametros totales | 3,69 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de 20 ms por paso (entrada (1, 320) a 16 kHz); memoria recurrente interna |
| Tipos de cuantizacion | ONNX (formato cuantizado respecto al modelo base p99lab/turn-1-mini); no se detallan otros esquemas |
| Idiomas soportados | Ingles (principalmente ingles asiatico de Singapur, con otros acentos) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (turn.onnx + turn.json con formas de memoria) |

## Arquitectura y entrenamiento

El modelo reutiliza las cuatro primeras capas de p99lab/turn-1-mini y anade una GRU pequena detras para mantener memoria a mas largo plazo. Procesa el audio en tramos de 20 ms (320 muestras a 16 kHz) y devuelve logits de 6 clases: si alguien esta hablando, si el turno ha terminado y si la voz vuelve en 0,5, 1, 2 o 4 segundos. Tras aplicar sigmoide, esas salidas alimentan la regla de disparo implementada en turn_end.py.

El entrenamiento se realizo durante varias horas en una unica RTX A4000, principalmente mediante destilacion desde modelos grandes de la familia turn-end-base, con datos aumentados con ruido, eco de sala y sonidos cortos. Las fuentes de datos incluyen National Speech Corpus (IMDA Singapore), Smart Turn v3.2 (Daily/Pipecat), eot-bench (LiveKit), Harper Valley Bank corpus (Gridspace), Open Yap 1K, otoSpeech-full-duplex-280h, y RIR/Noise Database (OpenSLR 28) con ruidos de MUSAN. El audio se segmento en turnos, se remuestreo a 16 kHz y se mezclo con ruido y eco. No se menciona RLHF ni DPO.

## Capacidades

- Deteccion de fin de turno en audio en streaming, con procesamiento paso a paso de 20 ms y sin look-ahead.
- Clasificacion de 6 estados: habla activa, fin de turno y retorno de voz en 0,5, 1, 2 y 4 s.
- Tolerancia a muletillas ("mmm", "uh"), pausas de pensamiento y ruido de fondo.
- Ejecucion en dispositivo y en navegador gracias al formato ONNX y a los 4,15 MB de peso.
- Entrada mono a 16 kHz; se recomienda alimentar solo el microfono del usuario.
- No soporta tool calling, agentes, vision, audio generativo ni razonamiento multi-paso: es exclusivamente un clasificador de audio.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo decide cuando el usuario ha terminado de hablar para activar la respuesta del asistente, evitando cortes en pausas de pensamiento donde una heuristica de silencio fallaria.
- Agentes de voz en navegador: al caber en 4,15 MB y ejecutarse en ONNX, puede cargarse en una pagina web y correr en el cliente sin enviar audio a servidores.
- Sistemas de atencion al cliente automatizada: gestiona conversaciones multi-turno detectando el fin de cada intervencion del usuario, con reinicio de memoria tras cada respuesta del asistente.
- Telefonia y call centers: integrado en pipelines de VoIP para segmentar turnos de hablantes en grabaciones o llamadas en directo a 16 kHz.
- Dispositivos embebidos y edge: su coste de ~0,6 ms por cada 20 ms de audio en un hilo de un portatil Apple permite ejecutarlo en hardware modesto.
- Transcripcion y diarizacion asistida: como preprocesador para dividir audio en turnos antes de pasar a un ASR, reduciendo cortes erroneos en pausas largas.
- Evaluacion de sistemas de dialogo: permite medir latencia de respuesta y calidad de deteccion de fin de turno en benchmarks propios.

## Benchmarks y rendimiento

Evaluado sobre 452 pausas de conversaciones reales (86 fines de turno y 366 pausas internas), ninguna usada en entrenamiento:

| Sistema | Tamano | Fines detectados en 2 s | Pausas tomadas como fin | Pausas >2 s correctas | Acierto global |
|---|---|---|---|---|---|
| Temporizador de 1,8 s de silencio | – | 94,2% | 8,2% | 83% | 92,3% |
| turn-end-nano | 0,77 MB | 91,9% | 8,2% | 79% | 91,8% |
| turn-end-small | 4,15 MB | 93,0% | 4,9% | 48% | 94,7% (IC 95%: 92–99) |
| turn-end-base | 353 MB | 91,9% | 4,4% | 45% | 94,9% |

El autor advierte que la diferencia frente al temporizador (+2,4 puntos, IC 95% de −0,8 a +5,6) no es estadisticamente concluyente con esta muestra, que gran parte de la mejora proviene de un solo hablante y que en un segundo conjunto mayor con pocas pausas largas el modelo no supero al temporizador.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB; el modelo pesa 4,15 MB en ONNX y la memoria recurrente es minima.
- GPU recomendadas: no requiere GPU; el entrenamiento se hizo en una RTX A4000, pero la inferencia corre en CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU y navegador.
- Opciones de despliegue: onnxruntime (Python, navegador, movil), con la optimizacion `basic` del runtime (niveles superiores produjeron NaN).
- Latencia: aproximadamente 0,6 ms por cada 20 ms de audio en un hilo de un portatil Apple; no se ha medido en hardware lento.
- Comportamiento temporal: espera habitualmente unos 1,7 s antes de declarar fin de turno; si sigue inseguro, cierra el turno tras 7 s sin voz. En ruido sin hablante reporta aproximadamente 1 fin cada 10 minutos.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Tarea | Acierto global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| turn-end-small | 3,69 M / 4,15 MB | Fin de turno (streaming) | 94,7% | Apache-2.0 | Hugging Face (ONNX) |
| turn-end-nano | no disponible / 0,77 MB | Fin de turno (streaming) | 91,8% | no disponible | Hugging Face |
| turn-end-base | no disponible / 353 MB | Fin de turno (streaming) | 94,9% | no disponible | Hugging Face |
| Temporizador de silencio 1,8 s | – | Heuristica | 92,3% | – | Implementacion propia |

## Limitaciones y advertencias

- La mejora frente a un temporizador de silencio no es concluyente estadisticamente en el conjunto de prueba publicado.
- Gran parte de la ganancia proviene de un unico hablante; el autor recomienda validar con conversaciones propias.
- En un segundo conjunto con pocas pausas largas no supero al temporizador.
- Sesgo de acento: entrenado principalmente con ingles asiatico (Singapur); el rendimiento en otros acentos no esta cuantificado.
- No esta disenado para responder rapido: espera ~1,7 s de media y hasta 7 s en caso de duda.
- Falsos positivos en ruido: aproximadamente 1 fin detectado cada 10 minutos sin hablante.
- Debe alimentarse solo con el microfono del usuario; otra voz se interpreta como habla.
- Reiniciar la memoria siempre que el asistente haya hablado.
- Usar solo la optimizacion `basic` de onnxruntime; niveles superiores producen NaN.
- Licencia Apache-2.0 para el modelo; los datos de entrenamiento conservan sus licencias propias (Singapore Open Data Licence, CC BY 4.0, Apache-2.0).
- Solo ingles; no hay soporte multilingue declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shanaka95/turn-end-small
- Modelo base: https://huggingface.co/p99lab/turn-1-mini
- turn-end-nano: https://huggingface.co/shanaka95/turn-end-nano
- turn-end-base: https://huggingface.co/shanaka95/turn-end-base
- Dataset Scicom-intl/semantic-vad-eot: https://huggingface.co/datasets/Scicom-intl/semantic-vad-eot
- Dataset eot-bench (LiveKit): https://huggingface.co/datasets/livekit/eot-bench-data
- Harper Valley Bank corpus: https://github.com/cricketclub/gridspace-stanford-harper-valley
- Dataset Open Yap 1K: https://huggingface.co/datasets/TheAgenticDataCompany/open-yap-1k
- Dataset otoSpeech-full-duplex-280h: https://huggingface.co/datasets/otoearth/otoSpeech-full-duplex-280h
