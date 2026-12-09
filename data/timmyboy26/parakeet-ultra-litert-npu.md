# timmyboy26/parakeet-ultra-LiteRT-NPU

## Resumen

Parakeet Ultra LiteRT NPU es una compilación anticipada (ahead-of-time, AOT) del encoder de Parakeet Ultra 0.6B, un modelo de reconocimiento automático del habla (ASR) basado en arquitectura TDT (Token-and-Duration Transducer). El autor, timmyboy26, parte del modelo `litert-community/parakeet-ultra`, que a su vez deriva del NVIDIA Parakeet TDT 0.6B v3 post-entrenado por moondream y con soporte para 25 idiomas europeos. El objetivo es claro: permitir que un teléfono móvil cargue el encoder sin necesidad de compilarlo en el dispositivo, ejecutándolo directamente sobre la NPU del SoC.

El repositorio contiene únicamente los encoders en float16 compilados con LiteRT para diez aceleradores neuronales de telefonía (Qualcomm Snapdragon, MediaTek Dimensity y Google Tensor), en ventanas de 10 y 30 segundos. El resto del pipeline (gráficas log-mel, decodificador TDT en int8 y tokenizador) se ejecuta en CPU y se toma sin cambios del modelo base. Está pensado para la app LLM Hub, que integra reconocimiento de voz on-device.

La relevancia actual reside en la combinación de un modelo ASR de 0.6B parámetros con despliegue en NPU de móvil: transcripciones de audio de 13 segundos en 0.24-0.72 segundos según el chip, con precisión de palabras del 99-100% en las pruebas publicadas. Es un caso práctico de inferencia local de bajo consumo sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), encoder transformer + decodificador TDT |
| Parametros totales | 0.6B (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de audio de 10 s y 30 s (dos variantes de encoder) |
| Tipos de cuantizacion | encoder float16; decodificador TDT int8 |
| Idiomas soportados | 25 idiomas europeos (según modelo base) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | TFLite (LiteRT), un fichero por SoC y ventana |

## Arquitectura y entrenamiento

El modelo subyacente es un transducer TDT, una variante de RNN-Transducer en la que el predictor emite simultáneamente tokens y duraciones, lo que reduce el número de pasos de decodificación frente a un CTC o un transducer clásico. El encoder procesa representaciones log-mel del audio y el decodificador TDT genera la secuencia de texto. El modelo original es NVIDIA Parakeet TDT 0.6B v3, post-entrenado por moondream para cubrir 25 idiomas europeos.

Este repositorio no entrena nada: compila el encoder float16 del modelo base con `ai_edge_litert.aot.aot_compile` (ai-edge-litert 2.3.0) sobre Linux x86_64, un encoder y un chip por proceso. Para Qualcomm se usa QAIRT 2.50.0.260828; para MediaTek, `ai-edge-litert-sdk-mediatek` 2.3.0; para Google Tensor, `ai-edge-litert-sdk-google-tensor` 2.3.0 con el SDK beta de Tensor ML. La innovación técnica destacable es la corrección del encoder GPU (`parakeet_ultra_encoder_30s_f16_lnfix.tflite`): en la primera LayerNorm del bloque 0, la varianza de las filas de padding caía por debajo del menor float16 normal tras el reescalado, el GPU la aplanaba a cero y la raíz cuadrada recíproca se volvía infinita, produciendo transcripciones basura ("tamb tamb tamb"). La corrección eleva el epsilon de esa LayerNorm a 2^-14; la salida difiere del modelo sin corrección en 1.2e-5 a 3.3e-5 y 77 de 83 ventanas de prueba dan exactamente los tokens de referencia.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio en 25 idiomas europeos.
- Transcripción de ventanas de audio de hasta 10 o 30 segundos según la variante del encoder.
- Decodificación TDT con emisión conjunta de tokens y duraciones, lo que acelera la inferencia.
- Ejecución del encoder en NPU del móvil y del resto del pipeline (log-mel, decodificador, tokenizador) en CPU.
- Carga sin compilación en el dispositivo gracias a la compilación AOT por SoC.
- Integración con la app LLM Hub para dictado y transcripción on-device.
- No soporta tool calling, agentes, visión ni audio más allá del ASR; es un modelo especializado exclusivamente en voz a texto.

## Casos de uso

- Dictado en aplicaciones móviles: el encoder compilado para la NPU permite transcribir frases de hasta 30 segundos en menos de un segundo en chips de gama alta (0.24-0.72 s en las pruebas), sin enviar audio a servidores.
- Subtitulado local de notas de voz: la app puede transcribir clips de 13-35 segundos con precisión de palabras del 99-100%, adecuado para mensajería y notas rápidas.
- Asistentes de voz offline: al ejecutarse íntegramente en el dispositivo, el reconocimiento funciona sin conectividad, útil en entornos con red limitada o por privacidad.
- Transcripción multilingüe en Europa: los 25 idiomas europeos del modelo base permiten una misma app para usuarios de distintos países sin cambiar de modelo.
- Accesibilidad: conversión de voz a texto para personas con dificultades auditivas o motoras, con latencia baja y sin coste de API.
- Procesamiento por lotes en el propio teléfono: la variante de 30 segundos permite transcribir fragmentos más largos concatenando ventanas, útil para reuniones cortas grabadas en el móvil.
- Evaluación de hardware NPU: el repositorio sirve como referencia para medir el rendimiento de ASR en Snapdragon, Dimensity y Tensor, con tiempos de carga y transcripción documentados por dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, WER sobre LibriSpeech, etc.) en la información disponible. La model card sí incluye mediciones de latencia y precisión de palabras en dispositivos reales con dos clips en inglés (13 s y 35 s):

