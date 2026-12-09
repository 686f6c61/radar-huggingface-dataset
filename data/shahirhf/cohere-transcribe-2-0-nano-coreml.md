# ShahirHF/cohere-transcribe-2.0-nano-coreml

## Resumen

Cohere Transcribe 2.0-Nano Core ML es una conversión optimizada del modelo ASR `CohereLabs/cohere-transcribe-2.0-nano` (455,95 M de parámetros, 14 idiomas, licencia Apache 2.0) realizada por el usuario ShahirHF. El artefacto empaqueta el modelo original en formato Core ML (`.mlpackage`) con pesos paletizados mediante k-means agrupado (INT6 e INT4) y está diseñado para ejecutarse de forma nativa sobre el Apple Neural Engine (ANE) mediante Swift y Core ML con la configuración `MLModel` y `computeUnits` en `.cpuAndNeuralEngine`. Resuelve el problema de desplegar ASR de alta calidad en hardware Apple sin GPU dedicada, con un consumo de memoria muy reducido.

El modelo base es un sistema de reconocimiento automático del habla multilingüe (14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) que cubre el pipeline `automatic-speech-recognition`. La conversión mantiene la fidelidad del modelo original: según la model card, el INT6 alcanza un 6,42 % de WER y un 2,41 % de CER agregados sobre 48 clips multilingües, con 43/48 coincidencias exactas frente a PyTorch FP16 y 18/18 en inglés.

