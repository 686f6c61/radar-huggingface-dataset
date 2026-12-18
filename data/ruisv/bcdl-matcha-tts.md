# ruisv/bcdl-matcha-tts

## Resumen

Matcha-TTS zh-en para RDK S100/S100P es un paquete de modelos BPU compilados (`.hbm`) que implementa un sistema de síntesis de voz (text-to-speech) listo para cargar sobre los SoC D-Robotics RDK S100 y S100P. Lo publica el autor `ruisv` dentro de su proyecto BCDL, una biblioteca de inferencia y multimedia en C++17 con bindings de Python para la serie RDK S. El modelo subyacente es Matcha-TTS, un sistema de síntesis acústica basado en flow matching, en su checkpoint zh-en `dengcunqin/matcha_tts_zh_en_20251010` (el mismo que sherpa-onnx empaqueta como `matcha-icefall-zh-en`).

La relevancia de esta ficha está en que elimina toda la cadena de conversión: no requiere exportación a ONNX, ni calibración, ni `hb_compile`. Se distribuyen directamente los artefactos compilados para la BPU (unidad de procesamiento neuronal del SoC), junto con la tabla de embeddings y el front end léxico. El paquete incluye un encoder de texto con predictor de duración (int16, 128 tokens, 10,7 MB) y un decoder U-Net con tres pasos de flow matching compilados (int16, 512 frames, 33,8 MB). El vocoder que convierte el mel en audio es un repositorio separado (`ruisv/bcdl-vocos`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS: encoder de texto con predictor de duración + decoder U-Net con flow matching (3 pasos compilados) + vocoder Vocos externo |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens en el encoder; 512 frames (8,2 s) en el decoder |
| Tipos de cuantizacion | int16 en encoder y decoder (int8 descartado por calidad) |
| Idiomas soportados | zh (chino); el léxico no incluye inglés, por lo que las palabras en latín se descartan |
| Licencia | Apache-2.0 (con caveat sobre datos de entrenamiento no divulgados) |
| Formato de pesos | `.hbm` (BPU compilado), `.npy` (embeddings), `.txt` (tokens y léxico) |

## Arquitectura y entrenamiento

Matcha-TTS es un modelo de síntesis acústica no autorregresivo basado en flow matching, derivado de la familia de modelos de difusión para TTS. El pipeline se divide en tres etapas: un encoder de texto con predictor de duración que produce la alineación temporal, un decoder U-Net que genera el espectrograma mel mediante tres pasos de flow matching compilados en el grafo, y un vocoder (Vocos, en repositorio aparte) que convierte el mel en forma de onda. En esta build, el encoder tiene una longitud fija de 128 tokens y el decoder de 512 frames (8,2 s de audio).

El checkpoint upstream es `dengcunqin/matcha_tts_zh_en_20251010`, un modelo zh-en afinado a partir de un modelo zh-en anterior del mismo autor entrenado con la receta `baker_zh` de icefall. La model card advierte que los datos de entrenamiento no se divulgan y que no se aclara si el corpus Baker (BZNSYP, no comercial) forma parte del dataset. La conversión a BPU incluyó reescritura del GroupNorm y de la máscara de atención del decoder para que el padding a 512 frames reproduzca el resultado sin padding, y la búsqueda de embeddings se hace en CPU porque una entrada float de token-id se cuantizaría como cualquier activación. La receta de conversión (exportación ONNX, calibración, configuración de `hb_compile` y números de aceptación) es pública en `bcdl-model-zoo`.

## Capacidades

- Síntesis de voz (text-to-speech) en chino a partir de texto.
- Normalización de texto en el front end: lectura de dígitos y porcentajes (`90` → 九十, `35%` → 百分之三十五).
- Pipeline completo de tres etapas disponible por separado (`MatchaFrontend`, `MatchaAcoustic`, `VocosVocoder`) además de la API unificada `TextToSpeech`.
- Ejecución íntegra en BPU (encoder, decoder y vocoder), con pre/post-procesado en CPU.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es un modelo exclusivamente de síntesis de voz.
- Capacidad multilingüe limitada al chino; el léxico no tiene entradas en inglés y las palabras en latín se descartan.

## Casos de uso

- Respuestas de robot en tiempo real: el modelo sintetiza frases cortas en 26 ms de media (factor de tiempo real 0,009) con Vocos en BPU, adecuado para sistemas embebidos que necesitan retroalimentación de voz inmediata en el RDK S100/S100P.
- Asistentes de voz embebidos en dispositivos D-Robotics: al no requerir exportación ONNX ni calibración, se integra directamente en el firmware del SoC para anuncios y confirmaciones en chino.
- Señalización y avisos en robótica industrial: frases de estado, alertas y confirmaciones de acción generadas dinámicamente con normalización de números y porcentajes en el front end.
- Interfaces de accesibilidad en chino: lectura en voz alta de texto de pantalla o notificaciones en dispositivos con recursos limitados de cómputo.
- Evaluación de pipelines TTS en BPU: el paquete sirve como referencia reproducible (receta pública en `bcdl-model-zoo`) para medir latencia y calidad en hardware RDK S-series antes de desplegar variantes propias.
- Prototipado de sistemas de diálogo zh: combinado con un reconocedor (el autor valida con FireRedASR2) permite cerrar el bucle voz-texto-voz en el mismo SoC con un error de carácter del 1,73 %.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre un S100P (BPU, `hrt_model_exec perf`, un hilo, 300 frames, mínimo de tres rondas):

| Etapa | Latencia |
|---|---|
| Encoder (BPU) | 1,18 ms |
| Decoder (BPU) | 7,93 ms |
| Frase completa con Vocos en BPU | 26 ms de media (RTF 0,009) |

Round trip a través de un reconocedor (FireRedASR2) sobre 60 frases cortas de respuesta de robot no usadas en calibración:

| Build | Tasa de error de carácter |
|---|---|
| Modelo float en CPU (sherpa-onnx) | 1,61 % |
| Esta build + Vocos, todo en BPU | 1,73 % |

Advertencia de cuantización documentada: un encoder int8 eleva el error round-trip al 2,85 % y un decoder int8 vuelve el habla ininteligible (99,4 %); los predictores automáticos de MOS puntuaron bien ese decoder int8, por lo que el criterio de aceptación es el reconocedor.

## Requisitos de hardware

- Hardware objetivo: SoC D-Robotics RDK S100 y RDK S100P con BPU; no está pensado para GPU convencional.
- Memoria: los artefactos ocupan 10,7 MB (encoder) + 33,8 MB (decoder) + 1,7 MB (embeddings), más el vocoder Vocos de `ruisv/bcdl-vocos`; no se especifica HBM total requerida.
- No cabe ni se distribuye para GPU consumer (RTX 4090, etc.); el formato `.hbm` es específico de la BPU.
- Despliegue: biblioteca BCDL (`conda install -c https://mirrors.ruis.ai/conda -c conda-forge bcdl`), con bindings Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 26 ms por frase de extremo a extremo en S100P con Vocos en BPU (solo tiempo de BPU; el pre/post-procesado en CPU se suma y está detallado en `benchmarks/RESULTS.md` de BCDL).

## Comparativa con modelos similares

| Modelo | Formato / hardware | Contexto / tamaño | Licencia | Notas |
|---|---|---|---|---|
| Matcha-TTS zh-en (esta build) | `.hbm` para BPU RDK S100/S100P | 128 tokens / 512 frames (8,2 s) | Apache-2.0 (datos no divulgados) | 26 ms por frase, CER 1,73 % |
| Matcha-TTS zh-en float (sherpa-onnx) | ONNX en CPU | mismo modelo upstream | Apache-2.0 | CER 1,61 %; referencia de calidad |
| Matcha-TTS original (shivammehta25) | PyTorch | no disponible | MIT (código) | Implementación de referencia, sin compilación BPU |

No se dispone de comparativas con otros modelos TTS compilados para BPU en la información proporcionada.

## Limitaciones y advertencias

- Solo chino en la práctica: el léxico no tiene inglés y las palabras en latín se descartan.
- La cuantización int8 no es viable: el encoder int8 sube el error al 2,85 % y el decoder int8 hace el habla ininteligible (99,4 %).
- Los datos de entrenamiento no se divulgan; no se aclara si el corpus Baker (BZNSYP, no comercial) está incluido, lo que debe revisarse antes de un producto comercial pese a la licencia Apache-2.0 declarada.
- La licencia Apache-2.0 de BCDL (runtime) es independiente de la de estos pesos y artefactos compilados.
- Un export de forma fija estándar no reproduce el modelo: requiere las reescrituras de GroupNorm y máscara de atención documentadas.
- El vocoder no está incluido; hay que obtenerlo de `ruisv/bcdl-vocos`.
- Riesgo de alucinación no aplica como en LLM, pero sí hay riesgo de pronunciación incorrecta en texto fuera de dominio o con caracteres no cubiertos por el léxico.
- Dependencia de hardware específico: los `.hbm` solo cargan en BPU RDK S100/S100P.

## Enlaces

- Hugging Face: https://huggingface.co/ruisv/bcdl-matcha-tts
- Vocoder (repositorio separado): https://huggingface.co/ruisv/bcdl-vocos
- BCDL (librería de inferencia): https://github.com/ruisv/bcdl
- Receta de conversión: https://github.com/ruisv/bcdl-model-zoo
- Resultados de benchmarks: https://github.com/ruisv/bcdl/blob/main/benchmarks/RESULTS.md
- API Python: https://github.com/ruisv/bcdl/blob/main/docs/API.md
- API Python (chino): https://github.com/ruisv/bcdl/blob/main/docs/API.zh.md
- Matcha-TTS upstream: https://github.com/shivammehta25/Matcha-TTS
- Checkpoint zh-en en ModelScope: https://modelscope.cn/models/dengcunqin/matcha_tts_zh_en_20251010
