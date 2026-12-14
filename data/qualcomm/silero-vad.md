# qualcomm/Silero-VAD

## Resumen

Silero-VAD es un detector de actividad de voz (VAD, Voice Activity Detection) compacto y orientado a produccion, desarrollado originalmente por Silero y reempaquetado por Qualcomm para su despliegue optimizado en dispositivos con chipset Snapdragon y plataformas Dragonwing. El modelo procesa fragmentos de audio de 32 ms a 16 kHz y devuelve una probabilidad de voz por fragmento, lo que permite segmentar habla en tiempo real tanto en streaming como sobre ficheros completos.

La relevancia de esta version concreta reside en su exportacion a runtimes de Qualcomm (ONNX, QNN_DLC y TFLite) y en su perfilado sobre la NPU de los SoC de la compania, con tiempos de inferencia inferiores a 0,25 ms por fragmento en todos los dispositivos medidos. Esto lo convierte en una pieza practica para pipelines de voz en el borde (asistentes, transcripcion, telefonia), donde el coste computacional y el consumo energetico son criticos.

El modelo es extremadamente pequeno (0,24 M de parametros, 2,27 MB en float) y se distribuye bajo licencia MIT. No es un modelo de lenguaje ni un sistema de reconocimiento de habla: su unica funcion es clasificar fragmentos de audio como voz o no voz, actuando como etapa de preprocesado para sistemas mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM (red recurrente) para clasificacion binaria por fragmento |
| Parametros totales | 0,24 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa fragmentos de 512 muestras (32 ms a 16 kHz) |
| Tipos de cuantizacion | float; w8a16_mixed_int16 |
| Idiomas soportados | no disponible (entrenado en un corpus multilingue segun la model card, sin listado de idiomas) |
| Licencia | MIT |
| Formato de pesos | ONNX, QNN_DLC, TFLite (exportaciones para Qualcomm AI Hub); pesos PyTorch originales via el repositorio de snakers4 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura basada en LSTM que consume ventanas de 512 muestras de audio a 16 kHz (32 ms) y emite una probabilidad de voz por ventana. Esta concepcion por fragmentos, con estado recurrente, es la que habilita el procesamiento en streaming con latencia de un solo bloque y sin necesidad de ventanas solapadas grandes.

La model card indica que el modelo fue entrenado sobre un corpus multilingue de gran tamano, pero no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino supervisado. La innovacion tecnica principal de esta publicacion no esta en el entrenamiento, sino en la exportacion y optimizacion para NPU de Qualcomm: se ofrecen variantes en precision float y w8a16_mixed_int16 compiladas con QAIRT 2.51 y ejecutables sobre ONNX Runtime, QNN y TFLite. La model card referencia el paper arXiv:2108.10447 como base del modelo original.

## Capacidades

- Deteccion de actividad de voz en tiempo real sobre flujos de audio, con resolucion temporal de 32 ms.
- Procesamiento de audio por fichero completo, generando segmentos de habla.
- Salida de probabilidad de voz por fragmento, lo que permite umbrales ajustables y postprocesado (suavizado, histéresis).
- Funcionamiento en streaming con estado recurrente, adecuado para llamadas, asistentes y transcripcion en vivo.
- Ejecucion en NPU de chipsets Snapdragon y plataformas Dragonwing, con latencias por debajo de 0,25 ms por fragmento.
- No soporta tool calling, agentes, vision, audio generativo ni razonamiento multi-paso; es exclusivamente un clasificador de audio.
- Capacidades multilingues: no documentadas de forma explicita; al operar sobre caracteristicas acusticas, la deteccion de voz es en gran medida independiente del idioma, pero no se ofrece listado ni evaluacion por idioma.

## Casos de uso

- Asistentes de voz en movil: el detector se ejecuta en la NPU antes del reconocimiento de habla para activar el microfono solo cuando hay voz, reduciendo consumo y falsos positivos. Su tamano de 2,27 MB y latencia inferior a 0,1 ms en Snapdragon 8 Elite lo hacen viable en el propio dispositivo.
- Transcripcion y subtitulado en tiempo real: segmentar el audio en tramos de habla antes de enviarlos a un ASR, evitando procesar silencios y reduciendo coste de inferencia en la nube.
- Telefonia y centros de contacto: deteccion de turnos de palabra y de silencios en llamadas VoIP para gestionar barge-in y medir tiempos de habla.
- Reuniones y notas automaticas: filtrado de segmentos con voz en grabaciones largas antes de la diarizacion o el resumen, con procesamiento por bloques de 32 ms.
- Dispositivos IoT y wearables: activacion por voz en hardware de bajas prestaciones gracias a los 0,24 M de parametros y a las exportaciones TFLite y QNN_DLC.
- Pipelines de datos de audio a gran escala: preprocesado por lotes para eliminar silencio y ruido no vocal antes de entrenar modelos de ASR o de habla.
- Sistemas de push-to-talk y cancelacion de ruido: integracion como etapa de compuerta que solo deja pasar audio con voz al codificador.

## Benchmarks y rendimiento

