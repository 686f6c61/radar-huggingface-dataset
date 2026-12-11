# strangelab/streaming-turn-detection-onnx

## Resumen

`streaming-turn-detection-onnx` es la exportación a ONNX Runtime del modelo `p99turn 2.0.0` de p99lab, publicada por el usuario strangelab. Su función no es generar texto ni audio, sino resolver un problema muy concreto en agentes de voz en tiempo real: decidir cuándo un interlocutor ha terminado su turno, cuándo interrumpe al agente y cuándo hay actividad de voz. Se trata de un modelo de detección de eventos de habla (speech endpointing) que consume audio sincronizado a 16 kHz mono y devuelve puntuaciones por hablante en pasos de 160 ms.

La relevancia de esta ficha está en el formato: el autor original distribuye el modelo en PyTorch, mientras que esta versión lo empaqueta en dos grafos ONNX en FP32 de 21,55 MB totales, eliminando la dependencia de PyTorch en producción. Según la model card, en un Mac con Apple silicon una instalación limpia pasa de 748.232 KiB a 202.792 KiB, un 73 % menos de espacio en disco, y las 46.752 decisiones de umbral medidas coinciden con el runtime original (diferencia absoluta máxima de 0,0001171).

No es un modelo de lenguaje: no tiene parámetros de transformer generativo, ni contexto de tokens, ni capacidades multilingües más allá del inglés. Es un componente de infraestructura para pipelines de voz, y conviene evaluarlo como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de detección de turnos basado en `p99lab/turn-1-mini`; la model card no detalla la topología interna) |
| Parametros totales | No disponible (dos grafos ONNX FP32 de 21,55 MB en total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en tokens; ventana de historial de audio definida por `history_samples` en `config.json` (valor no disponible) |
| Tipos de cuantizacion | FP32 (exportación oficial); no se documentan otras precisiones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encode.onnx`, `decide.onnx`) + `frontend.npz` + `config.json` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base `p99lab/turn-1-mini`. Lo que sí documenta es la interfaz de inferencia: dos grafos ONNX (`encode.onnx` y `decide.onnx`) que se ejecutan sobre `CPUExecutionProvider`, con un frontend mel implementado en NumPy/SciPy a partir de `frontend.npz` (ventana y banco de filtros). El modelo es stateful: `encode` recibe el estado recurrente como entradas adicionales (`state_names`) y el flujo se gestiona mediante `model.stream(channels=N)`, que devuelve un objeto `Stream` al que se le pasan bloques sincronizados con `push([canal_0, canal_1, ...])`.

El procesamiento es por tramas: cada paso de entrada de 160 ms produce ocho puntuaciones de 20 ms por canal, con un hop de 160 muestras y un `nfft` derivado de la ventana del frontend. El modelo admite configuraciones de uno, dos y cuatro canales de voz, además de una señal de actividad de reproducción (playback activity) para distinguir la voz del agente de la del usuario. Los tests de paridad se hicieron sobre dos diálogos Map Task y una reunión AMI, cubriendo uno, dos y cuatro canales, actividad de reproducción y reinicio de stream. No se documentan en la información disponible los datos de entrenamiento, el número de tokens de audio ni si hubo ajuste fino con RLHF o DPO.

## Capacidades

- Detección de fin de turno (end-of-turn) por hablante en audio en streaming.
- Detección de interrupción del hablante (speaker interruption) sobre la reproducción del agente.
- Detección de actividad de voz (voice activity detection) por canal.
- Procesamiento multi-canal sincronizado: 1, 2 o 4 canales de voz.
- Soporte de señal de actividad de reproducción para separar agente y usuario.
- Inferencia stateful con reinicio de stream documentado.
- Ejecución en CPU sin dependencia de PyTorch.
- Salida de puntuaciones cada 20 ms con pasos de entrada de 160 ms, apta para políticas de respuesta en aplicaciones.
- No incluye generación de texto, razonamiento, código, matemáticas, visión ni tool calling.
- Solo inglés.

## Casos de uso

- **Endpointing en agentes de voz telefónicos**: el modelo consume el audio del usuario a 16 kHz y emite puntuaciones de fin de turno cada 20 ms, lo que permite al orquestador decidir cuándo cerrar la captura y lanzar la respuesta del LLM sin depender de silencios fijos.
- **Detección de barge-in en asistentes conversacionales**: con la señal de actividad de reproducción y el canal del usuario, el modelo distingue una interrupción real de un ruido de fondo, evitando que el agente siga hablando cuando el usuario quiere tomar la palabra.
- **Enrutado de turnos en reuniones transcritas en vivo**: con configuración de cuatro canales (por ejemplo, varios micrófonos de sala), las puntuaciones por hablante permiten segmentar quién habla y cuándo en sistemas de actas o subtitulado en directo.
- **Voice activity detection en pipelines de ASR**: las puntuaciones de actividad de voz se pueden usar como filtro previo para no enviar silencio al recogniser, reduciendo coste de transcripción en despliegues con muchos streams concurrentes.
- **Despliegue en edge o contenedores sin GPU**: al ejecutarse en ONNX Runtime sobre CPU con 21,55 MB de pesos FP32, encaja en dispositivos con poca memoria y en servicios donde no se quiere arrastrar PyTorch (la model card reporta un 73 % menos de disco en una instalación limpia en Apple silicon).
- **Test de regresión de políticas de diálogo**: las 46.752 decisiones de umbral reproducidas de forma idéntica al runtime PyTorch permiten usar esta exportación como referencia en CI para validar cambios en la lógica de respuesta sin recalcular con el modelo original.
- **Prototipado de agentes duplex**: el ejemplo de la model card con el dataset Perit Duplex Support English (rol de soporte grabado, CC BY 4.0) sirve para montar un banco de pruebas de conversaciones agente-usuario con dos canales sincronizados.

## Benchmarks y rendimiento

| Comprobación | Resultado |
|---|---|
| Decisiones de umbral que coinciden con el runtime PyTorch | 46.752 de 46.752 |
| Diferencia absoluta máxima de puntuación | 0,0001171 |
| Instalación limpia en Apple silicon con ONNX Runtime | 202.792 KiB |
| Instalación limpia en Apple silicon con PyTorch | 748.232 KiB |
| Reducción de espacio en disco | 73 % |
| Pesos ONNX FP32 totales | 21,55 MB |
| Tamaño del repositorio | 0,0 GB (según Hugging Face) |

Los tests de paridad se realizaron sobre dos diálogos Map Task y una reunión AMI, con uno, dos y cuatro canales, actividad de reproducción y reinicio de stream. La propia model card advierte que estas pruebas miden paridad de conversión sobre habla grabada y que la precisión en dominios nuevos no se ha medido. No se han publicado resultados de benchmarks de precisión (tasa de falsos positivos, latencia de detección, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM**: no requiere GPU; la exportación está pensada para `CPUExecutionProvider`.
- **Memoria RAM**: no documentada explícitamente; los pesos suman 21,55 MB en FP32 y el frontend mel se carga desde `frontend.npz`, por lo que la huella es muy reducida.
- **GPU recomendadas**: no aplica; no se documenta soporte de CUDA, ROCm ni CoreML en esta exportación.
- **Consumer GPU**: irrelevante para este modelo; el objetivo es ejecución en CPU.
- **Opciones de despliegue**: ONNX Runtime (versión probada en el ejemplo: `onnxruntime==1.32.0`), con dependencias `numpy==2.5.5`, `scipy==1.18.1`, `soundfile==0.14.0` y `huggingface-hub==2.4.0` sobre Python 3.12. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- **Latencia y throughput**: no disponibles. El ejemplo reporta 1.496 tramas por canal para 30 segundos de audio y ocho puntuaciones de 20 ms por paso de 160 ms, pero no se publican cifras de latencia ni de streams concurrentes por núcleo.

## Comparativa con modelos similares

| Modelo | Tipo | Canales | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `strangelab/streaming-turn-detection-onnx` | Detección de turnos e interrupciones | 1, 2, 4 | ONNX FP32 | Apache 2.0 | Hugging Face |
| `p99lab/turn-1-mini` (modelo base) | Detección de turnos e interrupciones | No disponible en la información | PyTorch | No disponible en la información | Hugging Face |
| Detectores VAD genéricos (p. ej. Silero VAD) | Voice activity detection | 1 | ONNX / PyTorch | No disponible en la información | Hugging Face / GitHub |

La comparación con VAD genéricos es limitada: un VAD detecta presencia de voz, mientras que este modelo añade fin de turno e interrupción con señal de reproducción y soporte multi-canal. No se dispone de datos de precisión comparada entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés (`language: en`); no se documenta comportamiento en otros idiomas.
- La precisión en dominios nuevos no se ha medido: la model card solo reporta paridad de conversión sobre Map Task y AMI.
- El modelo no genera texto ni razona; cualquier lógica de respuesta debe implementarse externamente aplicando una política sobre las puntuaciones.
- Los umbrales de decisión no vienen calibrados para todos los casos; el ejemplo de la model card remite a las reglas recomendadas del modelo original.
- El estado del stream es stateful: hay que gestionar correctamente el reinicio (`stream reset`) entre sesiones para no arrastrar historial.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `p99lab/turn-1-mini` debe verificarse por separado; su licencia no se detalla en la información disponible.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado sobre habla en inglés puede degradarse con acentos no representados en el corpus de entrenamiento.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos o negativos en la detección de turnos, que pueden provocar cortes prematuros o respuestas solapadas en producción.
- El repositorio reporta 0,0 GB de tamaño y 89 descargas en el momento de la consulta; conviene verificar la integridad de los ficheros antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/streaming-turn-detection-onnx
- Modelo base: https://huggingface.co/p99lab/turn-1-mini
- Datos de benchmark y setup de test: `benchmark.json` en el repositorio del modelo
- AMI Meeting Corpus: https://groups.inf.ed.ac.uk/ami/corpus/
- Audio de ejemplo AMI (track 0): https://groups.inf.ed.ac.uk/ami/AMICorpusMirror/amicorpus/IS1001c/audio/IS1001c.Headset-0.wav
- Audio de ejemplo AMI (track 1): https://groups.inf.ed.ac.uk/ami/AMICorpusMirror/amicorpus/IS1001c/audio/IS1001c.Headset-1.wav
- Dataset Perit Duplex Support English: https://huggingface.co/datasets/perit-ai/perit-duplex-support-en
- Grabación de ejemplo Perit: https://huggingface.co/datasets/perit-ai/perit-duplex-support-en/resolve/2b280ef137530d682212d33916c3b6986d0d72ab/data/96_AGT-Aldo_CUS-Michael_2m22s.wav
