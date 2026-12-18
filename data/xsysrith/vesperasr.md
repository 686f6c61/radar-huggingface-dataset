# Xsysrith/VesperASR

## Resumen

VesperASR-Adaptive-EOU es un sistema de deteccion de fin de turno (end-of-turn, EOU) y transcripcion en streaming para agentes de voz, desarrollado por el usuario Xsysrith. No es un modelo de lenguaje generativo, sino un conjunto de cabezas pequenas (20 millones de parametros) que leen el encoder de NVIDIA Nemotron 3.5 ASR Streaming 0.6B, congelado, y anaden decisiones de temporizacion de turno, barge-in y deteccion de susurros sobre la transcripcion.

El problema que resuelve es el de los temporizadores de silencio fijos en agentes conversacionales de voz: en lugar de esperar un umbral fijo de silencio, el modelo adapta la espera segun lo dicho, como se ha dicho y como ha ido el turno. Una unica llamada `push` por bloque de audio devuelve eventos (palabras, Send, Commit, Cancel, Interrupt) que permiten arrancar el LLM antes de que el usuario termine de forma definitiva y cancelar respuestas si el usuario continua hablando.

La relevancia actual reside en que propone una alternativa medible a los detectores de fin de turno basados en silencio o en modelos tipo Smart Turn, con un benchmark propio (TurnBench v2) y una integracion directa con Pipecat. El modelo se distribuye en ONNX y PyTorch, ocupa 1.9 GB en el repositorio y esta orientado a despliegue en CPU y GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ASR en streaming (Nemotron 3.5 ASR Streaming 0.6B, congelado) mas cabezas de deteccion de turno (20M parametros) |
| Parametros totales | Base ASR 0.6B mas 20M de cabezas; total exacto no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de streaming por bloques de audio) |
| Tipos de cuantizacion | int8 (encoder con pesos fp16 en GPU, pesos 8-bit en CPU, decoder y joiner int8, cabezas int8) |
| Idiomas soportados | Ingles (entrenado y evaluado en conversacion en ingles); el ASR hereda los idiomas de Nemotron con `lang="auto"`, pero la temporizacion de turno en otros idiomas no esta probada |
| Licencia | MIT y OpenMDW 1.1 (`mit-and-openmdw-1.1`) |
| Formato de pesos | ONNX (encoder, decoder, joiner) y PyTorch pickle `.pt` (cabezas) |

## Arquitectura y entrenamiento

VesperASR combina un encoder ASR en streaming de NVIDIA (Nemotron 3.5 ASR Streaming 0.6B) que permanece congelado, con un conjunto de cabezas entrenadas de aproximadamente 20 millones de parametros que leen las salidas intermedias (taps) del encoder. Entre las cabezas se incluyen VesperTurn (una red int8 que decide el fin de turno), VesperSend (la politica de envio al LLM) y VesperVocalization (cabeza opcional de deteccion de susurros). El runtime expone una API de streaming con una llamada `push` por bloque de audio de 16 kHz mono, que emite eventos Word, Send, Transcript, Commit, Cancel e Interrupt.

El entrenamiento de las cabezas se realizo sobre conversacion en ingles, segun indica la model card. No se detallan el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos no estan disponibles. La innovacion destacable es la politica adaptativa de fin de turno: no hay un temporizador de silencio fijo, sino que la espera varia segun el contenido y la evolucion del turno, con presets configurables (instant, snappy, balanced, careful, patient) y un modo `policy="threshold"` para una decision unica de mantener o completar.

## Capacidades

- Transcripcion ASR en streaming por bloques de audio, con emision de palabras a medida que se reconocen.
- Deteccion de fin de turno adaptativa con dos umbrales: Send (el usuario probablemente ha terminado, se puede arrancar el LLM) y Commit (el usuario ha terminado con certeza, se puede empezar a hablar).
- Deteccion de barge-in: el modelo emite Interrupt cuando el usuario habla por encima del agente.
- Cancelacion de respuestas: si el usuario continua tras un Send, se emite Cancel para descartar la respuesta en curso.
- Deteccion de susurros: cada transcripcion indica si se ha susurrado (cabeza VesperVocalization, opcional).
- Integracion como servicio speech-to-text de Pipecat que toma las decisiones de turno por si mismo.
- Soporte multilingue limitado al reconocedor base (Nemotron), no validado para la temporizacion de turno.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni vision; no es un modelo generativo.

## Casos de uso

- Agentes de voz en atencion al cliente: el modelo permite arrancar el LLM en cuanto el usuario probablemente ha terminado (mediana de 0.33 s tras una frase acabada en el preset balanced) y empezar a hablar a los 0.83 s, reduciendo la latencia percibida frente a temporizadores de silencio fijos.
- Sistemas con barge-in: en llamadas donde el usuario interrumpe al agente, la emision de Interrupt permite cortar la respuesta y reanudar la escucha, algo critico en asistencia telefonica y soporte tecnico.
- Integracion en pipelines Pipecat: el repositorio incluye `vesperasr_pipecat.py`, que permite sustituir el servicio STT estandar por VesperASR y delegar en el las decisiones de turno sin logica adicional.
- Deteccion de susurros en entornos sensibles: la cabeza VesperVocalization marca si el usuario ha susurrado, util en contextos donde el habla en voz baja debe tratarse de forma distinta (por ejemplo, interfaces de voz en entornos compartidos).
- Despliegue en CPU para prototipos y edge: el encoder `encoder_taps_cpu.onnx` con pesos de 8 bits permite ejecutar el sistema sin GPU, adecuado para demos locales o dispositivos con recursos limitados.
- Evaluacion de politicas de turno: el modo `policy="threshold"` y los presets permiten comparar estrategias de espera (instant frente a patient) en un mismo pipeline para ajustar el equilibrio entre latencia y falsos cortes.
- Transcripcion en streaming con temporizacion de turno para investigacion en dialogo: los eventos Word, Send y Commit proporcionan anotaciones de turno alineadas con el audio, utiles para construir datasets o evaluar modelos de dialogo.

