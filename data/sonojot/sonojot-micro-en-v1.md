# SonoJot/sonojot-micro-en-v1

## Resumen

SonoJot Micro EN v1 es un modelo de reconocimiento automático del habla (ASR) en inglés, desarrollado por SonoJot, diseñado para ejecutarse localmente en dispositivos de bajos recursos como teléfonos, navegadores y sistemas de dictado por CPU con latencia ultrabaja. Se trata de un fine-tuning del encoder FastConformer de `nvidia/parakeet-tdt_ctc-110m`, comprimido mediante cuantización GPTQ de 4 bits en todas las capas y recorte de codificación posicional, lo que permite reducir el tamaño activo a 68,48 MB (variante por defecto) o 74,84 MB (variante de mayor precisión), manteniendo una precisión competitiva para su tamaño.

El modelo se distribuye en formato ONNX (int8) y se ejecuta mediante `onnxruntime`, con velocidades de 79,4× a 85,7× tiempo real sobre 4 hilos de CPU. Incluye además una cabeza de formato acústico-prosódico ("Format Head") de 6,12 MB, entrenada desde cero con licencia Apache-2.0, que añade puntuación, capitalización, normalización de texto inversa (ITN) y detección de fin de turno. Esta cabeza eleva la tasa de ITN en habla real del 0,0 % al 55,4 % y reduce el PC-WER en 1,96 puntos porcentuales.

Su relevancia actual radica en que ofrece una alternativa de ASR completamente local, sin dependencias de la nube, con licencia permisiva (CC-BY-4.0 para los pesos ASR, Apache-2.0 para la cabeza de formato) y un tamaño lo bastante pequeño como para desplegarse en el borde (edge). Está pensado para aplicaciones de dictado, subtitulado y transcripción en tiempo real donde el coste por inferencia, la privacidad y la latencia son críticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) con decodificador TDT/CTC, cuantizado a int8 con GPTQ de 4 bits |
| Parámetros totales | no disponible (modelo base: 110 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente de la implementación) |
| Tipos de cuantización | int8 (ONNX), GPTQ de 4 bits en todas las capas del encoder |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 (pesos ASR); Apache-2.0 (Format Head y renderizador ITN) |
| Formato de pesos | ONNX (int8) |
| Tamaño activo | 68,48 MB (b128_pe1250) / 74,84 MB (b64) + 6,12 MB (Format Head) |
| Modelo base | nvidia/parakeet-tdt_ctc-110m |
| Librería | onnxruntime |

## Arquitectura y entrenamiento

El modelo parte del encoder FastConformer de `nvidia/parakeet-tdt_ctc-110m`, un transformer convolucional optimizado para ASR con decodificación TDT (Token-and-Duration Transducer) y CTC. SonoJot aplica un fine-tuning sobre este modelo base y posteriormente lo comprime mediante GPTQ de 4 bits en todas las capas y un recorte de la codificación posicional, lo que reduce el tamaño del encoder por debajo de los 70 MB sin degradar significativamente la precisión. El resultado se exporta a ONNX en int8 para su ejecución en CPU.

