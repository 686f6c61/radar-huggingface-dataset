# Suraj527/srota-turn

## Resumen

Srota-Turn es un modelo de clasificación de audio de unos 200 millones de parámetros, desarrollado por Suraj527 como un ajuste fino de Qwen/Qwen3-ASR-0.6B, especializado en la detección de turnos de conversación (turn-taking) en llamadas de voz en inglés. Resuelve dos problemas clásicos de los agentes de voz: distinguir una pausa de un turno terminado, y distinguir una interrupción real (barge-in) de una señal de escucha pasiva (backchannel, como "mm-hm").

El modelo recibe dos canales de audio (llamante y agente) y emite, cada 80 ms, dos puntuaciones por hablante: probabilidad de fin de turno y probabilidad de interrupción real. Su relevancia actual radica en que la mayoría de agentes de voz deciden cuándo hablar esperando silencio o reaccionando a cualquier sonido, lo que provoca cortes indebidos o solapamientos; Srota-Turn aborda esto con proyección de actividad de voz y decisiones en streaming con una latencia de unos 65 ms en CPU Apple M1 (30-40 ms con pesos int8).

Se distribuye con pesos abiertos bajo licencia Apache-2.0, lo que permite uso comercial, y su tamaño reducido permite ejecutarlo incluso en CPU. El autor lo sitúa como número 1 entre modelos con pesos de licencia abierta y número 3 global en TurnBench v2, con 0.894 AUC en detección de fin de turno a +200 ms.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (ajuste fino de Qwen/Qwen3-ASR-0.6B) |
| Parámetros totales | 199.778.562 (~200 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos int8 mencionados en la model card (30-40 ms por paso en M1) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Srota-Turn es un ajuste fino del modelo Qwen/Qwen3-ASR-0.6B, con 199.778.562 parámetros totales según los metadatos del Hub. La arquitectura subyacente concreta no se detalla en la información disponible; el pipeline declarado es audio-classification y la familia de técnicas se describe como "voice-activity-projection" aplicada a audio de dos canales. El modelo procesa audio en streaming: cada decisión utiliza únicamente el audio escuchado hasta ese momento, con pasos de 80 ms.

El entrenamiento se realizó sobre cuatro datasets del autor: otoSpeech-full-duplex-280h, otoSpeech-full-duplex-processed-141h, otoSpeech-full-duplex-task-oriented-20h y otoSpeech-full-duplex-task-oriented-v2. No se especifican el número total de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es el enfoque de dos canales (llamante y agente) con dos salidas por hablante, que permite modelar tanto el fin de turno como la naturaleza del solapamiento (interrupción frente a backchannel).

## Capacidades

- Detección de fin de turno (end-of-turn / endpointing): decide si el hablante ha terminado o está pensando, con una puntuación por cada frame de 80 ms.
- Detección de interrupciones frente a backchannels: distingue una interrupción real (barge-in) de una señal de escucha pasiva ("mm-hm").
- Procesamiento de audio de dos canales: entrada simultánea de llamante y agente.
- Decisiones en tiempo real en streaming: cada paso usa solo el audio recibido hasta el momento.
- Inferencia en CPU: aproximadamente 65 ms por paso en Apple M1, 30-40 ms con pesos int8.
- Clasificación de audio en inglés (pipeline audio-classification).
- Integración con Pipecat mediante el paquete pipecat-srota-turn.
- No se mencionan capacidades de generación de texto, visión, tool calling ni razonamiento multi-paso; el modelo es exclusivamente de clasificación de audio.

## Casos de uso

- Agentes de voz en atención al cliente: el modelo permite gestionar conversaciones multi-turno detectando cuándo el cliente ha terminado de hablar (umbral de 0.31 a +200 ms) para responder sin interrumpir pausas de reflexión, lo que reduce cortes indebidos en llamadas reales.
- Gestión de barge-in en asistentes telefónicos: mientras el agente habla, se lee la puntuación de interrupción del llamante; por encima de 0.22 se detiene y escucha, por debajo continúa, evitando que el agente se calle ante cada "mm-hm".
- Sistemas de telefonía con detección de actividad de voz mejorada: sustituye o complementa la VAD tradicional (que solo distingue sonido de silencio) con proyección de actividad de voz que distingue pausas de turnos completos.
- Pipelines de voz full-duplex: integración en frameworks como Pipecat para construir agentes que escuchan y hablan de forma simultánea con decisiones cada 80 ms.
- Análisis de grabaciones de llamadas: clasificación offline de conversaciones de dos canales para medir tasas de interrupción, backchannels y tiempos de respuesta de agentes.
- Despliegue en dispositivos con recursos limitados: al caber en CPU (65 ms por paso en M1, 30-40 ms con int8), es adecuado para edge computing o servidores sin GPU en aplicaciones de voz en tiempo real.
- Evaluación y ajuste de umbrales en producción: el modelo expone puntuaciones continuas que permiten calibrar los umbrales de fin de turno e interrupción sobre llamadas propias del despliegue.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Fin de turno (shift vs hold), AUC a +200 ms | TurnBench v2 (dev) | ROC AUC | 0.866 |
| Interrupción vs backchannel, AUC a +200 ms | TurnBench v2 (dev) | ROC AUC | 0.806 |

Resultados adicionales reportados en la model card:

| Pregunta | Srota-Turn | Solo actividad de voz |
|---|---:|---:|
| ¿Terminado o solo pausando? | 0.825 | 0.575 |
| ¿Interrupción real o "mm-hm"? | 0.808 | 0.533 |

En el conjunto de test oculto de TurnBench v2, el autor reporta 0.894 para detección de fin de turno y 0.831 para distinguir interrupciones de backchannels, ambos medidos a +200 ms. La comparativa de 0.825 y 0.808 se realizó sobre 17 conversaciones grabadas con hablantes no vistos en entrenamiento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con ~200 M de parámetros, la inferencia en fp32 ocupa del orden de 0.8 GB de pesos, y con int8 aproximadamente 0.2 GB, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecutarse en CPU (Apple M1 como referencia).
- Cabe en GPU de consumo: sí, por tamaño (200 M de parámetros), aunque no se listan modelos concretos.
- Opciones de despliegue: paquete Python srota-turn (pip install srota-turn), integración con Pipecat (pip install pipecat-srota-turn); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 65 ms por paso en CPU Apple M1; 30-40 ms con pesos int8; pasos de 80 ms por frame; mismas puntuaciones que en los benchmarks.

## Comparativa con modelos similares

No se han publicado comparativas detalladas con modelos de la misma categoría en la información disponible. La model card indica que Srota-Turn es el número 1 entre modelos con pesos de licencia abierta y el número 3 global en TurnBench v2 (0.894 AUC a +200 ms), pero no nombra los modelos comparados ni sus resultados. Como referencia de la familia Srota, el autor lista Srota, Srota-Conv y Srota-Tutorial, todos ellos ajustes de Qwen3-ASR-0.6B orientados a reconocimiento de voz en Hinglish, no a detección de turnos, por lo que no son alternativas directas.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- El modelo está entrenado para llamadas de dos canales (llamante y agente); no se indica su comportamiento con audio mono o con más de dos hablantes.
- Los umbrales recomendados (0.31 para fin de turno, 0.22 para interrupción) son valores de partida que el autor aconseja calibrar sobre llamadas propias; usarlos sin ajuste puede degradar el rendimiento en producción.
- Los resultados de benchmarks del model-index están marcados como no verificados (verified: false).
- No se detallan sesgos conocidos ni tasas de alucinación; al ser un clasificador de audio, el riesgo principal es la clasificación errónea de pausas o interrupciones, no la generación de texto.
- La arquitectura y los detalles de entrenamiento (tokens, composición del dataset, RLHF/DPO) no están disponibles, lo que limita la reproducibilidad.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución.
- El modelo base Qwen/Qwen3-ASR-0.6B tiene su propia licencia y condiciones que deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suraj527/srota-turn
- TurnBench v2: https://turnbench.sesame.com/
- Documentación técnica (TECHNICAL.md): https://huggingface.co/Suraj527/srota-turn/blob/main/TECHNICAL.md
- Hilo de discusión: https://huggingface.co/Suraj527/srota-turn/discussions/1
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Srota (Hinglish ASR): https://huggingface.co/moorlee/qwen3-asr-0.6b-hinglish
- Srota-Conv: https://huggingface.co/moorlee/qwen3-asr-0.6b-hinglish-hiacc-v1
- Srota-Tutorial: https://huggingface.co/moorlee/qwen3-asr-0.6b-hinglish-openslr104-v2
- Srota para Mac: https://susrota.com/
- Datasets: otoearth/otoSpeech-full-duplex-280h, otoearth/otoSpeech-full-duplex-processed-141h, otoearth/otoSpeech-full-duplex-task-oriented-20h, otoearth/otoSpeech-full-duplex-task-oriented-v2 (en Hugging Face)
- Benchmark dev: mundo-ai/turn-benchmark-dev (en Hugging Face)
