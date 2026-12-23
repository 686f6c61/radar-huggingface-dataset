# zero-runtime/echo-omni-duplex

## Resumen

echo-omni-duplex es un modelo especializado en deteccion de turnos de habla (turn-taking) para agentes de voz en tiempo real, desarrollado por zero-runtime. Resuelve el problema del "end-of-turn" (EOU) y la deteccion de interrupciones (barge-in) en conversaciones full-duplex, una pieza critica para que un agente de voz sepa cuando el usuario ha terminado de hablar o cuando le esta interrumpiendo. Se publica bajo la pipeline `voice-activity-detection` de Hugging Face y esta orientado a entornos de baja latencia y streaming.

El modelo combina VAD clasico con VAD semantico (etiquetas como `semantic-vad`, `turn-detection`, `backchannel`), lo que sugiere que no solo detecta actividad acustica sino tambien pausas que son linguisticamente finales de turno frente a pausas de duda o continuacion. Esta disenado para integrarse en pipelines de agentes conversacionales (voz a texto, texto a voz, orquestacion de turnos) donde la latencia de decision de turno impacta directamente en la naturalidad percibida.

La informacion publica disponible es limitada: el repositorio figura con 0.0 GB, acceso restringido (gated) y solo se declaran resultados en el benchmark TurnBench v1. No se han publicado detalles de arquitectura, numero de parametros ni contexto en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | zero-runtime-model-license (license: other) |
| Formato de pesos | no disponible |
| Tamano del repo | 0.0 GB |
| Pipeline | voice-activity-detection |
| Libreria | zeroruntime |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo (transformer, SSM, modelo hibrido o red convolucional/recurrente para audio) en la informacion proporcionada. Los tags indican que combina VAD clasico con VAD semantico, lo que sugiere un componente acustico y otro linguistico o contextual, pero no se detalla la composicion ni el numero de parametros.

Tampoco se dispone de datos sobre el conjunto de entrenamiento (horas de audio, composicion, idiomas, si hubo RLHF/DPO o aprendizaje supervisado especifico). El unico dato de evaluacion declarado es su rendimiento en TurnBench v1, un benchmark orientado a turn-taking conversacional. No se confirma ni la innovacion tecnica concreta ni si emplea decodificacion especulativa u otras tecnicas de aceleracion.

## Capacidades

- Deteccion de fin de turno (end-of-turn / EOU) en audio de conversacion, con recall declarado del 97% y tasa de falsos positivos del 7,2% en TurnBench v1.
- Deteccion de interrupciones (barge-in) con recall del 98,4% y tasa de falsos positivos del 10,6% en TurnBench v1.
- VAD semantico: distingue pausas de continuacion de pausas que marcan final de turno, segun los tags del modelo.
- Deteccion de backchannel (senales de escucha como "si", "ajá") segun los tags.
- Operacion en streaming y baja latencia, orientada a agentes de voz en tiempo real.
- Soporte de full-duplex (procesamiento simultaneo de audio entrante y saliente).
- Idioma: ingles unicamente.

## Casos de uso

- Agentes de voz en atencion al cliente: el modelo decide cuando el usuario ha terminado su turno para disparar la respuesta del asistente, evitando cortes prematuros o esperas innecesarias en conversaciones multi-turno.
- Sistemas de barge-in en asistentes de voz: permite que el usuario interrumpa al agente mientras habla y que el sistema detecte la interrupcion y ceda el turno con baja latencia.
- Orquestacion de pipelines de voz (STT -> LLM -> TTS): actua como capa de decision de turno entre el reconocimiento de voz y la generacion de respuesta, reduciendo la latencia percibida en el bucle conversacional.
- Call centers automatizados y IVR avanzados: gestiona transiciones de turno en llamadas reales donde el ruido y las pausas de duda complican la deteccion de fin de habla.
- Asistentes en dispositivos con wake-word y modo conversacional: integrado en un pipeline local, decide cuando cerrar la escucha activa y pasar a procesamiento.
- Evaluacion y benchmarking de agentes conversacionales: sirve como componente de referencia para medir la calidad de turn-taking en sistemas propios frente a TurnBench.
- Sistemas de transcripcion con diarizacion en tiempo real: aporta senales de cambio de turno para segmentar el habla en reuniones o llamadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| End-of-turn detection | TurnBench v1 (test) | Recall | 0,97 | No |
| End-of-turn detection | TurnBench v1 (test) | False-positive rate | 0,072 | No |
| Interruption detection | TurnBench v1 (test) | Recall | 0,984 | No |
| Interruption detection | TurnBench v1 (test) | False-positive rate | 0,106 | No |

Fuente declarada: TurnBench leaderboard (https://turnbench.sesame.com/). No se han publicado resultados de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parametros ni formato de pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la libreria declarada es `zeroruntime`; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el modelo se describe como orientado a streaming y baja latencia, pero sin cifras concretas.

## Comparativa con modelos similares

No se dispone de datos suficientes de modelos comparables en la informacion proporcionada para construir una comparativa fiable (parametros, contexto, licencia y rendimiento de alternativas como detectores de turno basados en VAD o modelos de turn-taking de otros proveedores). No disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de rendimiento multilingue.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- La tasa de falsos positivos del 7,2% en EOU y del 10,6% en interrupciones implica que en produccion habra cortes o activaciones erroneas que conviene mitigar con logica de confirmacion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar, lo que condiciona el uso en pipelines automatizados.
- Licencia `zero-runtime-model-license` (license: other): no se detallan en la informacion disponible las restricciones exactas para uso comercial; es necesario revisar el texto completo de la licencia antes de desplegar en produccion.
- El repositorio figura con 0.0 GB, por lo que no se puede confirmar la disponibilidad ni el formato de los pesos.
- No hay informacion sobre sesgos, robustez frente a ruido, acentos o condiciones acusticas adversas.
- Riesgo de alucinacion no aplicable directamente (modelo de deteccion, no generativo), pero si de clasificacion erronea en condiciones fuera de distribucion.

## Enlaces

- Hugging Face: https://huggingface.co/zero-runtime/echo-omni-duplex
- TurnBench leaderboard: https://turnbench.sesame.com/
- Paper referenciado en tags: arxiv:2612.05869 (no se dispone de URL directa en la informacion proporcionada)
