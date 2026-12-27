# shanaka95/turn-end-base

## Resumen
turn-end-base es un modelo de clasificacion de audio disenado para detectar el final del turno de palabra en agentes de voz. Lo publica el usuario shanaka95 en Hugging Face y deriva del modelo base sshah03/cuelight-base mediante fine-tuning. El problema que resuelve es el "end-of-turn detection": determinar cuando el hablante ha terminado su intervencion para que un asistente vocal sepa cuando responder, evitando tanto silencios excesivos como interrupciones prematuras.

El modelo procesa audio de forma causal en pasos de 20 ms, sin mirar hacia delante, lo que lo hace adecuado para despliegue en tiempo real. Con 88,17 millones de parametros, es la variante grande de la familia (existe una turn-end-small de 4,15 MB para navegador y una turn-end-nano de 0,49 M de pesos). Su relevancia actual radica en que mejora la precision frente a reglas simples de silencio: en su conjunto de prueba reduce a la mitad los falsos finales de turno (4,4% frente al 8,2% de una regla de 1,8 s de silencio) manteniendo una deteccion de finales del 91,9%.

La licencia Apache-2.0 y los pesos en safetensors lo hacen directamente reutilizable en produccion comercial, aunque con la advertencia del autor de que en ruido sin hablante tiende a reportar falsos finales, por lo que recomienda anteponer un detector de voz.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de Whisper small convertido a causal (modelo de clasificacion de audio basado en transformer) |
| Parametros totales | 88.174.806 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; procesa audio en pasos de 20 ms de forma causal |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo utiliza el encoder de Whisper small modificado para ser causal, de modo que la decision sobre cada ventana de 20 ms solo depende del audio pasado y nunca de audio futuro. Para cada paso de 20 ms emite seis salidas que, tras aplicar una sigmoide, indican: si alguien esta hablando, si el turno ha terminado y si la voz volvera dentro de 0,5, 1, 2 y 4 segundos. El autor indica que es la variante grande y precisa, pensada para servidor o como modelo profesor.

El fine-tuning se realizo a partir de CueLight-Base durante aproximadamente 10 minutos en una unica GPU RTX A4000, con aumento de datos mediante ruido, eco de sala y sonidos cortos. Los datos de entrenamiento proceden de multiples corpus: National Speech Corpus (IMDA Singapore), los datos de entrenamiento de Smart Turn v3.2 (Daily/Pipecat), eot-bench (LiveKit), Harper Valley Bank (Gridspace), Open Yap 1K, otoSpeech-full-duplex-280h (100 de sus 151 archivos), la base de respuestas a impulso de sala y ruido OpenSLR 28, y ruidos puntuales de MUSAN. El audio se segmento en turnos, se remuestreo a 16 kHz y se mezclo con ruido y eco.

## Capacidades
- Deteccion de final de turno (end-of-turn) en audio mono a 16 kHz en pasos de 20 ms.
- Deteccion de actividad de voz implicita: indica si alguien esta hablando en cada ventana.
- Prediccion de retorno de la voz a 0,5, 1, 2 y 4 segundos, util para decidir si mantener o cerrar el turno.
- Procesamiento causal y en streaming, sin necesidad de mirar hacia delante.
- Clasificacion de audio orientada a enrutado de agentes de voz (pipeline audio-classification).
- No soporta tool calling, generacion de texto, vision ni capacidades multilingues segun la informacion disponible.

## Casos de uso
- Asistentes de voz en tiempo real: el modelo decide en pasos de 20 ms si el usuario ha terminado de hablar, lo que permite responder rapidamente sin esperar un silencio fijo de 1,8 s y sin interrumpir pausas internas del turno.
- Telefonia automatizada e IVR: al reducir los falsos finales de turno al 4,4%, el sistema evita cortar al usuario en pausas naturales durante menus o dictados por telefono.
- Atencion al cliente con voz: integrado en un pipeline de agente conversacional (por ejemplo con Daily o Pipecat), gestiona turnos de conversacion con un 94,9% de aciertos globales en el conjunto de prueba del autor.
- Modelo profesor para destilacion: al ser la variante grande y precisa, puede usarse para generar etiquetas o supervisar el entrenamiento de modelos ligeros como turn-end-nano o turn-end-small.
- Despliegue en servidor para agentes de voz en produccion: su naturaleza causal permite procesar el flujo del microfono sin buffering de futuro, con menor latencia de respuesta que modelos no causales.
- Investigacion en deteccion de fin de turno: sirve como referencia reproducible con licencia Apache-2.0 y datos de entrenamiento documentados para comparar con reglas de silencio o con Smart Turn.
- Analisis offline de grabaciones: el script turn_end.py permite procesar ficheros WAV a 16 kHz para anotar pausas y turnos en corpus conversacionales.