La relevancia actual radica en que permite transcripción en tiempo real (hasta 140x de velocidad en un Apple M1 de 8 GB) con un consumo de memoria plana de unos 67 MiB, lo que habilita ASR local en portátiles y dispositivos Apple sin depender de la nube. Es, por tanto, una pieza útil para quienes necesitan privacidad, baja latencia o funcionamiento offline en el ecosistema Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (modelo base Cohere Transcribe 2.0-Nano); conversión Core ML con paletización k-means agrupada (g=16) |
| Parametros totales | 455,95 M (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 20 s por inferencia (T_MEL=2000, T_ENC=250, MAX_DEC=128); procesamiento secuencial por ventanas |
| Tipos de cuantizacion | INT6 (k-means g=16, recomendado) e INT4 (k-means g=16, alternativo) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `.mlpackage` / `.mlmodelc` compilado (también assets auxiliares en JSON y binarios FP32) |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder-decoder para ASR con 455,95 M de parámetros, entrenado por Cohere Labs para transcripción multilingüe en 14 idiomas. La conversión a Core ML no reentrena el modelo: transforma los pesos originales en artefactos Core ML con paletización k-means agrupada (grupo de 16) a 6 y 4 bits, cuantizando el encoder y el decoder por separado. El paquete INT6 compilado ocupa 321,9 MiB (267,2 MiB encoder + 54,7 MiB decoder) y el INT4, 213,8 MiB (177,4 MiB encoder + 36,4 MiB decoder).

La innovación técnica principal es la ejecución nativa en el Apple Neural Engine: la model card reporta 16/16 intervalos de predicción del encoder y 608/608 del decoder en hardware ANE (0 en GPU) verificados con `xcrun xctrace`, frente a un control positivo en GPU. Se incluyen assets auxiliares: metadatos Swift (`swift_meta.json`) con dimensiones de ventana e IDs de prompt, vocabulario SentencePiece de 16.384 piezas (incluyendo tokens de idioma y fallbacks de bytes UTF-8) y cosenos/senos de RoPE del decoder precalculados en FP32. No se detalla en la información proporcionada el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 14 idiomas: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi y zh.
- Transcripción de audio en ventanas de 20 s con procesamiento secuencial continuo (probado con un flujo real de 1 hora y 329 clips únicos).
- Control de silencio: la model card reporta PASS en un control de 5,0 s de silencio (salida vacía) tanto en INT6 como en INT4.
- Manejo de acentos no nativos: el conjunto de evaluación incluye 10 clips Svarah de inglés con acento indio, con WER del 6,84 % en INT6.
- Soporte de tokens de idioma (`<|lang|>`) para forzar el idioma de salida.
- Fallback de bytes UTF-8 (`<0xXX>`) para caracteres fuera del vocabulario SentencePiece.
- Ejecución nativa en Apple Neural Engine mediante Core ML y Swift (`MLModel`, `.cpuAndNeuralEngine`).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción local en portátiles Apple: con 67 MiB de RSS y 140x de velocidad en tiempo real en un M1 de 8 GB, permite transcribir reuniones o notas de voz directamente en el dispositivo sin enviar audio a la nube, preservando la privacidad.
- Subtitulado y actas de reuniones multilingües: el soporte de 14 idiomas y los tokens de idioma permiten generar actas o subtítulos en entornos corporativos con participantes de distintos países usando un único modelo.
- Procesamiento por lotes de archivos de audio largos: el procesamiento secuencial por ventanas de 20 s (probado con 1 hora de audio en 25,71 s) lo hace adecuado para pipelines de transcripción masiva en macOS.
- Aplicaciones de accesibilidad: dictado por voz y transcripción en vivo integrada en apps Swift mediante Core ML, con latencia por ventana de 36,85 ms en encoder y 103,27 ms en decoder (mediana).
- Análisis de llamadas y atención al cliente: transcripción offline de grabaciones para extracción de métricas y cumplimiento, sin dependencia de servicios externos.
- Investigación en ASR y evaluación de cuantización: los artefactos INT6 e INT4 con paridad medida frente a FP16 permiten estudiar el impacto de la paletización en WER/CER sobre hardware Apple.
- Despliegue en dispositivos con recursos limitados: el paquete INT4 de 213,8 MiB y 66,9 MiB de RSS encaja en equipos Apple con 8 GB de RAM.

## Benchmarks y rendimiento

Resultados reportados en la model card (Apple M1, 8 GB RAM, macOS 27.2.1):

| Metrica | INT6 ANE (321,9 MiB) | INT4 ANE (213,8 MiB) |
|---|---:|---:|
| Tiempo total (3.600 s de audio) | 25,71 s | 24,87 s |
| RTFx agregado | 140,0x | 144,8x |
| Encoder / decoder mediana por ventana de 20 s | 36,85 ms / 103,27 ms (1,81 ms/paso) | 36,74 ms / 96,78 ms (1,71 ms/paso) |
| RSS pico / deriva | 67,0 MiB (plano) | 66,9 MiB (plano) |
| WER / CER global (n=48) | 6,42 % / 2,41 % | 6,67 % / 2,59 % |
| Coincidencias exactas vs. FP16 | 43/48 (44/48 normalizado) | 28/48 (37/48 normalizado) |
| Inglés (Svarah + FLEURS) | 18/18 exactas | 13/18 exactas |

Comparativa de paridad multilingüe (extracto):

| Grupo | n | FP16 W/C | INT6 W/C | INT6 = FP16 | INT4 W/C | INT4 = FP16 |
|---|---:|---:|---:|---:|---:|---:|
| Global | 48 | 6,04 % / 2,32 % | 6,42 % / 2,41 % | 43/48 | 6,67 % / 2,59 % | 28/48 |
| Svarah EN (10 L1) | 10 | 6,84 % / 3,51 % | 6,84 % / 3,51 % | 10/10 | 7,69 % / 3,66 % | 8/10 |
| FLEURS EN | 8 | 5,52 % / 2,53 % | 5,52 % / 2,53 % | 8/8 | 4,97 % / 2,53 % | 5/8 |
| No inglés (13 idiomas) | 30 | 6,04 % / 2,02 % | 6,64 % / 2,15 % | 25/30 | 7,04 % / 2,39 % | 15/30 |

Aceleración frente a otras unidades del M1: INT4 ANE es 4,54x más rápido que GPU M1 (6,1x menos RAM) y 2,95x más rápido que CPU M1 (17,9x menos RAM); INT6 ANE es 3,09x más rápido y usa 27,2x menos RAM que INT6 GPU (109,7 MiB frente a 2.989,5 MiB).

## Requisitos de hardware

- VRAM/RAM: no aplica VRAM dedicada; se ejecuta en el Apple Neural Engine. RSS pico medido de 67,0 MiB (INT6) y 66,9 MiB (INT4) en un M1 de 8 GB.
- GPU recomendadas: no requiere GPU; el diseño apunta al ANE. Como referencia, la model card compara con ejecución en GPU M1 (más lenta y con mucho más consumo de RAM).
- Cabe en hardware consumer: sí, verificado en Apple M1 con 8 GB de RAM. No hay datos publicados para otros chips Apple en la información disponible.
- Opciones de despliegue: Core ML con Swift (`MLModel`, `computeUnits = .cpuAndNeuralEngine`); el repositorio incluye un runner Swift y scripts de exportación. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 140,0x RTFx (INT6) y 144,8x RTFx (INT4) sobre 1 hora de audio; mediana por ventana de 20 s de 36,85 ms (encoder) y 103,27 ms (decoder) en INT6.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0-Nano Core ML (este) | 455,95 M | 20 s por ventana | 14 | Apache 2.0 | Core ML (INT6/INT4) |
| CohereLabs/cohere-transcribe-2.0-nano (base) | 455,95 M | 20 s por ventana | 14 | Apache 2.0 | PyTorch (FP32/FP16) |
| Whisper (variantes de tamano similar) | no disponible en la informacion | no disponible | no disponible | MIT (habitual) | PyTorch, GGUF, Core ML |
| Otros modelos ASR comparables | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar de forma directa con el modelo base en precisión (FP32/FP16 frente a INT6/INT4) y con la ejecución en GPU/CPU del M1 en velocidad y RAM. No se aportan datos de benchmarks de terceros para una comparativa cuantitativa con Whisper u otros ASR.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser un ASR multilingüe, es esperable un rendimiento desigual entre idiomas (por ejemplo, WER del 8,33 % en alemán frente al 3,03 % en árabe en la muestra evaluada).
- Riesgo de alucinación: no se reportan tasas de alucinación; el control de silencio de 5,0 s pasa, pero no se garantiza un comportamiento libre de inserciones en audio ruidoso o con música.
- Limitación de contexto: la inferencia procesa ventanas de 20 s; audios más largos requieren segmentación secuencial y pueden acumular errores en las fronteras de ventana.
- La evaluación multilingüe se basa en muestras pequeñas (n=48 en total, con 2-3 clips por idioma no inglés), por lo que las cifras de WER/CER por idioma tienen alta incertidumbre.
- La paletización INT4 reduce la paridad frente a FP16 (28/48 exactas frente a 43/48 en INT6); para producción se recomienda INT6 salvo que el espacio sea crítico.
- Requiere hardware Apple con Neural Engine y macOS reciente (probado en macOS 27.2.1); no es portable a otras plataformas sin reconversión.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de `LICENSE` y `NOTICE` del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversión de un tercero, no oficial de Cohere Labs, por lo que conviene validar los checksums SHA-256 incluidos antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShahirHF/cohere-transcribe-2.0-nano-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio con código, runner Swift y scripts de exportación: https://github.com/shershah1024/cohere-transcribe-2.0-nano-coreml
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- No se han encontrado en la información disponible otros enlaces a papers, blogs o demos.
