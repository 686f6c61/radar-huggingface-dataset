# Scicom-intl/Clearline-VAD

## Resumen

Clearline-VAD es un detector de actividad de voz (VAD) desarrollado por Scicom-intl, diseñado específicamente como alternativa directa a `silero.VAD` dentro de agentes construidos con LiveKit. El modelo resuelve el problema de segmentar habla frente a silencio y ruido en tiempo real, ejecutándose íntegramente en un único hilo de CPU mediante onnxruntime y numpy, sin dependencia de PyTorch ni de GPU. Esto lo hace especialmente adecuado para despliegues de telefonía y agentes de voz donde el coste por llamada y la latencia importan.

La arquitectura es una red neuronal pequeña exportada a ONNX que procesa audio a 16 kHz y emite una probabilidad de voz cada 16 ms (ventana de 256 muestras) o cada 32 ms (ventana de 512 muestras). Se distribuyen dos variantes principales: una "release" de 55.000 parámetros, orientada a maximizar turnos detectados y finalizaciones a tiempo en reuniones, y una "distilled" de 127.000 parámetros, orientada a entornos ruidosos y telefonía. El repositorio ocupa aproximadamente 0,1 GB e incluye el plugin de LiveKit en el directorio `clearline/`.

Su relevancia actual radica en que ofrece una mejora medible frente a Silero v6 en consumo de CPU (60 µs frente a 103 µs por cada 32 ms de audio en un núcleo Xeon) y en métricas de detección de turnos dentro de la máquina de estados de LiveKit, manteniendo una precisión de frame ROC-AUC comparable o superior en la mayoría de los conjuntos de prueba. La licencia no está declarada en la información disponible, lo que supone un caveat importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequena exportada a ONNX (detalle de capas no disponible) |
| Parametros totales | 55.000 (release) / 127.000 (distilled) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (procesamiento por ventanas de 256 o 512 muestras; actualizacion cada 16 o 32 ms) |
| Tipos de cuantizacion | no disponible (se distribuyen ficheros ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | multilingue (deteccion de voz independiente del idioma) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`clearline_vad.onnx`, `clearline_vad_distilled.onnx`, variantes `*_256.onnx`) |

## Arquitectura y entrenamiento

El modelo es una red neuronal de muy bajo parametraje (55k y 127k) exportada a formato ONNX para inferencia en CPU con onnxruntime. Procesa audio a 16 kHz y produce una probabilidad de voz por ventana de 256 muestras (16 ms) o 512 muestras (32 ms), segun la variante cargada. El plugin de LiveKit incluido remuestrea internamente audio de 8, 24, 32 y 48 kHz, de modo que el modelo siempre opera a su tasa nativa. No se detalla en la model card la topologia exacta (capas, tipo de bloque, atencion o convolucion), por lo que ese dato queda como no disponible.

Ambas variantes se entrenaron sobre audio que previamente ha pasado por un filtro de ruido, lo que refleja el flujo real de un agente LiveKit (filtro antes del VAD). La seleccion de hiperparametros y umbrales se hizo exclusivamente sobre conjuntos de desarrollo (AMI dev y VoxConverse dev, en banda ancha y a traves de codec telefonico), y ningun corpus de test se incluyo en entrenamiento. No se documentan en la informacion disponible el numero de tokens de audio, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un VAD, en cualquier caso). La innovacion principal es la eficiencia: inferencia en un solo hilo de CPU con coste de 60 µs por 32 ms de audio, y reutilizacion de una misma inferencia para dos streams del mismo VAD sobre el mismo audio.

## Capacidades

