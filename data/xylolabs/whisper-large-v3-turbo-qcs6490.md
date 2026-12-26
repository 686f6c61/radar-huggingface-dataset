# Xylolabs/whisper-large-v3-turbo-QCS6490

## Resumen

Whisper-large-v3-turbo-QCS6490 es una conversión cuantizada del modelo de reconocimiento automático del habla openai/whisper-large-v3-turbo a binarios de contexto QNN para la NPU Hexagon de Qualcomm, publicada por Xylolabs. El modelo resuelve la transcripción de audio multilingüe (inglés y coreano, además de la cobertura multilingüe heredada) directamente sobre hardware Qualcomm, evitando la ejecución en GPU o CPU. El objetivo es habilitar ASR de alta calidad en dispositivos con NPU Hexagon, como el sistema en chip QCS6490 (HTP v68).

La publicación es relevante ahora porque demuestra una cuantización W8A16 funcional sobre NPU con un coste de precisión mínimo: 2,39 % de WER en inglés frente al 2,28 % del modelo FP32, y 3,12 % de CER en coreano frente al 3,06 %. El repositorio ocupa 2,4 GB e incluye un script de ejecución (`run_whisper_qc.py`) para ONNX Runtime con el proveedor QNN. La arquitectura es la del Whisper largo (encoder de 32 capas y decoder de 4 capas, según la model card), con ventana de log-mel de 30 s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo: encoder de 32 capas, decoder de 4 capas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (log-mel) |
| Tipos de cuantizacion | W8A16 (pesos int8, activaciones fp16) |
| Idiomas soportados | Multilingüe; inglés y coreano evaluados; cobertura multiidioma heredada de Whisper large-v3-turbo |
| Licencia | MIT |
| Formato de pesos | ONNX / binarios de contexto QNN para Hexagon NPU |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base openai/whisper-large-v3-turbo (revisión `41f01f3fe87f`): encoder de 32 capas y decoder de 4 capas, con entrada de características log-mel de 30 segundos. En esta conversión, el encoder y el decoder se compilan a binarios de contexto QNN con cuantización W8A16; la model card indica que el encoder ejecuta LayerNorm y GELU como operaciones nativas de la NPU en lugar de descomponerlas.

No se proporcionan datos sobre el entrenamiento o el ajuste realizado por Xylolabs: la cuantización parte del modelo preentrenado de OpenAI sin información sobre datasets, número de tokens ni técnicas de RLHF/DPO en la información disponible. El único proceso documentado es la conversión a QNN y la medición de precisión frente al FP32 original, con pérdidas de 0,11 puntos porcentuales de WER en inglés y 0,06 puntos de CER en coreano.

## Capacidades

- Reconocimiento automático del habla (ASR) con transcripción de audio de hasta 30 s por ventana.
- Multilingüe, con cobertura heredada de Whisper large-v3-turbo; mediciones publicadas en inglés y coreano.
- Selección de idioma explícita en la ejecución (`--language en` en el script de ejemplo).
- Ejecución acelerada en NPU Qualcomm Hexagon (HTP v68) mediante ONNX Runtime QNN.
- Salida de transcripción en texto; no se documentan capacidades de traducción, diarización, tool calling, agentes, visión ni audio fuera de ASR.
- No se documenta soporte de «thinking mode» ni razonamiento multi-paso.

## Casos de uso

- Transcripción de reuniones en tiempo casi real en dispositivos con NPU Hexagon: con un RTF de 0,105 sobre ventanas de 30 s, el modelo procesa audio más rápido que el tiempo real, adecuado para actas automáticas en portátiles o sistemas embebidos.
- Subtitulado de vídeo o audio grabado en inglés y coreano: el decoder genera 27,24 tokens/s en modo autorregresivo, suficiente para subtitulado por bloques de 30 s.
- Atención al cliente con voz a texto en dispositivos de bajo consumo: 256 MB de RSS medidos lo hacen viable en equipos con memoria limitada junto a la NPU.
- Asistentes de voz embebidos en vehículos o sistemas industriales basados en QCS6490, donde no hay GPU dedicada pero sí NPU Hexagon.
- Transcripción offline de notas de voz en smartphones o equipos portátiles con NPU Qualcomm, sin enviar audio a la nube.
- Generación de datos etiquetados para pipelines de ML: transcribir corpus de audio masivos con precisión próxima al FP32 (WER 2,39 % en inglés) para construir datasets de entrenamiento o evaluación.

