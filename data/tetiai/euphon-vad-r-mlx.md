# tetiai/euphon-vad-r-mlx

## Resumen

Euphon VAD-R MLX es la conversión a MLX del modelo Euphon VAD-R 1.1.1 de TetiAI S.r.l. (Milán), una red de detección de actividad de voz (VAD) orientada a la gestión de turnos en agentes de voz. A diferencia de un VAD binario clásico, el modelo emite cada 20 ms de audio cuatro probabilidades independientes: si el usuario está hablando (VAD), si ha terminado su turno (end-of-turn), si la voz que se superpone al agente es una interrupción real (barge-in) y si encaja una reacción breve de confirmación (backchannel).

El modelo base tiene 6.519.132 parámetros y está entrenado sobre datos multilingües; esta variante MLX conserva los mismos pesos y produce salidas equivalentes al modelo original en fp32, con una desviación máxima de 0,000002 en las probabilidades y los mismos eventos a los mismos instantes en una conversación de 18 s con dos hablantes. Está pensada para ejecutarse en Apple silicon (macOS 15) y procesa 20 ms de audio en unos 4 ms, lo que permite integrarla en bucles de streaming de baja latencia.

Su relevancia radica en que unifica en un único modelo pequeño las decisiones de turn-taking que normalmente requieren varios componentes (VAD, detector de fin de turno, detector de barge-in y clasificador de backchannel), con licencia Apache 2.0 y despliegue local sin dependencias de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de deteccion de actividad de voz; arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | 6.519.132 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por tramas de 20 ms en streaming; 320 muestras a 16 kHz por paso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors para MLX; no se detallan variantes cuantizadas) |
| Idiomas soportados | multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx |
| Pipeline | voice-activity-detection |
| Tamano del repositorio | 0.0 GB (metadatos del Hub) |
| Frecuencia de muestreo de entrada | 16 kHz, mono, float32 |
| Cadencia de salida | 4 probabilidades cada 20 ms (vad, eot, barge_in, backchannel) |
| Modelo base | tetiai/euphon-vad-r (fine-tune/conversion) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de capas, atencion, convoluciones o estado recurrente). Se sabe que es una red de 6,5 millones de parametros que consume audio a 16 kHz en tramas de 320 muestras (20 ms) y emite, por cada trama, cuatro probabilidades: actividad de voz, fin de turno, barge-in y backchannel. El modelo expone dos modos de uso: `step()`, que devuelve las probabilidades por trama, y `listener()`, que aplica reglas de decision calibradas y emite eventos discretos (`speech_start`, `end_of_turn`, `barge_in`, etc.) con serializacion JSON.

Esta variante MLX es una conversion del modelo base `tetiai/euphon-vad-r` 1.1.1: comparte pesos y salidas con el original en fp32. No se dispone de informacion sobre el numero de tokens de audio, la composicion del dataset de entrenamiento, el uso de RLHF/DPO ni innovaciones tecnicas concretas mas alla de la propia formulacion multi-cabeza de las cuatro tareas. El autor remite a la model card original y al informe tecnico (DOI 10.5281/zenodo.25344354) para resultados, limitaciones y datos de entrenamiento.

## Capacidades

- Deteccion de actividad de voz (VAD) por trama de 20 ms con probabilidad calibrada.
- Deteccion de fin de turno (end-of-turn) para decidir cuando el usuario ha terminado de hablar.
- Deteccion de barge-in: distingue si la voz que se superpone al agente es una interrupcion real.
- Deteccion de backchannel: identifica donde encaja una reaccion breve de confirmacion ("si", "vale", "ajá").
- Procesamiento en streaming con tamano de chunk arbitrario en la API de alto nivel (`listener.push`).
- Salida de eventos discretos con reglas de decision calibradas y serializacion JSON.
- Salida de probabilidades por trama para integrar logica propia.
- Soporte multilingue segun los metadatos del modelo.
- Ejecucion en Apple silicon mediante MLX, con verificacion reproducible (`python verify.py`).

## Casos de uso

