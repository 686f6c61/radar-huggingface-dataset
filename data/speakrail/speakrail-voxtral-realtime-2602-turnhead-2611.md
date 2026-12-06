# speakrail/speakrail-voxtral-realtime-2602-turnhead-2611

## Resumen

Speakrail turn head for Voxtral Mini 4B Realtime (2611) es un adaptador ligero, concretamente una cabeza de clasificacion de turno de palabra (turn-taking), disenado para acoplarse al reconocedor de voz en streaming Voxtral Mini 4B Realtime de Mistral AI. No es un modelo generativo: es un MLP de 2,4 millones de parametros que lee la activacion de la capa 11 del decodificador de Voxtral y emite, cada 80 ms, una prediccion sobre el estado conversacional del usuario. Lo desarrolla el proyecto Speakrail, autor del asistente de voz full-duplex del mismo nombre.

El problema que resuelve es el endpointing o deteccion de fin de turno en asistentes de voz: decidir cuando el usuario ha terminado de hablar, cuando ha hecho una pausa a mitad de frase y cuando solo ha emitido un backchannel del tipo "mm-hmm". La cabeza clasifica cada frame en cuatro estados (hablando, completo, incompleto, backchannel) y anade tres probabilidades independientes de anticipacion del fin de turno a 80, 160 y 240 ms.

Su relevancia actual radica en que los pesos de Voxtral permanecen congelados, por lo que la transcripcion es identica bit a bit con y sin la cabeza, y el coste computacional es minimo: 0,02 ms por paso de 80 ms en una RTX 4090 dentro del runtime audio.cpp. La version 2611 sustituye a la anterior TurnHead, mejora la precision en conversaciones reales, dispara con un solo frame en lugar de tres y anade las salidas de anticipacion. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de dos capas (FC1 3072->768 con GELU exacta, FC2 768->8) sobre la activacion residual de la capa 11 del decodificador de Voxtral Mini 4B Realtime |
| Parametros totales | 2.366.216 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (hereda el contexto del trunk Voxtral; la cabeza procesa un vector por paso de 80 ms) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors y en formato VXTHEAD2 para audio.cpp; funciona sobre trunks Voxtral en q8_0 y q4_k (probados) y fue entrenado sobre estados de un trunk de 8 bits |
| Idiomas soportados | en (segun model card; el sistema de tags no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) y VXTHEAD2 (turn_head.vxth), con sidecar turn_head.vxth.json |

## Arquitectura y entrenamiento

La cabeza es un perceptron multicapa de dos capas que toma como entrada el flujo residual crudo de la capa 11 (doceava de 26) del decodificador de Voxtral Mini 4B Realtime, antes de cualquier normalizacion, correspondiente a la posicion que el decodificador acaba de procesar. La estandarizacion de la entrada esta plegada dentro de fc1, de modo que la cabeza consume directamente el residual. La salida tiene 8 dimensiones: cinco valores bajo softmax (speaking, complete, incomplete, backchannel y un indice wait reservado y sin entrenar con sesgo -20) y tres sigmoides independientes (ant80, ant160, ant240) que estiman la probabilidad de que el turno termine en los proximos 80, 160 y 240 ms.

El trunk Voxtral se mantiene congelado durante el entrenamiento de la cabeza, lo que garantiza que la transcripcion no se altera. La cabeza se entreno sobre estados generados por un trunk cuantizado a 8 bits y con un retardo de transcripcion de 480 ms; por eso el estado en la posicion de decodificador `f` ha escuchado audio hasta el frame `f + 6`, y las salidas deben desplazarse seis frames para alinearlas con el reloj de audio. La model card no detalla el volumen ni la composicion del dataset de entrenamiento, ni si se empleo RLHF o DPO (no procede en una cabeza discriminativa de este tipo).

## Capacidades

- Clasificacion de estado conversacional por frame: distingue si el usuario esta hablando, ha terminado su turno, ha hecho una pausa a mitad de pensamiento o ha emitido un backchannel.
- Anticipacion de fin de turno: tres probabilidades independientes de que el turno termine en 80, 160 o 240 ms, utiles para que un LLM o un conjunto de reglas decida cuando intervenir.
- Integracion con reconocimiento en streaming: consume la activacion interna de Voxtral Mini 4B Realtime sin modificar la transcripcion (identica bit a bit).
- Soporte de decodificacion "peek" en el fork de audio.cpp de Speakrail, que anade la cabeza y la decodificacion anticipada al modelo realtime de Voxtral.
- Compatibilidad con trunks cuantizados: funciona sobre GGUF q8_0 y q4_k.
- Generacion de senales para agentes: en Speakrail las salidas se convierten en tokens de senalizacion (cue tokens) para el LLM, que es quien toma la decision final de turno.
- Capacidades multilingues: no disponibles (solo se declara ingles).
- Capacidades de vision, audio generativo o tool calling: no disponibles (es una cabeza de clasificacion, no un modelo generativo).

## Casos de uso

