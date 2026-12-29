# yui-mhcp/audio_encoder_256_mel_lstm

## Resumen

`audio_encoder_256_mel_lstm` es un codificador de hablante (speaker encoder) desarrollado por el usuario `yui-mhcp` que transforma espectrogramas mel de audio en vectores normalizados de 256 dimensiones. El modelo se entrena con la funcion de perdida GE2E (Generalized End-to-End Loss for Speaker Verification, arXiv:1710.10467) sobre datos de CommonVoice y VoxForge en frances, de forma que los embeddings de un mismo hablante quedan proximos entre si segun distancia euclidiana.

Forma parte del sintetizador [sv2tts_siwis_v3](https://huggingface.co/yui-mhcp/sv2tts_siwis_v3) y se integra en el proyecto [encoders](https://github.com/yui-mhcp/encoders) del mismo autor, que descarga el modelo automaticamente en su primer uso. Es una pieza de infraestructura para pipelines de clonacion de voz y verificacion de hablante, no un modelo generativo.

El repo tiene un tamano de 0.0 GB y 0 descargas en el momento de la consulta, lo que indica que es un artefacto interno del ecosistema del autor con distribucion muy limitada fuera de ese proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D + LSTM (encoder de audio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: audio de 3 segundos en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | fr (frances) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Keras (libreria `keras`, repo de 0.0 GB; no se especifica formato de ficheros) |

## Arquitectura y entrenamiento

El modelo combina capas convolucionales 1D sobre el espectrograma mel con capas LSTM, tal y como indica la model card ("CNN 1D + LSTM"). La salida es un vector normalizado de 256 valores por clip de audio, disenado para que la distancia euclidiana entre embeddings sea pequena para el mismo hablante y grande entre hablantes distintos.

El entrenamiento utiliza la perdida GE2E, que minimise las distancias intra-hablante y maximiza las inter-hablante dentro de un batch de utterances, siguiendo el paper arXiv:1710.10467. Los datos de entrenamiento son audios en frances de CommonVoice y VoxForge, con clips de 3 segundos. No se indica en la informacion disponible numero de tokens, horas de audio, composicion exacta del dataset, ni si hubo RLHF/DPO (no aplica, al ser un encoder de similitud).

## Capacidades

- Extraccion de embeddings de hablante: convierte audio (espectrograma mel) en un vector de 256 dimensiones normalizado.
- Comparacion de similitud entre hablantes mediante distancia euclidiana con la metrica asociada al modelo (`model.distance_metric`).
- Uso como componente de un sintetizador voice-to-text-to-speech (sv2tts_siwis_v3).
- Entrada de clips de audio; el entrenamiento emplea clips de 3 segundos.
- Sin soporte documentado de tool calling, agentes, vision, audio generativo ni capacidades multilingues mas alla del frances.

## Casos de uso

- Clonacion de voz dentro de un pipeline de sintesis: el encoder genera el embedding de hablante de referencia que alimenta al sintetizador `sv2tts_siwis_v3` para condicionar la voz generada.
- Verificacion de hablante en escenarios controlados (misma sesion de grabacion): con 100% de precision en 12 hablantes de VoxForge dentro de la misma sesion, sirve para demos y validacion interna.
- Agrupacion de hablantes (speaker diarization ligera): agrupar clips anonimos de un corpus frances por cercania de embeddings euclidiana.
- Experimentos academicos con perdida GE2E: el modelo sirve como referencia de implementacion de CNN+LSTM con GE2E en Keras.
- Prototipado de sistemas de identificacion de locutor en el proyecto encoders, que lo descarga automaticamente.
- Filtro de calidad en datasets de voz: detectar clips mal etiquetados comparando el embedding con los del mismo locutor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es una precision del 100% en 12 hablantes de VoxForge dentro de la misma sesion de grabacion, y del 74% en otra sesion distinta.

## Requisitos de hardware

- No se especifica tamano de fichero (repo de 0.0 GB) ni numero de parametros, por lo que no es posible estimar VRAM con precision.
- Por la arquitectura (CNN 1D + LSTM sobre espectrograma mel con salida de 256 dimensiones), es previsible que sea un modelo pequeno y ejecutable en CPU; no obstante, no hay datos confirmados.
- Compatible con Keras/TensorFlow; no se documentan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

No disponible: no se han proporcionado modelos comparables en la informacion recibida. Como referencia generica del dominio, existen codificadores de hablante basados en GE2E (por ejemplo, los del paper arXiv:1710.10467 o implementaciones como SpeechBrain ECAPA-TDNN), pero no hay datos en esta ficha para compararlos numericamente.

## Limitaciones y advertencias

- Entrenado exclusivamente con audio en frances; se espera un rendimiento degradado en otros idiomas.
- Entrenado con clips de 3 segundos: el comportamiento con audios mucho mas largos o muy cortos no esta documentado.
- Sensibilidad a las condiciones de grabacion: la precision cae del 100% al 74% al cambiar de sesion en los 12 hablantes de prueba.
- El propio autor advierte de no usarlo para autenticacion.
- Consideraciones de privacidad: la voz es un dato biometrico; solo debe procesarse con el consentimiento de la persona.
- Licencia AGPL-3.0: presenta obligaciones de copyleft que afectan al uso en servicios en red y a la distribucion derivada; revisar antes de uso comercial cerrado.
- El dataset VoxForge se distribuye bajo GPL, lo que puede tener implicaciones adicionales segun el pais.
- Riesgo de falsos positivos en comparaciones entre sesiones distintas; conviene validar con umbrales calibrados en el dominio de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/yui-mhcp/audio_encoder_256_mel_lstm
- Proyecto encoders: https://github.com/yui-mhcp/encoders
- Sintetizador asociado: https://huggingface.co/yui-mhcp/sv2tts_siwis_v3
- Paper GE2E: https://arxiv.org/abs/1710.10467
- CommonVoice frances: https://commonvoice.mozilla.org/fr/datasets
- VoxForge: http://www.voxforge.org/
