# Rdz21/muaalem-onnx

## Resumen

Muaalem ONNX es una conversión a formato ONNX del modelo de reconocimiento automático de voz (ASR) `obadx/muaalem-fastconformer-base-v1`, orientado a la evaluación de la recitación del Corán en árabe a nivel de fonemas. Lo publica el usuario Rdz21 como trabajo derivado no oficial del modelo original de obadx, y su propósito principal es permitir la inferencia en dispositivos Apple (iPhone) mediante `onnxruntime`, sustituyendo los ficheros LiteRT/TFLite originales.

El modelo se basa en una arquitectura FastConformer (transformer convolucional con atención) especializada en audio árabe coránico, con un procesador de características asociado y un vocabulario de fonemas. El repositorio ocupa 0,2 GB e incluye una versión cuantizada dinámicamente a int8 de los pesos de las capas `MatMul` y `Gemm`, sin reentrenamiento ni ajuste fino.

Su relevancia radica en que demuestra un flujo de conversión reproducible (tf2onnx + cuantización int8) para llevar modelos ASR especializados a entornos móviles sin conexión, con una licencia restrictiva (Quran Muaalem License 1.0) que impone condiciones estrictas de uso, como mostrar un aviso de IA a los usuarios finales y prohibir la publicidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (transformer convolucional con atención), según el modelo base `obadx/muaalem-fastconformer-base-v1` |
| Parametros totales | no disponible (el fichero `muaalem-int8.onnx` ocupa 155.870.506 bytes; no se indica el número exacto de parámetros) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámica (sobre pesos de `MatMul` y `Gemm`); el procesador de características se mantiene en precisión original |
| Idiomas soportados | árabe (`ar`) |
| Licencia | Quran Muaalem License (QML) 1.0 (`quran-muaalem-license-1.0`) |
| Formato de pesos | ONNX (opset 17); ficheros `muaalem-int8.onnx` y `muaalem-processor.onnx`, más `vocab.json` |

## Arquitectura y entrenamiento

El modelo deriva de `obadx/muaalem-fastconformer-base-v1` (revisión `72a26d0765c70f8359b83972d034fbd11022acc8`), un modelo FastConformer para ASR en árabe con salida a nivel de fonemas. La conversión a ONNX se realizó con `tf2onnx 1.17.0` (opset 17) a partir de los ficheros LiteRT originales `fastconformer_streaming_f32.tflite` y `fastconformer_streaming_processor_f32.tflite`, seguida de una cuantización dinámica int8 de los pesos de `MatMul` y `Gemm` mediante `onnxruntime`.

No hubo reentrenamiento ni ajuste fino en esta conversión. El autor reporta una medición sobre Al-Fatiha recitada por 9 recitadores profesionales: el modelo ONNX int8 produjo 48/63 versículos con fonemas idénticos a la referencia, frente a 41/63 del TFLite int8 original. El propio autor advierte que se trata de una medición pequeña y no de una validación por un maestro cualificado. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni técnicas de alineación o RLHF del modelo base.

## Capacidades

- Reconocimiento automático de voz en árabe, con salida a nivel de fonemas orientada a la recitación coránica.
- Evaluación de la pronunciación (muaalem significa "maestro" en el contexto de la recitación), pensada para asistir en la corrección de la recitación.
- Inferencia en dispositivo (on-device) mediante `onnxruntime`, sin envío de audio a servidores.
- Procesamiento de características de audio incluido como modelo ONNX separado (`muaalem-processor.onnx`).
- Soporte de streaming, según el nombre de los ficheros TFLite de origen (`fastconformer_streaming_*`).
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes.

## Casos de uso

