# strangelab/silero-vad-v6.3-16k-onnx-fp16-storage

## Resumen

Silero VAD v6.3 (16 kHz, almacenamiento FP16) es una exportación ONNX del detector de actividad de voz de Silero Team, redistribuida por Strange Lab bajo licencia MIT. No es un modelo generativo ni un transformer de lenguaje: es una red neuronal recurrente ligera (menos de un millón de parámetros) que clasifica tramos de audio mono a 16 kHz como voz o no voz. Su función es segmentar audio antes de pasarlo a un sistema ASR, evitando transcribir silencios y ruido.

La aportación concreta de esta versión es el tamaño: 635.493 bytes (unos 0,6 MB), un 49,2 % menos que el fichero oficial de v6.3 a 16 kHz y un 72,7 % menos que el modelo v6.2 que descarga por defecto el cargador de `onnx-asr`. El autor consigue la reducción convirtiendo ocho tensores de pesos de FP32 a FP16, mientras que sesgos, entradas, estado recurrente, salidas y cómputo permanecen en FP32.

Es relevante para desarrolladores que despliegan pipelines de voz en entornos con poco espacio o ancho de banda (navegador, dispositivos embebidos, contenedores mínimos) y para quienes necesitan un VAD con comportamiento idéntico al oficial de Silero v6.3 sin cargar el fichero completo. La model card reporta los mismos intervalos de voz que la versión oficial sobre la grabación pública de 60 segundos de Silero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente ligera (VAD de Silero), exportada a ONNX; no es un transformer |
| Parametros totales | No disponible (modelo de menos de 1 MB; el fichero ONNX pesa 635.493 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa audio mono a 16 kHz por ventanas; la ventana concreta no se detalla en la model card) |
| Tipos de cuantizacion | Pesos en FP16 (8 tensores); sesgos, estado recurrente, entradas, salidas y cómputo en FP32 |
| Idiomas soportados | No disponible (detección de voz independiente del idioma) |
| Licencia | MIT, con el aviso de copyright original de Silero Team |
| Formato de pesos | ONNX (ejecutable con onnxruntime) |

## Arquitectura y entrenamiento

El modelo es una exportación del detector de actividad de voz de Silero v6.3, cuya arquitectura interna no se describe en la información proporcionada. Se sabe que mantiene estado recurrente (la model card menciona "recurrent state" entre los elementos que permanecen en FP32) y que opera sobre audio mono a 16 kHz. No hay datos sobre el conjunto de entrenamiento, número de tokens o horas de audio, ni sobre si hubo ajuste fino con RLHF o DPO; estos detalles corresponden al proyecto original de Silero y no se reproducen aquí.

La innovación técnica de esta ficha es puramente de empaquetado: la conversión de ocho tensores de pesos de FP32 a FP16 reduce el tamaño del fichero a la mitad aproximadamente. ONNX Runtime en CPU pliega las conversiones de tipo al cargar el grafo, de modo que el coste computacional en inferencia no debería aumentar, aunque el autor indica que el ahorro de memoria en tiempo de ejecución no se ha medido. El script de conversión (`convert.py`) está incluido en el repositorio.

## Capacidades

- Detección de actividad de voz (VAD) sobre audio mono a 16 kHz: devuelve intervalos de inicio y fin de habla en segundos.
- Discriminación de voz frente a silencio digital y audio de sala sin habla anotada.
- Integración con `onnx-asr` 0.12.0 mediante `load_vad` (carga por Hub ID o desde directorio local).
- Uso en navegador con `@ricky0123/vad-web` 0.0.31 seleccionando `model: "v6"` y sirviendo el fichero como `silero_vad_v6.onnx`.
- Compatibilidad con `sherpa-onnx` 2.0.3 a través del parámetro `--silero-vad-model`.
- Ejemplo opcional de transcripción completa combinándolo con el reconocedor INT8 Parakeet TDT 0.6B v3 de `istupakov`.
- No soporta generación de texto, tool calling, agentes, visión ni audio más allá de la clasificación voz/no voz.