| Dispositivo | SoC | Carga | Clip 13 s | Clip 35 s | Palabras correctas (13 s / 35 s) |
|---|---|---|---|---|---|
| Galaxy Tab S9+ | Snapdragon 8 Gen 2 | 1.5-4.2 s | 0.52 s | 0.69 s | 100% / 99% |
| Galaxy S24 Ultra | Snapdragon 8 Gen 3 | 2.1-3.1 s | 0.46 s | 0.63 s | 100% / 99% |
| Galaxy S25 | Snapdragon 8 Elite | 1.9 s | 0.32 s | 0.46 s | 100% / 99% |
| Galaxy S26 Ultra | Snapdragon 8 Elite Gen 5 | 1.2-3.0 s | 0.29 s | 0.38 s | 100% / 99% |
| Galaxy Tab S11 | Dimensity 9400 | 3.4-8.1 s | 0.60 s | 0.95 s | 100% / 99% |
| Galaxy Tab S12 Plus | Dimensity 9500 | 3.2-4.4 s | 0.42 s | 0.56 s | 100% / 99% |
| Pixel 11 | Google Tensor G6 | 1.9-2.3 s | 0.72 s | 0.97 s | 100% / 99% |
| QDC board | Snapdragon 8 Elite Extreme Gen 6 | 0.9-1.1 s | 0.24 s | 0.40 s | 100% / 99% |

Además, el encoder GPU corregido (`lnfix`) logra en Galaxy Tab S9+ 13 s en 0.50 s con todas las palabras correctas y 35 s en 1.00 s con 99%, frente al 85% del fichero original en el mismo tablet. En Galaxy S24 Ultra: 0.45 s y 1.51 s respectivamente.

## Requisitos de hardware

