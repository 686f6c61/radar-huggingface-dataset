# Tamarillo/voice-deepfake-guard-base

## Resumen

Tamarillo/voice-deepfake-guard-base es un clasificador de audio multiclase (fake/real) desarrollado por Tamarillo para la deteccion de voz sintetica, clones de voz neuronales y deepfakes de audio. Se construye sobre el backbone facebook/wav2vec2-xls-r-300m, un modelo preentrenado auto-supervisado multilingue basado en arquitectura wav2vec2 (CNN encoder + transformer), y anade una cabeza de clasificacion para audio-classification. El modelo tiene 315.701.659 parametros totales y se distribuye con licencia Apache-2.0 y pesos en safetensors y formatos ONNX.

El problema que resuelve es la verificacion de autenticidad de grabaciones de voz: distingue audio real de audio generado por TTS comerciales, modelos de difusion y sistemas de clonacion de voz. Su relevancia actual radica en que ofrece deteccion multilingue (en, de, fr, it, es, ja, zh) con un coste de inferencia bajo: segun la model card, procesa 1,0 s de audio en 76,1 ms sobre CPU en INT8 (ONNX, 355,5 MB) sin requerir trust_remote_code. El autor declara un EER OOD zero-touch agregado del 6,78% y lo presenta como el modelo principal de Tamarillo.

El repositorio tiene un tamano de 9,3 GB, lo que incluye pesos en varios formatos (safetensors, ONNX, cuantizacion INT8). El modelo se publico el 26-11-2026 y se actualizo el 24-12-2026, con 688 descargas y 0 likes en el Hub en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (XLS-R 300M: encoder convolucional + transformer) con cabeza de clasificacion binaria fake/real |
| Parametros totales | 315.701.659 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de audio; muestreo 16 kHz mono documentado en Quickstart) |
| Tipos de cuantizacion | safetensors (fp32/fp16 no detallado) y ONNX (incluye ONNX INT8 de 355,5 MB) |
| Idiomas soportados | en, de, fr, it, es, ja, zh (segun model card); metadatos Hub listan en, de, fr, it, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Backbone base | facebook/wav2vec2-xls-r-300m |
| Etiquetas de salida | id2label = {0: "fake", 1: "real"} |
| Libreria | transformers (pipeline audio-classification) |

## Arquitectura y entrenamiento

El modelo parte del backbone facebook/wav2vec2-xls-r-300m, un wav2vec2 entrenado de forma auto-supervisada sobre audio multilingue. Sobre las representaciones del backbone se anade una cabeza de clasificacion para la tarea audio-classification con dos etiquetas: `fake` (indice 0) y `real` (indice 1), compatible segun la model card con mo-thecreator/Deepfake-audio-detection y MelodyMachine/Deepfake-audio-detection-V2. El Quickstart documenta entrada a 16 kHz mono.

Los datasets listados en la model card incluyen Tamarillo/voice-deepfake-codecs-2026, jungjee/asvspoof5, SpeechAntiSpoofingBenchmarks/CD-ADD, SpeechAntiSpoofingBenchmarks/CVoiceFake_small, edinburghcstr/ami, PolyAI/minds14 y openslr/librispeech_asr. La model card no detalla el numero de horas de audio, la composicion exacta del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF/DPO (no procede en un clasificador, pero tampoco se documentan tecnicas de calibracion mas alla de una temperatura de validacion T = 0.9314 guardada en calibration.json).

Innovaciones y detalles tecnicos declarados: soporte ONNX sin PyTorch (SDK tamarillo-guardrails[onnx]), ausencia de trust_remote_code, calibracion de umbral (el ejemplo usa threshold=0.20) y una temperatura de validacion T = 0.9314. La model card tambien menciona resultados "zero-touch OOD" (sin ajuste especifico al dominio de test) y una demo WASM en navegador que usa un cliente compacto tiny-en, distinto de este modelo base de 315,7M.

## Capacidades

