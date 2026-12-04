# ShahirHF/haku-machiwake

## Resumen

Haku Machiwake (待ち分け, "saber cuándo esperar") es un clasificador de audio diseñado para detectar el final de turno (end-of-turn) en agentes de voz. Desarrollado por el usuario ShahirHF, responde a una pregunta concreta y crítica en telefonía conversacional: ¿ha terminado el usuario de hablar? Lo hace a partir únicamente del audio, sin necesidad de transcripción, analizando los últimos 8 segundos de voz a 16 kHz cuando se detecta una pausa.

El modelo se construye sobre la torre de audio de google/embeddinggemma-2 (capas 0-3), a la que añade una cabeza de 202.043 parámetros, sumando un total de 102.043.621 parámetros. Se distribuye en tres formatos (PyTorch, ONNX y Core ML int8) y está pensado para integrarse en pipelines de agentes de voz donde la latencia de respuesta y los cortes falsos son el principal problema de experiencia de usuario.

Su relevancia radica en los resultados que reporta sobre el benchmark público eot-bench de LiveKit: una media del 28,3% de cortes falsos con un presupuesto de latencia de 300 ms en 14 idiomas, frente al 40,6% de Smart Turn v3.2 y el 37,2% de Inworld SAVA. La licencia Apache-2.0 y su reducido tamaño (94 MB en int8) lo hacen desplegable en entornos de producción y en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 4 capas Conformer (torre de audio de EmbeddingGemma 2, capas 0-3) + cabeza de clasificación de 202.043 parámetros |
| Parametros totales | 102.043.621 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana fija de 8 segundos de audio a 16 kHz (últimos 8 s) |
| Tipos de cuantizacion | fp32 (PyTorch bf16/fp16 ejecutado en fp32), ONNX fp32, Core ML int8 |
| Idiomas soportados | 14 idiomas (según evaluación en eot-bench); lista concreta no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (opset 17, batch dinámico), Core ML mlpackage |

## Arquitectura y entrenamiento

El modelo reutiliza las cuatro primeras capas de la torre de audio de EmbeddingGemma 2 (un encoder de tipo Conformer) y añade una cabeza de clasificación de 202.043 parámetros que produce una probabilidad de fin de turno. Durante el ajuste fino se congelan las capas 0-1 y se entrenan las capas 2-3 junto con la cabeza. La entrada es una ventana fija de 8 segundos de audio a 16 kHz, preprocesada con AGC lento, log-mel y cuatro escalares por trama, un pipeline que solo requiere numpy.

El entrenamiento parte del checkpoint v1 (no publicado) y añade datos de diálogo real a dos bandas (llamadas telefónicas y reuniones) y aumentación de ruido de fondo telefónico. El conjunto de datos es pipecat-ai/smart-turn-data-v3.2-train, con licencia CC BY 4.0. El modelo está entrenado para decidir 200 ms después del inicio de una pausa. No se especifica el número de tokens de audio ni la composición detallada del dataset más allá de la fuente citada. No se menciona el uso de RLHF o DPO; el ajuste parece ser supervisado sobre la tarea de clasificación binaria.

## Capacidades

- Detección de fin de turno a partir de audio únicamente, sin transcripción ni ASR.
- Funciona en 14 idiomas, con evaluación específica por idioma en eot-bench.
- Ventana de 8 segundos de audio a 16 kHz mono.
- Salida de probabilidad calibrada (P(end of turn)) que permite aplicar políticas de umbral, retardo de acción y timeout.
- Diseñado para integrarse en agentes de voz con políticas configurables (fast, balanced, safe) ajustables por tráfico.
- Soporte de despliegue en Apple Neural Engine mediante Core ML int8 (unos 22 ms por decisión en un MacBook de la serie M).
- Exportación a ONNX con paridad prácticamente exacta respecto a la referencia PyTorch (diferencia máxima de probabilidad de 1e-6).
- No soporta tool calling, function calling, agentes multi-paso ni generación de texto: es un clasificador de audio, no un modelo generativo.

## Casos de uso

- Agentes de voz en atención al cliente: el modelo decide si el usuario ha terminado de hablar antes de que el agente responda, reduciendo cortes falsos en conversaciones multi-turno telefónicas. Su entrenamiento con llamadas reales lo hace adecuado para este dominio.
- Integración en pipelines de telefonía en tiempo real: al ejecutarse en Core ML int8 con unos 22 ms por decisión, puede puntuar cada pausa 200 ms después de su inicio sin añadir latencia perceptible.
- Reuniones y notas automáticas: aunque el rendimiento en audio de campo lejano es limitado (AUC 0.63 en AMI con micrófono cercano), puede usarse en configuraciones de micrófono próximo para segmentar turnos de habla.
- Asistentes de voz embebidos en dispositivos Apple: el paquete Core ML permite ejecución en la Neural Engine de Macs de la serie M, útil para prototipos y aplicaciones de escritorio.
- Sistemas de subtitulado y transcripción con segmentación de turnos: la señal de fin de turno permite cortar y rotar contextos de ASR de forma más limpia que un simple umbral de silencio.
- Investigación en endpointing y voice activity detection: el modelo y sus resultados en eot-bench sirven como referencia reproducible para comparar políticas de detección de fin de turno en 14 idiomas.
- Despliegue en servidores con ONNX Runtime: el formato ONNX fp32 con batch dinámico permite servir el modelo en infraestructura estándar sin dependencias de Apple.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre eot-bench (LiveKit, 14 idiomas, 16.230 pausas reales), cortes falsos con presupuesto de latencia de 300 ms (menor es mejor):

