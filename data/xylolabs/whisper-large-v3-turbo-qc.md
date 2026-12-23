# Xylolabs/whisper-large-v3-turbo-QC

## Resumen

whisper-large-v3-turbo-QC es una version cuantizada del modelo de reconocimiento automatico del habla openai/whisper-large-v3-turbo, empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y su objetivo es ejecutar Whisper large-v3-turbo sobre aceleradores Hexagon HTP mediante ONNX Runtime con el execution provider QNN, en lugar de sobre CPU o GPU convencionales.

El modelo mantiene la arquitectura original de Whisper large-v3-turbo (encoder de 32 capas y decoder de 4 capas) y aplica cuantizacion W8A16 tanto al encoder como al decoder. La revision del 22 de diciembre de 2026 sustituye a las anteriores: el encoder ejecuta LayerNorm y GELU como operaciones nativas de la NPU y el decoder se ha recalibrado. El resultado publicado es una mejora sustancial de velocidad del encoder (3,69x) con una perdida de precision muy contenida frente a FP32.

Es relevante ahora porque demuestra que un modelo ASR de gran tamano puede ejecutarse en tiempo real (RTF de 0,105 para ventanas de 30 s) sobre hardware movil y de borde con NPU, con un consumo de memoria de 256 MB y una temperatura de 56,2 grados, lo que habilita transcripcion local sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo: 32 capas encoder, 4 capas decoder) |
| Parametros totales | no disponible (modelo base: whisper-large-v3-turbo, ~809 M en la version original; no confirmado en esta ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (log-mel); no disponible el contexto en tokens |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) en encoder y decoder |
| Idiomas soportados | Multilingue; evaluado en ingles y coreano (tags: multilingual, en, ko) |
| Licencia | MIT (heredada de openai/whisper-large-v3-turbo) |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (onnxruntime-qnn); repo de 2,4 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3-turbo de OpenAI: un transformer encoder-decoder disenado para reconocimiento automatico del habla multilingue, con un encoder de 32 capas que procesa ventanas de log-mel de 30 segundos y un decoder de 4 capas que genera tokens de texto de forma autorregresiva. Esta version concreta no reentrena el modelo: parte del checkpoint `41f01f3fe87f` de openai/whisper-large-v3-turbo y lo cuantiza a W8A16 para ejecucion en la NPU Hexagon de Qualcomm.

La innovacion tecnica de esta publicacion es de despliegue, no de entrenamiento. Los binarios QNN permiten que el encoder ejecute LayerNorm y GELU como operaciones nativas de la NPU, y el decoder se ha recalibrado en la revision del 22 de diciembre de 2026. Segun la model card, el encoder es 3,69 veces mas rapido que en los ficheros anteriores, y el uso conjunto de encoder y decoder nuevos es obligatorio: mezclar el encoder nuevo con el decoder antiguo incumple el limite de precision fijado antes de la prueba (0,18 puntos peor en ingles, con intervalo de -0,41 a +0,92 y limite de +0,5). No se dispone de informacion sobre datos de entrenamiento, tokens vistos ni procesos de RLHF o DPO, ya que el modelo base es el de OpenAI y esta ficha no los detalla.

## Capacidades

- Reconocimiento automatico del habla multilingue (pipeline automatic-speech-recognition), con evaluacion publicada en ingles y coreano.
- Transcripcion de ventanas de audio de 30 segundos mediante procesado de log-mel.
- Generacion autorregresiva de tokens de texto en el decoder (AR=1 en los benchmarks).
- Ejecucion en NPU Hexagon de Qualcomm mediante ONNX Runtime con el execution provider QNN (onnxruntime-qnn).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio mas alla de la transcripcion.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Transcripcion local en dispositivos de borde: el modelo se ejecuta sobre la NPU Hexagon de un SoC Qualcomm con 256 MB de RSS y un RTF de 0,105 para ventanas de 30 s, lo que permite transcribir audio en tiempo real sin enviar datos a la nube.
- Subtitulado y actas de reuniones en movil: con un encoder de 1.480 ms por ventana de 30 s, es viable procesar grabaciones largas por fragmentos en un telefono o dispositivo IoT con NPU.
- Asistentes de voz embebidos: la latencia del encoder (1,48 s por 30 s de audio) y el throughput del decoder (27,24 tokens/s) permiten integrar transcripcion en pipelines de comandos de voz en local.
- Aplicaciones de accesibilidad: transcripcion de conversaciones para personas con discapacidad auditiva en dispositivos de bajo consumo, aprovechando el reducido uso de memoria (256 MB).
- Procesado de audio en entornos sin conectividad: industria, vehiculos o equipos de campo donde no hay red, usando los binarios QNN empaquetados en el dispositivo.
- Evaluacion y prototipado de ASR en NPU: el repo incluye `run_whisper_qc.py` y enlaces a benchmarks, lo que facilita medir precision (WER/CER) y rendimiento en hardware Hexagon antes de integrar el modelo en produccion.
- Transcripcion multilingue en coreano e ingles: los benchmarks publicados cubren ambos idiomas (WER 2,39% en ingles, CER 3,12% en coreano), adecuado para aplicaciones dirigidas a esos mercados.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ventana de log-mel de 30 s):