## Benchmarks y rendimiento

La model card proporciona resultados en el leaderboard TurnBench v2 (conjunto de test oculto), con fecha de 15 de diciembre de 2026:

| Metrica | VesperASR-Adaptive-EOU | VesperASR-0.7B-EOU | Smart Turn re-ajustado | Temporizador de silencio 0.7 s |
|---|---|---|---|---|
| AUC fin de turno | 0.872 | 0.823 | no disponible | no disponible |
| AUC interrupcion a +200 ms | 0.831 | 0.801 | no disponible | no disponible |
| Posicion en TurnBench v2 | 6 de 16 (ambas tareas) | no disponible | no disponible | no disponible |
| Mediana de envio tras frase acabada | 0.33 s | no disponible | 1.57 s | 0.83 s |
| Inicio de respuesta permitido | 0.83 s | no disponible | no disponible | 0.83 s |
| Cortes en pausas a mitad de idea | 3.0% | no disponible | 5.5% | 21% |

Los datos de Smart Turn y del temporizador de silencio provienen de la comparativa de la model card sobre 749 frases acabadas y 600 pausas a mitad de idea. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1.9 GB; el encoder en GPU usa int8 con pesos fp16, por lo que la huella en VRAM es del orden de 1-2 GB, aunque no se proporciona una cifra exacta.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona ejecucion en GPU NVIDIA con `vesperasr[gpu]` tras instalar una build CUDA de PyTorch.
- Compatibilidad con GPU de consumo: no disponible; el tamano reducido (0.6B base mas 20M de cabezas) sugiere que cabria en GPU de consumo, pero no hay datos confirmados.
- Opciones de despliegue: runtime propio `vesperasr` (instalacion via pip con extras `cpu`, `mic` o `gpu`), archivos ONNX para encoder, decoder y joiner, y servicio Pipecat mediante `vesperasr_pipecat.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en el preset balanced, mediana de 0.33 s hasta Send y 0.83 s hasta Commit; no se proporcionan cifras de throughput (bloques por segundo) ni latencia por bloque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VesperASR-Adaptive-EOU | 0.6B ASR congelado + 20M cabezas | no disponible (streaming) | AUC 0.872 EOU / 0.831 interrupcion; 3.0% cortes | MIT y OpenMDW 1.1 | Hugging Face y GitHub |
| VesperASR-0.7B-EOU | no disponible | no disponible | AUC 0.823 EOU / 0.801 interrupcion | no disponible | no disponible |
| Smart Turn (re-ajustado) | no disponible | no disponible | 1.57 s mediana de envio; 5.5% cortes | no disponible | no disponible |
| Temporizador de silencio 0.7 s | no aplica | no aplica | 0.83 s mediana de envio; 21% cortes | no aplica | no aplica |

La comparativa se limita a los datos de la model card; no se dispone de informacion sobre otros detectores de fin de turno ni sobre el modelo base Nemotron 3.5 ASR Streaming 0.6B en terminos comparativos.

## Limitaciones y advertencias

- Las cabezas se entrenaron y evaluaron solo en conversacion en ingles; el comportamiento en otros idiomas no esta probado, y los idiomas tonales pueden ser mas dificiles.
- El ASR hereda las limitaciones de Nemotron, incluidos sus sesgos y riesgos de alucinacion en transcripcion; no se detallan sesgos concretos.
- No realiza cancelacion de eco: la senal del microfono no debe contener la voz del propio agente (se requieren auriculares o cancelacion de eco externa).
- La licencia es compuesta (`mit-and-openmdw-1.1`) y remite a un enlace externo del repositorio GitHub; las condiciones exactas de uso comercial no estan detalladas en la model card.
- Los archivos `.pt` son pickles de PyTorch: solo deben cargarse desde este repositorio o desde la release oficial de GitHub, y `get_models.py` verifica sus sumas SHA-256.
- El modelo no es generativo: no produce texto libre ni respuestas, solo transcripcion y eventos de turno; cualquier uso como asistente requiere un LLM externo.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica un proyecto reciente y poco validado por la comunidad.
- No se proporcionan datos de contexto maximo, throughput ni requisitos exactos de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xsysrith/VesperASR
- Repositorio GitHub (codigo, documentacion y resultados): https://github.com/Xsysrith/VesperASR
- Licencias: https://github.com/Xsysrith/VesperASR#licences
- Resultados TurnBench: https://github.com/Xsysrith/VesperASR/blob/main/TURNBENCH.md
- Demo en video (45 segundos): https://www.youtube.com/watch?v=iAGSRQjhzHE
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Pipecat: https://github.com/pipecat-ai/pipecat