El entrenamiento y la calibración de GPTQ utilizan exclusivamente datasets públicos con licencias permisivas (Apache-2.0, MIT, CC-BY, CC0, dominio público): LibriSpeech, AMI Meeting Corpus, VoxPopuli, LoquaciousSet (que a su vez agrega VoxPopuli, LibriHeavy, YODAS, People's Speech y Common Voice 18), Common Voice 17 y People's Speech. Las transcripciones de entrenamiento se generaron con `nvidia/parakeet-tdt-0.6b-v2` y se conservaron solo cuando coincidían con la referencia humana dentro de un umbral de error por fuente. No se usan datos con licencias NC, ND o SA, ni audio privado, ni se produce filtración de benchmarks de evaluación.

La cabeza de formato (Format Head) es un modelo independiente de 6,12 MB entrenado desde cero con licencia Apache-2.0, que combina información acústica y prosódica para predecir puntuación, capitalización, preguntas, fin de turno y normalización de texto inversa. Incluye un renderizador ITN (`itn_renderer_p10.py`) y perfiles de inferencia configurables.

## Capacidades

- Reconocimiento automático del habla en inglés con decodificación TDT/CTC.
- Puntuación automática, capitalización y detección de signos de interrogación mediante la Format Head.
- Normalización de texto inversa (ITN): conversión de números, fechas, monedas y otras entidades habladas a su forma escrita (763/763 tipos en el conjunto de prueba ITN-763).
- Detección de fin de turno (end-of-turn) para sistemas de diálogo.
- Hotword boosting sin entrenamiento: admite una lista de palabras personalizadas de 1,7 KB que reduce el B-WER de palabras raras en un 39 %.
- Ejecución local en CPU con 4 hilos a 79–86× tiempo real.
- No soporta tool calling, function calling, agentes, visión ni audio más allá de la transcripción.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Dictado por voz en aplicaciones móviles y de escritorio: el modelo cabe en 68,5 MB y se ejecuta a 79× tiempo real en 4 hilos de CPU, lo que permite transcripción en vivo sin conexión y con privacidad total, integrándose mediante ONNX Runtime en apps iOS, Android o Electron.
- Subtitulado y transcripción de reuniones en local: con la Format Head se obtienen transcripciones puntuadas y capitalizadas, adecuadas para actas de reuniones (AMI) o entrevistas, sin enviar audio a la nube.
- Asistentes de voz embebidos en navegador: al ejecutarse con `onnxruntime-web` o WASM, permite dictado y comandos de voz directamente en el navegador, con latencia de milisegundos y sin servidor.
- Sistemas de atención al cliente con detección de fin de turno: la Format Head proporciona señales de end-of-turn que permiten a un sistema de diálogo saber cuándo el usuario ha terminado de hablar, mejorando la naturalidad de la conversación.
- Transcripción de audio con jerga o nombres propios: el hotword boosting de 1,7 KB permite personalizar el vocabulario (nombres de productos, términos médicos, marcas) y reducir un 39 % el error en palabras raras, sin reentrenar.
- Post-procesado de pipelines ASR existentes: la Format Head y el renderizador ITN pueden usarse como módulo independiente sobre transcripciones crudas de otros motores para añadir puntuación, mayúsculas y normalización numérica.
- Investigación en ASR de bajo recurso: al ser un modelo pequeño, permisivo y reproducible, sirve como baseline para experimentos de compresión, cuantización y personalización en el borde.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el arnés interno OpenASR-7 y conjuntos públicos. WER en %, menor es mejor.

| Conjunto | b128_pe1250 (68,5 MB) | b64 (74,8 MB) |
|---|---:|---:|
| OpenASR-7 (media 7 conjuntos) | 7,42 | 7,37 |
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

Rendimiento de la Format Head (SonoJot-FormatBench-v1, 5.229 utts):

| Configuración | Tamaño | Latencia 4T CPU (20 palabras) | PC-WER | FLEURS | E22 | Sent F1 | Comma F1 | Q? F1 | Case F1 | ITN real | ITN-763 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Micro (crudo) | 68,5 MB | — | 20,95 % | 15,59 % | 26,31 % | 0,923 | 0,571 | 0,761 | 0,898 | 0,0 % | — |
| Micro + Format Head (Modo B) | +6,12 MB | 0,491 ms | 18,99 % | 14,01 % | 23,97 % | 0,926 | 0,579 | 0,764 | 0,902 | 55,4 % | 763/763 |

Otros datos declarados: paridad argmax INT8/FP32 del 99,95 % (con +22,8 MB de RSS), WER invariante de formato del 13,96 % y CTEM determinista del 58,23 % en VoiceCodeBench.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo activo ocupa 68,48 MB (b128_pe1250) o 74,84 MB (b64), más 6,12 MB de la Format Head. Con el overhead de ONNX Runtime, el consumo de RSS ronda los 90–110 MB.
- GPU: no requiere GPU; está diseñado para CPU. Puede ejecutarse en GPU mediante ONNX Runtime con el proveedor CUDA o TensorRT, pero no se han publicado cifras de rendimiento en GPU.
- CPU: funciona en 4 hilos con velocidades de 79,4× (b128_pe1250) y 85,7× (b64) tiempo real. Cabe en cualquier CPU moderna de portátil, teléfono o placa embebida (Raspberry Pi, ARM).
- GPU de consumo: no aplica, ya que el modelo está pensado para CPU; no se han publicado requisitos de VRAM para GPU.
- Despliegue: ONNX Runtime (CPU, WASM, CUDA, TensorRT), integrable en aplicaciones móviles, navegador y servidores ligeros. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a ASR).
- Latencia: la Format Head tiene una mediana de 0,491 ms para 20 palabras en CPU de 4 hilos. La latencia del ASR depende del audio, pero a 79–86× tiempo real un audio de 10 s se transcribe en aproximadamente 0,12–0,13 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/audio | WER LibriSpeech test-clean | Licencia | Formato |
|---|---|---|---|---|---|
| SonoJot Micro EN v1 (b64) | 110 M base, comprimido a 74,8 MB | no disponible | 2,35 % | CC-BY-4.0 | ONNX int8 |
| nvidia/parakeet-tdt_ctc-110m (base) | 110 M | no disponible | no disponible en la información | CC-BY-4.0 | NeMo |
| Whisper tiny (referencia) | 39 M | 30 s | ~7,5 % (referencia pública) | MIT | PyTorch/ONNX |
| Whisper base (referencia) | 74 M | 30 s | ~5,0 % (referencia pública) | MIT | PyTorch/ONNX |