| Metrica | Este modelo (v2) | v1 | Smart Turn v3.2 | Inworld SAVA | p99lab turn-1-mini |
|---|---:|---:|---:|---:|---:|
| Media en 14 idiomas | 28,3% | 36,5% | 40,6% | 37,2% | No aplica (solo inglés) |
| Inglés (n = 3.902 pausas) | 36,5% | 40,3% | 46,8% | 43,0% | 39,6% |
| Inglés, cohorte general (400 turnos) | 23,5% | 29,4% | 35,2% | 37,0% | 22,6% |
| Idiomas donde es el mejor multilingüe | 14 / 14 | No aplica | 0 / 14 | 0 / 14 | No aplica |
| Tamano | 94 MB int8 | 94 MB int8 | 8 MB | 51 MB | 5,4 MB |

A 600 ms de presupuesto de latencia, la media en 14 idiomas es del 10,7% (v1 12,7%, SAVA 13,0%, Smart Turn 13,9%). En la cohorte general de inglés, p99lab turn-1-mini sigue ligeramente por delante (22,6% frente a 23,5%). En reuniones (AMI), el AUC es de 0,63 con micrófono cercano y 0,54 con micrófono lejano, frente a 0,65/0,61 de Smart Turn.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo PyTorch en fp32 ocupa unos 205 MB de pesos; en la práctica cabe en cualquier GPU con al menos 1 GB de memoria libre. La variante Core ML int8 ocupa 51 MB comprimidos.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para despliegue en servidor, cualquier GPU moderna (RTX 4090, A100, H100) es sobredimensionada para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer, e incluso en CPU y en la Neural Engine de Apple.
- Opciones de despliegue: PyTorch (script eot_model.py), ONNX Runtime (opset 17, batch dinámico), Core ML en dispositivos Apple. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de audio.
- Latencia y throughput: aproximadamente 22 ms por decisión en la Neural Engine de un MacBook de la serie M (ventana de 8 s, Core ML int8, mediana, medido con la máquina bajo carga), más unos pocos milisegundos de preprocesado numpy.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Idiomas | Cortes falsos (300 ms, media 14 idiomas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haku Machiwake (este modelo) | 102 M / 94 MB int8 | 14 | 28,3% | Apache-2.0 | Hugging Face |
| Smart Turn v3.2 | No disponible / 8 MB | 14 | 40,6% | No disponible en la informacion | Referenciado en eot-bench |
| Inworld SAVA | No disponible / 51 MB | 14 | 37,2% | No disponible en la informacion | Referenciado en eot-bench |
| p99lab turn-1-mini | No disponible / 5,4 MB | Solo inglés | No aplica (36,5% en inglés general) | No disponible en la informacion | Referenciado en eot-bench |

## Limitaciones y advertencias

- En inglés, p99lab turn-1-mini (5,4 MB, solo inglés) sigue siendo ligeramente mejor en la cohorte general: 22,6% frente a 23,5% de cortes falsos a 300 ms.
- Las respuestas cortas ("Yes, sir.", "Okay. It's…") siguen siendo difíciles: 49% de cortes falsos a 300 ms, un problema común a todos los modelos pequeños.
- En reuniones con audio de campo lejano y múltiples hablantes el rendimiento es débil: AUC de 0,63 con micrófono cercano y 0,54 con micrófono lejano en AMI.
- El ruido de fondo en la pausa afecta a la probabilidad: añadir dither a −90 dBFS cambia P(end) una media de 0,026 y hasta 0,19. Se recomienda alimentar la captura en bruto, sin dither ni ruido de confort adicional.
- El modelo es de un solo hablante: no sabe qué dijo el agente ni modela a otros hablantes.
- Las despedidas del tipo "thanks, goodbye" seguidas de más habla puntúan alto, y preguntas como "anything else I can help you with?" pueden puntuar bajo.
- Los umbrales y políticas (fast, balanced, safe) están ajustados sobre un conjunto de desarrollo propio; el autor advierte que deben recalibrarse sobre el tráfico real, ya que las distribuciones de puntuación cambian con micrófonos, códecs y dominios.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base EmbeddingGemma 2 también es Apache-2.0 según la model card; conviene verificar las condiciones del modelo base en su repositorio original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShahirHF/haku-machiwake
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Benchmark eot-bench de LiveKit: https://github.com/livekit/eot-bench
- Dataset de entrenamiento: https://huggingface.co/datasets/pipecat-ai/smart-turn-data-v3.2-train
