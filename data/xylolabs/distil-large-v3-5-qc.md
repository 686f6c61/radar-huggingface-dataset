# Xylolabs/distil-large-v3.5-QC

## Resumen

`Xylolabs/distil-large-v3.5-QC` es una versión cuantizada para NPU Qualcomm Hexagon del modelo de reconocimiento automático del habla `distil-whisper/distil-large-v3.5`. Lo publica Xylolabs como proyecto comunitario independiente, sin afiliación con Qualcomm, y distribuye los binarios de contexto QNN (QNN context binaries) necesarios para ejecutar la inferencia sobre el acelerador Hexagon mediante `onnxruntime-qnn`.

El modelo base es un Whisper destilado con 32 capas en el encoder y 2 capas en el decoder, y esta variante aplica cuantización W8A16 tanto al encoder como al decoder. El repositorio ocupa 1,3 GB e incluye un script de ejecución (`run_whisper_qc.py`) para transcribir audio en inglés sobre hardware con Hexagon HTP.

Su relevancia radica en que permite desplegar un modelo de transcripción de tamaño "large" en plataformas embebidas con NPU Qualcomm (por ejemplo, QCS6490 DragonWing), donde ejecutar el modelo en FP16 no sería viable por memoria y consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper destilado (encoder de 32 capas + decoder de 2 capas), exportado a ONNX y compilado a binarios QNN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (log-mel), según los benchmarks publicados |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) en encoder y decoder |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN para Hexagon NPU, consumidos vía `onnxruntime-qnn`; el repo también contiene el script de inferencia |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Distil-Whisper `distil-large-v3.5`, una destilación de Whisper large-v3.5 con un encoder de 32 capas y un decoder reducido a 2 capas. El modelo original está entrenado para transcripción de voz en inglés; esta variante no reentrena el modelo, sino que cuantiza y compila los grafos ONNX a binarios QNN específicos para el Hexagon NPU de Qualcomm.

La cuantización aplicada es W8A16 (pesos de 8 bits, activaciones de 16 bits) en ambas partes del modelo. El paquete se ejecuta con `onnxruntime-qnn` y requiere el runtime QNN de Qualcomm; el repositorio incluye el script `run_whisper_qc.py` que orquesta la carga del audio, el cálculo de características log-mel y la decodificación.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés sobre ventanas de audio de 30 s.
- Transcripción de audio con decoder autorregresivo (`AR=1` en los benchmarks publicados).
- Ejecución acelerada en NPU Qualcomm Hexagon (HTP v68 en el hardware de referencia).
- Integración con el ecosistema ONNX Runtime mediante el proveedor de ejecución QNN.
- No se documentan capacidades de traducción, identificación de idioma, visión, tool calling ni agentes en la información disponible.

## Casos de uso

- Transcripción en dispositivos embebidos con NPU Qualcomm: el modelo está compilado para Hexagon HTP y permite ASR en plataformas como QCS6490 DragonWing con un consumo de memoria de 171 MB RSS y 48,5 °C de temperatura en la medición publicada.
- Notas de voz y dictado en inglés en dispositivos de borde: la ventana de 30 s y el RTF de 0,211 permiten transcribir clips cortos en tiempo real en hardware de bajo consumo.
- Subtitulado y transcripción de reuniones en inglés en equipos con acelerador Qualcomm: el modelo procesa audio por ventanas de 30 s, adecuado para pipelines por lotes.
- Preprocesado de audio para asistentes locales: la salida de texto puede alimentar un LLM o un sistema de búsqueda sin salir del dispositivo.
- Análisis de llamadas y atención al cliente en inglés en infraestructura de borde: el bajo consumo de memoria (171 MB RSS) facilita el despliegue en gateways o equipos compactos.
- Prototipado e investigación en ASR sobre NPU: el repositorio incluye script de ejecución y benchmarks reproducibles para evaluar el rendimiento en Hexagon.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ventana log-mel de 30 s):

| Hardware | Precision | Binary | Encoder (30 s) | Decoder (AR=1, tokens/s) | RTF 30 s | RSS / Temp |
|---|---|---:|---:|---:|---:|---|
| QCS6490 DragonWing | W8A16 | 1.134,9 MB | 5.275 ms | 31,62 | 0,211 | 171 MB / 48,5 °C |

No se han publicado resultados de benchmarks estándar (WER en LibriSpeech, Common Voice, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68 en el equipo de referencia, QCS6490 DragonWing).
- Memoria: 171 MB RSS medidos en inferencia con W8A16; el binario QNN ocupa 1.134,9 MB en disco.
- No está pensado para GPU de consumo (RTX 4090, etc.) ni para CPU genérica: los binarios QNN son específicos del Hexagon NPU.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, `numpy`, `tokenizers` y `huggingface-hub`; el repo incluye `run_whisper_qc.py` para ejecutar la inferencia.
- Latencia y throughput medidos: encoder 5.275 ms para 30 s de audio; decoder 31,62 tokens/s con `AR=1`; RTF de 0,211.
- No se documentan opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI) para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/distil-large-v3.5-QC | no disponible | Ventana de audio de 30 s | MIT | ONNX Runtime + QNN (Hexagon NPU) |
| distil-whisper/distil-large-v3.5 | no disponible | Ventana de audio de 30 s | MIT | Transformers / PyTorch |
| Whisper large-v3.5 | no disponible | Ventana de audio de 30 s | MIT | Transformers / PyTorch |

La comparativa se limita a la información disponible; no se han publicado datos de rendimiento comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no se documenta multilingüismo.
- La ventana de audio es de 30 s, por lo que audios más largos requieren segmentación externa.
- Los binarios QNN son específicos del Hexagon NPU; no son portables a GPU o CPU sin recompilación.
- No se han publicado métricas de calidad de transcripción (WER) en la información disponible, por lo que el impacto de la cuantización W8A16 en precisión no está cuantificado.
- El proyecto es comunitario e independiente; no está afiliado ni respaldado por Qualcomm.
- Riesgo de alucinación típico de modelos Whisper en audio con ruido o silencios largos; no se documentan mecanismos de mitigación específicos.
- La licencia MIT proviene del modelo base; revisar el archivo NOTICE del repositorio para condiciones adicionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/distil-large-v3.5-QC
- Modelo base: https://huggingface.co/distil-whisper/distil-large-v3.5/tree/728a7691f3ff1d3d971528d3203a6e9559165d41
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/distil-large-v3.5-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de referencia de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
