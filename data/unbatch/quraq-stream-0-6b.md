# unbatch/quraq-stream-0.6b

## Resumen
Quraq-Stream-0.6B es un modelo de reconocimiento automático del habla (ASR) desarrollado por Unbatch para transcripción en tiempo real de audio en directo y llamadas telefónicas en kazajo, ruso e inglés, con soporte explícito de code-switching entre las tres lenguas. Está pensado para escenarios de baja latencia y hardware limitado: son 0,6 mil millones de parámetros (609.981.441 pesos según los metadatos del Hub) y el autor indica que consume entre 2 y 2,5 GB de memoria de GPU durante la inferencia.

El modelo parte del encoder de `nvidia/parakeet-tdt-0.6b-v3`, que se ha afinado y al que se ha añadido una nueva cabeza CTC y un vocabulario propio. El repositorio ocupa 4,9 GB e incluye pesos en safetensors y una exportación ONNX en FP32 (opset 17).

Su relevancia actual es doble: por un lado, cubre un hueco poco atendido, el ASR con mezcla de kazajo y ruso en audio telefónico de 8 kHz; por otro, es un modelo pequeño y desplegable en GPU de consumo con una licencia permisiva (CC-BY-4.0). La contrapartida es que, por precisión, queda por detrás de su hermano mayor `unbatch/quraq-1.7b` en todos los conjuntos de evaluación y de Whisper large-v3-turbo en ruso e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de `nvidia/parakeet-tdt-0.6b-v3` afinado con cabeza CTC nueva y vocabulario propio; salida CTC en una sola pasada por clip |
| Parametros totales | 609.981.441 (0,61 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 28 s por clip (no es un contexto de texto) |
| Tipos de cuantizacion | FP32 (exportación ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | kazajo (kk), ruso (ru), inglés (en), incluido code-switching |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors y ONNX (opset 17, FP32) |

## Arquitectura y entrenamiento
La arquitectura es un encoder transformer heredado de NVIDIA Parakeet TDT 0.6B v3, reentrenado con una nueva cabeza CTC y un vocabulario nuevo. La decodificación se hace en una sola pasada por clip mediante CTC; las grabaciones de más de 28 s deben cortarse previamente en pausas con `cut_long_audio`, y el servidor compatible con OpenAI hace ese corte por su cuenta. La exportación ONNX recibe características log-mel de 128 bins y una máscara de atención, y devuelve los logits CTC y sus longitudes; se decodifica con `onnx/spm.model`, con el token blank en el índice 1024. El autor indica que la salida ONNX coincide con PyTorch con un margen de 1,3e-5.

Los datos de entrenamiento suman 1.480,6 h e incluyen `govnejri/kazakh_speech_mfa_punctuation` (KSC2, 525,0 h de kazajo, licencia MIT en Hugging Face y CC BY 4.0 en la página de ISSAI), `espnet/yodas-granary`, `farabi-lab/kazakh-stt`, `Vikhrmodels/ToneBooks` y `bond005/sova_rudevices`. La model card solo detalla la primera fuente en el texto disponible; no se documenta el uso de RLHF ni DPO, ni la composición completa por lengua del resto del dataset.

La innovación destacable es el soporte nativo de code-switching kazajo-ruso y de canal telefónico de 8 kHz, entrenado con augmentación que simula una línea de teléfono; el autor advierte de que esa simulación emplea el mismo código de augmentación que los clips de entrenamiento y, por tanto, no representa un canal no visto.

## Capacidades
- Transcripción de voz a texto en kazajo, ruso e inglés, con puntuación y mayúsculas automáticas.
- Code-switching: maneja enunciados que mezclan las tres lenguas en una misma grabación.
- Streaming y baja latencia: pensado para audio en directo y llamadas telefónicas.
- Canales de 8 kHz: funciona con audio telefónico degradado y con grabaciones de móvil.
- Entrada flexible: acepta audio estéreo y frecuencias de muestreo distintas de 16 kHz, con re-muestreo interno en la versión 1.0.1.
- Detección de voz en pausas mediante `cut_long_audio`, que evita alimentar silencio al modelo.
- Exportación ONNX para despliegue en runtimes ligeros y servidor compatible con la API de OpenAI (`quraq.serve_bridge`).
- No es un modelo multimodal generativo: no hace traducción, resumen ni razonamiento sobre el texto; solo transcribe.

## Casos de uso
- Transcripción de llamadas telefónicas en ruso y kazajo: el modelo está entrenado con audio de 8 kHz y con datos de llamadas reales (`open_calls_ru`), por lo que es adecuado para sistemas de atención al cliente y registros de contact center con revisión humana posterior.
- Subtitulado en directo de eventos bilingües en Kazajistán: el soporte de code-switching permite transcribir ponentes que alternan kazajo y ruso sin cambiar de modelo.
- Asistentes de voz en movilidad: con 2-2,5 GB de VRAM en inferencia, puede ejecutarse en una GPU de consumo y atender solicitudes cortas de menos de 28 s.
- Anotación de podcasts y entrevistas: el pipeline de segmentación por pausas trocea grabaciones largas en piezas compatibles con la ventana de 28 s; los resultados en podcasts mixtos (`aralas_test_disjoint`, 64,3 % WER) exigen revisión manual.
- Despliegue en servidores de bajo coste: la exportación ONNX (FP32, opset 17) permite servir la transcripción en entornos sin PyTorch, y `serve_bridge` expone una API compatible con OpenAI.
- Transcripción de archivos de audio de dispositivos móviles: el modelo se evaluó en `farabi_kk` (kazajo, móvil, 21,1 % WER) y admite tasas de muestreo y estéreo.
- Preprocesado para búsqueda en archivos de audio: transcripciones con puntuación y mayúsculas listas para indexar en un buscador o en un sistema de cumplimiento normativo.

## Benchmarks y rendimiento
Los datos son WER (menor es mejor), sin puntuación ni mayúsculas y con elección automática de idioma. `tel8k` indica las mismas grabaciones pasadas por una línea telefónica simulada de 8 kHz.

| Conjunto | Descripcion | Quraq-Stream-0.6B | Quraq-1.7B | Whisper large-v3-turbo |
|---|---|---:|---:|---:|
| `fleurs_kk` | Kazajo, lectura | 17,2 % | **11,4 %** | 22,4 % |
| `tel8k_fleurs_kk` | Kazajo, telefono 8 kHz | 26,3 % | **17,3 %** | 39,6 % |
| `farabi_kk` | Kazajo, movil | 21,1 % | **12,4 %** | 20,8 % |
| `fleurs_ru` | Ruso, lectura | 12,3 % | 7,1 % | **5,4 %** |
| `tel8k_fleurs_ru` | Ruso, telefono 8 kHz | 16,6 % | 11,1 % | **8,4 %** |
| `sova_ru` | Ruso, dispositivos con ruido | 21,3 % | **18,1 %** | 19,4 % |
| `open_calls_ru` | Ruso, llamadas reales | 36,0 % | **30,7 %** | 31,2 % |
| `fleurs_en` | Ingles, lectura | 12,7 % | **4,9 %** | 5,3 % |
| `tim2190_cs` | Kazajo + ruso mezclado | 38,9 % | **26,1 %** | 80,6 % |
| `tel8k_tim2190_cs` | Mezclado, telefono 8 kHz | 45,5 % | **32,1 %** | 83,5 % |
| `aralas_test_disjoint` | Podcasts, mezclado | 64,3 % | **59,1 %** | 128,2 % |

Frente a Whisper large-v3-turbo, este modelo gana en kazajo de lectura y en habla mezclada, empata en `farabi_kk` y pierde en ruso e inglés. El autor advierte de que `tim2190_cs` solo tiene 31 clips y sus cifras son poco fiables, y de que el WER puede superar el 100 % cuando el modelo añade palabras. Los intervalos de confianza, tasas de error por carácter y el protocolo de evaluación están en `BENCHMARKS.md` del repositorio.

## Requisitos de hardware
- VRAM estimada: entre 2 y 2,5 GB de memoria de GPU en inferencia, según la model card.
- Peso del modelo: 2,4 GB (0,6B parámetros); el repositorio ocupa 4,9 GB por incluir safetensors y ONNX.
- GPU recomendadas: cualquier GPU con al menos 3-4 GB de VRAM. No requiere A100, H100 ni segmentos de datacenter; una GPU de consumo como RTX 4090 o superior está sobradamente dimensionada.
- GPU de consumo: cabe en tarjetas de gama media con 4 GB o más; 2,5 GB de uso deja margen en modelos de 4 GB y 6 GB.
- Opciones de despliegue: paquete Python `quraq` (depende de PyTorch), exportación ONNX con `onnx/spm.model`, y servidor compatible con OpenAI con `python -m quraq.serve_bridge --backend stream --model-id unbatch/quraq-stream-0.6b --port 8001`. No se carga mediante `transformers`.
- Latencia y throughput: no disponible. El autor solo indica que la decodificación es una pasada por clip y que la ventana máxima es de 28 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | WER kk (FLEURS) | WER mezcla (tim2190_cs) |
|---|---|---:|---|---|---:|---:|
| Quraq-Stream-0.6B | 0,61 B | 28 s por clip | kk, ru, en | CC-BY-4.0 | 17,2 % | 38,9 % |
| Quraq-1.7B | 1,7 B (segun el ID) | no disponible | kk, ru, en | no disponible en la informacion | 11,4 % | 26,1 % |
| Whisper large-v3-turbo | no disponible | no disponible | multilingue | no disponible en la informacion | 22,4 % | 80,6 % |

Quraq-1.7B es la alternativa natural si se necesita maxima precision, a costa de mas parametros y, presumiblemente, mas memoria. Whisper large-v3-turbo solo es competitivo en ruso e ingles; en habla mezclada kazajo-rusa y en kazajo de lectura queda muy por detras. No hay datos disponibles sobre otras familias comparables de 0,6 B para kazajo.

## Limitaciones y advertencias
- Precisión inferior a Quraq-1.7B en todos los conjuntos de evaluacion y a Whisper large-v3-turbo en ruso e ingles.
- Habla rapida: el modelo escribe como maximo 12,5 piezas de palabra por segundo y puede omitir letras o palabras cortas.
- Habla mezclada y podcasts con ruido: valores de WER de 38,9 % a 64,3 %; `tim2190_cs` solo tiene 31 clips y sus cifras son aproximadas.
- Sin el corte por pausas, escribe palabras sobre audio sin habla: en la version 1.0.0 daba palabras en 235 de 300 clips de ruido, tonos y silencio; el servidor 1.0.1 sigue escribiendo palabras en 5 de 400. Hay que usar `cut_long_audio` o el servidor.
- Frases muy cortas y tenues (en torno a 1 s) pueden devolver vacio, porque la comprobacion de voz exige 0,2 s de habla detectada.
- Ventana de 28 s: los clips mas largos deben cortarse, y decodificar en una sola pasada tendia a perder palabras a partir de 30 s en la 1.0.0.
- Defectos de la version 1.0.0: mediante el servidor, WER de 89,0 % en grabaciones de 60 s y 88,4 % en 120 s, frente a 14,7 % y 15,3 % decodificando pieza a pieza; los archivos estereo a 16 kHz daban 41,8 % en lugar de 13,9 %. Corregido en 1.0.1, que comparte pesos con 1.0.0.
- Canales no vistos: la simulacion de 8 kHz usa el mismo codigo de augmentacion que el entrenamiento y no demuestra robustez ante un canal telefonico real no visto.
- Uso responsable: no debe emplearse sin revision humana en decisiones medicas, legales o similares.
- Licencia CC-BY-4.0: permite uso comercial con atribucion. Los datasets de entrenamiento tienen licencias propias que conviene verificar; la model card solo detalla la de KSC2 (MIT en Hugging Face, CC BY 4.0 en ISSAI).
- Advertencia menor: en los resultados de busqueda web aparecio dominios de contenido pornografico no relacionados con el modelo; se descartan como enlaces relevantes.

## Enlaces
- Hugging Face: https://huggingface.co/unbatch/quraq-stream-0.6b
- Codigo, gateway y evaluacion: https://github.com/unbatch/quraq
- Benchmarks: https://github.com/unbatch/quraq/blob/main/docs/BENCHMARKS.md
- Changelog: https://github.com/unbatch/quraq/blob/main/CHANGELOG.md
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Version de mayor exactitud: https://huggingface.co/unbatch/quraq-1.7b
- Web del autor: https://unbatch.dev
- Pagina de ISSAI (licencia del dataset KSC2): URL truncada en la model card, no disponible
- Datasets citados: `govnejri/kazakh_speech_mfa_punctuation`, `espnet/yodas-granary`, `farabi-lab/kazakh-stt`, `Vikhrmodels/ToneBooks`, `bond005/sova_rudevices`
- Paper: no disponible
- Demo: no disponible