La model card no publica metricas de calidad (precision, recall, AUC) sobre conjuntos de evaluacion. Si se incluyen mediciones de latencia y memoria por dispositivo en la NPU, que se resumen a continuacion para las variantes float y w8a16_mixed_int16.

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 0,072 | 0-24 |
| Snapdragon 8 Elite | ONNX | float | 0,071 | 0-24 |
| Snapdragon X2 Elite | ONNX | float | 0,058 | 1-1 |
| Snapdragon X Elite | ONNX | float | 0,072 | 0-0 |
| Snapdragon 8 Gen 3 | ONNX | float | 0,078 | 0-35 |
| Snapdragon 8 Gen 1 | ONNX | float | 0,128 | 0-40 |
| Dragonwing IQ-8275 | ONNX | float | 0,22 | 0-4 |
| Dragonwing QCS8550 (Proxy) | ONNX | float | 0,098 | 0-2 |
| QCS8450 | ONNX | float | 0,128 | 0-40 |
| Dragonwing IQ-9075 | ONNX | float | 0,108 | 0-4 |
| Dragonwing IQ-X7181 | ONNX | float | 0,072 | 0-0 |
| Dragonwing Q-8750 | ONNX | float | 0,071 | 0-24 |
| Snapdragon 8 Elite Extreme Gen 6 | ONNX | float | 0,061 | 0-25 |
| Snapdragon 8 Elite Gen 6 | ONNX | float | 0,064 | 0-25 |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a16_mixed_int16 | 0,069 | 0-25 |
| Snapdragon X2 Elite | ONNX | w8a16_mixed_int16 | 0,069 | 1-1 |
| Snapdragon 8 Gen 3 | ONNX | w8a16_mixed_int16 | 0,084 | 0-34 |
| Dragonwing IQ-8275 | ONNX | w8a16_mixed_int16 | 0,097 | 0-4 |
| Dragonwing IQ-9075 | ONNX | w8a16_mixed_int16 | 0,102 | 0-3 |

No se han publicado resultados de benchmarks de calidad (accuracy, F1, AUC) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el modelo en float ocupa 2,27 MB de pesos; la memoria pico medida en NPU oscila entre 0 y 40 MB segun el chipset. Cabe holgadamente en cualquier dispositivo con unos pocos megabytes libres.
- GPU recomendadas: no se documentan requisitos de GPU de escritorio. El foco esta en la NPU integrada de los SoC Snapdragon y Dragonwing listados en la tabla de rendimiento.
- GPU de consumo: al ser un modelo de 0,24 M de parametros, se ejecuta sin problema en CPU y en cualquier GPU de consumo (por ejemplo, RTX 4090 o inferiores) mediante ONNX Runtime, aunque no se publican latencias para esos entornos.
- Opciones de despliegue: ONNX Runtime (1.28.0 y 1.30.0), QAIRT 2.51 con QNN_DLC, TFLite, y exportacion personalizada mediante la libreria Qualcomm AI Hub Models. Los pesos PyTorch originales pueden ejecutarse con la implementacion de snakers4/silero-vad.
- Latencia y throughput: entre 0,058 y 0,22 ms por fragmento de 32 ms en NPU, lo que supone un margen de tiempo real superior a dos ordenes de magnitud. El throughput depende del runtime y del dispositivo; no se publican cifras agregadas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Silero-VAD (esta ficha) | 0,24 M | 32 ms a 16 kHz | MIT | LSTM por fragmento, optimizado para NPU Qualcomm | Hugging Face, Qualcomm AI Hub |
| WebRTC VAD | no disponible | tramas de 10/20/30 ms | BSD | Basado en reglas y energia espectral | Integrado en WebRTC |
| Silero-VAD original (snakers4) | 0,24 M | 32 ms a 16 kHz | MIT | LSTM, pesos PyTorch y ONNX genericos | GitHub, PyPI |

La comparativa con otros detectores neuronales de voz (por ejemplo, MarbleNet o modelos VAD de NVIDIA NeMo) no esta disponible en la informacion proporcionada. Frente a WebRTC VAD, el enfoque neuronal de Silero-VAD suele ofrecer mejor robustez en ruido, pero no se aportan metricas comparativas en esta publicacion.

## Limitaciones y advertencias

- No se publican metricas de calidad ni evaluaciones por idioma o dominio; el rendimiento real depende del umbral elegido y del ruido de fondo.
- El modelo solo distingue voz de no voz; no identifica hablante, idioma ni contenido.
- La model card no detalla sesgos del corpus de entrenamiento; al ser un detector acustico, puede comportarse de forma distinta ante determinados acentos, edades o tipos de microfono.
- Riesgo de falsos positivos ante musica vocal, ruido de television o voces sinteticas, no cuantificado en la documentacion.
- Las latencias publicadas corresponden exclusivamente a NPU de chipsets Qualcomm; no hay datos de rendimiento en CPU, GPU de escritorio ni en otros aceleradores.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo original de Silero y las condiciones de las herramientas de exportacion de Qualcomm.
- El repositorio de Hugging Face registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una publicacion reciente y poca validacion comunitaria.
- Para produccion, es recomendable aplicar suavizado temporal y umbrales calibrados sobre datos propios, ya que el modelo entrega probabilidades por fragmento sin postprocesado incluido.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Silero-VAD
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/silero_vad
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/silero_vad
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementacion original de Silero-VAD: https://github.com/snakers4/silero-vad
- Paper de referencia: https://arxiv.org/abs/2108.10447
- Web de Qualcomm: https://www.qualcomm.com/
