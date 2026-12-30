# ShUnYA200/ShunyaDiarize-v1

## Resumen

ShunyaDiarize v1 es un modelo de embeddings de voz basado en una arquitectura Mini ECAPA-TDNN, desarrollado por ShUnYA200 como parte del stack de audio offline Shunya-Suite. Su funcion principal es generar huellas de voz ("voiceprints") de 192 dimensiones normalizadas L2 que permiten tanto la verificacion de hablantes como la diarizacion de reuniones con multiples intervinientes.

El modelo destaca por su extremada compacidad: 1.451.968 parametros y 5,82 MB en formato FP32 ONNX, lo que le permite ejecutarse exclusivamente con NumPy, SciPy y ONNX Runtime sobre CPU, sin dependencias de PyTorch ni pyannote. Está entrenado con perdida ArcFace sobre 134 hablantes de LibriSpeech (ingles).

Su relevancia actual reside en que ofrece una alternativa ligera y sin dependencias pesadas para pipelines de diarizacion y verificacion de voz en entornos con recursos limitados, con un rendimiento reportado de 7,25% EER en verificacion open-set y 1,41 ms por clip de 2 segundos en un MacBook Air M4 con un solo hilo de CPU.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mini ECAPA-TDNN |
| Parametros totales | 1.451.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings de audio, no de texto) |
| Tipos de cuantizacion | FP32 ONNX (5,82 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (entrenado solo con hablantes de ingles de LibriSpeech; los autores indican que las huellas acusticas transfieren entre idiomas) |
| Licencia | Apache 2.0 (codigo y pesos) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mini ECAPA-TDNN (Emphasized Channel Attention, Propagation and Aggregation Time Delay Neural Network en su variante reducida), una red neuronal convolucional disenada especificamente para extraer embeddings de hablante a partir de espectrogramas de audio. La salida es un vector de 192 dimensiones normalizado L2 que actua como huella de voz.

El entrenamiento se realizo con perdida ArcFace sobre 134 hablantes del corpus LibriSpeech en ingles. Los autores indican que la version v2 esta planteada para entrenarse con mas de 1.000 hablantes multilingues (VoxCeleb / IndicVoices), lo que segun ellos deberia reducir el EER al rango del 2-3%. No se documentan en la informacion disponible detalles sobre el numero de tokens o horas de audio utilizadas, composicion exacta del dataset ni uso de tecnicas como RLHF o DPO (no aplicables a este tipo de modelo). La inferencia puede ejecutarse mediante ONNX Runtime sobre CPU; la diferencia maxima entre la implementacion PyTorch y la ONNX reportada es de 7,45e-08.

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones normalizados L2 a partir de audio.
- Verificacion de hablantes (speaker verification) en modo open-set: comparacion entre dos clips para determinar si pertenecen al mismo hablante.
- Diarizacion de reuniones con multiples hablantes ("Who Spoke When") mediante agrupamiento (clustering) de segmentos.
- Integracion con ShunyaVAD para segmentacion previa de voz.
- Ejecucion exclusiva en CPU con NumPy, SciPy y ONNX Runtime, sin PyTorch ni pyannote.
- Generacion de huellas de voz (speaker embeddings) reutilizables para tareas posteriores de identificacion o agrupamiento.
- No soporta generacion de texto, razonamiento, codigo, vision ni tool calling; es un modelo especializado en audio.

## Casos de uso

- Diarizacion de reuniones y transcripciones: combinado con ShunyaVAD, el modelo segmenta turnos de habla y asigna un identificador a cada interviniente, permitiendo anotar transcripciones con "quien hablo cuando" en entornos sin GPU.
- Verificacion de identidad por voz en aplicaciones de acceso o autenticacion ligera: la comparacion de dos clips mediante sus embeddings permite un control de acceso basico ejecutado en CPU.
- Analisis forense o de archivos de audio offline: al no requerir PyTorch ni servicios en la nube, encaja en pipelines de procesamiento local de grabaciones con requisitos de privacidad.
- Procesamiento en dispositivos de borde (edge): sus 5,82 MB y su ejecucion en CPU con un solo hilo lo hacen apto para Raspberry Pi, portatiles antiguos o contenedores sin GPU.
- Agrupamiento de grabaciones por hablante en archivos historicos: permite etiquetar automaticamente grandes volumenes de audio archivado para su posterior indexacion.
- Integracion en pipelines de investigacion acustica: la salida de vectores de 192 dimensiones puede alimentarse a clasificadores o sistemas de agrupamiento propios sin necesidad de reentrenar el extractor.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| EER en verificacion open-set (LibriSpeech dev-clean, hablantes no vistos, 2.000 pares) | 7,25% |
| Precision de verificacion | 92,75% |
| Parametros | 1.451.968 |
| Tamano FP32 ONNX | 5,82 MB |
| Velocidad (MacBook Air M4, 1 hilo de CPU, sin PyTorch) | 1,41 ms por clip de 2,0 s (1.419x tiempo real) |
| Diferencia maxima PyTorch vs ONNX | 7,45e-08 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, DER de diarizacion o metricas en VoxCeleb) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo esta disenado para ejecutarse en CPU.
- GPU recomendadas: no requeridas; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer, incluyendo portatiles y dispositivos de bajo consumo, al ocupar 5,82 MB en FP32.
- Opciones de despliegue: ONNX Runtime (libreria declarada `onnx`), con NumPy, SciPy y soundfile; el repositorio Shunya-Suite incluye script de linea de comandos `shunya_diarize.py` y una API Python (`ShunyaDiarize`).
- Latencia y throughput: 1,41 ms por clip de 2,0 s en un MacBook Air M4 con un hilo de CPU, equivalente a 1.419x tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / dimension de embedding | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShunyaDiarize v1 | 1,45 M | embedding de 192 dimensiones | 7,25% EER (LibriSpeech dev-clean, open-set) | Apache 2.0 | Hugging Face (ONNX) |
| ECAPA-TDNN estandar (SpeechBrain) | ~20 M | embedding de 192 dimensiones | no disponible en la informacion proporcionada | Apache 2.0 | disponible |
| pyannote/embedding | no disponible | embedding de 512 dimensiones | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | disponible |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento con otros modelos de diarizacion o verificacion; la comparativa anterior solo contrasta tamano, dimension de embedding y disponibilidad.

## Limitaciones y advertencias

- Entrenado solo sobre 134 hablantes de LibriSpeech en ingles; los autores reconocen que v2 con mas de 1.000 hablantes multilingues deberia reducir el EER al rango del 2-3%.
- No separa habla solapada: el agrupamiento de segmentos asigna un unico hablante por turno de habla.
- La diarizacion requiere un paso previo de segmentacion (VAD) y un algoritmo de clustering; la calidad final depende de ambos.
- Riesgo de alucinacion no aplica en el sentido textual, pero si existe riesgo de asignaciones erroneas de hablante en condiciones acusticas adversas o hablantes no representados en el entrenamiento.
- Licencia Apache 2.0 permite uso comercial y modificacion, con las obligaciones habituales de atribucion y aviso de licencia.
- El repositorio tiene 0 descargas y 0 likes; es un modelo recien publicado y sin validacion comunitaria externa.
- La informacion sobre idiomas soportados no esta disponible explicitamente; la transferencia entre idiomas es una afirmacion de los autores no respaldada con metricas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShUnYA200/ShunyaDiarize-v1
- Repositorio Shunya-Suite: https://github.com/Shunya2003/Shunya-Suite
