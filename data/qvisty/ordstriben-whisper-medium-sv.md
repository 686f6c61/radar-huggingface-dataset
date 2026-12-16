# Qvisty/ordstriben-whisper-medium-sv

## Resumen

`Qvisty/ordstriben-whisper-medium-sv` es una conversión a sherpa-onnx con cuantización int8 de `KBLab/kb-whisper-medium`, un modelo Whisper medium ajustado por KBLab (Biblioteca Nacional de Suecia) para reconocimiento automático del habla en sueco. El autor, Qvisty, lo exporta a ONNX para poder ejecutar transcripción offline en un teléfono, y lo utiliza en la aplicación de dictado Ordstriben. No se ha realizado ningún reentrenamiento: los pesos son los de KBLab, solo convertidos y cuantizados.

El modelo base es un Whisper medium (arquitectura encoder-decoder transformer, 24 capas de encoder y 24 de decoder, 80 bins mel) que parte de `openai/whisper-medium` y continúa su preentrenamiento con audio en sueco. El repositorio publica únicamente los ficheros int8 (encoder, decoder y tokens), con un tamaño total de aproximadamente 946 MB, lo que lo hace viable en dispositivos con recursos limitados.

Su relevancia radica en ofrecer un ASR en sueco de calidad cercana al modelo original (7,1 % WER en FLEURS `sv_se` según las pruebas del autor) en un formato portable y sin dependencia de red, algo útil para aplicaciones de dictado, subtitulado y transcripción en entornos sin conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer), 24 capas de encoder y 24 de decoder, 80 bins mel |
| Parametros totales | No disponible (Whisper medium estándar, ~769 M según el modelo base; no confirmado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de hasta 30 segundos |
| Tipos de cuantizacion | int8 (cuantización dinámica del exportador de sherpa-onnx) |
| Idiomas soportados | Sueco (`sv`) en la práctica; otros idiomas no verificados |
| Licencia | Apache 2.0 (pesos de KBLab); Whisper base MIT |
| Formato de pesos | ONNX int8 (`medium-sv-encoder.int8.onnx`, `medium-sv-decoder.int8.onnx`) + `medium-sv-tokens.txt` |

## Arquitectura y entrenamiento

El modelo es un Whisper medium estándar: encoder-decoder transformer con 24 capas en cada parte y 80 bins mel, derivado de `openai/whisper-medium`. KBLab realizó un preentrenamiento continuado sobre audio en sueco (según la model card de origen, unos 34.000 horas de subtítulos suecos, grabaciones del Parlamento sueco RixVox bajo ODC-BY, ISOF y NST). No se documenta en esta ficha el uso de RLHF ni DPO.

La conversión realizada por Qvisty consistió en renombrar los pesos al layout de OpenAI Whisper, cargarlos con `openai-whisper` 20250625 (carga estricta, sin tensores faltantes ni inesperados) y exportarlos con `scripts/whisper/export-onnx.py` de sherpa-onnx v1.13.8 usando el exportador TorchScript legacy (`dynamo=False`) y la cuantización dinámica int8 propia del script. Versiones empleadas: torch 2.15.0 (CPU), onnx 1.23.2, onnxruntime 1.32.0, Python 3.13. No hay innovaciones técnicas adicionales más allá de la cuantización y el formato ONNX para inferencia offline.

## Capacidades

- Reconocimiento automático del habla (ASR) en sueco, con transcripción de audio de hasta 30 segundos por ventana.
- Ejecución offline en dispositivo (teléfono) mediante sherpa-onnx, sin conexión a internet.
- Decodificación greedy (según las pruebas del autor) con soporte de tarea `transcribe` y parámetro de idioma (`language="sv"`).
- Integración vía API Python de sherpa-onnx (`OfflineRecognizer.from_whisper`).
- No se documentan capacidades de tool calling, agentes, visión, audio bidireccional ni modo de razonamiento extendido; es un modelo exclusivamente ASR.
- Capacidad multilingüe no verificada: la model card indica que en la práctica es solo sueco.

## Casos de uso

- Dictado por voz offline en aplicaciones móviles: el modelo se integra en sherpa-onnx y permite transcribir dictado sin conexión, como en la app Ordstriben, con un tamaño de 946 MB adecuado para almacenamiento local en el dispositivo.
- Subtitulado y transcripción de reuniones o entrevistas en sueco: con ventanas de hasta 30 segundos y un WER del 7,1 % en FLEURS `sv_se`, es adecuado para generar transcripciones de audio grabado en sueco con revisión posterior.
- Transcripción de contenido archivístico o parlamentario en sueco: el modelo base fue entrenado con grabaciones del Parlamento sueco (RixVox) y subtítulos, por lo que encaja en proyectos de digitalización de audio institucional en sueco.
- Procesamiento por lotes en servidores CPU: según las pruebas del autor, con 4 hilos en una CPU de 4 núcleos procesa audio a ~1,6 veces tiempo real, lo que permite transcripción batch en infraestructura sin GPU.
- Accesibilidad y asistencia a personas con discapacidad auditiva: transcripción en tiempo casi real de conversaciones en sueco en entornos sin conectividad.
- Integración en pipelines de análisis de audio: al ser ONNX int8 y ejecutarse con onnxruntime, puede incrustarse en servicios ligeros o aplicaciones de escritorio para indexar y buscar contenido hablado en sueco.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos con sherpa-onnx 2.0.3 (Python), decodificación greedy, sobre 253 grabaciones (46 minutos, 5108 palabras) del split de test FLEURS `sv_se` (cada tercera fila), en minúsculas y sin puntuación antes de puntuar:

| Modelo (int8, sherpa-onnx) | Tamano | WER | CER | Segundos por clip |
|---|---:|---:|---:|---:|
| `csukuangfj/sherpa-onnx-whisper-small` genérico | 375 MB | 25,0 % | 7,5 % | 3,7 |
| KB-Whisper small, convertido igual | 375 MB | 8,4 % | 2,9 % | 3,9 |
| **KB-Whisper medium (este repositorio)** | 946 MB | **7,1 %** | **2,3 %** | 17,7 |

Velocidad medida con 4 hilos en una CPU cloud de 4 núcleos; los clips promedian 11 segundos, por lo que el modelo corrió a ~1,6 veces tiempo real. KBLab reporta 6,6 % WER para medium en FLEURS con los pesos originales y su propia normalización. El autor advierte que la normalización de texto es simple y no maneja numerales, que dos clips se detuvieron en el límite de tokens del decoder y que las cifras son indicativas. La velocidad y el uso de memoria en teléfono no se han medido.

## Requisitos de hardware

- VRAM/RAM estimada: los ficheros int8 suman ~946 MB (encoder 374 MB + decoder 571 MB + tokens 0,8 MB); el consumo en ejecución no se documenta, pero cabe en dispositivos con ~1-2 GB de memoria libre.
- GPU recomendadas: no se documentan requisitos de GPU; el modelo está pensado para CPU y ejecución offline en teléfono.
- Cabe en GPU de consumo: sí, por tamaño, aunque no se han publicado pruebas específicas en GPU de consumo.
- Opciones de despliegue: sherpa-onnx (formato nativo publicado), con onnxruntime; no se publican pesos GGUF ni safetensors en este repositorio.
- Latencia y throughput: ~17,7 segundos por clip de ~11 segundos con 4 hilos en CPU de 4 núcleos (~1,6x tiempo real). En teléfono, no medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | WER FLEURS sv_se (int8) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KB-Whisper medium int8 (este repo) | Whisper medium (~769 M, no confirmado) | 30 s | 7,1 % | Apache 2.0 | Hugging Face (ONNX int8) |
| KB-Whisper small int8 | Whisper small (~244 M, no confirmado) | 30 s | 8,4 % | Apache 2.0 | Conversión similar del autor |
| `csukuangfj/sherpa-onnx-whisper-small` genérico | Whisper small | 30 s | 25,0 % | no disponible en la ficha | Hugging Face (ONNX int8) |

El modelo base original `KBLab/kb-whisper-medium` en pesos Hugging Face reporta 6,6 % WER en FLEURS con su propia normalización, ligeramente mejor que la versión int8 aquí publicada.

## Limitaciones y advertencias

- En la práctica solo funciona en sueco; otros idiomas no se han comprobado.
- El audio se procesa en ventanas de hasta 30 segundos.
- Medium tiene 24 capas de decoder y es notablemente más lento que los modelos small o turbo; la velocidad y memoria en teléfono no se han medido.
- Silencios, ruido y nombres poco familiares pueden producir texto incorrecto.
- La cuantización int8 puede costar algo de precisión frente a los pesos originales.
- La normalización de texto usada en las pruebas es simple y no maneja numerales; dos clips se cortaron en el límite de tokens del decoder.
- Licencia: los pesos son Apache 2.0 (KBLab), pero la model card advierte que la licencia cubre los pesos y no describe los términos de los datos de subtítulos usados en el entrenamiento; para redistribución o uso comercial conviene revisar los términos.
- No se incluye audio ni transcripciones de entrenamiento en el repositorio.
- La model card no es asesoramiento legal; el autor recomienda verificar los términos antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Qvisty/ordstriben-whisper-medium-sv
- Modelo base: https://huggingface.co/KBLab/kb-whisper-medium
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Scripts de conversión: https://github.com/qvisty/Ordstriben/tree/main/tools/whisper-sv
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Paper de KB-Whisper (Interspeech 2025): doi 10.21437/Interspeech.2025-2646
