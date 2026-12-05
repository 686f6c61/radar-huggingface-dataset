# szz185/song2midi-onnx

## Resumen

song2midi-onnx es una exportación a ONNX del modelo CRNN de transcripción de piano desarrollado por Qiuqiang Kong et al. y publicado originalmente en el artículo "High-resolution Piano Transcription with Pedals by Regressing Onset and Offset Times" (IEEE/ACM TASLP, 2021). El modelo realiza transcripción automática de música de piano: recibe una señal de audio mono a 16 kHz y produce eventos de nota (pitch, onset, offset, velocidad) junto con eventos de pedal de sustain. El autor de esta exportación es el usuario szz185, que la publica como componente del espacio de Hugging Face Song2MIDI, una herramienta de transcripción que se ejecuta en el navegador.

La relevancia de esta ficha radica en que se trata de un artefacto de inferencia empaquetado para onnxruntime, con el front-end log-mel incluido en el propio grafo, lo que simplifica el despliegue en entornos web y en dispositivos sin GPU. El repositorio ocupa aproximadamente 0,1 GB e incluye una variante con pesos en float16 que reduce el tamaño a la mitad manteniendo el cómputo en float32.

No se dispone de información sobre parámetros totales, longitud de contexto ni idiomas, ya que no son magnitudes aplicables a un modelo de transcripción musical. Los datos disponibles se limitan a la model card y a los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) para transcripción de piano, con front-end log-mel integrado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 10 s (160000 muestras a 16 kHz) |
| Tipos de cuantizacion | float32 y float16 (pesos en fp16 con cast a fp32 en carga; cómputo en fp32) |
| Idiomas soportados | no aplica (modelo de audio) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (opset 17); variantes `model.onnx` y `model-w16.onnx` |

## Arquitectura y entrenamiento

El modelo es un CRNN que combina capas convolucionales para la extracción de características acústicas con capas recurrentes para el modelado temporal. La innovación principal del trabajo original es la regresión de tiempos de onset y offset en lugar de la clasificación por frames, lo que permite una resolución temporal alta en la detección de notas. La salida se organiza en seis tensores de forma `[batch, 1001, 88]` para las componentes de nota (onset, offset, frame y velocidad) y `[batch, 1001, 1]` para las componentes de pedal (onset, offset y frame), cubriendo las 88 teclas del piano y el pedal de sustain.

La exportación a ONNX incluye el front-end log-mel dentro del grafo, de modo que la entrada es directamente la forma de onda de audio. Se exportó con `torch.onnx.export` en opset 17. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card no los detalla. El checkpoint original se distribuye en Zenodo con el nombre `CRNN_note_F1=0.9677_pedal_F1=0.9186.pth`, lo que indica los valores de F1 reportados por los autores en su evaluación.

## Capacidades

- Transcripción de audio de piano a eventos MIDI: detección de pitch, onset, offset y velocidad por nota.
- Detección de pedal de sustain (onset, offset y estado por frame).
- Procesamiento de ventanas de 10 s de audio mono a 16 kHz.
- Inferencia en navegador mediante onnxruntime, sin necesidad de backend con GPU.
- Variante float16 para reducir el tamaño del artefacto a 77 MB frente a 154 MB.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente de transcripción musical.

## Casos de uso

- Herramienta web de transcripción musical: el modelo se integra en el espacio Song2MIDI para que el usuario suba un audio de piano y obtenga un MIDI en el navegador, gracias a la inclusión del front-end log-mel en el grafo ONNX.
- Generación de partituras editables: a partir de los eventos de nota y pedal se puede construir un MIDI que alimente un editor de partituras o un DAW.
- Análisis musicológico automatizado: extracción de onsets, velocidades y uso de pedal para estudiar interpretaciones y comparar grabaciones.
- Entrenamiento de modelos de generación musical: el MIDI transcrito sirve como dato etiquetado para pipelines de música simbólica.
- Aplicaciones educativas de piano: detección de notas y pedal para evaluar la ejecución de un estudiante en tiempo casi real.
- Procesamiento por lotes en servidor sin GPU: al ser ONNX con cómputo en fp32, puede ejecutarse en CPU con onnxruntime en pipelines de conversión masiva de grabaciones.
- Sincronización audio-MIDI en producción audiovisual: alineación de eventos de nota con vídeo o subtítulos para visualizaciones musicales.

## Benchmarks y rendimiento

La model card indica que el checkpoint original reporta F1 de 0.9677 para notas y 0.9186 para pedal. La variante float16 reproduce el 99,68 % de las notas del modelo PyTorch original (pitch y onset dentro de 50 ms) en una grabación de prueba de 2 minutos. No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a este tipo de modelo.

| Metrica | Valor | Fuente |
|---|---|---|
| F1 de notas (checkpoint original) | 0.9677 | Nombre del checkpoint en Zenodo |
| F1 de pedal (checkpoint original) | 0.9186 | Nombre del checkpoint en Zenodo |
| Retención de notas de la variante fp16 | 99,68 % | Model card |
| Tolerancia de coincidencia | pitch + onset dentro de 50 ms | Model card |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo es pequeño (77 MB en fp16, 154 MB en fp32) y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (CUDA o TensorRT); no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos cientos de MB de memoria libre; también en CPU.
- Opciones de despliegue: onnxruntime (CPU, CUDA, TensorRT, Web), integrable en navegador mediante WebAssembly o WebGPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| song2midi-onnx (este) | CRNN ONNX | Audio 10 s, 16 kHz | CC BY 4.0 | Hugging Face |
| Kong et al. 2021 (PyTorch original) | CRNN | Audio 10 s, 16 kHz | CC BY 4.0 | Zenodo + GitHub |
| Basic Pitch (Spotify) | CNN | Audio variable | Apache 2.0 | GitHub / pip |
| Onsets and Frames (Magenta) | CNN + LSTM | Audio variable | Apache 2.0 | GitHub / TF Hub |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en piano; no está diseñado para otros instrumentos ni para mezclas polifónicas complejas.
- La ventana de entrada es fija de 10 s, lo que obliga a fragmentar grabaciones largas y a gestionar los solapamientos entre ventanas.
- No se han documentado sesgos específicos, pero al entrenarse presumiblemente con grabaciones de piano, puede tener un rendimiento inferior en estilos, afinaciones o calidades de audio alejadas de la distribución de entrenamiento.
- Riesgo de alucinación en el sentido de detección de notas falsas o pérdida de notas en pasajes con pedales densos o reverberación.
- La licencia CC BY 4.0 permite uso comercial con atribución; es necesario citar el trabajo original de Kong et al.
- La variante fp16 introduce una pérdida mínima (0,32 % de notas no reproducidas en la prueba del autor), aceptable para la mayoría de usos pero no para aplicaciones que exijan exactitud máxima.
- No se proporcionan garantías de mantenimiento ni soporte por parte del autor de la exportación.

## Enlaces

- Hugging Face: https://huggingface.co/szz185/song2midi-onnx
- Espacio Song2MIDI: https://huggingface.co/spaces/szz185/song2midi
- Checkpoint original en Zenodo: https://zenodo.org/record/4034264
- Código original: https://github.com/qiuqiangkong/piano_transcription_inference
- Artículo: Kong, Li, Song, Wan, Wang, "High-resolution Piano Transcription with Pedals by Regressing Onset and Offset Times", IEEE/ACM TASLP 29 (2021).
