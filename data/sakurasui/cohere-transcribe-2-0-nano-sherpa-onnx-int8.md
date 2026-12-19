# sakurasui/cohere-transcribe-2.0-nano-sherpa-onnx-int8

## Resumen

`cohere-transcribe-2.0-nano-sherpa-onnx-int8` es una conversión comunitaria, no oficial, del modelo de reconocimiento automático del habla Cohere Transcribe 2 Nano de Cohere Labs, empaquetado como grafos ONNX cuantizados para su uso directo con el reconocedor offline `cohere_transcribe` de sherpa-onnx. El modelo original tiene 450 millones de parámetros, arquitectura Conformer con decodificador Transformer y cubre 14 idiomas, entre ellos el español.

La conversión reduce el peso en disco a unos 512 MB en tres ficheros (`encoder.onnx`, `decoder.onnx` y `tokens.txt`), con pesos mayoritariamente int8 y cuatro matrices `gate_proj` del decodificador en 4 bits. El objetivo es la inferencia rápida en CPU sin PyTorch ni operadores personalizados: el autor reporta una latencia mediana de unos 60 ms por segmento corto con 4 hilos en un AMD Ryzen 9 9950X.

Su relevancia práctica radica en que permite desplegar un ASR multilingüe de calidad razonable en entornos sin GPU, con una integración directa mediante la API de sherpa-onnx. La contrapartida es que esta conversión no expone detección de idioma, marcas de tiempo ni alineamiento forzado, funcionalidades que sí ofrece el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder de 24 capas) + decoder Transformer (4 capas) |
| Parametros totales | 450 millones (modelo base Cohere Transcribe 2 Nano) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 general; `down_proj` en 8 bits `MatMulNBits`; `gate_proj` del decoder en 4 bits `MatMulNBits` |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.onnx + encoder.onnx.data, decoder.onnx + decoder.onnx.data) y tokens.txt |
| Tamano en disco | Aproximadamente 512 MB (repositorio de 0,7 GB) |
| Vocabulario | 16.384 tokens |
| Entrada de audio | 16 kHz mono |
| Libreria | sherpa-onnx >= 2.0.0 (probado con 2.0.4 y ONNX Runtime 1.28.2) |
| Modelo base | CohereLabs/cohere-transcribe-2.0-nano |

## Arquitectura y entrenamiento

El modelo original es un sistema de reconocimiento del habla de tipo Conformer: un encoder de 24 capas que procesa la señal de audio y un decoder Transformer autorregresivo de 4 capas que genera la transcripción. El vocabulario es de 16.384 tokens. Cohere Labs entrenó los pesos originales en precisión bf16; esta conversión no ha realizado entrenamiento adicional, solo exportación a ONNX y recuantización.

La conversión aplica cuantización int8 a la mayor parte de los pesos, con `MatMulNBits` en 8 bits para las capas `down_proj` del feed-forward y, desde la revisión `42f8572`, `MatMulNBits` en 4 bits para las cuatro matrices `gate_proj` del decoder, recuantizadas desde los pesos bf16 originales. Según el autor, este cambio redujo el CER en su conjunto de prueba en japonés y eliminó una salida falsa sobre ruido. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Transcripción de voz a texto multilingüe en 14 idiomas, incluido el español.
- Detección del idioma hablado en el modelo original, aunque no disponible en esta conversión sherpa-onnx (el idioma se pasa como parámetro obligatorio).
- Transcripción literal (verbatim) o limpia en el modelo original; en esta conversión, la salida es texto plano.
- Marcas de tiempo a nivel de palabra y función de alineador forzado en el modelo original, no disponibles en esta conversión.
- Inferencia offline por segmentos de audio a 16 kHz mono.
- Ejecución en CPU con sherpa-onnx 2.0.0 o superior, sin PyTorch ni operadores personalizados.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso, por tratarse de un modelo ASR.

## Casos de uso

- Transcripción de reuniones y llamadas en CPU: el modelo procesa segmentos de audio de 6 a 15 segundos con latencias de decenas de milisegundos, lo que permite transcribir grabaciones completas en servidores sin GPU y con un consumo de memoria inferior a 1 GB.
- Subtitulado de vídeo y streaming: con una latencia mediana de unos 60 ms por segmento en 4 hilos, es viable generar subtítulos casi en tiempo real para contenido en español u otros idiomas soportados, siempre que se acepte la ausencia de marcas de tiempo nativas y se segmenten las pistas con VAD.
- Atención al cliente con grabaciones: permite convertir llamadas almacenadas a texto para su indexación y búsqueda posterior, usando el parámetro de idioma para fijar el idioma esperado y evitar errores de detección.
- Procesamiento por lotes en entornos embebidos o de borde: al ocupar unos 512 MB en disco y ejecutarse con ONNX Runtime en CPU, encaja en dispositivos con recursos limitados para dictado o transcripción de notas de voz.
- Análisis de contenido audiovisual multilingüe: al cubrir 14 idiomas, sirve para transcribir y clasificar material en distintos idiomas dentro de un mismo pipeline, ejecutando una instancia por idioma.
- Prototipado e investigación en ASR: la integración con sherpa-onnx mediante `OfflineRecognizer.from_cohere_transcribe` facilita comparar variantes cuantizadas (esta versión nano frente a la de 2B) en condiciones de CPU controladas.
- Accesibilidad: transcripción de audio a texto para personas con discapacidad auditiva en aplicaciones de escritorio o web que no dispongan de GPU.