## Benchmarks y rendimiento
El autor reporta resultados sobre 452 pausas de conversaciones reales (86 finales de turno y 366 pausas internas), ninguna usada en entrenamiento:

| Modelo / regla | Finales encontrados en 2 s | Pausas tomadas por final | Pausas > 2 s mal clasificadas | Acierto global |
|---|---|---|---|---|
| Regla de 1,8 s de silencio | 94,2% | 8,2% | 83% | 92,3% |
| turn-end-nano (0,49 M pesos) | 91,9% | 8,2% | 79% | 91,8% |
| turn-end-base (88,17 M pesos) | 91,9% | 4,4% | 45% | 94,9% (IC 95%: 91-98) |

El autor advierte que el conjunto de prueba es pequeno y que se compararon varias versiones sobre el, por lo que el rendimiento real puede variar unos puntos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 88,17 M de parametros en safetensors, el peso en precision completa ronda los 0,35 GB (el repositorio ocupa 0,4 GB).
- GPU recomendadas: el autor menciona una RTX A4000 para el fine-tuning; para inferencia, cualquier GPU con al menos ~1 GB de VRAM libre deberia ser suficiente, aunque no se dan cifras oficiales.
- Cabe en GPU de consumo: si, por el tamano de pesos (0,4 GB en el repo); no hay requisitos minimos publicados.
- Opciones de despliegue: el autor proporciona un script Python (turn_end.py) con dependencias numpy, soundfile y huggingface_hub, mas la libreria CueLight instalable desde git. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el modelo procesa en pasos de 20 ms y es causal, pero no se publican mediciones de latencia.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto / paso | Acierto global (prueba del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| turn-end-base | 88,17 M | 20 ms, causal | 94,9% | Apache-2.0 | Hugging Face (shanaka95) |
| turn-end-nano | 0,49 M | 20 ms, causal | 91,8% | No disponible | Hugging Face (shanaka95) |
| turn-end-small | 4,15 MB | 20 ms | No disponible | No disponible | Hugging Face (shanaka95) |
| Regla de silencio (1,8 s) | 0 | No aplica | 92,3% | No aplica | No aplica |

No se dispone de comparativas con otros modelos de deteccion de fin de turno (por ejemplo Smart Turn de Daily/Pipecat) en la informacion proporcionada, aunque sus datos de entrenamiento se citan como fuente.

## Limitaciones y advertencias
- Debilidad conocida: en ruido sin nadie hablando reporta aproximadamente 15 finales en 10 minutos, frente a 2 del modelo nano; el autor recomienda anteponer un detector de voz.
- El conjunto de prueba (452 pausas) es pequeno y se compararon varias versiones sobre el; el rendimiento real puede diferir unos puntos.
- Solo soporta ingles; no hay soporte multilingue declarado.
- Debe alimentarse unicamente con el microfono del usuario y reiniciarse cada vez que el asistente habla, ya que otra voz se cuenta como habla.
- Riesgo de falsos finales de turno en pausas largas internas (45% de las pausas de mas de 2 s se clasifican mal), lo que puede provocar respuestas prematuras.
- Restricciones de licencia: el modelo es Apache-2.0, pero los datos de entrenamiento conservan sus propias licencias (Singapore Open Data Licence, CC BY 4.0, Apache-2.0), que deben respetarse.
- No se han publicado datos de cuantizacion ni de despliegue en frameworks estandar (GGUF, vLLM, etc.), lo que limita su integracion fuera del script proporcionado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/shanaka95/turn-end-base
- Modelo base: sshah03/cuelight-base (no se proporciona URL directa en la informacion disponible)
- Variante para navegador: https://huggingface.co/shanaka95/turn-end-small
- Repositorio CueLight: https://github.com/sshah03/CueLight
- Dataset Scicom-intl/semantic-vad-eot: https://huggingface.co/datasets/Scicom-intl/semantic-vad-eot
- Dataset eot-bench (LiveKit): https://huggingface.co/datasets/livekit/eot-bench-data
- Corpus Harper Valley Bank (Gridspace): https://github.com/cricketclub/gridspace-stanford-harper-valley
- Dataset Open Yap 1K: https://huggingface.co/datasets/TheAgenticDataCompany/open-yap-1k
- Dataset otoSpeech-full-duplex-280h: https://huggingface.co/datasets/otoearth/otoSpeech-full-duplex-280h
- Datos Smart Turn v3.2 (Daily/Pipecat): citados en la model card, sin URL directa en la informacion disponible
- OpenSLR 28 (RIR and Noise Database) y MUSAN: citados en la model card, sin URL directa en la informacion disponible