## Casos de uso

- Segmentación previa a ASR en producción: insertar el VAD delante de un reconocedor (por ejemplo, Parakeet INT8) para recortar silencios y reducir el coste de transcripción. La model card reporta que, con el mismo reconocedor y ajustes, este export obtuvo un WER de 20,07 % en el conjunto de validación frente al 21,15 % del v6.2 por defecto de `onnx-asr`.
- Detección de voz en el navegador: con `@ricky0123/vad-web` 0.0.31 y el fichero servido como `silero_vad_v6.onnx`, se pueden emitir eventos de inicio y fin de habla en tiempo real; el autor verificó la reproducción en Chrome sobre una grabación pública.
- Push-to-talk y cancelación de ruido en aplicaciones de voz: usar los intervalos devueltos para activar la captura solo cuando hay habla, ahorrando ancho de banda y batería en clientes móviles o web.
- Preprocesado de corpus de audio: filtrar grabaciones de reuniones (el autor usa extractos AMI de 90 segundos en campo lejano) para eliminar tramos sin habla antes de la anotación o el alineado forzado.
- Despliegue en dispositivos con almacenamiento limitado: con 0,6 MB, el modelo cabe en imágenes de contenedor mínimas, firmware embebido o paquetes de aplicación web sin penalizar la carga inicial.
- Integración en `sherpa-onnx`: usar `--silero-vad-model` para eliminar segmentos no hablados de ficheros de audio dentro de un pipeline ya basado en sherpa-onnx.
- Transcripción con marcas de tiempo: combinar el VAD con un reconocedor que aporte timestamps por palabra para generar subtítulos alineados, descartando las regiones sin voz.

## Benchmarks y rendimiento

La model card incluye una comparación de transcripción con el mismo reconocedor CPU INT8 Parakeet y los ajustes por defecto de `onnx-asr` 0.12.0. El conjunto de evaluación: 32 extractos públicos de LibriSpeech a volumen natural y a −24 dB, seis extractos continuos de 90 segundos de AMI en campo lejano, dos piezas de audio de sala sin habla anotada y un clip de silencio digital. El holdout usó reuniones, timestamps y filas de LibriSpeech distintos.

| Detector de voz | Bytes del modelo | WER original | WER holdout | Puntos medios de palabra AMI fuera de todos los intervalos de habla (holdout) |
|---|---:|---:|---:|---:|
| Este export v6.3 | 635.493 | 27,07 % | 20,07 % | 76 / 1.519 |
| Oficial v6.3, 16 kHz | 1.250.932 | 27,17 % | 20,03 % | 76 / 1.519 |
| v6.2 por defecto de onnx-asr | 2.327.524 | 29,84 % | 21,15 % | 132 / 1.519 |
| ONNX Community INT8 (dic. 2024) | 639.383 | 28,76 % | 20,03 % | 127 / 1.519 |
| ONNX Community FP16 (dic. 2024) | 1.153.003 | — | 20,96 % | 149 / 1.519 |

En el holdout, este export coincidió con los timestamps y las transcripciones oficiales de v6.3 en 69 de 70 clips de habla; el clip restante tuvo una sustitución de token adicional. Ambos produjeron siete palabras en los dos clips de audio de sala y ninguna en el silencio digital. El export igualó 2.100 palabras de referencia frente a 2.071 del v6.2 por defecto. No hay cifras de latencia ni de throughput en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para CPU mediante `onnxruntime` (CPUExecutionProvider). No se han medido ahorros de memoria en tiempo de ejecución.
- GPU recomendadas: no disponible; la model card solo documenta ejecución en CPU y en navegador.
- GPU de consumo: irrelevante para este modelo por su tamaño (0,6 MB); puede ejecutarse en cualquier CPU moderna.
- Opciones de despliegue: `onnxruntime` 1.32.0, `onnx-asr` 0.12.0 (extras `[cpu]` o `[cpu,hub]`), `@ricky0123/vad-web` 0.0.31 en navegador, `sherpa-onnx` 2.0.3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Bytes | Licencia | Formato | Observaciones |
|---|---:|---|---|---|
| Este export (strangelab, v6.3 16 kHz FP16 storage) | 635.493 | MIT | ONNX | Mismo comportamiento que el oficial v6.3 en la grabación de prueba; WER holdout 20,07 % |
| Silero VAD v6.3 oficial 16 kHz | 1.250.932 | MIT | ONNX | Referencia de calidad; WER holdout 20,03 % |
| Silero VAD v6.2 (descarga por defecto de onnx-asr) | 2.327.524 | MIT | ONNX | Peor WER holdout (21,15 %) y más puntos medios AMI fuera de habla (132/1.519) |
| ONNX Community INT8 (dic. 2024) | 639.383 | No disponible en la información | ONNX | Tamaño similar; WER holdout 20,03 %, 127/1.519 puntos medios fuera de habla |