- Deteccion de actividad de voz en tiempo real con probabilidad por frame cada 16 ms o 32 ms.
- Funcionamiento en un unico hilo de CPU con onnxruntime y numpy, sin PyTorch ni GPU.
- Compatibilidad directa como sustituto de `silero.VAD` en agentes LiveKit (`VAD.load()`).
- Remuestreo interno de audio a 8, 24, 32 y 48 kHz dentro del plugin.
- Soporte de audio de banda ancha y telefonico (wideband y telephone).
- Umbral de activacion configurable (0,825 por defecto; 0,875 con `window=256`) y suavizado configurable via `smoothing_alpha` (0,35 por defecto).
- Variante destilada optimizada para salas ruidosas, telefonia y segmentacion offline.
- Modo `legacy_stream=True` para usar el bucle de stream propio de LiveKit sobre el mismo modelo.
- Integracion alternativa via STT-API (`ClearlineVAD.load(variant="distilled")`) y uso con ONNX en crudo sin LiveKit.
- Capacidad multilingue por diseno (la deteccion de voz no depende del idioma).

## Casos de uso

- Agentes de voz en LiveKit: sustitucion directa de `silero.VAD` en `AgentSession` con `VAD.load()`, reduciendo el consumo de CPU del VAD del 4,3% al 1,6% de un nucleo por llamada.
- Telefonia y centros de llamadas: el modelo maneja audio telefonico y codecs de telefonia con ROC-AUC de frame de 0,924 a 0,939 en FLEURS a traves de cinco codecs, lo que lo hace adecuado para deteccion de turno en llamadas.
- Segmentacion offline de reuniones y retransmisiones: la variante release detecta mas turnos que Silero v6 en 7 de 10 conjuntos y finaliza turnos a tiempo en el 75,7% de los casos.
- Salas ruidosas y entornos con ruido de fondo: la variante distilled reduce falsos disparos a 21,4 por hora en 10 conjuntos (frente a 29,6 de Silero v6) y a 14,3 sin los conjuntos telefonicos privados.
- Despliegue en servidores sin GPU: al ejecutarse en un solo hilo de CPU con 0,56% de un nucleo por stream a 16 kHz y 8 streams, permite escalar muchos streams concurrentes por maquina.
- Integracion en pipelines de STT: como etapa previa de deteccion de voz para APIs de reconocimiento de voz, usando `ClearlineVAD.load(variant="distilled")` desde STT-API.
- Segmentacion de audio para entrenamiento o anotacion: la variante distilled ofrece el mejor ranking de frames en 11 de 13 conjuntos de prueba, util para preprocesar corpus.
- Agentes embebidos o de borde: al no requerir torch ni GPU, encaja en entornos con recursos limitados donde el coste por stream es critico.

## Benchmarks y rendimiento

| Metrica | Silero v6 | Clearline-VAD | Clearline-VAD distilled |
|---|---:|---:|---:|
| ROC-AUC de frame medio, 13 conjuntos | 0,912 | 0,920 (mejor en 8) | 0,921 (mejor en 10) |
| LiveKit: turnos detectados / onset mediano | 0,801 / 247 ms | 0,835 / 261 ms | 0,801 / 465 ms |
| LiveKit: turnos finalizados a tiempo | 0,718 | 0,757 | 0,728 |
| LiveKit: falsos disparos por hora, 10 conjuntos | 29,6 | 35,1 | 21,4 |
| LiveKit: falsos disparos por hora, sin telefonia privada | 28,1 | 23,6 | 14,3 |
| Telefonia, ROC-AUC de frame: FLEURS con 5 codecs | 0,936 | 0,924 | 0,939 |
| Telefonia, ROC-AUC de frame: dev sets por telefono | 0,963 | 0,961 | 0,966 |
| Telefonia, LiveKit en AMI dev: onsets / ends / falsos por hora | 0,877 / 0,750 / 17,4 | 0,944 / 0,866 / 34,3 | 0,929 / 0,825 / 22,7 |

| Coste CPU (un nucleo Xeon, menor es mejor) | Silero v6 | Clearline-VAD | Clearline-VAD distilled |
|---|---:|---:|---:|
| CPU del modelo por 32 ms | 103 µs | 60 µs | 83 µs |
| CPU del plugin por stream, 16 kHz, 8 streams (% de nucleo) | 1,36% | 0,56% | 0,68% |
| CPU del plugin por stream, 48 kHz, 8 streams | 1,54% | 0,63% | 0,74% |
| Dos streams VAD de una llamada a 24 kHz, CPU por 32 ms | 887 µs | 197 µs | 245 µs |
| Dentro de un agente LiveKit: parte del VAD por llamada (% de nucleo) | 4,3% | 1,6% | 2,1% |