## Benchmarks y rendimiento

Mediciones publicadas para QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ventana de log-mel de 30 s):

| Hardware | Precision | Binary | Encoder (30 s) | Decoder (AR=1, tokens/s) | 30 s RTF | RSS / Temp |
|---|---:|---:|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A16 | 1.090,9 MB | 1.480 ms | 27,24 | 0,105 | 256 MB / 56,2 °C |

Precisión:

| Metrica | Estos ficheros | FP32 |
|---|---:|---:|
| WER en inglés, 207 clips de LibriSpeech | 2,39 % | 2,28 % |
| CER en coreano, 100 clips de FLEURS | 3,12 % | 3,06 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que es un modelo de ASR, no de texto generativo general.

## Requisitos de hardware

- NPU Qualcomm Hexagon (HTP v68); las mediciones se realizan en el sistema en chip QCS6490 DragonWing.
- El modelo no está diseñado para ejecutarse en GPU convencional (A100, H100, RTX 4090): los binarios de contexto QNN son específicos de NPU.
- Huella de memoria medida: 256 MB de RSS y 1.090,9 MB de binario en W8A16.
- Consumo térmico medido: 56,2 °C durante la ejecución.
- Despliegue mediante `onnxruntime` y `onnxruntime-qnn`, con dependencias `numpy`, `tokenizers<1` y `huggingface-hub`; el repositorio incluye `run_whisper_qc.py` para la inferencia.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 1.480 ms para el encoder sobre 30 s de audio; throughput del decoder de 27,24 tokens/s; RTF de 0,105 para la ventana completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Precisión referenciada |
|---|---|---|---|---|---|
| Xylolabs/whisper-large-v3-turbo-QCS6490 | no disponible (derivado de large-v3-turbo) | 30 s de audio | NPU Qualcomm Hexagon (HTP v68) | MIT | WER 2,39 % LibriSpeech; CER 3,12 % FLEURS coreano |
| openai/whisper-large-v3-turbo (FP32) | no disponible en esta ficha | 30 s de audio | GPU/CPU | MIT | WER 2,28 % LibriSpeech; CER 3,06 % FLEURS coreano |
| openai/whisper-large-v3 | no disponible en esta ficha | 30 s de audio | GPU/CPU | MIT | no disponible en esta ficha |
| Xylolabs/whisper-large-v3-turbo-QC | no disponible en esta ficha | 30 s de audio | NPU Qualcomm Hexagon | MIT | no disponible en esta ficha |

No hay más alternativas comparadas en la información proporcionada.

## Limitaciones y advertencias

- Solo se han publicado métricas de precisión para inglés y coreano; no hay datos del resto de idiomas heredados de Whisper large-v3-turbo.
- La ventana de audio es de 30 s por bloque, lo que requiere segmentación previa para grabaciones largas.
- Existe una pérdida ligera de precisión frente a FP32: +0,11 pp de WER en inglés y +0,06 pp de CER en coreano.
- Los binarios QNN son específicos del chip objetivo (QCS6490, HTP v68); no se garantiza su ejecución en otras NPU Hexagon sin recompilación.
- La ejecución depende de `onnxruntime-qnn` y de la versión compatible de `tokenizers`; las dependencias no están congeladas.
- Licencia MIT, uso comercial permitido con atribución; el proyecto se declara independiente y no está afiliado ni respaldado por Qualcomm.
- Riesgo de alucinación propio de los modelos Whisper en audio de baja calidad, ruido o silencios largos; no se documenta mitigación adicional en esta ficha.
- No se ha verificado el rendimiento en otras plataformas ni con cuantizaciones distintas a W8A16.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-QCS6490
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo/tree/41f01f3fe87f28c78e2fbf8b568835947dd65ed9
- Guía de ejecución: https://modelzoo.xylolabs.com/m/whisper-large-v3-turbo-qc/
- Benchmarks del proyecto: https://github.com/XylolabsInc/npu-benchmarks
- Organización: https://github.com/XylolabsInc
- Repositorio de referencia de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
