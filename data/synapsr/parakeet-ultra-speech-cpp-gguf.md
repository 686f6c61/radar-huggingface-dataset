# Synapsr/parakeet-ultra-speech-cpp-gguf

## Resumen

Parakeet Ultra (GGUF para speech.cpp) es una conversión de formato del modelo de reconocimiento automático del habla moondream/parakeet-ultra, un post-entrenamiento de NVIDIA parakeet-tdt-0.6b-v3 realizado por Moondream. El repositorio, publicado por Synapsr, no reentrena ni ajusta pesos: reescribe el `model.safetensors` original en el formato GGUF propietario de speech.cpp, con las matrices de las capas lineales, el LSTM y el embedding de tokens en F16 y el resto en F32.

El modelo conserva la arquitectura FastConformer con decodificación TDT (Token-and-Duration Transducer), el mismo tokenizador y los 25 idiomas europeos del original. Con 627.011.734 parámetros y un único archivo de 1,3 GB, resuelve la transcripción de voz en local con un consumo de memoria reducido, lo que permite ejecutarlo en un Mac con Metal mediante speech.cpp o Sondine, sin depender de GPUs de centro de datos.

Su relevancia inmediata es práctica: ofrece una alternativa portable y autocontenida para ASR multilingüe en dispositivos de usuario, con una mejora medida de tactual WER de 31,46 % a 26,27 % frente a parakeet-tdt-0.6b-v3 en el conjunto de reuniones SUMM-RE en francés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer), red neuronal convolucional y LSTM |
| Parametros totales | 627.011.734 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR por ventanas de audio, sin ventana de texto especificada) |
| Tipos de cuantizacion | F16 (matrices lineales, LSTM y embedding de tokens) y F32 (resto); el repositorio solo distribuye F16 |
| Idiomas soportados | 25: en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (disposición específica de speech.cpp; incompatible con llama.cpp y transcribe.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es FastConformer con decodificación TDT, la misma de NVIDIA parakeet-tdt-0.6b-v3: codificador convolucional con atención, decodificador LSTM y cabeza de predicción de tokens y duraciones. Moondream realizó el post-entrenamiento sobre el modelo de NVIDIA; este repositorio únicamente transforma el formato de pesos.

Los cambios aplicados en la conversión son mecánicos: las matrices de capas lineales, el LSTM y el embedding de tokens se escriben en F16 y el resto en F32; la convolución con compuerta se divide en dos, la normalización por lotes se pliega en la convolución depthwise y los dos sesgos de cada capa LSTM se suman, siguiendo el convertidor propio de speech.cpp. La cabeza de detección de actividad de voz se elimina porque speech.cpp no la utiliza. Los ajustes, el vocabulario y el banco de filtros mel provienen del GGUF de parakeet-tdt-0.6b-v3 de Sakasegawa. No se ha reentrenado ni ajustado ningún peso. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 idiomas europeos.
- Transcripción de audio a texto mediante speech.cpp, con comando `speech asr`.
- Ejecución local en Apple Silicon con Metal mediante Sondine.
- Compatibilidad con el formato GGUF propio de speech.cpp en versiones 0.9.3 en adelante.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio adicional en la información disponible.
- No documenta funcionalidades de diarización integradas; en el benchmark SUMM-RE la separación de interlocutores se realizó con un modelo externo (Nemotron-3-Diarization 99M).

## Casos de uso

- Transcripción local en Mac: ejecutar `speech asr` con Metal sobre archivos WAV para obtener texto sin enviar audio a la nube, gracias a su tamaño de 1,3 GB y a la conversión F16 optimizada para consumer hardware.
- Subtitulado y actas de reuniones multilingües: el modelo cubre 25 idiomas europeos, por lo que una misma instalación sirve para reuniones en francés, alemán, español o polaco sin modelos separados.
- Procesamiento por lotes de grabaciones en estaciones de trabajo sin GPU dedicada: el peso de 627 M parámetros y el formato GGUF permiten ejecutar múltiples transcripciones en CPU o GPU integrada.
- Integración en aplicaciones de escritorio con Sondine: usar el binario o la librería para transcribir dictado por voz en tiempo real en macOS.
- Investigación comparativa de ASR: reproducir el benchmark SUMM-RE con el script `ultra.py` y verificar las métricas de tcpWER y cpWER frente a parakeet-tdt-0.6b-v3.
- Evaluación de arquitecturas FastConformer-TDT en entornos de bajo presupuesto: el modelo sirve como referencia práctica para medir latencia, memoria y precisión en hardware de consumo.
- Pipelines de dictado en aplicaciones de accesibilidad: transcripción offline para usuarios con conexiones limitadas o requisitos de privacidad sobre el audio.

## Benchmarks y rendimiento

Datos medidos en las 8 reuniones de prueba de SUMM-RE (francés, 3 a 4 interlocutores), con turnos separados en vivo por Nemotron-3-Diarization 99M y ejecución en Apple M2 con speech.cpp 0.9.3:

| Modelo | tcpWER (collar 5 s) | cpWER |
| --- | ---: | ---: |
| parakeet-tdt-0.6b-v3, F16 | 31,46 % | 30,59 % |
| parakeet-ultra, F16 (este archivo) | 26,27 % | 25,48 % |

Solo se ha medido francés en esta ficha; para el resto de idiomas se remite a la model card de Moondream.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 1,3 GB (1.255.370.656 bytes); con overhead de ejecución conviene disponer de unos 2 GB de memoria libre.
- GPU recomendadas: no se especifican GPUs concretas en la información disponible; el autor lo probó en Apple M2 con Metal.
- Cabe en GPU de consumo: sí, con 2 GB de memoria disponible; compatible con Apple Silicon mediante Metal y previsiblemente con GPUs de consumo Nvidia/AMD si speech.cpp las soporta.
- Opciones de despliegue: speech.cpp (versión 0.9.3 probada) y Sondine en macOS. No es compatible con llama.cpp, transcribe.cpp ni otros cargadores GGUF genéricos.
- Latencia y throughput: no se han publicado mediciones en la información disponible; solo datos de calidad (tcpWER y cpWER) en Apple M2.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Calidad en SUMM-RE (fr) |
| --- | ---: | ---: | --- | --- | --- |
| Synapsr/parakeet-ultra-speech-cpp-gguf | 627 M | 25 | CC-BY-4.0 | GGUF (speech.cpp) | tcpWER 26,27 %, cpWER 25,48 % |
| moondream/parakeet-ultra | No disponible en la información | 25 | CC-BY-4.0 | safetensors | No disponible aquí (remite a su model card) |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 B (por nombre) | 25 | No disponible en la información | safetensors | tcpWER 31,46 %, cpWER 30,59 % (GGUF F16 de Sakasegawa) |
| sakasegawa/parakeet-tdt-0.6b-v3-GGUF | 0,6 B (por nombre) | 25 | No disponible en la información | GGUF (speech.cpp) | No disponible; sirve de base para este conversor |

## Limitaciones y advertencias

- Formato no estándar: el GGUF sigue la disposición propia de speech.cpp; no se carga en llama.cpp, transcribe.cpp ni otras herramientas que lean GGUF.
- Vocabulario sin comillas angulares: el modelo escribe « ⁇ » en su lugar, con poca frecuencia.
- Solo se ha medido calidad en francés en este repositorio; el rendimiento en los otros 24 idiomas no está cuantificado aquí.
- Eliminación de la cabeza VAD: si el pipeline necesita detección de actividad de voz, debe aportarla externamente.
- Licencia CC-BY-4.0: obliga a atribución a NVIDIA (parakeet-tdt-0.6b-v3), Moondream (parakeet-ultra) y Sakasegawa (GGUF base).
- No se documentan sesgos, tasas de alucinación ni limitaciones de contexto en la información disponible.
- Requiere speech.cpp 0.9.3 o posterior; versiones anteriores pueden no cargar el archivo.
- No se especifican restricciones de uso comercial más allá de la atribución exigida por CC-BY-4.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/parakeet-ultra-speech-cpp-gguf
- Modelo base (moondream/parakeet-ultra): https://huggingface.co/moondream/parakeet-ultra
- Revisión del modelo base usada: https://huggingface.co/moondream/parakeet-ultra/tree/73175eb7aeb0d82f1e2a6b53b3aabc10a90bcd0b
- parakeet-tdt-0.6b-v3 (NVIDIA): https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- GGUF base de Sakasegawa: https://huggingface.co/sakasegawa/parakeet-tdt-0.6b-v3-GGUF
- speech.cpp: https://github.com/nyosegawa/speech.cpp
- Sondine: https://github.com/Synapsr/sondine
- Script de conversión `ultra.py`: https://github.com/Synapsr/sondine/blob/e603c380535cda5abd1067f31fafb0c0bacb275a/apps/bench/src/asr/live-voices/ultra.py
- Resultados de benchmark: https://github.com/Synapsr/sondine/blob/e603c380535cda5abd1067f31fafb0c0bacb275a/bench/results/live-voices-2026-12-31.md
- Dataset SUMM-RE: https://huggingface.co/datasets/linagora/SUMM-RE
- Moondream: https://moondream.ai
