# Xylolabs/distil-large-v3.5-QC

## Resumen

Xylolabs/distil-large-v3.5-QC es una version cuantizada en binarios de contexto QNN de distil-whisper/distil-large-v3.5, orientada a la inferencia de reconocimiento automatico del habla (ASR) sobre la NPU Hexagon de Qualcomm. El modelo original distil-large-v3.5 es un destilado de Whisper large-v3.5 que mantiene las capacidades de transcripcion y traduccion del original pero con una fraccion de los parametros y del coste computacional.

La publicacion resulta relevante para desarrolladores que despliegan ASR en plataformas edge con NPU de Qualcomm, como la QCS6490 DragonWing, donde un modelo de Whisper en tamano completo es inviable. El paquete integra el encoder de 32 capas y el decoder de 2 capas en precision W8A16 y se distribuye con un script de ejecucion especifico para onnxruntime-qnn, lo que simplifica la puesta en marcha frente a la conversion manual de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper, destilado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | ventana de audio de 30 s (log-mel) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | binarios de contexto QNN para Qualcomm Hexagon NPU (ONNX Runtime QNN) |

## Arquitectura y entrenamiento

El modelo base distil-whisper/distil-large-v3.5 es una destilacion de Whisper large-v3.5 con encoder de 32 capas y decoder de 2 capas. El paquete de Xylolabs no reentrena el modelo: convierte ambos componentes a bindings QNN con precision W8A16 para su ejecucion en la NPU Hexagon (segun el autor, la version de referencia es el commit 728a7691f3ff del modelo base). El repositorio ocupa 1,3 GB y el binario medido en la QCS6490 es de 1.134,9 MB.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovacion practica de este repositorio es el empaquetado QNN y el script run_whisper_qc.py, que automatiza la inferencia de ASR sobre el acelerador de Qualcomm.

## Capacidades

- Reconocimiento automatico del habla en ingles sobre ventanas de 30 s.
- Transcripcion de audio con el pipeline automatic-speech-recognition.
- Decodificacion autoregresiva token a token en el decoder (2 capas).
- Ejecucion acelerada sobre NPU Hexagon de Qualcomm via onnxruntime-qnn (HTP v68 en la QCS6490).
- Soporte de modo `burst` en la plataforma DragonWing segun los benchmarks del autor.
- No se documentan capacidades de traduccion multilingue, tool calling, agentes, vision ni audio adicionales.

## Casos de uso

- Transcripcion local en dispositivos edge con NPU Qualcomm: el encoder de 32 capas y el decoder de 2 capas procesan ventanas de 30 s con un RTF de 0,211 en QCS6490, lo que permite transcripcion en tiempo real en hardware de bajo consumo (48,5 °C y 171 MB de RSS).
- Sistemas de notas por voz en terminales industriales: el paquete QNN se integra mediante onnxruntime-qnn sin recompilar el modelo, util en equipos con memoria restringida.
- Subtitulado y transcripcion de reuniones en ingles en dispositivos portatiles: la ventana de 30 s y el throughput de 31,62 tokens/s del decoder permiten transcripciones por bloques con latencia acotada.
- Pipelines de accesibilidad en kioscos o paneles: la licencia MIT y el formato ONNX permiten incrustar el modelo en aplicaciones comerciales sin restricciones de redistribucion.
- Evaluacion de ASR en cajas de desarrollo DragonWing: el repositorio XylolabsInc/npu-benchmarks y el binario de 1.134,9 MB facilitan la comparativa de precision y latencia con otras variantes cuantizadas.
- Prototipado rapido con agentes de codigo: el prompt de inicio rapido permite a un agente de programacion instalar y ejecutar el modelo en minutos via pip y hf download.

## Benchmarks y rendimiento

El autor publica un unico punto de medida sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ventana log-mel de 30 s):

| Hardware | Precision | Binario | Encoder (30 s) | Decoder (AR=1, tokens/s) | RTF 30 s | RSS / Temp |
|---|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W8A16 | 1.134,9 MB | 5.275 ms | 31,62 | 0,211 | 171 MB / 48,5 °C |

No se han publicado en la informacion disponible resultados de benchmarks de calidad (WER, MMLU, etc.) ni comparativas con otras cuantizaciones.

## Requisitos de hardware

- Pensado para NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing); no se documenta ejecucion en GPU generica.
- Memoria residente medida: 171 MB de RSS durante la inferencia en QCS6490.
- Tamano del binario QNN: 1.134,9 MB (W8A16).
- Latencia del encoder para 30 s de audio: 5.275 ms; decoder a 31,62 tokens/s con AR=1.
- No cabe en GPU consumer por el formato: requiere onnxruntime-qnn y NPU Hexagon.
- Opciones de despliegue: onnxruntime + onnxruntime-qnn, numpy, tokenizers<1 y huggingface-hub; script incluido run_whisper_qc.py.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Precision | Plataforma | Licencia |
|---|---|---|---|---|---|
| Xylolabs/distil-large-v3.5-QC | no disponible | 30 s | W8A16 QNN | NPU Hexagon | MIT |
| distil-whisper/distil-large-v3.5 | no disponible | 30 s | fp32/fp16 | GPU/CPU | MIT |
| Whisper large-v3.5 | no disponible | 30 s | fp32/fp16 | GPU/CPU | MIT |

La comparativa queda limitada porque la informacion proporcionada no incluye conteos de parametros ni resultados de WER para ninguno de los modelos. La diferencia principal del paquete QC es el formato QNN especifico para NPU Qualcomm y el script de ejecucion asociado.

## Limitaciones y advertencias

- Solo soporta ingles (etiqueta `en`), por lo que no es adecuado para transcripcion en castellano u otros idiomas.
- La cuantizacion W8A16 puede degradar la calidad de transcripcion frente al modelo base en float; no se han publicado metricas de WER para cuantificar la perdida.
- El modelo esta atado a la NPU Hexagon y a onnxruntime-qnn; no es portable a GPU o CPU sin reconvertir.
- Ventana de audio fija de 30 s: audios mas largos requieren segmentacion y gestion de contexto entre bloques.
- La model card declara que el proyecto es independiente y no esta afiliado ni respaldado por Qualcomm; las marcas Dragonwing y Hexagon pertenecen a Qualcomm.
- Licencia MIT heredada del modelo base con NOTICE adicional; revisar el NOTICE antes de redistribuir.
- Riesgo de alucinacion inherente a los modelos Whisper, especialmente con audio ruidoso o silencios, no evaluado en la informacion disponible.
- El numero de descargas (74) y likes (0) sugiere adopcion temprana; el repositorio se creo el 19 de diciembre de 2026.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/distil-large-v3.5-QC
- Modelo base: https://huggingface.co/distil-whisper/distil-large-v3.5
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/distil-large-v3.5-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
