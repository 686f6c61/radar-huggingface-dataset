# SonoJot/sonojot-micro-en-v1

## Resumen

SonoJot Micro EN v1 es un sistema de reconocimiento automático del habla (ASR) en inglés, ultraligero y diseñado para ejecución local en dispositivos de bajos recursos. Lo desarrolla SonoJot y deriva del modelo `nvidia/parakeet-tdt_ctc-110m` de NVIDIA, al que aplica una cuantización de 4 bits (Gram-GPTQ) sobre todas las capas del encoder y un recorte de codificación posicional para reducir el tamaño del despliegue por debajo de los 70 MB. Se distribuye en formato ONNX para su uso con `onnxruntime`, lo que permite inferencia en CPU sin dependencias de nube.

El paquete incluye dos variantes del encoder (`b128_pe1250`, de 68,48 MB, y `b64`, de 74,84 MB) y una cabeza de formato independiente de 6,12 MB, entrenada desde cero y publicada con licencia Apache-2.0, que añade puntuación, mayúsculas, interrogaciones e inversión de texto normalizado (ITN). El autor declara velocidades de entre 79 y 86 veces el tiempo real sobre 4 hilos de CPU, lo que lo sitúa en la categoría de dictado local para móviles, navegadores y sistemas embebidos.

Su relevancia actual reside en la combinación de tamaño mínimo, licencia permisiva (CC-BY-4.0 para los pesos ASR, Apache-2.0 para la cabeza de formato) y un conjunto de benchmarks declarados que cubren dominios diversos (LibriSpeech, AMI, VoxPopuli, Earnings-22, GigaSpeech, SPGISpeech, FLEURS y un conjunto acentuado propio). Está pensado para escenarios donde la privacidad y la latencia importan más que la precisión absoluta de un modelo grande en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (17 capas en el encoder) derivada de Parakeet TDT/CTC; cabeza de formato acústico-prosódica independiente |
| Parametros totales | no disponible (el modelo base declara 110M; el tamaño desplegado es de 68,48 MB y 74,84 MB en INT8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por segmentos de audio, no de contexto textual) |
| Tipos de cuantizacion | INT8 en el encoder desplegado; cuantización interna de 4 bits (Gram-GPTQ) sobre todas las capas durante la compresión; cabeza de formato en INT8 |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 para los pesos ASR derivados de Parakeet-110M; Apache-2.0 para la cabeza de formato y el renderizador ITN |
| Formato de pesos | ONNX (ejecutable con onnxruntime); incluye `SHA256SUMS` y `manifest.json` |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/parakeet-tdt_ctc-110m`, un encoder FastConformer de 17 capas con decodificación híbrida TDT/CTC. SonoJot aplica una cuantización de 4 bits tipo Gram-GPTQ a todas las capas del encoder y recorta la codificación posicional, lo que permite reducir el artefacto desplegable a 68,48 MB (variante `b128_pe1250`) o 74,84 MB (variante `b64`) manteniendo la precisión declarada. La inferencia se ejecuta en ONNX Runtime sobre CPU, con un rendimiento declarado de 79,4× y 85,7× tiempo real respectivamente sobre 4 hilos.

La cabeza de formato (`format_head/`) es un componente independiente entrenado desde cero, con licencia Apache-2.0, que opera en modo B (audio más prosodia) y añade puntuación, mayúsculas, interrogaciones y normalización ITN. Según el autor, mejora la ITN en habla real del 0,0 % al 55,4 % y reduce el PC-WER de FormatBench-v1 en 1,96 puntos porcentuales, con una latencia mediana de 0,491 ms para 20 palabras en CPU de 4 hilos. El entrenamiento y la calibración se realizaron exclusivamente con datasets públicos permisivos (Apache-2.0, MIT, CC-BY, CC0, dominio público), sin datos privados ni fugas de benchmarks de evaluación, según declara el autor.

## Capacidades

- Reconocimiento de voz en inglés con salida de texto y marcas de tiempo a nivel de palabra (según el pipeline ASR estándar de la familia Parakeet).
- Puntuación automática, mayúsculas, signos de interrogación y normalización de texto inversa (ITN) mediante la cabeza de formato incluida.
- Personalización sin reentrenamiento mediante hotwords escritas: el autor declara una reducción del 39 % en el B-WER de palabras raras con un archivo de 1,7 KB.
- Ejecución local en CPU con ONNX Runtime, sin dependencias de nube.
- Soporte de despliegue en móviles, navegadores y sistemas embebidos gracias al tamaño reducido del artefacto.
- No incluye tool calling, function calling, razonamiento multi-paso ni capacidades de agente; es un modelo puramente ASR.
- No soporta visión, audio generativo ni otros idiomas distintos del inglés.

## Casos de uso

- Dictado local en aplicaciones móviles: el modelo cabe en 68,5 MB y corre a más de 79× tiempo real en 4 hilos de CPU, por lo que puede integrarse en apps de notas de voz sin enviar audio a la nube y preservando la privacidad del usuario.
- Subtitulado en tiempo real en navegador: al ejecutarse con ONNX Runtime y un artefacto por debajo de 75 MB, es viable cargarlo en una pestaña y transcribir audio de videollamadas o vídeos locales con latencia baja.
- Transcripción de reuniones y notas de voz: la cabeza de formato añade puntuación y mayúsculas, lo que reduce el trabajo de postprocesado en actas y resúmenes automáticos, aunque el WER en AMI-IHM (13,49 %) limita su uso en audio de sala muy ruidoso.
- Asistentes de voz embebidos: la velocidad de 85,7× tiempo real en la variante `b64` permite dictado por voz en dispositivos con CPU modesta, como Raspberry Pi o televisiones, sin GPU dedicada.
- Procesamiento por lotes de audio en servidores sin GPU: al ser ONNX puro sobre CPU, puede desplegarse en contenedores ligeros para transcribir grandes volúmenes de audio con coste energético bajo.
- Personalización de vocabulario técnico: el soporte de hotwords escritas permite adaptar el reconocimiento a jerga de dominio (medicina, legal, nombres propios) sin reentrenar, lo que resulta útil en dictado especializado.
- Cumplimiento y privacidad: al no requerir conexión externa, encaja en entornos regulados donde el audio no puede salir del dispositivo, como sanidad o administración pública.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente; `verified: false` en el model-index). WER en %, menor es mejor.

| Benchmark | b128_pe1250 (68,5 MB) | b64 (74,8 MB) |
|---|---:|---:|
| OpenASR-7 (media de 7 conjuntos) | 7,42 | 7,37 |
| Pooled-8 | 8,62 | 8,57 |
| Macro-8 | 10,90 | 10,84 |
| Fast-5 | 7,89 | 7,81 |
| LibriSpeech test-clean | 2,41 | 2,35 |
| LibriSpeech test-other | 5,21 | 5,16 |
| AMI-IHM | 13,49 | 13,27 |
| AMI-SDM | 35,26 | 35,11 |
| VoxPopuli | 6,78 | 6,76 |
| Earnings-22 | 11,56 | 11,53 |
| GigaSpeech | 9,92 | 9,99 |
| SPGISpeech | 2,58 | 2,54 |
| EDACC-500 (acentuado) | 16,63 | 16,47 |
| FLEURS-EN | 7,84 | 7,73 |

Rendimiento de la cabeza de formato en FormatBench-v1 (5.229 utterances públicas):

| Configuración | Tamaño | Latencia 4T CPU (20 palabras) | PC-WER | ITN real | ITN-763 |
|---|---:|---:|---:|---:|---:|
| Micro (raw, b128_pe1250) | 68,5 MB | — | 20,95 % | 0,0 % | — |
| Micro + Format Head (modo B) | +6,12 MB | 0,491 ms | 18,99 % | 55,4 % | 763/763 |

El autor declara además una paridad de argmax INT8/FP32 del 99,95 % y un WER invariante al formato del 13,96 % en VoiceCodeBench.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para CPU y no requiere GPU.
- GPU recomendadas: no necesarias; puede ejecutarse en cualquier CPU x86 o ARM con ONNX Runtime.
- Cabe en cualquier dispositivo consumer: el artefacto completo (encoder más cabeza de formato) ocupa aproximadamente 74,6 MB para `b128_pe1250` y 80,9 MB para `b64`.
- Memoria RAM: el autor indica un incremento de 22,8 MB de RSS para la paridad INT8/FP32 de la cabeza de formato; el consumo total no se detalla.
- Opciones de despliegue: ONNX Runtime (principal), integrable en aplicaciones móviles, navegadores y contenedores ligeros; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput declarados: 79,4× tiempo real (`b128_pe1250`) y 85,7× tiempo real (`b64`) sobre 4 hilos de CPU; 0,491 ms de mediana para 20 palabras en la cabeza de formato.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SonoJot Micro EN v1 | 68,5–74,8 MB (INT8) | no aplica | 2,41 / 2,35 | CC-BY-4.0 (ASR) + Apache-2.0 (cabeza) | Hugging Face, ONNX |
| nvidia/parakeet-tdt_ctc-110m (base) | 110M | no aplica | no disponible en la información | CC-BY-4.0 | Hugging Face |
| Whisper small (referencia de la categoría) | 244M | 30 s de audio | no disponible en la información | MIT | Hugging Face, múltiples formatos |
| Whisper tiny (referencia de la categoría) | 39M | 30 s de audio | no disponible en la información | MIT | Hugging Face, múltiples formatos |

La comparación con Whisper se ofrece solo como referencia de categoría; no se dispone de resultados de benchmarks de esos modelos en la información proporcionada, por lo que no se afirman cifras comparativas.

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe declarado.
- WER elevado en audio de reuniones y dominio financiero: AMI-SDM alcanza el 35,26 % y Earnings-22 el 11,56 %, lo que desaconseja su uso sin supervisión en esos dominios.
- El WER en habla acentuada (EDACC-500) es del 16,63 %, notablemente superior al de habla estándar.
- Los benchmarks son declarados por el autor y están marcados como no verificados (`verified: false`); no se han validado de forma independiente.
- La cuantización INT8 y la compresión a 4 bits pueden introducir degradaciones no reflejadas en los conjuntos de evaluación públicos.
- La cabeza de formato está entrenada desde cero y su calidad en dominios muy alejados de los datos de calibración no está documentada.
- Aunque la licencia CC-BY-4.0 permite uso comercial con atribución, conviene revisar los términos heredados de NVIDIA para los pesos derivados y la Apache-2.0 para la cabeza de formato.
- No incluye capacidades de agente, tool calling ni razonamiento; cualquier flujo que las requiera necesita un modelo adicional.
- El autor declara ausencia de fugas de benchmarks y de datos privados, pero no se aporta auditoría externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SonoJot/sonojot-micro-en-v1
- Portal de investigación y benchmarks: https://cody-stevens.github.io/sonojot-research/
- Repositorio público de investigación: https://github.com/Cody-Stevens/sonojot-research
- Aplicación SonoJot: https://sonojot.com
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset AMI: https://huggingface.co/datasets/edinburghcstr/ami
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Dataset LoquaciousSet: https://huggingface.co/datasets/speechcolab/loquaciousset
- Dataset Common Voice 17: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