- Agentes de voz en tiempo real: el modelo decide en cada trama de 20 ms si el usuario habla y si ha terminado su turno, lo que permite cerrar el turno del asistente sin esperas fijas y reducir la latencia percibida en conversaciones telefonicas o de soporte.
- Gestion de interrupciones (barge-in) en asistentes: cuando el usuario habla por encima del agente, la cabeza `barge_in` distingue una interrupcion real de ruido o de una reaccion breve, evitando que el asistente se calle ante falsos positivos.
- Insercion de backchannels naturales: la cabeza `backchannel` indica donde encaja un "si" o "vale" del agente, lo que hace la conversacion mas natural sin interrumpir el turno del usuario.
- Pipelines de atencion al cliente automatizada: al procesar audio en streaming con chunk arbitrario, el modelo se integra en un bucle de captura de microfono y reproduccion de TTS, gestionando conversaciones multi-turno con deteccion de fin de turno.
- Aplicaciones locales en macOS para desarrolladores: al ejecutarse en MLX sobre Apple silicon con unos 4 ms por cada 20 ms de audio, permite prototipar agentes de voz completamente en local sin enviar audio a la nube.
- Telefonia y centros de contacto: la deteccion de actividad de voz y de fin de turno sirve para segmentar llamadas, medir tiempos de habla y activar el siguiente paso del flujo sin depender de umbrales de energia.
- Evaluacion y depuracion de sistemas de voz: la salida por trama (`vad`, `eot`, `barge_in`, `backchannel`) y los eventos JSON permiten registrar y auditar decisiones de turn-taking en pruebas de regresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de equivalencia con el modelo original en fp32: desviacion maxima de 0,000002 en las probabilidades y los mismos eventos en los mismos instantes en una conversacion de 18 s con dos hablantes. En cuanto a rendimiento, se indica aproximadamente 4 ms de computo por cada 20 ms de audio en Apple silicon (macOS 15, maquina virtual).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 6.519.132 parametros, los pesos en fp32 ocupan aproximadamente 26 MB y en fp16 unos 13 MB, por lo que la huella es muy reducida.
- GPU recomendadas: Apple silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no se mencionan GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple silicon; no aplica a GPU de consumo NVIDIA/AMD porque la libreria es MLX.
- Opciones de despliegue: MLX (`pip install mlx`), con descarga de pesos via `huggingface_hub` (`hf download tetiai/euphon-vad-r-mlx euphon_vadr_mlx.py --local-dir .`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 4 ms por cada 20 ms de audio en Apple silicon (macOS 15, maquina virtual), lo que equivale a un factor de tiempo real de unas 5 veces; el throughput maximo no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / cadencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Euphon VAD-R MLX (este) | 6.519.132 | VAD + end-of-turn + barge-in + backchannel | Tramas de 20 ms en streaming | Apache 2.0 | Hugging Face, libreria MLX |
| Euphon VAD-R (base) | 6.519.132 | VAD + end-of-turn + barge-in + backchannel | Tramas de 20 ms en streaming | Apache 2.0 | Hugging Face |
| Otros VAD (p. ej. Silero VAD) | no disponible en la informacion proporcionada | VAD binario | no disponible | no disponible | no disponible |

La comparativa con alternativas de terceros no se puede completar con datos de la informacion proporcionada; solo se dispone de la relacion entre esta variante MLX y su modelo base, con pesos y salidas equivalentes.

## Limitaciones y advertencias

- La informacion disponible no detalla sesgos conocidos del modelo; el autor remite a la model card original para limitaciones.
- Riesgo de alucinacion no aplica en el sentido habitual (no genera texto), pero si existe riesgo de falsos positivos y falsos negativos en las cuatro cabezas de decision; no se reportan tasas de error.
- El modelo esta disenado para audio a 16 kHz, mono y float32; otras frecuencias o formatos requieren remuestreo previo.
- La conversion es especifica de MLX y Apple silicon; no se documenta soporte para CUDA, ROCm ni CPU generica.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda citar el informe tecnico (DOI 10.5281/zenodo.25344354) segun indica el autor.
- El modelo tiene 50 descargas y 2 likes en el Hub en el momento de la consulta, por lo que la validacion comunitaria es limitada.
- No se documentan variantes cuantizadas ni requisitos de memoria explicitos; las estimaciones de tamano de pesos son calculos a partir del numero de parametros, no datos del autor.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/tetiai/euphon-vad-r-mlx
- Modelo base: https://huggingface.co/tetiai/euphon-vad-r
- Informe tecnico: https://doi.org/10.5281/zenodo.25344354
- Libreria MLX: https://github.com/ml-explore/mlx
- Libreria euphon-vad-r (paquete Python citado en la model card): no disponible como URL directa en la informacion proporcionada
