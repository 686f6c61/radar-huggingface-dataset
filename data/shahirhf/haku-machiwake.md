# ShahirHF/haku-machiwake

## Resumen

Haku Machiwake (待ち分け, "saber cuándo esperar") es un modelo de detección de fin de turno (*end-of-turn*, EOT) puramente acústico y diseñado para ejecución en dispositivo. Lo desarrolla ShahirHF y se publica bajo licencia Apache-2.0. Su tarea es recibir los últimos 8 segundos de audio mono a 16 kHz y, evaluado 200 ms dentro de una pausa, devolver una probabilidad de que el hablante haya terminado su turno. No usa transcripción ni ASR: trabaja solo con señal de audio, lo que reduce latencia y dependencia de servicios externos en agentes de voz.

Arquitectónicamente no es un modelo de lenguaje: reutiliza las 4 primeras capas Conformer de la torre de audio de google/embeddinggemma-2 y añade una cabeza de 202.000 parámetros, con un total de 102.043.621 parámetros según los pesos en safetensors. Se distribuye en tres formatos (PyTorch, ONNX fp32 y Core ML int8 para Apple Neural Engine) y está entrenado sobre 23 idiomas y evaluado sobre 14.

Su relevancia actual está en el *endpointing* de agentes de voz: decidir cuándo el usuario ha dejado de hablar es un problema con impacto directo en la naturalidad de la conversación, y los modelos abiertos pequeños disponibles tenían tasas altas de cortes prematuros. El autor reporta mejoras medibles frente a Smart Turn v3.2 e Inworld SAVA en los 14 idiomas de eot-bench con un presupuesto de latencia de 300 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 4 capas Conformer (torre de audio de EmbeddingGemma 2, capas 0-3) + cabeza de 202k parámetros |
| Parametros totales | 102.043.621 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana fija de 8 s de audio a 16 kHz mono |
| Tipos de cuantizacion | int8 (Core ML), fp32 (ONNX), bf16/fp16 en pesos PyTorch ejecutados en fp32 |
| Idiomas soportados | entrenado en 23 idiomas, evaluado en 14; lista concreta no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (opset 17), Core ML (.mlpackage) |

## Arquitectura y entrenamiento

El modelo toma cinco entradas de forma fija generadas por `eot_preprocess.py` (solo requiere numpy): un AGC lento, log-mel y cuatro escalares por trama. Sobre esas entradas corre un tronco de 4 capas Conformer extraído de la torre de audio de EmbeddingGemma 2, seguido de una cabeza de 202.000 parámetros que produce una única probabilidad. Según la model card, las capas 2 y 3 junto con la cabeza se afinan; el resto permanece congelado.

El entrenamiento usa datos CC BY 4.0: smart-turn-data-v3.2-train (23 idiomas) y diálogo real de dos participantes (llamadas telefónicas y reuniones), con aumentación de telefonía y de ruido de fondo. No se documenta en la información disponible el número de tokens ni si hubo RLHF o DPO; al ser una tarea de clasificación binaria, el ajuste se orienta a la probabilidad de fin de turno. La innovación destacable es el despliegue multiformato con paridad verificada: ONNX fp32 con diferencia máxima de probabilidad de 1e-6 y 40/40 decisiones coincidentes frente a la referencia PyTorch, y Core ML int8 con diferencia máxima de 0,010 y 40/40 decisiones coincidentes en el umbral 0,3574.

## Capacidades

- Clasificación binaria de fin de turno a partir de audio, sin transcripción ni ASR.
- Detección de pausas en conversaciones de dos participantes (llamadas y reuniones).
- Funcionamiento multilingüe: entrenado en 23 idiomas y evaluado en 14.
- Inferencia en dispositivo: Core ML int8 sobre Apple Neural Engine y ONNX para otros entornos.
- Entrada de audio mono a 16 kHz con ventana de 8 s y evaluación 200 ms dentro de la pausa.
- No soporta tool calling, function calling, agentes multi-paso ni generación de texto: es un clasificador de audio.
- No modela el contenido del agente ni a otros hablantes; solo evalúa la señal acústica del hablante actual.

## Casos de uso

- Endpointing en agentes de voz telefónicos: el modelo puntúa cada pausa 200 ms después de que empiece y permite responder cuando la pausa supera el retardo de acción y la probabilidad supera el umbral; con la política "balanced" (umbral 0,53, retardo 0,7 s, timeout 2,0 s) se obtiene un 9,9% de cortes prematuros y 1,19 s de retardo medio en el conjunto de desarrollo.
- Asistentes de voz en dispositivos Apple: el paquete Core ML int8 se ejecuta en el Neural Engine con unos 16 ms por decisión en un M1 (mediana de 300 ejecuciones, p90 17 ms) más unos 2 ms de preprocesado numpy, lo que permite barge-in fluido sin enviar audio a la nube.
- Turnos en sistemas de atención al cliente con latencia ajustada: la política "fast" (umbral 0,52, retardo 0,2 s, timeout 1,5 s) reduce el retardo medio a 0,68 s a costa de un 19,8% de cortes prematuros, adecuada para flujos donde la reanudación es barata.
- Transcripción en streaming con diarización implícita: usar la probabilidad de fin de turno para segmentar el audio antes de enviarlo a un ASR, evitando cortar frases a mitad y mejorando la calidad de la transcripción en llamadas.
- Reuniones y notas automáticas: aunque el rendimiento en campo lejano es débil (AUC 0,63 en AMI con micrófono cercano y 0,54 con micrófono lejano), puede emplearse como señal auxiliar en grabaciones de close-talk para marcar cambios de hablante.
- Integración en pipelines ONNX existentes: el archivo ONNX fp32 con batch dinámico y paridad de 1e-6 frente a PyTorch permite desplegarlo en servidores con vLLM-adyacentes o servicios de inferencia ONNX Runtime sin reentrenar.
- Filtro de silencios en asistentes de dictado: decidir cuándo cerrar un dictado por pausa prolongada usando la política "safe" (umbral 0,66, retardo 1,0 s, timeout 2,5 s), que baja los cortes prematuros al 4,9% con 1,88 s de retardo medio.

