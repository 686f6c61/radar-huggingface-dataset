# Xylolabs/whisper-large-v3-QC

## Resumen

whisper-large-v3-QC es una redistribución cuantizada de openai/whisper-large-v3 en forma de context binaries de QNN (Qualcomm Neural Network) para ejecutar el modelo de reconocimiento automático de voz sobre la NPU Hexagon de Qualcomm. El proyecto lo mantiene Xylolabs como iniciativa comunitaria independiente, sin afiliación con Qualcomm, y se publica bajo licencia Apache-2.0 heredada del modelo original.

El paquete contiene un encoder de 32 capas dividido en 2 shards (W8A16) y un decoder autorregresivo de 32 capas (W8A16), con ventana de audio de 30 segundos y 128 canales mel, y se distribuye a través de la librería onnxruntime junto con el runtime onnxruntime-qnn. El repositorio ocupa 2,1 GB y las etiquetas de idioma cubren inglés, coreano, chino, japonés y multilingüe.

Su relevancia radica en que permite desplegar un modelo Whisper large-v3 en hardware Qualcomm Dragonwing/Hexagon sin GPU dedicada, con cifras medidas de paridad frente a FP32 y sin apenas pérdida de calidad (0,00 % de diferencia en WER en el decoder). Es un ejemplo de cuantización específica para aceleradores de bajo consumo orientada a transcripción en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3): encoder de 32 capas y decoder autorregresivo de 32 capas |
| Parametros totales | no disponible (modelo base whisper-large-v3; el repo pesa 2,1 GB en binarios QNN) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por segmento (128 canales mel); longitud de contexto textual no disponible |
| Tipos de cuantizacion | W8A16 (pesos en 8 bits, activaciones en 16 bits) |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | Context binaries de QNN para Hexagon (ONNX Runtime QNN); encoder en 2 shards y decoder en un binario |

## Arquitectura y entrenamiento

Se trata de una versión cuantizada de openai/whisper-large-v3 (commit `06f233fe06e7`). La arquitectura es la de Whisper: un encoder de 32 capas que procesa espectrogramas mel de 128 canales sobre ventanas de 30 segundos y un decoder autorregresivo de 32 capas. En este repositorio ambos componentes se han convertido a binarios QNN específicos para la NPU Hexagon (HTP v68) y se ejecutan con onnxruntime-qnn.

La cuantización es W8A16 en ambos bloques, con el encoder particionado en dos shards y una ejecución "phased" del decoder en modo autorregresivo con AR=1. El autor no documenta en la información disponible detalles de reentrenamiento, dataset adicional, RLHF/DPO ni innovaciones de decodificación más allá de la propia cuantización para NPU. Según la model card, el encoder mantiene paridad carácter a carácter frente a FP32 y el decoder presenta un 0,00 % de diferencia de WER frente a FP32.

## Capacidades

- Reconocimiento automático de voz (transcripción) con pipeline automatic-speech-recognition.
- Transcripción multilingüe con soporte declarado para inglés, coreano, chino, japonés y multilingüe.
- Procesamiento de segmentos de audio de hasta 30 segundos por ventana con 128 canales mel.
- Ejecución en decodificación autorregresiva del decoder sobre NPU Hexagon.
- No se documentan capacidades de tool calling, agentes, visión, audio adicional o razonamiento multi-paso en la información disponible.
- No se documenta modo "thinking" ni etiquetas think en la model card.

## Casos de uso

