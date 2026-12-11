# strangelab/silero-vad-v6.3-16k-onnx-fp16-storage

## Resumen

Silero VAD v6.3 (exportación compacta de Strange Lab) es un detector de actividad de voz (VAD) para audio mono a 16 kHz, empaquetado como grafo ONNX para ejecutarse con ONNX Runtime. No es un modelo de lenguaje: es un clasificador binario de voz/no voz que segmenta audio en intervalos de habla. Lo desarrolla el equipo de Silero (snakers4) y esta versión concreta la publica Strange Lab como reexportación optimizada en tamano del grafo oficial v6.3.

La aportacion principal es de empaquetado: convierte ocho tensores de pesos de FP32 a FP16 mientras mantiene en FP32 sesgos, entradas, estado recurrente, salidas y calculo. El grafo resultante ocupa 635.493 bytes, un 49,2 % menos que el oficial de 16 kHz (1.250.932 bytes) y un 72,7 % menos que el v6.2 que descarga por defecto el loader de `onnx-asr`. Segun la model card, los timestamps y transcripciones coinciden con el v6.3 oficial en 69 de 70 clips de habla de un conjunto de validacion.

Es relevante para pipelines de ASR y para aplicaciones de voz en navegador o en CPU, donde el coste de descarga y el peso del modelo importan. Se integra con `onnx-asr`, `sherpa-onnx` y `@ricky0123/vad-web`, y mantiene la licencia MIT del proyecto original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente para VAD (grafo ONNX del Silero VAD v6.3; arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa audio mono a 16 kHz por ventanas (tamano de ventana no detallado) |
| Tipos de cuantizacion | FP16 en ocho tensores de pesos; sesgos, estado recurrente, entradas y salidas en FP32 |
| Idiomas soportados | independiente del idioma (deteccion acustica de voz, no reconocimiento) |
| Licencia | MIT, con aviso de copyright del equipo de Silero |
| Formato de pesos | ONNX (grafo unico, 635.493 bytes) |
| Frecuencia de muestreo | 16 kHz, audio mono |
| Runtime | ONNX Runtime (CPU y navegador via WASM) |
| Tarea | voice-activity-detection |

## Arquitectura y entrenamiento

El modelo es una exportacion ONNX del Silero VAD v6.3 oficial, un detector de actividad de voz basado en una red recurrente que consume audio a 16 kHz y produce intervalos de habla. Strange Lab no reentrena: parte de los pesos oficiales (`silero_vad_16k_op15.onnx`) y aplica una conversion de precision selectiva. Solo ocho tensores de pesos pasan a FP16; los sesgos, las entradas, el estado recurrente, las salidas y toda la computacion permanecen en FP32. ONNX Runtime en CPU pliega las conversiones al cargar el grafo, de modo que la reduccion afecta principalmente al tamano de descarga, no al coste de inferencia (el ahorro de memoria en runtime no se ha medido).

No hay informacion sobre el dataset de entrenamiento original, el numero de tokens de audio ni si hubo ajuste fino adicional; esos datos pertenecen al proyecto Silero y no se detallan en esta model card. La innovacion tecnica destacable es el empaquetado: un grafo casi identico en comportamiento al oficial con la mitad de bytes, verificado con un reconocedor Parakeet INT8 sobre LibriSpeech y AMI.

## Capacidades

- Deteccion de actividad de voz en audio mono a 16 kHz: devuelve intervalos de inicio y fin de habla.
- Segmentacion de audio para preprocesar pipelines de ASR (recorte de silencio y de segmentos sin voz).
- Funcionamiento independiente del idioma: detecta voz, no contenido linguistico.
- Ejecucion en CPU con ONNX Runtime, sin GPU.
- Ejecucion en navegador via WASM con `@ricky0123/vad-web` 0.0.31 (seleccionando `model: "v6"`).
- Integracion con `onnx-asr` 0.12.0 mediante `load_vad`.
- Integracion con `sherpa-onnx` 2.0.3 mediante `--silero-vad-model`.
- No soporta tool calling, agentes, vision, audio generativo ni razonamiento multi-paso; es un componente de senal.

## Casos de uso

- Preprocesado de ASR en produccion: recortar silencios y segmentos sin voz antes de enviar audio a un reconocedor como Parakeet, reduciendo coste de inferencia y latencia. El modelo esta pensado exactamente para este flujo y se integra con `onnx-asr`.
- Deteccion de turnos en atencion al cliente telefonica: marcar cuando el usuario habla y cuando calla para gestionar barge-in y turnos en un bot de voz, ejecutando el VAD en CPU a bajo coste.
- Transcripcion de reuniones largas: segmentar grabaciones de 90 segundos o mas en intervalos de habla antes de la transcripcion, como en la evaluacion con excerpts de AMI.
- Voz en navegador: deteccion de inicio y fin de habla en el cliente con `@ricky0123/vad-web` y el grafo servido como `silero_vad_v6.onnx`, sin enviar audio continuo al servidor.
- Filtrado de audio sin habla: descartar clips de silencio digital o ruido de sala antes de procesarlos, evitando transcripciones vacias o alucinadas por el ASR.
- Sistemas embebidos y edge: al ocupar 635 KB, cabe en dispositivos con almacenamiento y memoria limitados y se ejecuta en CPU con ONNX Runtime.
- Control de grabacion y consumo: activar la captura solo cuando hay voz, ahorrando bateria y ancho de banda en aplicaciones moviles o de vigilancia.

## Benchmarks y rendimiento

Datos de la model card, con el mismo reconocedor Parakeet TDT 0.6B v3 INT8 en CPU y `onnx-asr` 0.12.0:

| Detector de voz | Bytes del modelo | WER original | WER holdout | Puntos medios de palabra AMI fuera de intervalos de habla |
|---|---:|---:|---:|---:|
| Esta exportacion v6.3 | 635.493 | 27,07 % | 20,07 % | 76 / 1.519 |
| v6.3 oficial, 16 kHz | 1.250.932 | 27,17 % | 20,03 % | 76 / 1.519 |
| v6.2 por defecto en `onnx-asr` | 2.327.524 | 29,84 % | 21,15 % | 132 / 1.519 |
| ONNX Community INT8 (dic. 2024) | 639.383 | 28,76 % | 20,03 % | 127 / 1.519 |
| ONNX Community FP16 (dic. 2024) | 1.153.003 | no disponible | 20,96 % | 149 / 1.519 |

En el conjunto de validacion, esta exportacion coincidio con los timestamps y transcripciones del v6.3 oficial en 69 de 70 clips de habla; el clip restante tuvo una sustitucion de token adicional. En la grabacion publica de 60 segundos devolvio los mismos 21 intervalos que el v6.3 oficial, frente a 19 del modelo por defecto de `onnx-asr`. Sobre los dos clips de audio de sala genero siete palabras y ninguna en silencio digital.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta disenado para CPU.
- Memoria: el grafo ocupa 635.493 bytes en disco; el consumo en runtime no se ha medido segun la model card.
- GPU recomendadas: ninguna necesaria. Puede ejecutarse en CPU de cualquier portatil o servidor.
- Consumer GPU: no aplica; funciona en CPU y en navegador via WASM.
- Despliegue: ONNX Runtime (CPUExecutionProvider), `onnx-asr` 0.12.0, `sherpa-onnx` 2.0.3, `@ricky0123/vad-web` 0.0.31.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Bytes | Contexto / uso | WER holdout (Parakeet INT8) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este Silero VAD v6.3 compacto | 635.493 | VAD 16 kHz | 20,07 % | MIT | Hugging Face (`strangelab/...`) |
| Silero VAD v6.3 oficial 16 kHz | 1.250.932 | VAD 16 kHz | 20,03 % | MIT | GitHub de Silero |
| Silero VAD v6.2 (defecto `onnx-asr`) | 2.327.524 | VAD 16 kHz | 21,15 % | MIT | Hugging Face (`istupakov/silero-vad-onnx`) |
| ONNX Community INT8 (dic. 2024) | 639.383 | VAD 16 kHz | 20,03 % | MIT | Hugging Face (`onnx-community/silero-vad`) |

Frente a los tres, esta exportacion ofrece el menor tamano con un WER de holdout practicamente identico al oficial y mejor que el v6.2 por defecto. La alternativa INT8 de la comunidad es comparable en tamano pero muestra mas puntos de palabra AMI fuera de intervalos de habla (127 frente a 76).

## Limitaciones y advertencias

- Solo audio mono a 16 kHz; no admite otras frecuencias sin remuestreo previo.
- El ahorro de memoria en runtime no se ha medido; la ventaja documentada es el tamano de descarga.
- La evaluacion se hizo con un unico reconocedor (Parakeet INT8) y conjuntos pequenos (32 excerpts de LibriSpeech, seis de AMI); el WER en reuniones es aproximado por solapamiento de hablantes.
- El modelo por defecto de `onnx-asr` sigue apuntando al v6.2; hay que seleccionar explicitamente este release por ID de Hub o ruta local.
- En `@ricky0123/vad-web` 0.0.31 hay que fijar `model: "v6"` y servir el archivo como `silero_vad_v6.onnx` junto al worklet.
- No detecta contenido linguistico ni identifica hablantes; solo voz frente a no voz.
- Riesgo de falsos positivos en audio con musica, ruido vocal o habla muy degradada; la model card no documenta sesgos especificos.
- Licencia MIT con aviso de copyright del equipo de Silero; permite uso comercial, pero conviene conservar el aviso.
- La fecha de creacion del repo (2026-11-26) es posterior a la del modelo base; verificar la procedencia de los pesos si se usa en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/silero-vad-v6.3-16k-onnx-fp16-storage
- Release de Silero v6.3: https://github.com/snakers4/silero-vad/releases/tag/v6.3
- Pesos oficiales de origen: https://github.com/snakers4/silero-vad/blob/63d4a2a7bfce8cd9bb39ed8fa0afcb5236d73e01/src/silero_vad/data/silero_vad_16k_op15.onnx
- Modelo por defecto de `onnx-asr`: https://huggingface.co/istupakov/silero-vad-onnx/tree/b3e3ee3cce4c11ceb63b1a0b229d916069c1ddf6
- Exportaciones ONNX Community (dic. 2024): https://huggingface.co/onnx-community/silero-vad/tree/e71cae966052b992a7eca6b17738916ce0eca4ec/onnx
- `onnx-asr` v0.12.0: https://github.com/istupakov/onnx-asr/releases/tag/v0.12.0
- Grabacion publica de prueba: https://github.com/snakers4/silero-vad/blob/63d4a2a7bfce8cd9bb39ed8fa0afcb5236d73e01/tests/data/test.wav
- Configuracion en navegador (`vad-web`): https://docs.vad.ricky0123.com/user-guide/browser/
- Seleccion de modelo en `vad-web`: https://docs.vad.ricky0123.com/user-guide/models/
- Ejemplo de VAD en `sherpa-onnx`: https://github.com/k2-fsa/sherpa-onnx/blob/38016c6e0622e90bf417c35e8b47e0eb805af417/python-api-examples/vad-remove-non-speech-segments-from-file.py
- LibriSpeech: https://www.openslr.org/12
- Metodos de transcripcion AMI: https://groups.inf.ed.ac.uk/ami/corpus/transcription.shtml