Nota: los datos de Whisper son referencias públicas habituales y no proceden de la información proporcionada; se incluyen solo como orientación. No se dispone de comparativas verificadas en el mismo arnés para modelos competidores.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas, lo que limita su uso en entornos multilingües.
- WER elevado en audio con ruido o solapamiento: AMI-SDM alcanza 35,26 % y AMI-IHM 13,49 %, lo que indica degradación en reuniones con múltiples hablantes y solapamientos.
- Acento: el WER en EDACC-500 es del 16,63 %, notablemente superior al de habla estándar; el rendimiento en acentos fuertes puede ser insuficiente para producción.
- Alucinación y errores en audio de baja calidad: como todo ASR, puede producir transcripciones plausibles pero incorrectas en segmentos ruidosos o con habla no nativa.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente; el arnés OpenASR-7 es interno.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige mantener la atribución a NVIDIA y SonoJot; la Format Head es Apache-2.0.
- El modelo base Parakeet tiene 110 M de parámetros; la compresión a 4 bits puede introducir degradaciones no documentadas en dominios no cubiertos por la calibración.
- No soporta tool calling, agentes ni razonamiento multi-paso; es exclusivamente un modelo ASR.
- El hotword boosting requiere construir y mantener una lista de palabras personalizada; su eficacia fuera del conjunto de prueba no está verificada.
- No se han publicado datos sobre latencia en GPU ni sobre despliegue en servidores de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/SonoJot/sonojot-micro-en-v1
- Portal de investigación y benchmarks: https://cody-stevens.github.io/sonojot-research/
- Repositorio de investigación: https://github.com/Cody-Stevens/sonojot-research
- Aplicación SonoJot: https://sonojot.com
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Modelo de transcripciones de entrenamiento: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Dataset LoquaciousSet: https://huggingface.co/datasets/speechbrain/LoquaciousSet
- Paper LoquaciousSet (Interspeech 2025): no disponible como enlace directo en la información proporcionada