- Clasificacion binaria de audio: etiqueta cada clip como `fake` o `real` junto con una probabilidad (`synthetic_prob` y `authentic_prob`).
- Deteccion de deepfake de voz y anti-spoofing en multiples generadores: la model card reporta evaluacion en TTS comerciales, difusion (DFADD), ataques in-the-wild, ASVspoof2021 LA, ASVspoof5 y DECRO chino.
- Multilingue: cubre en, de, fr, it, es, ja y zh segun la model card.
- Soporte de cuantizacion INT8 via ONNX para despliegue en CPU.
- Ejecucion sin trust_remote_code, lo que reduce la superficie de ejecucion de codigo arbitrario en entornos de produccion.
- No es un modelo generativo: no soporta tool calling, function calling, agentes ni razonamiento multi-paso. Es un clasificador de audio.

## Casos de uso

- Verificacion de llamadas en atencion al cliente: el modelo puntua cada segmento de 16 kHz mono y marca como sospechosas las llamadas con alta probabilidad de voz sintetica, integrandose en el flujo previo a la transaccion o a la autenticacion por voz.
- KYC y banca telefónica: clasificar grabaciones de clientes antes de aceptar una firma vocal o una orden, usando `synthetic_prob` como señal auxiliar para revision manual.
- Moderacion de contenido en plataformas de audio: procesar en lotes clips subidos por usuarios y aplicar el umbral calibrado (`threshold`) segun la tasa de falsos positivos aceptable en la plataforma.
- Forense de agentes de voz: analizar trazas de audio generadas por agentes y asistentes de voz para distinguir qué segmentos provienen de un TTS frente a locutor humano, como indica la etiqueta `agent-forensics`.
- Deteccion de fraude en facturacion de call centers: filtrar audios sospechosos de ser generados por TTS comerciales antes de pasarlos a transcripcion o analisis, reduciendo coste en modelos aguas abajo.
- Despliegue en borde o CPU: gracias al ONNX INT8 de 355,5 MB y 76,1 ms por segundo de audio en CPU segun la model card, se puede ejecutar en un servidor sin GPU o en un entorno con recursos limitados.
- Auditoria de datasets de voz: etiquetar automaticamente un corpus para detectar muestras sinteticas antes de usarlo en entrenamiento o evaluacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false` en el model-index):

| Dataset / escenario | Metrica | Valor |
|---|---|---|
| OOD Commercial TTS (Zero-Touch) | EER | 10.72% |
| OOD Commercial TTS (Zero-Touch) | ROC-AUC | 0.951 |
| OOD DFADD Diffusion (Zero-Touch) | EER | 0.52% |
| OOD In-The-Wild (Zero-Touch) | EER | 3.25% |
| OOD ASVspoof2021 LA (Zero-Touch) | EER | 12.65% |
| ASVspoof5 Eval (ataques no vistos A17-A32) | EER | 16.45% |
| OOD DECRO Chinese (Zero-Touch) | EER | 1.31% |
| Held-Out Kokoro-2026 (cross-generator) | EER | 9.29% |

La model card cita ademas un EER OOD zero-touch agregado del 6,78% y el siguiente comportamiento con umbral argmax por defecto 0.50:

| Escenario | FPR de locutores reales | Recall de fake | TPR@5% FPR |
|---|---|---|---|
| Commercial TTS (limpio) | 0.4% | 21.2% | 71.8% |
| DFADD | 0.0% | 93.3% | no disponible |
| In-The-Wild | 0.0% | 80.3% | no disponible |

Metricas de inferencia declaradas: 76,1 ms por 1,0 s de audio en CPU con ONNX INT8 (archivo de 355,5 MB).

## Requisitos de hardware

- VRAM estimada (fp32): aproximadamente 1,3 GB para 315,7M parametros, mas activaciones. En fp16, alrededor de 650 MB. En ONNX INT8, el archivo ocupa 355,5 MB y no requiere GPU.
- GPU recomendadas: no disponibles en la informacion consultada. El fabricante orienta el modelo a CPU via ONNX INT8; para inferencia en GPU puede usarse la version PyTorch/transformers.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2 GB de VRAM en fp16 (por ejemplo GTX 1650, RTX 3060 o superiores); el modelo no requiere una GPU de centro de datos.
- Opciones de despliegue: PyTorch con transformers (`pipeline("audio-classification")`), ONNX Runtime via el SDK tamarillo-guardrails[onnx], y exportacion a ONNX (el repositorio incluye el fichero quantizado `onnx/model_quantized.onnx`). No hay soporte declarado de vLLM, llama.cpp, Ollama ni TGI, por tratar de un clasificador de audio y no de un modelo de lenguaje.
- Latencia y rendimiento: 76,1 ms por segundo de audio en CPU con ONNX INT8 (declarado por el autor). Throughput en GPU no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de los modelos comparables en la informacion consultada; la comparativa se limita a lo que documenta la model card.

| Modelo | Parametros | Contexto / entrada | Rendimiento en deteccion de deepfake | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/voice-deepfake-guard-base | 315.701.659 | audio 16 kHz mono | EER OOD declarado 6,78% (agregado); detalle en tabla de benchmarks | Apache-2.0 | Hugging Face, ONNX, SDK tamarillo-guardrails |
| mo-thecreator/Deepfake-audio-detection | no disponible | no disponible | no disponible | no disponible | Hugging Face (API compatible segun la model card) |
| MelodyMachine/Deepfake-audio-detection-V2 | no disponible | no disponible | no disponible | no disponible | Hugging Face (API compatible segun la model card) |
| facebook/wav2vec2-xls-r-300m | 300M aprox. | audio multilingue | no es detector de deepfake (modelo base auto-supervisado) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Resultados no verificados: todos los valores del model-index figuran con `verified: false`. Proceden del autor y conviene reproducirlos en el dominio de destino antes de tomar decisiones de produccion.
- Rendimiento variable por generador: el EER en Commercial TTS (10,72%) y en ASVspoof5 (16,45%) es notablemente peor que en DFADD (0,52%) o DECRO chino (1,31%). No debe asumirse un rendimiento uniforme frente a generadores no vistos.
- El recall de fake con umbral por defecto 0.50 en Commercial TTS es solo del 21,2%: hay que calibrar el umbral (`threshold`) para cada caso de uso segun el equilibrio entre falsos positivos y falsos negativos.
- Riesgo de alucinacion no aplicable estrictamente, pero si de clasificacion errónea en entornos ruidosos, con codec, recorte de audio fuera de las condiciones documentadas (16 kHz mono) o con alteraciones que el modelo no haya visto.
- Idiomas: la model card lista en, de, fr, it, es, ja y zh, mientras que los metadatos del Hub enumeran solo en, de, fr, it y zh. Discrepancia sin resolver; conviene validar el castellano y el japones en datos propios.
- Depende del backbone XLS-R 300M y, por tanto, hereda sus sesgos sobre acentos y condiciones de grabacion del corpus de preentrenamiento.
- Licencia Apache-2.0: permite uso comercial, modificacion y redistribucion, con las obligaciones habituales de atribucion y aviso de cambios.
- Separacion del modelo de demo: la demo WASM en navegador usa un cliente `tiny-en` distinto de este modelo base de 315,7M; no debe inferirse el comportamiento del modelo base a partir de la demo.
- Tamano del repositorio: 9,3 GB; la descarga introduce un coste de almacenamiento relevante si solo se necesita el ONNX INT8 (355,5 MB), en cuyo caso conviene descargar unicamente ese archivo.
- Los resultados de busqueda web devueltos corresponden al fruto tamarillo y no guardan relacion con este modelo; no se ha podido localizar informacion externa adicional del autor Tamarillo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/voice-deepfake-guard-base
- Demo WASM en Hugging Face Spaces: https://huggingface.co/spaces/Tamarillo/voice-deepfake-guard-demo
- SDK en PyPI: https://pypi.org/project/tamarillo-guardrails/
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Dataset Tamarillo/voice-deepfake-codecs-2026: https://huggingface.co/datasets/Tamarillo/voice-deepfake-codecs-2026
- Dataset jungjee/asvspoof5: https://huggingface.co/datasets/jungjee/asvspoof5
- Documentacion de la licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