## Limitaciones y advertencias

- Solo detecta voz frente a no voz; no transcribe, no identifica hablantes y no procesa otros idiomas de forma diferenciada (la detección es independiente del idioma).
- El ahorro de memoria en tiempo de ejecución no se ha medido; la reducción es de tamaño en disco y de descarga, no necesariamente de RAM.
- La evaluación se apoya en un conjunto pequeño (32 extractos de LibriSpeech, seis de AMI, dos de sala y uno de silencio); el propio autor advierte que el WER en AMI es aproximado por el solapamiento de hablantes.
- Riesgo de alucinación no aplica (no genera texto), pero sí puede producir falsos positivos o negativos en condiciones de ruido no representadas en la evaluación.
- Licencia MIT con el aviso de copyright de Silero Team: permite uso comercial, pero conviene conservar el aviso y revisar la licencia upstream enlazada.
- La carga por Hub ID requiere seleccionar explícitamente este repositorio; el cargador por defecto de `onnx-asr` sigue descargando el v6.2.
- En navegador hay que servir el fichero con el nombre `silero_vad_v6.onnx` y mantener los recursos WASM del paquete; no se documentan otros navegadores aparte de Chrome.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/silero-vad-v6.3-16k-onnx-fp16-storage
- Release oficial de Silero v6.3: https://github.com/snakers4/silero-vad/releases/tag/v6.3
- Pesos originales de Silero: https://github.com/snakers4/silero-vad/blob/63d4a2a7bfce8cd9bb39ed8fa0afcb5236d73e01/src/silero_vad/data/silero_vad_16k_op15.onnx
- Licencia upstream de Silero: https://github.com/snakers4/silero-vad/blob/63d4a2a7bfce8cd9bb39ed8fa0afcb5236d73e01/LICENSE
- Grabación pública de prueba de Silero: https://github.com/snakers4/silero-vad/blob/63d4a2a7bfce8cd9bb39ed8fa0afcb5236d73e01/tests/data/test.wav
- Modelo por defecto de onnx-asr (v6.2): https://huggingface.co/istupakov/silero-vad-onnx/tree/b3e3ee3cce4c11ceb63b1a0b229d916069c1ddf6
- Exports ONNX Community de diciembre de 2024: https://huggingface.co/onnx-community/silero-vad/tree/e71cae966052b992a7eca6b17738916ce0eca4ec/onnx
- onnx-asr v0.12.0: https://github.com/istupakov/onnx-asr/releases/tag/v0.12.0
- Documentación de vad-web (navegador): https://docs.vad.ricky0123.com/user-guide/browser/
- Selección de modelo en vad-web: https://docs.vad.ricky0123.com/user-guide/models/
- Ejemplo de VAD en sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/blob/38016c6e0622e90bf417c35e8b47e0eb805af417/python-api-examples/vad-remove-non-speech-segments-from-file.py
- LibriSpeech: https://www.openslr.org/12
- Métodos de transcripción de AMI: https://groups.inf.ed.ac.uk/ami/corpus/transcription.shtml