- El modelo está diseñado exclusivamente para NPU de móvil; no hay variante para GPU de escritorio ni CPU genérica en este repositorio.
- SoCs soportados: Snapdragon 8 Gen 2 (SM8550), 8 Gen 3 (SM8650), 8 Elite (SM8750), 8 Elite Gen 5 (SM8850), 8 Elite Gen 6 (SM8950), 8 Elite Extreme Gen 6 (SM8975), Dimensity 9400 (MT6991), Dimensity 9500 (MT6993), Google Tensor G5 y Tensor G6.
- No cabe ni está pensado para GPU consumer (RTX 4090, A100, H100); el despliegue es en dispositivo Android mediante LiteRT y la app LLM Hub.
- Tamaño del repositorio: 25.6 GB, repartido entre los encoders de 10 s y 30 s para cada SoC.
- Opciones de despliegue: app LLM Hub (Accelerator.NPU), LiteRT runtime (QAIRT para Qualcomm, SDK MediaTek, SDK Google Tensor). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: transcripción completa de 13 s en 0.24-0.72 s y de 35 s en 0.38-0.97 s según el chip; carga en frío de 0.9-8.1 s.
- El build SM8950 (8 Elite Gen 6) no se ha probado en dispositivo físico; el SM8975 sí pasó en una placa de Qualcomm Device Cloud.
- El build de Tensor G5 falla al cargar en Pixel 10 con Android 16 ("Failed to compile model") pero funciona en Android 17.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| parakeet-ultra-LiteRT-NPU (este) | 0.6B | 10 s / 30 s | 25 europeos | CC-BY-4.0 | NPU móvil (LiteRT) |
| litert-community/parakeet-ultra | 0.6B | 10 s / 30 s | 25 europeos | CC-BY-4.0 | LiteRT (compilación en dispositivo o GPU) |
| moondream/parakeet-ultra | 0.6B | no disponible | 25 europeos | no disponible | PyTorch / formato original |
| NVIDIA parakeet-tdt-0.6b-v3 | 0.6B | no disponible | inglés (v3 base) | no disponible | NeMo / PyTorch |

La diferencia principal frente a los tres es el despliegue: este repositorio es el único que ofrece encoders precompilados por SoC para NPU de móvil, eliminando la compilación en el dispositivo. Frente al modelo de litert-community, añade la corrección de LayerNorm para GPU y builds para chips más recientes (8 Elite Gen 5/6, Dimensity 9500, Tensor G5/G6). No hay datos de benchmarks comparativos de precisión entre estas variantes en la información disponible.

## Limitaciones y advertencias

- Solo contiene los encoders: sin las gráficas log-mel, el decodificador TDT int8 y el tokenizador del modelo base, el repositorio no es funcional por sí solo.
- Dependencia estricta del SoC: cada fichero está compilado para un chip concreto; cargarlo en otro SoC no funcionará.
- El build SM8950 no se ha ejecutado en un dispositivo real, solo compilado.
- El build de Tensor G5 falla en Android 16 y solo funciona en Android 17.
- El encoder GPU original presentaba un fallo grave con audio con padding (transcripciones basura); hay que usar la variante `lnfix` en GPU.
- Riesgo de alucinación en ASR: aunque la precisión de palabras es del 99-100% en los clips de prueba, no se documentan tasas de error en condiciones de ruido, acentos o audio fuera de dominio.
- Sesgos: no se documentan sesgos por idioma, género o acento; los 25 idiomas europeos pueden tener coberturas desiguales.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene verificar la licencia del modelo base y de NVIDIA Parakeet, que puede imponer condiciones adicionales.
- Los tiempos y precisiones publicados corresponden a dos clips en inglés; no hay validación multilingüe en dispositivo.
- El repositorio ocupa 25.6 GB por incluir builds para diez SoC y dos ventanas; en producción conviene descargar solo el fichero del chip objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/timmyboy26/parakeet-ultra-LiteRT-NPU
- Modelo base LiteRT: https://huggingface.co/litert-community/parakeet-ultra
- Modelo moondream: https://huggingface.co/moondream/parakeet-ultra
- NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio LLM Hub: https://github.com/timmyy123/LLM-Hub
- Script de compilación: `android/tools/parakeet_npu/compile_npu.py` en el repositorio LLM Hub
