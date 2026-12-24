# zephyredevs/songlab-beats

## Resumen

songlab-beats es un paquete de artefactos en formato ONNX para el seguimiento de pulsos y tiempos fuertes (beat y downbeat tracking) en audio musical, orientado a inferencia en dispositivo ("on-device") dentro del proyecto Song Lab. No es un modelo original: el autor, zephyredevs, declara explícitamente que todo el mérito corresponde a los autores de Beat This!, del CPJKU (Institute of Computational Perception, Universidad Johannes Kepler de Linz), y publica una exportación propia del checkpoint oficial `small0` junto con los ficheros auxiliares necesarios para preprocesar el audio.

El paquete contiene una red neuronal que recibe un espectrograma log-mel de 128 bandas a 50 frames por segundo (audio mono a 22 050 Hz) y devuelve dos series de logits, una para pulsos y otra para tiempos fuertes. El repositorio incluye dos revisiones: r1, que es una copia de un ONNX de terceros que el propio autor advierte que no coincide con el modelo oficial, y r2, exportada desde el checkpoint original con una diferencia máxima de 1e-5 frente a PyTorch y un F=1.0 en la detección de beats y downbeats respecto a la implementación de referencia `File2Beats`.

Es relevante porque permite ejecutar un modelo de referencia en la tarea de beat tracking sin depender de PyTorch, con un artefacto de unos 10,5 MB, lo que facilita su integración en aplicaciones de escritorio o móviles. La licencia es MIT y los pesos están disponibles en ONNX; no se documentan parámetros totales, longitud de contexto ni idiomas, ya que se trata de un modelo de audio, no de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal de beat tracking; se desconoce la topología exacta) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en bloques de 1500 frames a 50 frames/s, es decir, 30 s por bloque) |
| Tipos de cuantizacion | no disponible (pesos exportados en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17) y fichero binario de banco de filtros mel |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo más allá de identificar el checkpoint `small0` de Beat This!. El pipeline de inferencia está completamente especificado: audio mono a 22 050 Hz con downmix por media, STFT con `n_fft` 1024, hop 441 y ventana Hann, 128 bandas mel mediante `mel-filterbank-r1.bin` (float32 [513, 128], row-major), transformación `log1p(1000·x)` y entrada `spectrogram` de forma [batch, time, 128] a 50 frames por segundo, procesada en bloques de 1500 frames. Las salidas son `beat` y `downbeat` como logits float32 [batch, time].

El entrenamiento no está documentado en el repositorio; corresponde al trabajo original publicado en el artículo "Beat This! Accurate Beat Tracking Without DBN Postprocessing" (Foscarin, Schlüter y Widmer, ISMIR 2024). La innovación principal de ese trabajo, según el título del artículo, es eliminar el postprocesado con redes bayesianas dinámicas (DBN) que habitualmente se emplea en beat tracking. La exportación a ONNX se realizó con torch 2.15, opset 17 y carga con `weights_only`; el autor reporta una diferencia máxima de 1e-5 respecto a PyTorch y una coincidencia perfecta (F = 1.0) con `File2Beats` en una canción de prueba.

## Capacidades

- Detección de pulsos (beats) en audio musical: devuelve logits por frame a 50 Hz.
- Detección de tiempos fuertes (downbeats), lo que permite inferir el compás.
- Inferencia en dispositivo sin PyTorch, mediante runtime ONNX.
- Procesamiento por bloques de 30 segundos, adecuado para pistas largas.
- Preprocesado determinista y reproducible: banco de filtros mel incluido en el repositorio.
- Sin soporte de texto, visión, tool calling, agentes ni capacidades multilingües: es un modelo exclusivamente de audio.

## Casos de uso

