# SonoJot/sonojot-mobile-en-v1

## Resumen

SonoJot Mobile EN v1 es un modelo de reconocimiento automático del habla (ASR) en inglés, desarrollado por SonoJot, que parte de `ibm-granite/granite-speech-5.0-470m-turboctc` mediante fine-tuning. Su propuesta principal es ofrecer una precisión competitiva con un consumo de recursos muy reducido: 136,3 MB en disco y un pico de RAM de 629 MB, lo que lo sitúa en el rango de dispositivos móviles y sistemas embebidos. Emplea una arquitectura CTC de 8 capas con vocabulario inglés, cuantizada a 4 bits mediante Gram-GPTQ, y se distribuye en formato ONNX para su ejecución con onnxruntime.

El modelo incorpora además una cabeza auxiliar de formato (Format Head) de 6,25 MB entrenada desde cero, que añade puntuación, mayúsculas y normalización inversa de texto (ITN) a partir de información acústico-prosódica. El paquete completo incluye un modelo de lenguaje KenLM de 5-gramas y un conjunto de ajustes de inferencia orientados a minimizar latencia y memoria.

Es relevante porque demuestra que un reconocedor con licencia Apache-2.0 y datos de entrenamiento estrictamente permisivos puede competir con alternativas de mayor tamaño en varios benchmarks, manteniendo un coste de cómputo y memoria notablemente inferior en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CTC (transformer de 8 capas) con cabeza de formato acústico-prosódica auxiliar; decodificación con KenLM 5-gramas |
| Parámetros totales | no disponible (modelo base de 470 M; versión cuantizada de 131,0 MB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT4 (Gram-GPTQ) para el ASR; INT8 para la Format Head |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 (runtime KenLM bajo LGPL-2.1-or-later, documentado aparte) |
| Formato de pesos | ONNX (onnxruntime); KenLM `.arpa.gz` |
| Tamaño en disco | 136,3 MB (ASR) + 6,25 MB (Format Head) |
| Pico de RAM | 629 MB (con SessionOptions ligeras) |
| Vocabulario | inglés, 4 bits |

## Arquitectura y entrenamiento

El modelo es un reconocedor CTC derivado de `granite-speech-5.0-470m-turboctc`, con 8 capas y vocabulario inglés, cuantizado a 4 bits con Gram-GPTQ hasta 131,0 MB. La decodificación utiliza búsqueda por haces CTC con un KenLM de 5-gramas permisivo (`alpha=0.2`, `beta=1.4`) y una optimización de "blank-skip" (cuando `P(blank) > 0.99`) que reduce un 15 % el tiempo de CPU del haz sin degradar el WER. Se incluye además un trie opcional de hotwords personalizadas (1,7 KB, peso 6,0) que reduce entre un 39 % y un 48 % el error en palabras poco frecuentes.

La Format Head se entrena desde cero (clean-room) bajo Apache-2.0 y añade puntuación, mayúsculas e ITN combinando señal acústica y prosódica; alcanza una paridad de argmax INT8/FP32 del 99,98 % con una deriva CTC nula. El entrenamiento y la calibración usan exclusivamente corpus públicos permisivos (Apache-2.0, MIT, CC-BY, CC0, dominio público), sin conjuntos de evaluación retenidos (SPGI, GigaSpeech, Earnings-22, EDACC, FLEURS) ni audio privado. Las transcripciones de entrenamiento se generaron con `nvidia/parakeet-tdt-0.6b-v2` y se conservaron solo cuando coincidían con la referencia humana dentro de un umbral por fuente. Cabe señalar que el modelo base declara 150 h de AMI y 105 h de Earnings-22 en su propio corpus de preentrenamiento.

## Capacidades

- Reconocimiento de voz en inglés en formato CTC con salida de texto.
- Puntuación, mayúsculas y normalización inversa de texto (ITN) mediante la Format Head acústico-prosódica (763/763 en el conjunto ITN-763).
- Decodificación con modelo de lenguaje KenLM 5-gramas para mejorar la fluidez y la ortografía.
- Soporte de hotwords personalizadas mediante trie tipado para vocabulario específico de dominio.
- Ejecución en CPU con onnxruntime, optimizada para dispositivos de borde (edge).
- Capacidades de formato evaluadas con métricas de F1 para frases, comas, interrogación y mayúsculas.
- No soporta tool calling, agentes ni multimodalidad; es un modelo puramente ASR.

## Casos de uso

- Subtitulado en tiempo real en dispositivos móviles: con 95,7–138× de tiempo real en 4 hilos de CPU y 629 MB de pico de RAM, puede transcribir audio en directo en un teléfono o tableta sin GPU.
- Transcripción de reuniones: su WER de 10,30 en AMI-IHM lo hace adecuado para diarización posterior y actas automáticas en entornos de sala de juntas.
- Asistentes de voz embebidos: el reducido tamaño (136,3 MB) permite integrarlo en aplicaciones de escritorio o IoT que necesitan reconocimiento local sin conexión.
- Dictado con formato automático: la Format Head añade puntuación y mayúsculas, útil para notas de voz convertidas en texto legible en aplicaciones de productividad.
- Transcripción de llamadas y atención al cliente: el soporte de hotwords permite adaptar el vocabulario a nombres de producto o términos internos, reduciendo errores en dominios específicos.
- Procesamiento por lotes en servidores sin GPU: la ejecución en CPU con onnxruntime y el bajo consumo de memoria permiten desplegar múltiples instancias en un solo nodo.
- Accesibilidad: subtitulado automático para personas con discapacidad auditiva en aplicaciones locales de bajo consumo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), con el mismo harness:

| Benchmark | WER (%) |
|---|---|
| OpenASR-7 (media de 7 conjuntos) | 7,12 |
| LibriSpeech test-clean | 2,14 |
| LibriSpeech test-other | 4,76 |
| AMI-IHM | 10,30 |
| VoxPopuli | 7,34 |
| Earnings-22 | 10,75 |
| GigaSpeech | 10,66 |
| SPGISpeech | 3,91 |
| EDACC-500 (con acento) | 18,29 |
| FLEURS-EN | 9,50 |

Comparativa del autor en el mismo harness:

| Modelo | Disco / RAM pico | RTFx en CPU 4 hilos | OA-7 | Fast-5 | AMI-IHM | E22 | EDACC | FLEURS |
|---|---|---|---|---|---|---|---|---|
| SonoJot Mobile EN v1 | 136,3 MB / 629 MB | 95,7–138× | 7,12 | 7,06 | 10,30 | 10,75 | 18,29 | 9,50 |
| Phonon-2 | 163,5 MB / 1.404 MB | 139–151× | 5,21* | 7,24 | 11,37 | 11,33 | 15,24 | 7,20 |
| Moonshine-v2 Medium | 245 MB | 8,3× | 6,65* | 7,93 | — | — | — | — |

\*Cifra de la model card o paper del creador.

Format Head (SonoJot-FormatBench-v1, 5.229 utts):

| Configuración | Tamaño | CPU 4 hilos (20 palabras) | PC-WER (FE) | FLEURS | E22 | Sent F1 | Comma F1 | Q? F1 | Case F1 | ITN real | ITN-763 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mobile v2 (raw) | 136,3 MB | — | 19,28 % | 16,13 % | 22,43 % | 0,926 | 0,690 | 0,663 | 0,874 | 61,8 % | — |
| Mobile v2 + Format Head | +6,25 MB | 0,499 ms | 18,80 % | 15,56 % | 22,03 % | 0,926 | 0,692 | 0,663 | 0,884 | 68,8 % | 763/763 |

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecución en CPU (pico de RAM de 629 MB).
- GPU: no requiere GPU; puede ejecutarse en CPU de 4 hilos con onnxruntime.
- Cabe en cualquier dispositivo con al menos ~700 MB de RAM disponible, incluidos móviles y sistemas embebidos.
- Despliegue: onnxruntime (recomendado), con SessionOptions ligeras (`enable_cpu_mem_arena=False`, `enable_mem_pattern=False`, `set_denormal_as_zero="1"`).
- Latencia: Format Head con mediana de 0,499 ms a 20 palabras en CPU de 4 hilos; ASR con RTFx de 95,7–138× en CPU de 4 hilos.
- Throughput: no se publican cifras absolutas de peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | WER OA-7 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SonoJot Mobile EN v1 | 136,3 MB (ASR) + 6,25 MB (Format Head) | no disponible | 7,12 | Apache-2.0 | Hugging Face, ONNX |
| FermionResearch/Phonon-2 | 163,5 MB | no disponible | 5,21* | no disponible en la información | Hugging Face |
| Moonshine-v2 Medium | 245 MB | no disponible | 6,65* | MIT | Hugging Face |

\*Cifra de la model card o paper del creador.

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe declarado.
- El WER en acentos (EDACC-500, 18,29 %) es notablemente peor que en inglés estándar, lo que puede afectar a poblaciones diversas.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- El modelo base incluye 150 h de AMI y 105 h de Earnings-22 en su preentrenamiento, por lo que parte de los conjuntos de evaluación pueden solaparse con datos vistos.
- La licencia Apache-2.0 cubre el modelo, pero el runtime KenLM es LGPL-2.1-or-later y debe gestionarse por separado en la distribución.
- Riesgo de alucinación en audio ruidoso o con solapamiento de hablantes; el WER en AMI-SDM (25,22 %) refleja esta dificultad.
- No dispone de tool calling, agentes ni capacidades multimodales.
- La Format Head puede introducir errores de formato en dominios muy alejados de los datos de calibración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SonoJot/sonojot-mobile-en-v1
- Portal de investigación y benchmarks: https://cody-stevens.github.io/sonojot-research/
- Repositorio de investigación: https://github.com/Cody-Stevens/sonojot-research
- Aplicación SonoJot: https://sonojot.com
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Transcriptor usado en entrenamiento: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