Notas: los umbrales se eligieron solo sobre conjuntos de desarrollo (AMI dev y VoxConverse dev). Silero v6 se evalua en su mejor punto sobre esos mismos conjuntos (umbral 0,70). El onset mediano de la variante distilled esta dominado por CHiME-6 (fiestas de cena): captura el 6% de turnos con 2,7 s de retraso; sobre los otros nueve conjuntos el onset es de 220 ms, similar a Silero.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU con onnxruntime y numpy.
- CPU: un unico hilo es suficiente; 60 µs por 32 ms de audio (release) y 83 µs (distilled) en un nucleo Xeon.
- GPU recomendadas: no aplica. El modelo esta disenado para CPU.
- Cabe en GPU consumer: irrelevante, no usa GPU.
- Opciones de despliegue: plugin de LiveKit incluido en `clearline/`, STT-API (`ClearlineVAD.load`), o ONNX en crudo con onnxruntime.
- Latencia y throughput: actualizacion cada 16 ms o 32 ms segun ventana; 0,56% de un nucleo por stream a 16 kHz con 8 streams (release); 1,6% de un nucleo por llamada dentro de un agente LiveKit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | ROC-AUC frame (13 sets) | Turnos detectados (LiveKit) | CPU por 32 ms | Licencia |
|---|---|---:|---:|---:|---:|---|
| Clearline-VAD (release) | 55k | 256 o 512 muestras | 0,920 | 0,835 | 60 µs | no disponible |
| Clearline-VAD distilled | 127k | 256 o 512 muestras | 0,921 | 0,801 | 83 µs | no disponible |
| Silero v6 | no disponible | no disponible | 0,912 | 0,801 | 103 µs | no disponible |

La comparativa se limita a Silero v6, unico modelo frente al que el autor publica resultados. No se dispone de datos de otros VAD comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial sin consultar al autor; caveat critico para produccion.
- El umbral por defecto (0,825) difiere del de Silero (0,5); usar 0,5 con este modelo duplica los falsos disparos en los conjuntos de desarrollo.
- La variante release genera mas falsos disparos por hora que Silero v6 en los dos conjuntos telefonicos privados (35,1 frente a 29,6 en global).
- La variante distilled tiene un onset mediano muy alto en CHiME-6 (2,7 s de retraso, solo 6% de turnos capturados), lo que la hace inadecuada para reuniones lejanas ruidosas.
- El modelo solo detecta voz; no transcribe, no identifica hablantes ni procesa contenido semantico.
- No se documentan sesgos especificos, pero al ser multilingue y entrenado sobre corpus concretos (AMI, VoxConverse, FLEURS, CHiME-6) puede tener sesgos hacia esos dominios y acentos.
- Riesgo de alucinacion no aplica (no genera texto), pero si de falsos positivos y negativos en la deteccion.
- Depende de onnxruntime y numpy; no hay soporte documentado para otros runtimes.
- El repositorio es pequeno (0,1 GB) y tiene 0 descargas en el momento de la consulta, lo que sugiere poca validacion externa.
- La model card indica que el paper esta pendiente de publicacion (preprint), por lo que las cifras no han pasado revision por pares.

## Enlaces

- Hugging Face: https://huggingface.co/Scicom-intl/Clearline-VAD
- Filtro de ruido CPU: https://huggingface.co/Scicom-intl/Clearline-NC-CPU
- Filtro de ruido GPU: https://huggingface.co/Scicom-intl/Clearline-NC-GPU
- Coleccion Clearline: https://huggingface.co/collections/Scicom-intl/clearline-6ae3f6e7cbdc1a74fc801725
- Plugin LiveKit en STT-API: https://github.com/Scicom-AI-Enterprise-Organization/STT-API/tree/main/stt_api/livekit_plugin/clearline