- Sincronización de contenido visual con la música: el modelo genera una cuadrícula de tiempos que puede usarse para alinear cortes de vídeo, cambios de plano o animaciones con los pulsos y los tiempos fuertes detectados.
- Aplicaciones de DJ y mezcla automática: la salida de beats y downbeats permite calcular BPM por segmento y anclar bucles a compases, útil en software de mezcla que necesite ejecutarse localmente sin GPU.
- Edición rítmica y cuantización de pistas: en una estación de audio digital, los beats detectados sirven para cuantizar notas o para generar una pista de metrónomo alineada con la grabación.
- Extracción de BPM y estructura métrica en bibliotecas musicales: procesar por lotes ficheros de una colección y almacenar los tiempos detectados permite clasificar por tempo y compás.
- Generación de partituras o transcripciones asistidas: los downbeats determinan la posición de compás necesaria para segmentar y alinear transcripciones automáticas.
- Integración en aplicaciones móviles o de escritorio: al ser un ONNX de unos 10,5 MB y con una entrada de 50 frames por segundo, puede ejecutarse con ONNX Runtime en CPU y con latencia baja fuera de entornos de servidor.
- Herramientas de práctica musical: visualización de un metrónomo que sigue la grabación, con marcas diferenciadas de pulso y tiempo fuerte.
- Evaluación comparativa de sistemas de beat tracking: el paquete sirve como referencia reproducible con licencia MIT para validar implementaciones propias frente a `File2Beats`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta dos comprobaciones internas: diferencia máxima de 1e-5 entre la exportación ONNX y PyTorch, y F = 1.0 en coincidencia de beats y downbeats con `File2Beats` de Beat This! en una canción de prueba. No se incluyen métricas sobre conjuntos estándar como GTZAN o Ballroom.

## Requisitos de hardware

- VRAM estimada: no disponible; el fichero ONNX r2 ocupa 10 555 592 bytes, por lo que el peso del modelo en memoria es de aproximadamente 10 MB en float32.
- Memoria adicional: el banco de filtros mel ocupa 262 656 bytes; la mayor parte del consumo vendrá de los tensores de entrada (1500 × 128 × 4 bytes por bloque) y del estado del runtime.
- GPU recomendada: no se especifica; el modelo está diseñado para inferencia en dispositivo y no requiere GPU.
- GPU de consumo: cabe en cualquier GPU de consumo e, incluso, en CPU; no se documentan requisitos mínimos.
- Opciones de despliegue: ONNX Runtime (portable a CPU, GPU y móvil); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Tarea | Formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| songlab-beats (r2) | Beat y downbeat tracking | ONNX | MIT | Hugging Face (zephyredevs) | Exportación del checkpoint small0 de Beat This! |
| Beat This! (small0) | Beat y downbeat tracking | Checkpoint PyTorch (`beat_this-small0.ckpt`) | MIT | GitHub CPJKU/beat_this | Modelo original de referencia; requiere PyTorch |
| musetric/beat-this-onnx | Beat tracking | ONNX + mel filterbank | no disponible | Hugging Face (musetric) | Fuente del fichero mel-filterbank.bin usado en este repositorio |
| ashudesai/songbird-models | Beat tracking | ONNX | no disponible | Hugging Face (ashudesai) | Fuente del ONNX r1, que el autor señala como defectuoso |

## Limitaciones y advertencias

- El autor advierte explícitamente de que la revisión r1 (`beat-this-small0-r1.onnx`) no coincide con el modelo oficial: sus logits difieren hasta en 16 y detecta unos 300 BPM en una canción de 73 BPM. Debe usarse la revisión r2.
- La revisión r2 es una exportación propia del checkpoint oficial; aunque se reporta una diferencia máxima de 1e-5 frente a PyTorch, no hay una batería pública de validación sobre conjuntos de referencia.
- No se documentan sesgos del modelo respecto a géneros musicales, instrumentación, audio con ruido o grabaciones en directo. El modelo original está entrenado para música, no para voz ni audio general.
- Riesgo de alucinación de pulsos en pasajes sin ritmo claro, silencios o cambios de tempo, como es habitual en modelos de beat tracking; no hay datos publicados al respecto en esta model card.
- No se especifican parámetros totales ni arquitectura, lo que dificulta estimar coste computacional o comparar con otras propuestas.
- La salida son logits, no tiempos finales: el usuario debe aplicar umbrales y decodificación (por ejemplo, búsqueda de picos o programación dinámica) para obtener marcas de beat y downbeat.
- La licencia MIT proviene de los autores originales; el trabajo derivado se distribuye sin garantías y sin soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria.
- Los ficheros no se reemplazan: cada revisión recibe un nombre nuevo (r1, r2, r3…), lo que obliga a fijar la revisión que se quiera consumir.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zephyredevs/songlab-beats
- Modelo original (código y checkpoint small0): https://github.com/CPJKU/beat_this
- Artículo: Foscarin, Schlüter y Widmer, "Beat This! Accurate Beat Tracking Without DBN Postprocessing", ISMIR 2024
- Fuente del ONNX r1 (small0.onnx), revisión 813eff2f8a91c564783f6194b062ade2b46a3ed6: https://huggingface.co/ashudesai/songbird-models
- Fuente del banco de filtros mel, revisión 25308706dda545c0d5950065bb0604ad71bcf1f5: https://huggingface.co/musetric/beat-this-onnx
