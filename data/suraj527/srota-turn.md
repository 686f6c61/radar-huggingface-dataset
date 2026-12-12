# Suraj527/srota-turn

## Resumen

Srota-Turn es un modelo de clasificación de audio especializado en la gestión de turnos de conversación (turn-taking) para agentes de voz. Lo desarrolla Suraj527 bajo el paraguas de Srota y se distribuye con licencia Apache-2.0. Resuelve un problema muy concreto y muy caro en telefonía automatizada: decidir cuándo el interlocutor humano ha terminado de hablar y cuándo su solapamiento con el agente es una interrupción real frente a un simple asentimiento ("mm-hm"). Los sistemas habituales usan detección de actividad de voz (VAD), que no distingue una pausa de un pensamiento acabado ni un ruido de fondo de una petición de turno.

El modelo parte del encoder de Qwen3-ASR-0.6B y se afina como clasificador binario sobre audio de dos canales (llamante y agente por separado). Con unos 200 millones de parámetros, emite dos puntuaciones cada 80 ms: probabilidad de fin de turno del usuario y probabilidad de que el solapamiento sea una interrupción. Es relevante ahora porque el ecosistema de agentes de voz full-duplex (Pipecat, LiveKit, etc.) demanda componentes ligeros, desplegables en CPU y con licencia permisiva para producción.

