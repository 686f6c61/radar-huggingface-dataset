# talkxo/sangam-coreml

## Resumen

Sangam es un modelo de reconocimiento automático del habla (ASR) especializado en hindi y hinglish, desarrollado por TalkXO. Su particularidad es que transcribe code-switching intraoracional de forma natural: las palabras hindi se emiten en escritura devanagari y las palabras inglesas se mantienen en alfabeto latino, reproduciendo cómo escriben realmente los hablantes bilingües. El modelo se distribuye como build de Core ML pensado para ejecutarse íntegramente en el Neural Engine de Apple, sin conexión y sin enviar audio fuera del dispositivo.

Arquitectura de tipo transducer (RNN-T) con encoder Conformer de 17 capas y anchura 512, heredado de AI4Bharat IndicConformer Hindi, y una cabeza de predicción LSTM más joiner entrenada por TalkXO. Cuenta con aproximadamente 115 millones de parámetros y ocupa 234 MB en disco en precisión de 16 bits. El vocabulario es de 641 piezas (256 word pieces hindi, 384 latinas y blank), con decodificación greedy sin modelo de lenguaje externo.

Su relevancia actual radica en que ofrece un WER de 8,85 % en el conjunto público hindi del Open ASR Leaderboard (753 clips, 468 hablantes) con un tamaño muy reducido, lo que lo hace apto para inferencia local en portátiles y móviles en escenarios de privacidad estricta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transducer (RNN-T): encoder Conformer de 17 capas (anchura 512, atención con posición relativa) + prediction network LSTM + joiner |
| Parámetros totales | Aproximadamente 115 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 15 s (entrada mel [1, 80, 1501]) |
| Tipos de cuantización | 16 bits (Core ML); existe build de 8 bits en ONNX para Android |
| Idiomas soportados | Hindi (hi) e inglés (en), con code-switching hinglish |
| Licencia | No disponible |
| Formato de pesos | Core ML (`.mlmodelc`); build alternativo en ONNX 8 bits |
| Front end | Log-mel de 80 bandas a 16 kHz, paso de 10 ms |
| Decodificación | Greedy, sin modelo de lenguaje |
| Tamaño en disco | 234 MB (16 bits) |

## Arquitectura y entrenamiento

El modelo no se entrenó desde cero: se conservó la parte de escucha (encoder Conformer) de IndicConformer Hindi de AI4Bharat y se reentrenó con una nueva cabeza de escritura de tipo transducer. El encoder tiene 17 capas, anchura 512 y atención con posición relativa; la cabeza RNN-T consta de una red de predicción LSTM y un joiner. El vocabulario es de 641 piezas (256 hindi, 384 latinas y blank) y la decodificación es greedy sin LM.

El entrenamiento se realizó en rondas sucesivas, evaluando cada ronda contra el mismo conjunto de test público hindi antes de conservarla. Sangam 1 se entrenó con 71 h de habla real (IndicVoices Hindi y HiACC) en un MacBook Pro M4 Max y alcanzó 11,00 % de WER. Sangam 2 amplió a 759 h de IndicVoices Hindi en una RTX 4090 y bajó a 9,12 %. Sangam 3 añadió 90 h de Vaani por slices, conservando solo las que mejoraban el test, hasta 8,83 %. La ronda de slang (estos pesos) añadió 7.854 clips generados de frases con jerga mezclados con 55 h de habla real, entrenada en una A40, con 8,86 % de WER. Los datos principales son IndicVoices Hindi y Vaani (ambos CC BY 4.0), más HiACC en versiones tempranas y frases de slang sintetizadas con voces Apache-2.0.

## Capacidades

- Transcripción de voz a texto en hindi y en inglés, con salida mixta devanagari/latino.
- Code-switching intraoracional: frases como "kal subah das baje meeting hai" se transcriben con las palabras hindi en devanagari y las inglesas en latino.
- Reconocimiento de habla india cotidiana: habla leída, espontánea y conversacional, entrenada con más de 850 h de hablantes reales de India.
- Cobertura parcial de jerga Gen Z (rizz, aura, situationship, bunking) y abreviaturas habladas como OTP, tras una ronda específica de entrenamiento.
- Ejecución totalmente offline en el Neural Engine de Apple, sin enviar audio fuera del dispositivo.
- Inferencia de baja latencia: aproximadamente 60 ms por clip para el encoder en M4 Max y 1,33 h de audio procesadas en 56 s.
- No dispone de tool calling, capacidades de agente, visión ni modo de razonamiento; es un modelo ASR puro.

## Casos de uso