## Benchmarks y rendimiento

Datos de eot-bench (protocolo oficial de LiveKit, 14 idiomas, 16.230 pausas reales), cortes prematuros con presupuesto de 300 ms (menor es mejor):

| Metrica | Haku Machiwake | Smart Turn v3.2 | Inworld SAVA | p99lab turn-1-mini |
|---|---:|---:|---:|---:|
| Media en los 14 idiomas | 28,3% | 40,6% | 37,2% | solo inglés |
| Inglés (n = 3.902 pausas) | 36,5% | 46,8% | 43,0% | 39,6% |
| Inglés, cohorte general (400 turnos, 850 pausas) | 23,5% | 35,2% | 37,0% | 22,6% |
| Idiomas donde es el más bajo de los multilingües | 14/14 | 0/14 | 0/14 | no aplica |
| Tamano | 94 MB int8 | 8 MB | 51 MB | 5,4 MB |

A 600 ms, la media en 14 idiomas es 10,7% (SAVA 13,0%, Smart Turn 13,9%). Las tablas por idioma, los cuatro puntos de operación del leaderboard, las cohortes en inglés y las AUC están en `EVAL.md` del repositorio. Los números de los competidores proceden de las ejecuciones comprometidas en el leaderboard de LiveKit y los del modelo se puntuaron con el mismo harness y la misma revisión de dataset.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo es un clasificador de audio de 94 MB en int8 y 205 MB en safetensors, por lo que cabe en memoria de cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime o PyTorch; en Apple Silicon se usa el Neural Engine vía Core ML.
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente; también en CPU y en dispositivos Apple.
- Opciones de despliegue: PyTorch (`eot_model.py` con safetensors), ONNX Runtime (opset 17, batch dinámico) y Core ML (int8, ANE).
- Latencia y throughput: unos 16 ms por decisión en el Neural Engine de un M1 (mediana de 300 ejecuciones, p90 17 ms) más unos 2 ms de preprocesado numpy, es decir, unos 17 ms de extremo a extremo. No se dispone de datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento (cortes a 300 ms) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Haku Machiwake | 102 M / 94 MB int8 | 8 s de audio | 28,3% media 14 idiomas; 36,5% inglés | Apache-2.0 | Hugging Face, ONNX, Core ML |
| Smart Turn v3.2 | no disponible / 8 MB | no disponible | 40,6% media; 46,8% inglés | no disponible en la información | referenciado en eot-bench |
| Inworld SAVA | no disponible / 51 MB | no disponible | 37,2% media; 43,0% inglés | no disponible en la información | referenciado en eot-bench |
| p99lab turn-1-mini | no disponible / 5,4 MB | no disponible | 39,6% inglés; 22,6% cohorte general | no disponible en la información | referenciado en eot-bench |

## Limitaciones y advertencias

- En inglés puro, p99lab turn-1-mini sigue siendo ligeramente mejor en la cohorte general de eot-bench: 22,6% frente a 23,5% de cortes prematuros a 300 ms.
- Las respuestas cortas ("Yes, sir.", "Okay. It's…") siguen siendo difíciles: 49% de cortes a 300 ms, un problema común a todos los modelos pequeños.
- Reuniones con micrófono lejano y varios hablantes: AUC 0,63 en AMI con close-talk y 0,54 con micrófono lejano, frente a 0,65/0,61 de Smart Turn.
- El ruido de fondo en la pausa afecta a la predicción: añadir dither a −90 dBFS cambia P(end) 0,026 de media y hasta 0,19 (40 clips × 3 semillas); debe alimentarse con la captura cruda, sin dither ni ruido de confort.
- No modela lo que dijo el agente ni a otros hablantes; solo evalúa la señal acústica del hablante actual.
- Frases de despedida ("thanks, goodbye") seguidas de más habla puntúan alto, y "anything else I can help you with?" puede puntuar bajo.
- Los umbrales de `config.json` son puntos de partida: las distribuciones de puntuación cambian con micrófonos, códecs y dominios, por lo que hay que calibrar sobre el tráfico propio.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base EmbeddingGemma 2 también es Apache-2.0 según la model card; conviene verificar los términos del modelo base antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShahirHF/haku-machiwake
- Dataset de entrenamiento: https://huggingface.co/datasets/pipecat-ai/smart-turn-data-v3.2-train
- Benchmark eot-bench de LiveKit: https://github.com/livekit/eot-bench
- Modelo base: https://huggingface.co/google/embeddinggemma-2
