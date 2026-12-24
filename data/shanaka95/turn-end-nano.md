# shanaka95/turn-end-nano

## Resumen

turn-end-nano es un clasificador de audio en miniatura (0,49 M de pesos, 0,77 MB en ONNX con pesos de 8 bits) desarrollado por el usuario de Hugging Face shanaka95, derivado por ajuste fino de CueLight-Nano. Su tarea es la deteccion de final de turno (end-of-turn detection): escucha a un unico hablante en tramas de 20 ms (320 muestras a 16 kHz) y decide si la persona ha terminado de hablar, manteniendo memoria del turno completo para no confundir pausas de duda ("mmm", "uh") ni ruido de fondo con el final real de la intervencion.

El modelo resuelve un problema concreto de los agentes de voz: saber cuando debe responder el asistente sin esperar un temporizador fijo de silencio. Su interes practico reside en el tamano (cabe en una pagina web) y en la latencia declarada por el autor (unos 0,1 ms por cada 20 ms de audio en un hilo de un portatil Apple), lo que permite ejecucion en el navegador o en dispositivos sin GPU. La contrapartida, documentada por el propio autor, es que en su conjunto de prueba de 452 pausas reales su precision global (91,8 %) queda a la par de una regla simple de 1,8 s de silencio (92,3 %).

Esta pensado para ingles, entrenado mayoritariamente con ingles asiatico (Singapur) y otros acentos, y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con estado recurrente interno (memoria `s0`, `s1`, ...); el tipo exacto de capa no se detalla en la model card. Heredada de CueLight-Nano |
| Parametros totales | 502.294 (0,49 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica en tokens; procesa tramas de 20 ms (320 muestras a 16 kHz) con memoria del turno completo. Limite de espera de la regla de disparo: 7 s |
| Tipos de cuantizacion | ONNX con pesos de 8 bits (0,77 MB); `model.safetensors` en precision completa |
| Idiomas soportados | Ingles (entrenado mayoritariamente con ingles de Singapur y otros acentos) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`turn.onnx`, `turn.json` con formas de memoria) y safetensors (`model.safetensors`, `config.json`) |

## Arquitectura y entrenamiento

El modelo es una red de clasificacion de audio con estado que consume tramas de 20 ms (`sound`, forma 1x320) junto con su propia memoria (`s0`, `s1`, ... inicializada a ceros) y devuelve seis logits junto con la memoria actualizada. Tras aplicar una sigmoide, las seis salidas corresponden a: alguien esta hablando; el turno ha terminado; y si la voz vuelve en 0,5, 1, 2 y 4 s. La model card no detalla el tipo de capa recurrente ni la composicion interna de CueLight-Nano, por lo que la arquitectura exacta mas alla de su caracter recurrente no esta disponible.

Se obtiene por ajuste fino desde CueLight-Nano usando como profesores turn-1-mini y CueLight-Base ajustado, con aumento de datos de ruido, eco de sala y sonidos cortos. Los datos de entrenamiento incluyen National Speech Corpus (IMDA Singapur, Singapore Open Data Licence) en la preparacion de Scicom-intl/semantic-vad-eot, grabaciones humanas en ingles de Smart Turn v3.2 (Daily/Pipecat, CC BY 4.0), eot-bench de LiveKit (CC BY 4.0), Harper Valley Bank de Gridspace (CC BY 4.0), Open Yap 1K (CC BY 4.0) y el Room Impulse Response and Noise Database de OpenSLR 28 (Apache-2.0) con ruidos puntuales de MUSAN (CC BY 4.0). El audio se corto en turnos, se remuestreo a 16 kHz y se mezclo con ruido y eco. No se documenta uso de RLHF ni DPO.

## Capacidades

- Clasificacion de audio en streaming a 20 ms por trama, con memoria del turno completo.
- Deteccion de final de turno en conversaciones de un solo hablante, resistente a "mmm", "uh", pausas de pensamiento y ruido de fondo.
- Prediccion auxiliar de retorno de voz en horizontes de 0,5, 1, 2 y 4 s.
- Inferencia en dispositivo y en navegador gracias al formato ONNX (0,77 MB con pesos de 8 bits).
- Ejecucion en CPU: alrededor de 0,1 ms por cada 20 ms de audio en un hilo de un portatil Apple.
- No es un modelo generativo: no produce texto, no hace tool calling, no soporta razonamiento multi-paso ni capacidades de agente mas alla de la senal de fin de turno.
- Solo ingles; no se documenta soporte multilingue.

## Casos de uso

- Agente de voz en navegador: al cargar `turn.onnx` (0,77 MB) en una pagina web, el asistente puede cerrar el turno del usuario sin enviar audio a un servidor ni esperar un temporizador fijo de silencio.
- Asistente telefonico en ingles asiatico: el modelo esta entrenado mayoritariamente con ingles de Singapur y se apoya en National Speech Corpus, por lo que es adecuado para lineas de atencion en ese acento, con la advertencia del punto debil en pausas de mas de 2 s.
- Deteccion de fin de turno en dispositivos con CPU y sin GPU: la inferencia en un solo hilo a ~0,1 ms por trama de 20 ms permite ejecutar la deteccion junto a un ASR ligero en un dispositivo empotrado.
- Comparacion frente a un temporizador de silencio: sirve como referencia experimental para medir si un sistema de turnos mejora sobre la regla de 1,8 s de silencio, ya que sus resultados en ese escenario estan publicados (91,8 % frente a 92,3 %).
- Pipeline de evaluacion de agentes de voz en tiempo real: al devolver seis probabilidades (habla, fin de turno y retorno a 0,5/1/2/4 s), permite ajustar politicas de respuesta y de interrupcion con distintos umbrales.
- Preprocesado de grabaciones conversacionales: sobre ficheros WAV de 16 kHz mono (`turn_end.py` incluye la regla de disparo), puede segmentar turnos antes de pasar el audio a un sistema ASR o de analisis.

