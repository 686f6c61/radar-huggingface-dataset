# SayedShaun/GTCRN-Lock

## Resumen

GTCRN-Lock es un modelo pequeno de aislamiento de voz en tiempo real disenado para reuniones y llamadas en linea. Lo desarrolla el usuario de Hugging Face SayedShaun como una variante del modelo GTCRN (MIT) de Xiaobin Rong, y su rasgo diferencial es que no elimina todo el ruido ni deja pasar todas las voces: aprende la huella de una persona concreta a partir de unos segundos de audio y atenia el ruido de fondo, las multitudes y las voces cercanas, manteniendo la del usuario.

Con 2,0 millones de parametros y un paquete de 8 MB mas un modelo de huella vocal de 29 MB, esta pensado para ejecutarse en un solo nucleo de CPU (4 % de uso en Python y 9 % en Chrome sobre un i9-14900K, con 32 ms y 80 ms de latencia respectivamente) sin GPU y con el audio procesado en local. Maneja audio de 16 kHz mono y se distribuye en ONNX, ademas de pesos PyTorch.

Su relevancia actual reside en la extraccion de hablante objetivo en entornos ruidosos (cafeterias, oficinas compartidas, casas concurridas) para casos donde los supresores de ruido convencionales fallan porque conservan cualquier voz. Se entrenó con 1.174 horas de audio en 51 idiomas y 11.302 hablantes etiquetados, lo que le da cobertura multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GTCRN (red de extraccion de voz objetivo con modulo de huella vocal CAM++; inferencia via ONNX) |
| Parametros totales | 2,0 M (modelo principal); el modelo de huella vocal CAM++ anade su propio tamano no detallado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; procesa bloques de audio (32 ms en Python, 80 ms en Chrome) |
| Tipos de cuantizacion | no disponible (los pesos ONNX distribuidos son el artefacto de 8 MB) |
| Idiomas soportados | 51 idiomas en el conjunto de entrenamiento; la model card indica que no esta ligado a un solo idioma |
| Licencia | CC BY-SA 4.0 para el modelo; MIT para el codigo; CAM++ y las fuentes de datos mantienen sus licencias |
| Formato de pesos | ONNX (carpeta `models/`), PyTorch (carpeta `pytorch/`), codigo Python (`infer.py`) y codigo web (`web/` con ONNX Runtime Web) |

## Arquitectura y entrenamiento

GTCRN-Lock parte de GTCRN, una red de mejora de voz eficiente en parametros, y le anade un modulo de comprobacion de hablante basado en el modelo de huella vocal CAM++ de WeSpeaker (sin modificaciones, entrenado sobre VoxCeleb bajo CC BY 4.0). La entrada es audio de 16 kHz mono; el modelo combina la senal limpia con la huella del usuario para decidir que voz conservar, aplicando un proceso iterativo de "bloqueo" que aprende la voz durante la propia llamada. El modelo se puede alimentar con una muestra previa de 3 a 20 segundos (`model.stream(sample)`) o inicializarse sin muestra (`model.live()`), en cuyo caso se queda con la primera voz que escucha. No requiere GPU ni salida a servidor: la inferencia ocurre en ONNX Runtime nativo en Python o en ONNX Runtime Web en el navegador.

El entrenamiento usó 1.174 horas: 1.073 horas de habla, 43 horas de habla a distancia en salas de reuniones y 58 horas de ruido, con 11.302 hablantes etiquetados en 51 idiomas. Las grabaciones se convirtieron a 16 kHz mono y, en la mayoria del habla, se compararon los clips de cada hablante etiquetado mediante huella vocal, eliminando 29 horas que no parecian corresponder al hablante. La aumentacion se genero en linea: eco de sala aleatorio, ruido de fondo, multitudes, interlocutores cercanos con voces similares, turnos de palabra y solapamiento, volumenes variables, sonido telefonico, microfonos pobres y saturacion (clipping). No se documenta enfriamiento con RLHF o DPO.

## Capacidades

- Extraccion de hablante objetivo: conserva la voz del usuario y atenia el ruido de fondo, las multitudes y las voces cercanas.
- Supresion de ruido con foco en voz: utilizable como filtro de audio para llamadas y grabaciones.
- Limpieza de audio offline (`model.isolate(call, sample)`) y en tiempo real (`model.stream(...)` o `model.live()`).
- Aprendizaje incremental de la voz durante la llamada; permite reiniciar el aprendizaje (`lock.relearn()`).
- Procesamiento por bloques de tamano arbitrario en Python o via `lock.stream` en el navegador.
- Multilingue: 51 idiomas en el conjunto de entrenamiento, sin idioma fijado por diseno.
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling: es exclusivamente un modelo de audio-audio.

## Casos de uso