| Hardware | Precision | Binario | Encoder (30 s) | Decoder (AR=1, tokens/s) | RTF 30 s | RSS / Temp |
|---|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 1.090,9 MB | 1.480 ms | 27,24 | 0,105 | 256 MB / 56,2 °C |

| Tasa de error | Estos ficheros | Ficheros 2026-12-14 | FP32 | Cambio, puntos (intervalo 95%) |
|---|---|---|---|---|
| WER ingles, 207 clips LibriSpeech | 2,39% | 3,75% | 2,28% | -1,36 (-1,91 a -0,83) |
| CER coreano, 100 clips FLEURS | 3,12% | 5,04% | 3,06% | -1,92 (-4,75 a -0,25) |

El encoder es 3,69x mas rapido que en los ficheros anteriores. La model card advierte que deben usarse ambas partes nuevas juntas: el encoder nuevo con el decoder antiguo incumple el limite de precision fijado (0,18 puntos peor en ingles, intervalo -0,41 a +0,92, limite +0,5). Los resultados por build y los clips con bucle estan en BENCHMARKS.md del repositorio.

## Requisitos de hardware

- VRAM/RAM estimada: 256 MB de RSS en QCS6490 DragonWing segun la model card; el binario QNN ocupa 1.090,9 MB.
- GPU/NPU recomendadas: NPU Hexagon HTP v68 (QCS6490 DragonWing); no se documenta soporte para GPU convencionales ni para otras NPU.
- No cabe en GPU consumer en el sentido habitual: el modelo esta empaquetado como binarios de contexto QNN para Hexagon, no como pesos genericos para CUDA o ROCm.
- Opciones de despliegue: ONNX Runtime con el execution provider QNN (`onnxruntime-qnn`), segun las instrucciones de la model card (`pip install onnxruntime onnxruntime-qnn numpy "tokenizers<1" huggingface-hub` y ejecucion con `run_whisper_qc.py`). No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: encoder 1.480 ms por ventana de 30 s; decoder 27,24 tokens/s con AR=1; RTF de 0,105; temperatura de 56,2 °C en la prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-QC (este) | no disponible (~809 M en el base) | 30 s | WER 2,39% ingles, CER 3,12% coreano; RTF 0,105 en QCS6490 | MIT | Hugging Face, binarios QNN |
| openai/whisper-large-v3-turbo (FP32) | ~809 M (no confirmado en esta ficha) | 30 s | WER 2,28% ingles, CER 3,06% coreano (referencia FP32 de la model card) | MIT | Hugging Face |
| Ficheros 2026-12-14 de este repo | no disponible | 30 s | WER 3,75% ingles, CER 5,04% coreano | MIT | Hugging Face (sustituidos) |

No se dispone de datos comparativos con otras alternativas ASR (por ejemplo, Whisper large-v3 sin turbo u otros modelos de la familia) en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion publicada se limita a ingles (207 clips LibriSpeech) y coreano (100 clips FLEURS); el rendimiento en otros idiomas del modelo base no esta documentado en esta ficha.
- Riesgo de alucinacion y bucles: la model card menciona "looping clips" en BENCHMARKS.md, lo que indica que existen casos de repeticion en la decodificacion que conviene revisar.
- Dependencia estricta de hardware: los binarios QNN estan orientados a la NPU Hexagon de Qualcomm; no son pesos portables a GPU o CPU sin conversion adicional.
- Deben usarse conjuntamente el encoder y el decoder de la revision del 22 de diciembre de 2026; mezclarlos con versiones anteriores degrada la precision por encima del limite aceptado.
- La cuantizacion W8A16 introduce una perdida de precision frente a FP32 (0,11 puntos de WER en ingles y 0,06 puntos de CER en coreano en la medicion publicada).
- Licencia MIT heredada de openai/whisper-large-v3-turbo; el proyecto es comunitario e independiente, sin afiliacion ni respaldo de Qualcomm. Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- El repositorio tiene 113 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-QC
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo/tree/41f01f3fe87f28c78e2fbf8b568835947dd65ed9
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/whisper-large-v3-turbo-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de referencia: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