## Benchmarks y rendimiento

Evaluacion sobre 452 pausas de conversaciones reales (86 fines de turno y 366 pausas internas), no usadas en entrenamiento:

| Metrica | Espera de 1,8 s de silencio | turn-end-nano | turn-end-base (88 M pesos) |
|---|---|---|---|
| Fines de turno detectados en 2 s | 94,2 % | 91,9 % | 91,9 % |
| Pausas tomadas erroneamente por fin de turno | 8,2 % | 8,2 % | 4,4 % |
| Todo correcto | 92,3 % | 91,8 % (intervalo del 95 %: 88-97) | 94,9 % |

Punto debil declarado por el autor: acierta el 79 % de las pausas de pensamiento de mas de 2 s.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo pesa 0,77 MB en ONNX de 8 bits y 502.294 parametros en safetensors de precision completa, por lo que cabe en RAM o en cualquier cache de CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. El autor reporta ~0,1 ms por 20 ms de audio en un hilo de un portatil Apple, sin medicion en hardware mas lento.
- Cabe en cualquier GPU de consumo e incluso en navegador y sistemas empotrados, por el tamano del fichero ONNX.
- Despliegue: `onnxruntime` (con optimizacion `basic`; el autor advierte de que niveles mas agresivos produjeron NaN con estos ficheros), `cuelight.hub.load` para los pesos safetensors, y ejecucion directa del script `turn_end.py` con `numpy`, `soundfile`, `onnxruntime` y `huggingface_hub`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~0,1 ms por trama de 20 ms en un hilo de un portatil Apple; no hay datos de throughput adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Salida | Todo correcto (452 pausas) | Licencia |
|---|---|---|---|---|
| turn-end-nano | 0,49 M | 6 logits (habla, fin de turno, retorno a 0,5/1/2/4 s) | 91,8 % | Apache-2.0 |
| turn-end-base | 88 M | deteccion de fin de turno | 94,9 % | no disponible en la informacion proporcionada |
| Regla de 1,8 s de silencio | no aplica | regla heuristica | 92,3 % | no aplica |

Ademas, el autor cita turn-1-mini (p99lab) y CueLight-Base como profesores del ajuste fino, y Smart Turn v3.2 (Daily/Pipecat) y eot-bench (LiveKit) como fuentes de datos y referencias del area; no se proporcionan metricas de esos modelos en esta ficha.

## Limitaciones y advertencias

- En el conjunto de prueba propio, el modelo esta a la par de un temporizador simple de 1,8 s de silencio, no por encima: 91,8 % frente a 92,3 %.
- Solo acierta el 79 % de las pausas de pensamiento de mas de 2 s.
- La evaluacion es pequena (452 pausas) y se compararon varias versiones sobre ella, por lo que el rendimiento real puede variar unos puntos.
- Con cinco voces sinteticas de macOS el modelo nunca estuvo seguro de que el turno hubiera terminado y espero su limite de 7 s (turn-end-base los cerro en ~1,5 s). Debe probarse con personas, no con voces de ordenador.
- Solo ingles, con sesgo hacia ingles de Singapur; el rendimiento en otros acentos y en otros idiomas no esta medido.
- Debe alimentarse unicamente con el microfono del usuario: otra voz cuenta como habla y puede reiniciar o prolongar el turno.
- Conviene inicializar memoria nueva cada vez que el asistente ha hablado.
- Con ONNX Runtime debe usarse la optimizacion `basic`; niveles superiores produjeron NaN en las pruebas del autor.
- La licencia del modelo es Apache-2.0, pero los datos de entrenamiento conservan sus propias licencias (Smart Turn v3.2, eot-bench, Gridspace, Open Yap 1K y MUSAN con CC BY 4.0; OpenSLR 28 con Apache-2.0; National Speech Corpus con Singapore Open Data Licence), lo que puede condicionar el uso comercial segun como se apliquen los terminos de atribucion.
- No se han documentado sesgos especificos ni tasas de alucinacion (no es un modelo generativo), pero la deteccion se apoya en la acustica y puede degradarse en ruido o acentos no representados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shanaka95/turn-end-nano
- Modelo base: https://huggingface.co/sshah03/cuelight-nano
- turn-end-base: https://huggingface.co/shanaka95/turn-end-base
- turn-1-mini: https://huggingface.co/p99lab/turn-1-mini
- Dataset Scicom-intl/semantic-vad-eot: https://huggingface.co/datasets/Scicom-intl/semantic-vad-eot
- eot-bench (LiveKit): https://huggingface.co/datasets/livekit/eot-bench-data
- Harper Valley Bank corpus (Gridspace): https://github.com/cricketclub/gridspace-stanford-harper-valley
- Open Yap 1K: https://huggingface.co/datasets/TheAgenticDataCompany/open-yap-1k