- Reuniones virtuales en entornos ruidosos: cada participante envia su audio con la huella de su propia voz bloqueada, de modo que la plataforma recibe una senal mas limpia sin necesidad de filtros por habitacion. Los 32 ms de retardo en Python son compatibles con conversacion en tiempo real.
- Llamadas desde cafeterias u oficinas compartidas: el modelo distingue la voz del usuario del murmullo y de otras conversaciones cercanas, reduciendo la necesidad de un microfono direccional.
- Aplicaciones de voz en el navegador (WebRTC): el runtime en JS (`lockVoice(mic)`) se integra en llamadas web y flujos de grabacion, con 9 % de un nucleo y 80 ms de retardo en Chrome; el audio no sale del dispositivo.
- Limpieza de grabaciones existentes: `model.isolate(call, sample)` permite postprocesar una llamada grabada a partir de una muestra de 3 a 20 segundos de la voz del usuario, por ejemplo para transcripcion posterior.
- Proteccion de privacidad en asistentes de voz locales: el audio se filtra en dispositivo antes de cualquier procesamiento o nube, y el modelo corre en CPU, lo que simplifica despliegues en dispositivos sin GPU.
- Trabajo remoto con audio deficiente: microfonos pobres, clipping o sonido telefonico estan explicitamente cubiertos por la aumentacion de entrenamiento, util en entornos con equipos modestos.
- Sistemas de transcripcion/ASR en produccion: al cerrar la etiqueta de hablante objetivo, reduce la confusion de voces en el reconocedor y la alucinacion sobre ruido de fondo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las unicas metricas de rendimiento facilitadas son recursos de ejecucion: 2,0 M de parametros, 8 MB el modelo principal, 29 MB el modelo de huella vocal, 4 % de un nucleo i9-14900K en Python y 9 % en Chrome, con 32 ms y 80 ms de retardo respectivamente.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo principal ocupa 8 MB y la huella vocal 29 MB en memoria.
- CPU: un solo nucleo es suficiente (4 % de uso en Python, 9 % en Chrome sobre un i9-14900K).
- GPU recomendadas: ninguna. Opcionalmente puede ejecutarse con ONNX Runtime sobre GPU, pero la model card no lo documenta ni lo recomienda.
- Cabe en cualquier portatil, movil o navegador moderno con ONNX Runtime Web; el despliegue en el navegador exige colocar `web` y `models` en el mismo directorio accesible.
- Opciones de despliegue: Python (`onnxruntime`, `soundfile`, `numpy`, `huggingface_hub`) con `infer.py`; runtime web con ONNX Runtime Web; pesos PyTorch en `pytorch/` para integraciones propias.
- Latencia y throughput estimados: 32 ms (Python) y 80 ms (Chrome); no se documenta throughput formal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| GTCRN-Lock v2.1 | 2,0 M (+ CAM++) | No aplica (bloques de 32/80 ms) | Extraccion de hablante objetivo y supresion de ruido | CC BY-SA 4.0 (modelo), MIT (codigo) | CPU-only, ONNX y navegador |
| GTCRN (original, Xiaobin Rong) | No disponible | No aplica | Mejora de voz | MIT | Base del diseno; no bloquea la voz de un hablante concreto |
| CAM++ (WeSpeaker) | No disponible | No aplica | Reconocimiento/verificacion de hablante | CC BY 4.0 | Se usa sin cambios como componente de huella vocal |
| Supresores de ruido genericos (RNNoise, DeepFilterNet, etc.) | No disponible | No aplica | Supresion de ruido | no disponible | No seleccionan hablante objetivo |

La informacion proporcionada no incluye metricas comparativas de calidad (PESQ, STOI, SDR) frente a estos modelos, por lo que la comparativa es cualitativa.

## Limitaciones y advertencias

- Voces similares pueden filtrarse cuando el usuario esta callado; los solapamientos entre voces son el caso mas dificil y pueden perderse palabras del usuario.
- Requiere una muestra de 3 a 20 segundos (mas larga es mejor) si no se usa el modo `live()`, donde se fija con la primera voz que se oye; en ese modo, la calidad depende de la primera frase.
- El modelo es un filtro de hablante, no un separador completo: no reconstruye con fidelidad una conversacion de varias personas.
- Licencia CC BY-SA 4.0 en el modelo: uso comercial permitido con atribucion y, si se redistribuye el modelo o adaptaciones, bajo la misma licencia. El codigo es MIT. Las fuentes de datos y CAM++ mantienen sus licencias propias (algunas CC BY-SA 4.0, lo que puede afectar a redistribuciones derivadas).
- No es una version oficial de GTCRN; no hay soporte del autor original.
- El modelo esta publicado el 23 de diciembre de 2026, con 114 descargas y 0 likes: no hay validacion externa ni resultados de benchmarks publicados, por lo que conviene evaluar calidad en el caso concreto antes de produccion.
- La informacion sobre cuantizaciones adicionales a los ONNX suministrados no esta disponible; los demos solo cubren audio de 16 kHz mono.
- Sesgos conocidos: no disponibles; el conjunto de entrenamiento tiene una distribucion de idiomas e idiomas de 51 lenguas que puede no estar equilibrada, y se eliminaron 29 horas por incoherencias de huella vocal, lo que introduce un sesgo de seleccion.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; el riesgo es de artefactos de audio (distorsion, atenuacion excesiva de la voz del usuario en condiciones extremas).

## Enlaces

- Hugging Face: https://huggingface.co/SayedShaun/GTCRN-Lock
- GTCRN original (diseno): https://github.com/Xiaobin-Rong/gtcrn
- CAM++ / WeSpeaker (modelo de huella vocal): https://github.com/wenet-e2e/wespeaker
- ONNX Runtime Web: https://github.com/microsoft/onnxruntime
- LibriSpeech: https://www.openslr.org/12
- AMI: https://groups.inf.ed.ac.uk/ami/corpus/
- FLEURS: https://huggingface.co/datasets/google/fleurs
- Multilingual LibriSpeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
- MLS English: https://huggingface.co/datasets/parler-tts/mls_eng_10k
- VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- WAXAL: https://huggingface.co/datasets/google/WaxalNLP
- Zeroth-Korean: https://www.openslr.org/40
- AISHELL-1: https://www.openslr.org/33
- Russian LibriSpeech: https://huggingface.co/datasets/istupakov/russian_librispeech
- OpenSLR (Javanese, Sundanese, Sinhala, Bengali): https://www.openslr.org/35 , https://www.openslr.org/36 , https://www.openslr.org/52 , https://www.openslr.org/53
- MUSAN: https://www.openslr.org/17
- FSD50K: https://zenodo.org/records/4060432
- RIRS_NOISES: https://www.openslr.org/28
- DNS Challenge: https://github.com/microsoft/DNS-Ch