- Dictado local en aplicaciones de escritorio para Mac: el modelo se integra en la app Saymore y transcribe voz a texto sin conexión, lo que permite dictar contenido confidencial sin que el audio salga del equipo.
- Transcripción de reuniones bilingües hindi-inglés: gracias a la ventana de 15 s y al code-switching intraoracional, puede procesar intervenciones mixtas manteniendo cada palabra en su escritura correcta.
- Subtitulado y actas de contenido audiovisual indio: con 1,33 h de audio procesadas en 56 s en M4 Max, es viable transcribir lotes de grabaciones en un portátil.
- Asistentes de voz en dispositivos móviles: el build de 8 bits en ONNX (205 MB) está en pruebas internas para Android, lo que permite reconocimiento en el dispositivo sin depender de la nube.
- Aplicaciones de accesibilidad para usuarios bilingües: la salida en devanagari y latino según el idioma de cada palabra facilita la lectura a hablantes de hinglish que escriben de esa forma.
- Procesamiento de audio con requisitos de privacidad o RGPD: al no requerir red, encaja en entornos sanitarios, legales o corporativos donde no se permite enviar audio a servidores externos.
- Anotación y generación de datasets ASR: como modelo ligero y rápido, puede usarse para preetiquetar grabaciones hindi/inglés antes de una revisión humana.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por un tercero):

| Modelo | Tamaño | Ejecución | WER (OIWER) |
|---|---|---|---|
| AI4Bharat IndicConformer Hindi, CTC | No medido | ONNX 8 bits | 15,40 % |
| SraVaani 1.0 (ARTPARK-IISc) | 430 M parámetros | PyTorch | 11,11 % |
| Sangam, build Android | ~115 M parámetros, 205 MB | ONNX 8 bits | 8,91 % |
| Sangam, original | ~115 M parámetros | PyTorch 32 bits | 8,86 % |
| Sangam, build Core ML (este) | ~115 M parámetros, 234 MB | Core ML 16 bits, Neural Engine | 8,85 % |

Conjunto de evaluación: Monsoon hi-IN público (Open ASR Leaderboard Hindi), split test, 753 clips y 468 hablantes, puntuado con OIWER (voi_oiwer 0.1.4). Todas las cifras fueron medidas por el autor en una única máquina (M4 Max, 36 GB, macOS 27) y no constituyen una entrada oficial en el leaderboard.

## Requisitos de hardware

- VRAM/RAM estimada: alrededor de 234 MB de pesos en 16 bits para el build Core ML; el build ONNX de 8 bits ocupa 205 MB.
- GPU recomendadas: el build Core ML está optimizado para el Apple Neural Engine (M4 Max medido); el build ONNX puede ejecutarse en CPU o GPU convencional.
- Cabe en hardware de consumo: sí, en cualquier Mac con Neural Engine y en móviles Android mediante el build ONNX de 8 bits.
- Opciones de despliegue: Core ML (coremltools 9.0, conversión del 26 de noviembre de 2026) y ONNX 8 bits; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR de este tipo.
- Latencia y throughput: aproximadamente 60 ms por clip para el encoder en Neural Engine (M4 Max) y 1,33 h de audio en 56 s.
- El front end mel y la lista de tokens viven en la aplicación, no en los ficheros del repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/ventana | WER (OIWER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sangam (Core ML) | ~115 M | 15 s | 8,85 % | No disponible | Core ML y ONNX |
| AI4Bharat IndicConformer Hindi CTC | No disponible | No disponible | 15,40 % | No disponible | ONNX 8 bits |
| SraVaani 1.0 (ARTPARK-IISc) | 430 M | No disponible | 11,11 % | No disponible | PyTorch |

Sangam es aproximadamente una cuarta parte del tamaño de SraVaani 1.0 y obtiene mejor WER en el mismo conjunto de 753 clips con el mismo scorer, según las mediciones del autor.

## Limitaciones y advertencias

- Los resultados de benchmarks son autodeclarados y no están verificados ni listados oficialmente en el Open ASR Leaderboard.
- La licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial sin consultar al autor.
- La cobertura de jerga Gen Z y abreviaturas habladas es parcial y está en crecimiento; el autor indica explícitamente que hay términos no probados.
- El modelo está orientado a hindi e inglés; no se declara soporte para otras lenguas indias.
- La decodificación es greedy y sin modelo de lenguaje, lo que puede penalizar la corrección gramatical en pasajes ambiguos.
- La ventana de entrada es de 15 s, por lo que audios más largos requieren segmentación en la aplicación.
- El build Core ML depende del Neural Engine de Apple; en otras plataformas debe usarse el build ONNX.
- No se han publicado análisis de sesgos por acento, género o dialecto más allá de la composición de los datasets de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/talkxo/sangam-coreml
- Demo en el navegador: https://huggingface.co/spaces/talkxo/sangam
- Perfil del autor: https://huggingface.co/talkxo
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset Vaani: https://huggingface.co/datasets/ARTPARK-IISc/Vaani
- Conjunto de evaluación: VoiceArena/MonsoonASR-Open-ASR-leaderboard-hi-IN