- Endpointing en asistentes de voz full-duplex: la cabeza emite cada 80 ms la probabilidad de que el usuario haya terminado, lo que permite al asistente responder sin esperar silencios fijos y reducir la latencia percibida en conversaciones naturales.
- Deteccion de pausas a mitad de pensamiento: al distinguir entre "complete" e "incomplete", el sistema puede evitar interrumpir al usuario cuando hace una pausa breve para reformular, algo habitual en dictado o en consultas largas.
- Gestion de backchannels: reconocer "mm-hmm" o "yeah" permite al asistente no tratarlos como fin de turno y mantener el turno del usuario, mejorando la naturalidad del dialogo.
- Anticipacion de respuesta en agentes conversacionales: las salidas ant80, ant160 y ant240 permiten al LLM preparar o iniciar una respuesta con hasta 240 ms de antelacion, reduciendo el hueco entre el fin del habla y la primera palabra del asistente.
- Integracion en pipelines de transcripcion en streaming con audio.cpp: desplegada junto a un GGUF de Voxtral Mini 4B Realtime (q8_0 o q4_k) en un servidor audiocpp_server, expone las senales de turno en cada paso decodificado via SSE.
- Investigacion en interaccion conversacional: al ser un adaptador pequeno y de pesos congelados en el trunk, sirve como banco de pruebas reproducible para estudiar politicas de turn-taking sin alterar el reconocedor.
- Sistemas de voz embebidos o de bajo coste: con 2,4 M de parametros y 0,02 ms por paso en RTX 4090, el coste anadido es despreciable frente al trunk, lo que facilita su inclusion en despliegues ya existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente reporta metricas de coste y consistencia: 0,02 ms por paso de 80 ms en una RTX 4090 dentro de audio.cpp, y una diferencia maxima de probabilidad de 5e-7 entre los pesos safetensors y el checkpoint de entrenamiento sobre estados ocultos reales. No se aportan cifras de exactitud, F1 ni latencia de extremo a extremo.

## Requisitos de hardware

- VRAM estimada para la cabeza: despreciable (2,4 M de parametros, unos pocos MB en float32); el grueso de la VRAM lo consume el trunk Voxtral Mini 4B Realtime.
- GPU recomendadas: RTX 4090 para el escenario medido (0,02 ms por paso de 80 ms); cualquier GPU capaz de servir el trunk Voxtral en streaming (A100, H100, L40S, RTX 4090/3090) es suficiente para la cabeza.
- Cabe en GPU de consumo: si, la cabeza por si sola cabe en cualquier GPU consumer; el requisito real lo marca el trunk de 4B, que en q4_k o q8_0 puede servirse en GPUs de 8-16 GB.
- Opciones de despliegue: fork de audio.cpp de Speakrail (rama turn-head-2611) con audiocpp_server y backend CUDA; tambien es posible integrarla en PyTorch/transformers mediante un forward hook en `language_model.layers[11]` y cargando model.safetensors.
- Latencia y throughput: 0,02 ms por paso de 80 ms en RTX 4090 segun la model card; no se proporcionan cifras de throughput agregado ni de latencia de extremo a extremo.
- Alineacion temporal: recordar el desfase de 6 frames (480 ms) entre la posicion del decodificador y el audio escuchado.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de turn-taking en la documentacion proporcionada. La unica referencia directa es la version anterior del mismo autor, speakrail/Voxtral-Mini-4B-Realtime-2602-TurnHead, que esta release sustituye.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| speakrail-voxtral-realtime-2602-turnhead-2611 | 2,4 M (cabeza) | no aplica | 0,02 ms/paso en RTX 4090; sin benchmarks publicados | Apache 2.0 | Hugging Face |
| speakrail/Voxtral-Mini-4B-Realtime-2602-TurnHead (predecesor) | no disponible | no disponible | la model card indica menor precision en conversaciones reales y disparo en tres frames | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el comportamiento en otros idiomas no esta documentado.
- La cabeza no toma decisiones de turno por si misma: entrega senales que un LLM o un conjunto de reglas debe interpretar; usarla como decisor autonomo no es su proposito declarado.
- El indice wait (posicion 4) esta reservado y sin entrenar (sesgo -20); debe ignorarse.
- Existe un desfase de 6 frames (480 ms) entre la posicion del decodificador y el audio escuchado; una alineacion incorrecta degrada la utilidad de las salidas de anticipacion.
- Se entreno sobre estados de un trunk de 8 bits y se probo en q8_0 y q4_k; no se documenta su comportamiento con otras cuantizaciones.
- No se publican benchmarks de exactitud, sesgos ni tasas de falsos positivos/negativos, por lo que la evaluacion en produccion requiere validacion propia sobre el dominio objetivo.
- Depende de la version concreta del trunk (Voxtral Mini 4B Realtime 2602) y de la capa 11; cambios en el trunk invalidan la cabeza.
- Riesgo de alucinacion: no aplica directamente al ser un clasificador, pero sus predicciones erroneas pueden provocar interrupciones prematuras o esperas excesivas en el asistente.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Voxtral y del runtime audio.cpp por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/speakrail/speakrail-voxtral-realtime-2602-turnhead-2611
- Modelo base: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602
- Version anterior (sustituida): https://huggingface.co/speakrail/Voxtral-Mini-4B-Realtime-2602-TurnHead
- Repositorio Speakrail: https://github.com/speakrail/speakrail
- Fork de audio.cpp con la cabeza y peek decoding: https://github.com/speakrail/audio.cpp/tree/turn-head-2611
- GGUFs de audio.cpp para Voxtral: https://huggingface.co/audio-cpp/audio.cpp-gguf
- Paper referenciado en los tags: arxiv:2606.13450 (no se dispone de URL verificada en la informacion proporcionada)
