# shanaka95/turn-end-nano

## Resumen

turn-end-nano es un clasificador de audio de muy pequeño tamano (502.294 pesos) desarrollado por el usuario shanaka95, derivado por fine-tuning del modelo base CueLight-Nano de sshah03. Su tarea es la deteccion de fin de turno (end-of-turn) en conversaciones habladas: escucha a un unico hablante y determina cuando ha terminado de hablar, de modo que un asistente de voz sepa cuando debe responder. Procesa el audio en ventanas de 20 ms con memoria del turno completo y esta disenado para resistir pausas de pensamiento ("mmm", "uh") y ruido de fondo.

El modelo se distribuye en formato ONNX con pesos de 8 bits (0,77 MB) y en safetensors a precision completa, lo que permite cargarlo en el navegador o en dispositivos de borde. Su relevancia actual radica en que ofrece una alternativa ligera a los temporizadores de silencio fijos en agentes de voz en streaming. Segun la model card, su rendimiento en el conjunto de prueba es equivalente a una regla simple de 1,8 s de silencio (91,8% de acierto global frente a 92,3%), por lo que debe evaluarse con cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de audio en streaming con estado recurrente; el modelo base es CueLight-Nano) |
| Parametros totales | 502.294 (0,49 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como ventana de texto; procesa audio en ventanas de 20 ms (320 muestras a 16 kHz) con memoria del turno completo |
| Tipos de cuantizacion | Pesos de 8 bits en ONNX (0,77 MB); safetensors a precision completa |
| Idiomas soportados | Ingles (entrenado principalmente con ingles asiatico, Singapur, con otros acentos) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (turn.onnx) y safetensors (model.safetensors + config.json) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la informacion disponible. El modelo se presenta como una red con estado: la entrada `turn.onnx` recibe `sound` con forma (1, 320) y su propia memoria `s0`, `s1`, ... (inicializada a ceros al inicio, con formas definidas en `turn.json`), y devuelve `logits` de forma (1, 6) junto con la memoria actualizada. Tras aplicar una sigmoide, las seis salidas indican: si alguien esta hablando; si el turno ha terminado; y si la voz vuelve en 0,5, 1, 2 y 4 s.

El modelo se obtuvo por fine-tuning de CueLight-Nano, usando como profesores turn-1-mini (p99lab) y un CueLight-Base ajustado, con datos aumentados con ruido, eco de sala y sonidos cortos. Los datos de entrenamiento provienen de National Speech Corpus (IMDA Singapur), Smart Turn v3.2 (Daily/Pipecat), eot-bench (LiveKit), Harper Valley Bank (Gridspace), Open Yap 1K y OpenSLR 28 / MUSAN para ruido e impulso de sala. El audio se corto en turnos, se remuestreo a 16 kHz y se mezclo con ruido y eco. No se menciona uso de RLHF ni DPO.

## Capacidades

- Deteccion de fin de turno en audio en streaming, con procesamiento ventana a ventana de 20 ms.
- Memoria del turno completo para mantener el estado a lo largo de pausas y ruido.
- Salida multitarea: actividad de voz y probabilidad de que el turno termine, mas predicciones de reanudacion a 0,5, 1, 2 y 4 s.
- Resistencia disenada a pausas de pensamiento ("mmm", "uh") y ruido de fondo.
- Ejecucion en dispositivo y en navegador gracias al formato ONNX de 0,77 MB.
- Solo ingles; no soporta tool calling, agentes, vision ni otras modalidades.

## Casos de uso

- Asistentes de voz en navegador: el modelo se carga como ONNX de 0,77 MB en una pagina web y decide en el cliente cuando el usuario ha terminado de hablar, evitando depender de un temporizador fijo de silencio.
- Agentes de voz en streaming: integrado en un pipeline de reconocimiento de voz, marca el fin de turno para que el asistente responda sin cortar al usuario en pausas naturales.
- Aplicaciones de borde y moviles: su tamano (0,49 M de parametros) permite ejecutarlo en dispositivos con recursos limitados, con un coste aproximado de 0,1 ms por cada 20 ms de audio en un hilo de un portatil Apple.
- Diarizacion simple y segmentacion de conversaciones: la salida de actividad de voz y fin de turno ayuda a dividir grabaciones en intervenciones, siempre que se alimente con un unico microfono de hablante.
- Filtrado de ruido y falsos finales: al tolerar ruido de fondo y pausas, se usa en entornos con ruido ambiental donde una regla de silencio fallaria.
- Evaluacion comparativa de politicas de turno: sirve como referencia ligera para comparar contra temporizadores de silencio (1,8 s) o modelos mayores como turn-end-small o turn-end-base.

## Benchmarks y rendimiento

La model card reporta resultados sobre 452 pausas de conversaciones reales (86 fines de turno y 366 pausas internas), ninguna usada en entrenamiento:

| Modelo / regla | Fines detectados en 2 s | Pausas tomadas como fin | Acierto global |
|---|---|---|---|
| Temporizador de 1,8 s de silencio | 94,2% | 8,2% | 92,3% |
| turn-end-nano | 91,9% | 8,2% | 91,8% (IC 95%: 88-97) |
| turn-end-base (88 M de pesos) | 91,9% | 4,4% | 94,9% |
| turn-end-small (4,15 MB) | No disponible | No disponible | 94,7% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB en ONNX de 8 bits (0,77 MB de pesos); el modelo cabe en CPU y en memoria de cualquier dispositivo.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. No se especifican GPU concretas.
- Cabe en cualquier GPU de consumo (y en CPU y navegador) por su tamano; no hay restriccion practica de VRAM.
- Opciones de despliegue: ONNX Runtime (se recomienda el nivel de optimizacion `basic`; niveles superiores produjeron valores NaN con estos archivos), carga via `cuelight.hub.load` con safetensors, y uso en navegador mediante ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 0,1 ms por cada 20 ms de audio en un hilo de un portatil Apple; no se ha medido en hardware mas lento. El autor indica que con cinco voces sinteticas de macOS el modelo espero hasta su limite de 7 s sin decidir el fin de turno.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Acierto global (test de 452 pausas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| turn-end-nano | 0,49 M | 0,77 MB (ONNX 8 bits) | 91,8% | Apache-2.0 | ONNX y safetensors |
| turn-end-small | No disponible | 4,15 MB | 94,7% | No disponible | Hugging Face (shanaka95) |
| turn-end-base | 88 M | No disponible | 94,9% | No disponible | Hugging Face (shanaka95) |
| Temporizador de 1,8 s de silencio | No aplica | No aplica | 92,3% | No aplica | Implementacion trivial |

## Limitaciones y advertencias

- En el conjunto de prueba del autor, el modelo iguala a un temporizador simple de 1,8 s de silencio (91,8% frente a 92,3%), no lo supera.
- Su punto debil son las pausas de pensamiento de mas de 2 s, de las que solo detecta el 79% como fin de turno.
- El conjunto de prueba es pequeno (452 pausas) y se compararon varias versiones sobre el mismo, por lo que el rendimiento real puede variar algunos puntos.
- Con voces sinteticas de macOS, el modelo no decidio que el turno habia terminado y espero hasta el limite de 7 s; el autor recomienda probarlo con personas, no con voz de ordenador.
- Solo soporta ingles, entrenado principalmente con ingles asiatico (Singapur); otros acentos pueden degradar el rendimiento.
- Alimentar solo con el microfono del usuario: otra voz cuenta como habla.
- Reiniciar la memoria cada vez que el asistente ha hablado.
- Riesgo de falso positivo o falso negativo en entornos ruidosos o con ecos; no se reportan sesgos de genero o etnicos especificos, pero no hay evaluacion publicada al respecto.
- Licencia Apache-2.0 para el modelo, pero los datos de entrenamiento conservan sus propias licencias (Singapur Open Data Licence, CC BY 4.0, Apache-2.0), lo que debe revisarse para uso comercial.
- Usar el nivel de optimizacion `basic` de ONNX Runtime; niveles mas agresivos produjeron NaN con estos archivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shanaka95/turn-end-nano
- Modelo base: https://huggingface.co/sshah03/cuelight-nano
- turn-end-base: https://huggingface.co/shanaka95/turn-end-base
- turn-end-small: https://huggingface.co/shanaka95/turn-end-small
- turn-1-mini: https://huggingface.co/p99lab/turn-1-mini
- Dataset Scicom semantic-vad-eot: https://huggingface.co/datasets/Scicom-intl/semantic-vad-eot
- Dataset eot-bench: https://huggingface.co/datasets/livekit/eot-bench-data
- Dataset Open Yap 1K: https://huggingface.co/datasets/TheAgenticDataCompany/open-yap-1k
- Corpus Harper Valley Bank: https://github.com/cricketclub/gridspace-stanford-harper-valley
