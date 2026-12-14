# strangelab/silero-vad-v6.3-16k-onnx-fp16-storage

## Resumen

Silero VAD v6.3 en formato ONNX compacto, empaquetado por Strange Lab para su uso con la librería `onnx-asr`. Se trata de un detector de actividad de voz (VAD) derivado del modelo oficial Silero VAD v6.3 de 16 kHz, en el que se han convertido ocho tensores de pesos de FP32 a FP16 para reducir el tamano del grafo ONNX de 1.250.932 bytes a 635.493 bytes, un 49,2 % menos. El resto de la computacion (sesgos, entradas, estado recurrente y salidas) permanece en FP32, y ONNX Runtime pliega las conversiones al cargar el grafo en CPU.

El modelo resuelve un problema muy concreto: el cargador por defecto de `onnx-asr` descarga una version antigua (v6.2) del detector, y el archivo oficial de v6.3 para 16 kHz pesa aproximadamente el doble. Esta variante compacta mantiene los intervalos de habla detectados practicamente identicos a los del modelo oficial, lo que la hace atractiva para pipelines de ASR con restricciones de ancho de banda o de almacenamiento, especialmente en despliegues en el navegador o en entornos embebidos.

No es un modelo de lenguaje ni un sistema de reconocimiento de voz: es un componente auxiliar de preprocesado de audio que segmenta el habla frente al silencio y el ruido. Su relevancia actual radica en que reduce el peso de descarga sin degradar de forma medible la calidad de la transcripcion posterior, segun las mediciones del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente (VAD de Silero), exportada a grafo ONNX; pesos parcialmente en FP16 |
| Parametros totales | no disponible (grafo ONNX de 635.493 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio mono a 16 kHz por ventanas) |
| Tipos de cuantizacion | FP16 en ocho tensores de pesos; FP32 en sesgos, entradas, estado recurrente y salidas |
| Idiomas soportados | no disponible (deteccion de voz independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (ejecutable con ONNX Runtime) |

## Arquitectura y entrenamiento

El modelo es una conversion del Silero VAD v6.3 oficial para audio de 16 kHz, originalmente distribuido como grafo ONNX (`silero_vad_16k_op15.onnx`). Strange Lab no reentrena el modelo: aplica una conversion de precision sobre ocho tensores de pesos, pasando de FP32 a FP16, mientras mantiene en FP32 los sesgos, las entradas, el estado recurrente, las salidas y el resto de la computacion. ONNX Runtime en CPU pliega las conversiones de tipo al cargar el grafo, de modo que el ahorro principal se produce en el tamano de descarga; el ahorro de memoria en tiempo de ejecucion no ha sido medido por el autor.

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens o horas de audio, ni sobre si hubo ajuste fino con RLHF o DPO, ya que estos detalles pertenecen al modelo base de Silero y no se reproducen en la model card de esta conversion. La innovacion tecnica destacable es la reduccion del grafo en un 49,2 % respecto al oficial y un 72,7 % respecto al archivo v6.2 que descarga el cargador por defecto de `onnx-asr`, manteniendo los mismos intervalos detectados en 69 de 70 clips de evaluacion.

## Capacidades

- Deteccion de actividad de voz en audio mono a 16 kHz, devolviendo intervalos de habla en segundos.
- Segmentacion de habla frente a silencio y ruido de fondo en grabaciones de distinta duracion.
- Integracion con la libreria `onnx-asr` mediante `load_vad`, tanto por ID de Hub como por ruta local.
- Compatibilidad con el runtime WASM de `@ricky0123/vad-web` 0.0.31 seleccionando `model: "v6"` y sirviendo el archivo como `silero_vad_v6.onnx`.
- Compatibilidad con `sherpa-onnx` 2.0.3 a traves del parametro `--silero-vad-model`.
- Uso como etapa previa a un reconocedor ASR (por ejemplo, Parakeet TDT 0.6B v3 en INT8) para recortar silencios antes de transcribir.
- No soporta tool calling, generacion de texto, vision ni razonamiento multi-paso: su funcion es exclusivamente la deteccion de voz.

## Casos de uso

- Transcripcion por lotes con recorte de silencios: se aplica el VAD antes de pasar el audio a un reconocedor como Parakeet, eliminando segmentos sin habla y reduciendo el coste computacional del ASR.
- Reconocimiento de voz en el navegador: al servirse como `silero_vad_v6.onnx` junto al worklet de `@ricky0123/vad-web`, permite activar la captura del microfono solo cuando hay voz, con un archivo de menos de 640 KB que se descarga rapidamente.
- Asistentes de voz con deteccion de turno: el modelo identifica el inicio y el fin del habla del usuario para disparar la transcripcion y la respuesta sin enviar audio silencioso al backend.
- Pipelines de subtitulado automatico: la segmentacion precisa de intervalos facilita la alineacion de subtitulos con las frases detectadas, usando los tiempos devueltos por el VAD.
- Telefonia y centros de contacto: filtrado de llamadas sin habla o con ruido antes de la transcripcion, lo que reduce el volumen de audio procesado por los modelos ASR.
- Sistemas embebidos y de bajo consumo: el reducido tamano del grafo y el uso de ONNX Runtime en CPU permiten desplegarlo en dispositivos con poca memoria, como Raspberry Pi o mini-PC.
- Preprocesado en `sherpa-onnx`: integracion directa en flujos de eliminacion de segmentos no hablados mediante `--silero-vad-model`, sin necesidad de codigo adicional.

## Benchmarks y rendimiento

Los resultados proceden de la model card del autor (no verificados de forma independiente) y se obtuvieron con el mismo reconocedor Parakeet en CPU INT8 y los ajustes por defecto de `onnx-asr` 0.12.0. El conjunto de prueba incluye 32 extractos de LibriSpeech a volumen natural y a −24 dB, seis extractos continuos de 90 segundos de AMI en campo lejano, dos fragmentos de audio de sala sin habla anotada y un clip de silencio digital.

| Metrica | v6.3 oficial | v6.3 compacto |
|---|---:|---:|
| Tamano del grafo ONNX (bytes) | 1.250.932 | 635.493 |
| WER del pipeline (%) | 20,03 | 20,07 |
| Puntos medios de palabra AMI fuera de habla detectada | 76 / 1.519 | 76 / 1.519 |
| Clips con marcas de tiempo y subtitulos identicos a v6.3 oficial | no disponible | 69 / 70 |

En la grabacion publica de 60 segundos de Silero, el cargador nativo devolvio los mismos 21 intervalos que la v6.3 oficial, frente a los 19 del modelo por defecto del paquete. No se han publicado datos de latencia ni de throughput en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime.
- Memoria: el grafo ocupa 635.493 bytes en disco; el consumo en tiempo de ejecucion no ha sido medido por el autor.
- GPU recomendadas: no disponibles; el modelo no requiere GPU.
- Cabe en cualquier equipo consumer, incluidos dispositivos de bajas prestaciones y navegadores, al ejecutarse con el runtime WASM.
- Opciones de despliegue: ONNX Runtime (CPU), `onnx-asr` 0.12.0 con extras `cpu` y `hub`, `sherpa-onnx` 2.0.3 y `@ricky0123/vad-web` 0.0.31 en el navegador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano del grafo | Formato | Licencia | Notas |
|---|---:|---|---|---|
| silero-vad-v6.3-16k-onnx-fp16-storage (este) | 635.493 bytes | ONNX (FP16 parcial) | MIT | Conversion compacta de v6.3 |
| Silero VAD v6.3 oficial 16 kHz | 1.250.932 bytes | ONNX | MIT | Referencia oficial |
| Silero VAD v6.2 (por defecto en `onnx-asr`) | no disponible (72,7 % mayor que este) | ONNX | MIT | Version que descarga el cargador por defecto |
| Exportacion ONNX Community de diciembre de 2024 (8 bits) | 639.383 bytes | ONNX | no disponible | Tamano muy cercano a este modelo |

## Limitaciones y advertencias

- El ahorro de memoria en tiempo de ejecucion no ha sido medido; la reduccion afecta principalmente al tamano de descarga.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- Un clip de los 70 de evaluacion no coincidio con las marcas de tiempo y subtitulos del modelo oficial; pueden existir diferencias puntuales en la segmentacion.
- El modelo detecta voz, no transcribe ni comprende el contenido; depende de un ASR posterior para cualquier tarea de reconocimiento.
- No se documentan sesgos especificos, pero al ser una conversion del modelo base de Silero, hereda las limitaciones de este en cuanto a ruido, acentos y condiciones acusticas.
- El cargador por defecto de `onnx-asr` selecciona la version v6.2; es necesario indicar explicitamente este repositorio para usar la variante compacta.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y revisar las condiciones del modelo base de Silero.
- No se dispone de informacion sobre idiomas soportados ni sobre el dataset de entrenamiento original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/silero-vad-v6.3-16k-onnx-fp16-storage
- Model card y mediciones: https://huggingface.co/strangelab/silero-vad-v6.3-16k-onnx-fp16-storage/blob/0adb4e13113c5ae5970b5e42af291679509e7026/README.md
- Release oficial de Silero VAD v6.3: https://github.com/snakers4/silero-vad/releases/tag/v6.3
- Pesos originales de Silero: https://github.com/snakers4/silero-vad/blob/63d4a2a7bfce8cd9bb39ed8fa0afcb5236d73e01/src/silero_vad/data/silero_vad_16k_op15.onnx
- Grabacion publica de prueba de Silero: https://github.com/snakers4/silero-vad/blob/63d4a2a7bfce8cd9bb39ed8fa0afcb5236d73e01/tests/data/test.wav
- Modelo por defecto de `onnx-asr`: https://huggingface.co/istupakov/silero-vad-onnx/tree/b3e3ee3cce4c11ceb63b1a0b229d916069c1ddf6
- Exportaciones ONNX Community de diciembre de 2024: https://huggingface.co/onnx-community/silero-vad/tree/e71cae966052b992a7eca6b17738916ce0eca4ec/onnx
- Libreria `onnx-asr` v0.12.0: https://github.com/istupakov/onnx-asr/releases/tag/v0.12.0
- Reconocedor Parakeet TDT 0.6B v3 ONNX: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Documentacion de `@ricky0123/vad-web` para navegador: https://docs.vad.ricky0123.com/user-guide/browser/
- Seleccion de modelos en `@ricky0123/vad-web`: https://docs.vad.ricky0123.com/user-guide/models/
- Ejemplo de VAD en `sherpa-onnx`: https://github.com/k2-fsa/sherpa-onnx/blob/38016c6e0622e90bf417c35e8b47e0eb805af417/python-api-examples/vad-remove-non-speech-segments-from-file.py