- Aplicaciones móviles de aprendizaje del Corán: el modelo se integra en apps iOS (como Tajweed-AI) para evaluar la recitación del usuario en el dispositivo, comparando fonemas emitidos frente a la referencia sin enviar audio a la nube.
- Corrección de pronunciación en tiempo real: gracias al soporte de streaming del FastConformer, puede procesarse audio por fragmentos y señalar fonemas incorrectos durante la recitación.
- Herramientas de memorización (hifz): la salida a nivel de fonemas permite detectar omisiones o sustituciones en versículos memorizados y generar retroalimentación automática.
- Investigación en ASR árabe especializado: sirve como punto de partida para experimentos de cuantización int8 y despliegue ONNX comparando frente a la versión TFLite.
- Aplicaciones sin conexión en entornos con conectividad limitada: al ejecutarse localmente con `onnxruntime`, funciona sin acceso a red, algo relevante en escuelas y mezquitas.
- Evaluación comparativa de pipelines de conversión: el repositorio documenta hashes SHA-256 y un flujo tf2onnx reproducible, útil como referencia para convertir otros modelos LiteRT a ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER sobre corpus públicos) en la información disponible. La única medición reportada es interna:

| Prueba | Modelo | Resultado |
|---|---|---|
| Al-Fatiha, 9 recitadores profesionales, fonemas idénticos a la referencia | ONNX int8 (`muaalem-int8.onnx`) | 48/63 versículos |
| Al-Fatiha, 9 recitadores profesionales, fonemas idénticos a la referencia | TFLite int8 original | 41/63 versículos |

El autor subraya que esta medición es pequeña y no constituye una validación por un maestro cualificado.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero de pesos int8 ocupa aproximadamente 156 MB, por lo que la huella de memoria es compatible con dispositivos móviles; no se publican cifras exactas de RAM en ejecución.
- GPU recomendadas: no disponible; el caso de uso declarado es ejecución en iPhone con `onnxruntime`, sin requisitos de GPU de escritorio documentados.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del fichero (155,9 MB en int8), aunque no se documentan pruebas en GPU concretas (RTX 4090, etc.).
- Opciones de despliegue: `onnxruntime` (caso de uso principal, en iOS); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR ONNX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A nivel estructural, la referencia directa es el modelo original del que deriva:

| Modelo | Formato | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|
| Rdz21/muaalem-onnx | ONNX (opset 17) | int8 dinámica | QML 1.0 | Hugging Face (0 descargas, 0 likes) |
| obadx/muaalem-fastconformer-base-v1 | LiteRT/TFLite | f32 e int8 | QML 1.0 | Hugging Face (modelo base oficial) |

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede cometer errores y que es solo una ayuda: no sustituye a un maestro cualificado y autorizado, ya que el Corán se transmite oralmente (mushafahah).
- La licencia QML 1.0 impone condiciones estrictas: todo producto debe mostrar el aviso de IA a cada usuario final (§2.1), nunca puede presentarse como sustituto de un maestro autorizado, prohíbe la publicidad (§2.3), exige garantizar una vía de acceso gratuita y obliga a reproducir la licencia completa en toda redistribución.
- Es un trabajo derivado no oficial de los autores originales; no cuenta con su respaldo.
- La evaluación reportada (48/63 versículos en Al-Fatiha con 9 recitadores) es una muestra pequeña y no una validación pedagógica.
- El modelo solo cubre árabe y está especializado en recitación coránica; no está pensado para ASR general ni para otros idiomas.
- No se documentan sesgos, tasas de alucinación ni límites de contexto para este modelo.
- La cuantización int8 puede degradar la precisión fonética frente a la versión en punto flotante; el autor no publica comparación con la versión f32.
- El repositorio no tiene descargas ni likes registrados, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rdz21/muaalem-onnx
- Modelo base: https://huggingface.co/obadx/muaalem-fastconformer-base-v1
- Licencia (QML 1.0): https://huggingface.co/Rdz21/muaalem-onnx/blob/main/LICENSE
- Aviso completo (NOTICE): https://huggingface.co/Rdz21/muaalem-onnx/blob/main/NOTICE