## Benchmarks y rendimiento

El autor publica resultados propios en japonés sobre 421 segmentos VAD de cuatro vídeos de directos, con CER tras normalización NFKC y eliminación de puntuación, espacios y símbolos. No es un benchmark estándar y solo cubre japonés.

| Modelo | CER total, 6 s / 15 s | CER voz, 6 s / 15 s | Latencia mediana | Clips solo de ruido con texto (de 24) |
|---|---:|---:|---:|---:|
| Esta conversión, revisión actual | 18,3 % / 16,0 % | 16,7 % / 14,4 % | 60 ms | 0 |
| Esta conversión, revisión `dcb5907` (decoder todo int8) | 18,7 % / 16,1 % | 17,1 % / 14,6 % | 61 ms | 1 |
| Conversión de 2B, revisión actual | 16,3 % / 14,1 % | 14,7 % / 12,5 % | 147 ms | 0 |

Medido con sherpa-onnx 2.0.4, AMD Ryzen 9 9950X, 4 hilos. No se han publicado resultados de benchmarks estándar (por ejemplo, MMLU, HumanEval o GSM8K, no aplicables a un modelo ASR) en la información disponible; para evaluaciones propias de Cohere debe consultarse la model card y el informe técnico del modelo original.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es en CPU con ONNX Runtime.
- Memoria en disco: aproximadamente 512 MB para los grafos ONNX y el vocabulario.
- GPU recomendadas: no aplica; el paquete está orientado a CPU. No se documenta ejecución en GPU con esta conversión.
- Cabe en cualquier CPU moderna; el autor reporta 60 ms de latencia mediana por segmento corto con 4 hilos en un AMD Ryzen 9 9950X.
- Opciones de despliegue: sherpa-onnx 2.0.0 o superior (probado con 2.0.4 y ONNX Runtime 1.28.2 en Windows x86_64), mediante `OfflineRecognizer.from_cohere_transcribe`. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este formato.
- Throughput estimado: no disponible más allá de la latencia mediana citada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Esta conversión (Cohere Transcribe 2 Nano, sherpa-onnx int8) | 450 M | 14 | ONNX cuantizado | Apache 2.0 | Conversión comunitaria; sin timestamps ni detección de idioma; 60 ms medianos en CPU |
| Cohere Transcribe 2 Nano original | 450 M | 14 | Pesos originales (bf16) | Apache 2.0 | Modelo oficial; incluye detección de idioma, timestamps y alineamiento forzado |
| Conversión sherpa-onnx int8 de Cohere Transcribe 2 (2B) | 2 B | 14 | ONNX cuantizado | Apache 2.0 | Misma familia, mayor precisión (CER 16,3 % / 14,1 % en el test japonés del autor) y 147 ms medianos |
| Whisper (variantes pequeñas) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | Alternativa habitual de ASR multilingüe, pero sin datos comparativos en la información disponible |

## Limitaciones y advertencias

- Conversión no oficial: no está hecha ni respaldada por Cohere; los créditos del modelo corresponden a Cohere Labs.
- No expone detección de idioma: el parámetro `language` es obligatorio y debe fijarse manualmente entre los 14 idiomas soportados.
- No ofrece marcas de tiempo a nivel de palabra ni alineamiento forzado, funcionalidades presentes en el modelo original.
- La evaluación del autor se limita a japonés y a un conjunto pequeño de 10 ventanas; la precisión en los otros 13 idiomas, incluido el español, no se ha vuelto a medir tras la cuantización.
- Riesgo de alucinación en audio no verbal: aunque en la revisión actual no se observaron salidas de texto en 24 clips solo de ruido, la revisión anterior produjo una, por lo que conviene aplicar VAD y filtros de confianza en producción.
- En el binding de Python, leer `stream.result.tokens` puede lanzar `UnicodeDecodeError` si un token de reserva contiene solo parte de un carácter UTF-8; debe usarse `stream.result.text` o envolver la lectura en `try`.
- Requiere audio de entrada a 16 kHz mono; no se documenta remuestreo interno.
- Cada fichero `.onnx.data` debe permanecer junto a su `.onnx` correspondiente.
- Licencia Apache 2.0: permite uso comercial con atribución; deben conservarse `LICENSE` y `NOTICE.md`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sakurasui/cohere-transcribe-2.0-nano-sherpa-onnx-int8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo hermano de 2B: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Conversión sherpa-onnx int8 del modelo de 2B: https://huggingface.co/sakurasui/cohere-transcribe-2.0-sherpa-onnx-int8
- sherpa-onnx (repositorio): https://github.com/k2-fsa/sherpa-onnx
- Informe técnico de Cohere Transcribe 2: https://cohere.com/research/papers/cohere-transcribe-2-0-robust-speech-recognition-with-timestamps-2026-12-07
- Cohere Labs: https://cohere.com/research