- Transcripción en dispositivos de borde con NPU Qualcomm: ejecutar Whisper large-v3 en hardware Dragonwing/Hexagon permite transcribir audio localmente sin GPU ni conexión a la nube, útil en dispositivos con restricciones de consumo energético.
- Subtitulado local de grabaciones: el modelo procesa ventanas de 30 s con 128 canales mel, lo que permite generar transcripciones y subtítulos en inglés, coreano, chino y japonés sobre el propio dispositivo.
- Procesamiento de audio en tiempo casi real en portátiles o sistemas embebidos: con un encoder que tarda ~5,7 s por segmento de 30 s y un decoder de ~3,8 tokens/s en QCS6490, encaja en aplicaciones de transcripción diferida o por lotes en local.
- Integración en pipelines de ONNX Runtime: al distribuirse como binarios QNN y script de ejecución (`run_whisper_qc.py`), se puede incorporar en aplicaciones Python que ya usan onnxruntime-qnn.
- Prototipado de aplicaciones de voz sin infraestructura GPU: el paquete se instala con `pip install onnxruntime onnxruntime-qnn` y se ejecuta sobre NPU, reduciendo la dependencia de servidores con GPU.
- Evaluación de cuantización para desarrolladores de modelos: sirve como referencia práctica de cómo cuantizar Whisper large-v3 a W8A16 para NPU manteniendo paridad con FP32, útil para equipos que quieran replicar el proceso con otros modelos.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---:|---|---:|
| Encoder (30 s, 2 shards) | QCS6490 DragonWing | W8A16 | 1,15 GB | 5695,1 ms | Paridad caracterexacta frente a FP32 |
| Decoder (32L, AR=1) | QCS6490 DragonWing | W8A16 | 814,9 MB | 3,79 tokens/s (EN) / 3,78 (KO) | 0,00 % de diferencia de WER frente a FP32 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, WER absoluto sobre datasets públicos) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68), probado en QCS6490 DragonWing; no se documenta ejecución en GPU o CPU.
- Memoria del modelo: binarios de 1,15 GB (encoder) y 814,9 MB (decoder); el repo ocupa 2,1 GB.
- VRAM estimada para inferencia en GPU: no disponible (el paquete es de QNN/NPU).
- GPU recomendadas: no aplica; no hay datos para A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no soportada por los binarios distribuidos; se requiere plataforma con NPU Hexagon.
- Despliegue: ONNX Runtime QNN (`onnxruntime` + `onnxruntime-qnn`), con script `run_whisper_qc.py` incluido en el repo.
- Latencia y throughput estimados: encoder ~5,7 s por segmento de 30 s y decoder ~3,8 tokens/s en QCS6490 DragonWing; no hay datos para otros dispositivos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/whisper-large-v3-QC | Whisper large-v3 cuantizado W8A16 en QNN | Repo 2,1 GB | Ventana 30 s (128 mel) | 5695,1 ms encoder y 3,79 tok/s decoder en QCS6490, 0,00 % WER diff vs FP32 | Apache-2.0 | Hugging Face (56 descargas) |
| openai/whisper-large-v3 | Whisper large-v3 en FP32 | ~1,55 B parametros (dato no incluido en la informacion proporcionada; conviene verificar) | Ventana 30 s (128 mel) | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face (modelo base) |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia de hardware: los binarios QNN solo funcionan en NPU Qualcomm Hexagon; no son portables a GPU, CPU o otros aceleradores.
- Cobertura de idiomas declarada limitada a en, ko, zh, ja y multilingüe; no se detallan el resto de idiomas de whisper-large-v3.
- Riesgo de alucinación propio de los modelos Whisper en audio con ruido, silencios o habla muy tenue; no hay datos específicos del efecto de la cuantización sobre esas condiciones.
- La cuantización W8A16 puede introducir degradación en casos límite; el autor reporta 0,00 % de diferencia de WER en su entorno, pero no hay evaluación independiente.
- Sin soporte documentado de tool calling, agentes ni otras capacidades más allá de transcripción.
- Licencia Apache-2.0 heredada del modelo base; revisar NOTICE para más detalles de atribución.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Repositorio con bajo número de descargas (56) y 0 likes; sin evidencia de uso amplio en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-QC
- Modelo base: https://huggingface.co/openai/whisper-large-v3 (commit `06f233fe06e710322aca913c1bc4249a0d71fce1`)
- Guía de ejecución: https://modelzoo.xylolabs.com/m/whisper-large-v3-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Otros enlaces encontrados en la model card: `BENCHMARKS.md` y `NOTICE` dentro del repositorio del modelo; recursos de marca en https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/
