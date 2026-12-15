# zephyredevs/songlab-beats

## Resumen

songlab-beats es un paquete de inferencia en formato ONNX que replica el checkpoint `small0` del modelo Beat This!, desarrollado originalmente por Foscarin, Schlüter y Widmer (Johannes Kepler University Linz) y publicado en el congreso ISMIR 2024. El modelo realiza seguimiento de pulsos y pulsos fuertes (beat y downbeat tracking) directamente sobre audio musical, sin necesidad de postprocesado basado en redes bayesianas dinámicas (DBN), que era el enfoque dominante hasta la publicación del paper. El repositorio lo mantiene el usuario `zephyredevs` como componente on-device para un proyecto llamado Song Lab.

El interés practico del paquete es que ofrece un modelo de beat tracking de 10,4 MB en ONNX listo para ejecutarse en CPU o en dispositivos con recursos limitados, con los ficheros byte a byte identicos a las revisiones de origen. No es un modelo nuevo: el autor lo declara explicitamente como una copia de terceros, con atribucion al proyecto original y a los repositorios de los que se extrajeron los pesos y el banco de filtros mel. La licencia es MIT, heredada de los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para beat/downbeat tracking (arquitectura exacta no disponible; se infiere del paper Beat This! que es una red convolucional/recurrente sobre espectrogramas mel, pero no se detalla en la model card) |
| Parametros totales | No disponible (el fichero ONNX pesa 10 401 044 bytes, aproximadamente 10,4 MB, lo que sugiere un modelo pequeno) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; procesa en ventanas de 1500 frames a 50 frames/s, es decir, 30 segundos de audio por chunk |
| Tipos de cuantizacion | No disponible (pesos en ONNX float32 presumiblemente; no se especifica) |
| Idiomas soportados | No aplica (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`beat-this-small0-r1.onnx`) + banco de filtros mel en binario float32 (`mel-filterbank-r1.bin`) + metadatos JSON |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento. Lo unico que se indica es que se trata de una copia del checkpoint `small0` de Beat This!, cuyo paper (Foscarin, Schlüter y Widmer, ISMIR 2024) propone un metodo de beat tracking sin postprocesado DBN. El pipeline de entrada es completamente especificado: audio mono a 22 050 Hz con downmix por media, STFT con `n_fft` 1024, hop 441 y ventana Hann, conversion a 128 bins mel mediante `mel-filterbank-r1.bin` (matriz float32 de forma [513, 128] en orden row-major), transformacion `log1p(1000·x)` y alimentacion de un tensor `spectrogram` float32 de forma [batch, time, 128] a 50 frames por segundo, procesado en chunks de 1500 frames (30 segundos). Las salidas son dos tensores de logits float32 de forma [batch, time]: `beat` y `downbeat`.

No se dispone de informacion sobre el numero de tokens de audio, la composicion del dataset de entrenamiento ni si hubo tecnicas de ajuste fino o regularizacion especificas. Cualquier afirmacion al respecto seria especulativa y no se incluye.

## Capacidades

- Deteccion de pulsos (beats) en audio musical, con salida de logits por frame a 50 Hz.
- Deteccion de pulsos fuertes (downbeats), es decir, el primer pulso de cada compas.
- Funcionamiento on-device: el modelo cabe en 10,4 MB y puede ejecutarse en CPU sin GPU.
- Procesamiento por chunks de 30 segundos con solapamiento gestionado por el consumidor (el modelo no gestiona el solapamiento internamente).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de analisis de audio.
- No dispone de modo de razonamiento (thinking) ni de capacidades de vision o audio generativo.

## Casos de uso