La propuesta es deliberadamente estrecha: no transcribe, no genera texto ni razona; solo proyecta actividad de voz sobre intención conversacional. Esa especialización es la que permite su tamaño reducido y su latencia baja (unos 65 ms por paso en CPU Apple M1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de Qwen3-ASR-0.6B afinado como clasificador binario (audio-classification) con proyección de actividad de voz |
| Parametros totales | 199.778.562 (aproximadamente 200M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio por frame de 80 ms; decisión causal sobre audio escuchado hasta el momento) |
| Tipos de cuantizacion | int8 (mencionada por el autor, con latencia de 30-40 ms por paso); no se detallan otros formatos |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de Qwen3-ASR-0.6B (Apache-2.0) y lo adapta mediante fine-tuning a una tarea de clasificación de audio con dos cabezas de salida: fin de turno (shift vs hold) e interrupción frente a backchannel. La entrada es audio de dos canales, con el llamante en el canal izquierdo y el agente en el derecho, lo que permite al modelo razonar sobre el solapamiento real entre ambos hablantes en lugar de sobre un único flujo mezclado. Las decisiones son causales y se emiten cada 80 ms usando únicamente el audio recibido hasta ese instante, lo que habilita su uso en streaming.

El entrenamiento se apoya en los corpus full-duplex de otoSpeech (otoearth, CC BY 4.0): 280 h full-duplex, 141 h procesadas, 20 h orientadas a tareas y la variante task-oriented-v2, además de Open Yap 1K bajo su acuerdo de uso de datos. No se detallan en la información disponible el número total de tokens de audio, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; al tratarse de una tarea de clasificación supervisada, lo previsible es entrenamiento discriminativo con etiquetas de turno, pero este extremo no se confirma en la documentación. La innovación destacable es la formulación del problema como "voice-activity-projection": proyectar la actividad de voz sobre la intención conversacional en lugar de sobre la mera presencia de sonido.

## Capacidades

- Clasificación de fin de turno (end-of-turn): distingue si el hablante ha terminado o está pensando, con una puntuación por frame de 80 ms.
- Clasificación de interrupción frente a backchannel: determina si el solapamiento del usuario con el agente es una petición de turno o un asentimiento.
- Procesamiento de dos canales simultáneos (llamante y agente) con dos puntuaciones de salida por hablante.
- Inferencia causal en streaming: cada decisión usa solo el audio escuchado hasta el momento, sin mirar al futuro.
- Despliegue ligero en CPU, con latencia de aproximadamente 65 ms por paso en Apple M1 y 30-40 ms con pesos int8.
- Integración con Pipecat mediante el paquete pipecat-srota-turn.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio más allá de la clasificación de turnos.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Agentes de voz en atención al cliente: el modelo permite al agente esperar a que el cliente termine de verdad su frase antes de responder, leyendo la puntuación de fin de turno unos 200 ms después de que el cliente se detenga y respondiendo cuando supera el umbral recomendado de 0,31. Evita las respuestas precipitadas ante pausas de duda.
- Gestión de barge-in en asistentes telefónicos: mientras el agente habla, se consulta la puntuación de interrupción del usuario; por encima de 0,22 el agente se detiene y escucha, por debajo sigue hablando. Esto reduce las paradas falsas provocadas por asentimientos.
- Integración en pipelines de Pipecat: al existir un paquete oficial (pipecat-srota-turn), se puede insertar como procesador de turnos en un pipeline de voz existente sin reescribir la lógica de conversación.
- Sistemas de call center con detección de solapamiento: el modelo distingue interrupciones reales de ruidos de escucha en conversaciones grabadas o en tiempo real, útil para métricas de calidad y para el enrutamiento dinámico.
- Prototipado en CPU de agentes conversacionales: con unos 200M de parámetros y latencia de decenas de milisegundos, permite validar lógica de turnos en portátiles o servidores sin GPU antes de escalar a producción.
- Investigación en interacción humano-máquina: sirve como componente de referencia abierto para estudiar turn-taking, barge-in y backchannel en corpus full-duplex, con pesos Apache-2.0 y benchmark público (TurnBench v2).
- Evaluación comparativa de VAD frente a proyección de intención: el modelo permite medir en un sistema propio cuánto mejora la decisión de turno respecto a un VAD clásico, usando los umbrales recomendados como punto de partida.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Fin de turno (shift vs hold) a +200 ms | TurnBench v2 (dev) | ROC AUC | 0,866 |
| Interrupción vs backchannel a +200 ms | TurnBench v2 (dev) | ROC AUC | 0,806 |

Resultados adicionales reportados en la model card sobre 17 conversaciones grabadas con hablantes no vistos en entrenamiento, frente a un baseline de actividad de voz:

| Pregunta | Srota-Turn | Solo actividad de voz |
|---|---:|---:|
| ¿Ha terminado o solo pausa? | 0,825 | 0,575 |
| ¿Interrupción real o "mm-hm"? | 0,808 | 0,533 |

En el conjunto de test oculto de TurnBench v2, el autor declara 0,894 en fin de turno y 0,831 en interrupción, situándose tercero de 15 en fin de turno y primero entre los modelos con pesos abiertos. Estos datos no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con aproximadamente 200M de parámetros en safetensors, la inferencia en fp32 ronda los 0,8 GB y en int8 alrededor de 0,2 GB, aunque el autor no publica cifras exactas de VRAM.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de memoria es suficiente; no se especifican modelos concretos (A100, H100, RTX 4090) en la documentación.
- Cabe en GPU de consumo: sí, con margen amplio en cualquier RTX o equivalente; el autor destaca que es lo bastante pequeño para ejecutarse en CPU.
- Opciones de despliegue: paquete Python srota-turn (pip install srota-turn), integración con Pipecat (pipecat-srota-turn) y uso directo con soundfile para lectura de audio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de clasificador.
- Latencia y throughput: aproximadamente 65 ms por paso de decisión en CPU Apple M1 y 30-40 ms con pesos int8; el autor indica que en CPU cada decisión tarda hoy entre 0,1 y 0,25 segundos en algunos entornos, y que están trabajando en optimizarlo.

## Comparativa con modelos similares

No se dispone en la información proporcionada de una comparativa con modelos alternativos de la misma categoría (clasificación de turnos para agentes de voz). El único punto de referencia publicado es el baseline de actividad de voz (VAD), que obtiene 0,575 y 0,533 de AUC frente a 0,825 y 0,808 de Srota-Turn en las pruebas del autor. Como referencia de tamaño, el encoder base Qwen3-ASR-0.6B tiene 0,6B parámetros, tres veces más que este modelo afinado.

| Modelo | Parametros | Contexto | AUC fin de turno | AUC interrupcion | Licencia |
|---|---|---:|---:|---:|---|
| Srota-Turn | ~200M | no disponible | 0,866 (dev) / 0,894 (test oculto) | 0,806 (dev) / 0,831 (test oculto) | Apache-2.0 |
| Baseline VAD | no disponible | no disponible | 0,575 | 0,533 | no aplica |

## Limitaciones y advertencias

- Solo inglés: el modelo no soporta otros idiomas, lo que limita su uso en mercados hispanohablantes sin reentrenamiento.
- Requiere dos canales separados (llamante y agente); no funciona sobre audio mezclado en un único canal.
- Es un lanzamiento de investigación: el autor indica que se ha probado en llamadas grabadas y no en un producto en vivo.
- Latencia en CPU de 0,1 a 0,25 segundos por decisión en algunos entornos, superior a los 65 ms declarados en M1; puede ser insuficiente para aplicaciones de muy baja latencia sin GPU o sin int8.
- Los umbrales recomendados (0,31 para fin de turno, 0,22 para interrupción) deben recalibrarse sobre llamadas propias; no son universales.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; no hay validación independiente publicada.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en acentos, ruido de fondo o solapamientos atípicos no representados en el corpus de entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero el corpus de entrenamiento Open Yap 1K se usa bajo su propio acuerdo de uso de datos, cuyas condiciones conviene revisar antes de un despliegue comercial.
- No sustituye a un VAD ni a un ASR: es un componente adicional que debe integrarse en un pipeline de voz completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suraj527/srota-turn
- Documentación técnica: https://huggingface.co/Suraj527/srota-turn/blob/main/TECHNICAL.md
- Hilo de casos de uso: https://huggingface.co/Suraj527/srota-turn/discussions/1
- Web de Srota: https://www.susrota.com/
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Dataset otoSpeech full-duplex 280h: https://huggingface.co/datasets/otoearth/otoSpeech-full-duplex-280h
- Dataset otoSpeech full-duplex processed 141h: https://huggingface.co/datasets/otoearth/otoSpeech-full-duplex-processed-141h
- Dataset otoSpeech full-duplex task-oriented 20h: https://huggingface.co/datasets/otoearth/otoSpeech-full-duplex-task-oriented-20h
- Dataset otoSpeech full-duplex task-oriented v2: https://huggingface.co/datasets/otoearth/otoSpeech-full-duplex-task-oriented-v2
- Benchmark TurnBench v2 (dev): https://huggingface.co/datasets/mundo-ai/turn-benchmark-dev
- Contacto del autor: surajprasad8977@gmail.com