- Sincronizacion de letras y karaoke: el modelo proporciona los tiempos de beat y downbeat a 50 Hz, lo que permite alinear lineas de letra con los pulsos de la cancion en una aplicacion de reproduccion o edicion.
- Edicion automatica de video musical: los downbeats detectados sirven como puntos de corte para montajes que cambian de plano en cada compas, sin intervencion manual.
- Herramientas de DJ y mezcla: la deteccion de tempo y fase de beat permite calcular BPM y alinear dos pistas para transiciones sincronizadas en aplicaciones de mezcla en tiempo real.
- Analisis musicologico y extraccion de caracteristicas: el modelo genera una rejilla de pulsos que alimenta pipelines de analisis de estructura musical, deteccion de compases o segmentacion de secciones.
- Aplicaciones moviles o de escritorio on-device: al ser un ONNX de 10,4 MB y no requerir GPU, puede integrarse en apps de movil o escritorio para procesar audio localmente sin enviar datos a la nube.
- Generacion de partituras o transcripcion asistida: los downbeats y beats sirven como referencia temporal para alinear notas transcritas con la grabacion original en herramientas de transcripcion.
- Sistemas de iluminacion o espectaculos sincronizados: los pulsos detectados disparan cambios de luz o efectos en instalaciones interactivas que reaccionan al ritmo de la musica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de F-measure, accuracy ni comparaciones numericas con otros sistemas de beat tracking. El paper de origen (ISMIR 2024) contiene evaluaciones, pero no se han incluido en el repositorio.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU, el modelo ocupa aproximadamente 10,4 MB de pesos mas los tensores intermedios del espectrograma (forma [batch, time, 128] float32), por lo que el consumo es inferior a 1 GB en practicamente cualquier configuracion.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Si se usa GPU, cualquier tarjeta con soporte ONNX Runtime (GTX 1050, RTX 3060, RTX 4090, A100, H100) funciona sin problemas.
- Cabe en cualquier GPU consumer, incluida la gama integrada, y tambien en Raspberry Pi y dispositivos moviles con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, CoreML, DirectML), ONNX Runtime Web para navegador. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que son servidores para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles. El procesamiento es por chunks de 30 segundos de audio a 50 frames/s (1500 frames), pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| songlab-beats (este) | ~10,4 MB ONNX | Chunks de 30 s (1500 frames) | Beat y downbeat tracking | MIT | Hugging Face |
| Beat This! original (CPJKU) | Checkpoint `small0` y otros; tamano no disponible en la ficha | No disponible | Beat y downbeat tracking | No disponible en la ficha | GitHub CPJKU/beat_this |
| musetric/beat-this-onnx | No disponible | No disponible | Beat y downbeat tracking (ONNX) | No disponible | Hugging Face |
| ashudesai/songbird-models | No disponible | No disponible | Beat tracking (ONNX, small0) | No disponible | Hugging Face |

La comparativa se limita a variantes del mismo modelo o empaquetados del mismo checkpoint, ya que no se dispone de datos de otros sistemas de beat tracking en la informacion proporcionada. No se han incluido modelos como madmom o librosa porque no aparecen en la busqueda.

## Limitaciones y advertencias

- El autor declara explicitamente que no es su modelo: es una copia de Beat This! (small0) y todo el credito corresponde a los autores originales.
- No se especifica la arquitectura interna ni los datos de entrenamiento, lo que dificulta evaluar sesgos o dominios de aplicacion.
- El modelo esta pensado para audio musical con pulso regular; su rendimiento en musica sin ritmo claro, grabaciones con mucho ruido o generos con cambios de tempo no esta documentado.
- El procesamiento es por chunks de 1500 frames (30 segundos); la gestion del solapamiento y la continuidad entre chunks es responsabilidad del consumidor, y una implementacion incorrecta puede producir discontinuidades en los pulsos detectados.
- La licencia MIT se hereda de los autores originales; el repositorio incluye un fichero LICENSE, pero no se detallan restricciones adicionales.
- Al ser un modelo de analisis de audio, no tiene capacidades de generacion de texto, codigo ni conversacion; no debe confundirse con un modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Los ficheros se versionan con nombres que incluyen `r1` y no se reemplazan; cualquier consumidor debe fijar la version concreta que desea usar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zephyredevs/songlab-beats
- Proyecto original Beat This! (CPJKU): https://github.com/CPJKU/beat_this
- Repositorio de origen del ONNX: https://huggingface.co/ashudesai/songbird-models (revision 813eff2f8a91c564783f6194b062ade2b46a3ed6)
- Repositorio de origen del banco mel: https://huggingface.co/musetric/beat-this-onnx (revision 25308706dda545c0d5950065bb0604ad71bcf1f5)
- Paper: Foscarin, Schlüter, Widmer, "Beat This! Accurate Beat Tracking Without DBN Postprocessing", ISMIR 2024 (no se proporciona URL directa en la informacion disponible)
