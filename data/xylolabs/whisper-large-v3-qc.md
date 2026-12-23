# Xylolabs/whisper-large-v3-QC

## Resumen

whisper-large-v3-QC es una versión cuantizada y compilada para el acelerador NPU Hexagon de Qualcomm del modelo de reconocimiento automático de voz openai/whisper-large-v3. Lo desarrolla Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y se distribuye como binarios de contexto QNN empaquetados en un repositorio de 2,1 GB con la librería onnxruntime.

El modelo resuelve la inferencia de ASR (transcripción de audio a texto) en hardware de borde con NPU Qualcomm, en lugar de requerir GPU o CPU de escritorio. Está pensado para ejecutarse mediante el backend onnxruntime-qnn en plataformas como QCS6490 DragonWing (Hexagon HTP v68), con un encoder de 32 capas en dos shards y un decoder autorregresivo de 32 capas, ambos en precisión W8A16 y ventana de 30 segundos con 128 bandas mel.

Su relevancia radica en que permite desplegar Whisper large-v3 (un modelo de reconocimiento multilingüe de referencia) en dispositivos embebidos con aceleración NPU, manteniendo una paridad declarada frente a FP32 en precisión (encoder char-exact, decoder 0,00 % de diferencia de WER) a costa de una velocidad de decodificación limitada (en torno a 3,8 tokens por segundo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3), compilado a binarios QNN para Hexagon NPU |
| Parametros totales | no disponible (el modelo base Whisper large-v3 tiene ~1.550 M; no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s con 128 bandas mel; longitud de contexto textual no disponible |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | en, ko, zh, ja y multilingüe (etiqueta multilingual) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (repositorio onnxruntime; 2,1 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openai/whisper-large-v3: un encoder y un decoder transformer de 32 capas cada uno, con entrada de espectrograma mel de 128 bandas sobre ventanas de 30 segundos. La adaptación de Xylolabs no reentrena el modelo, sino que cuantiza y compila los pesos a binarios de contexto QNN para ejecutarse en la NPU Hexagon de Qualcomm mediante onnxruntime-qnn.

El encoder se distribuye en dos shards (1,15 GB en total) y el decoder se ejecuta de forma autorregresiva con AR=1 y ejecución por fases, con un tamaño de 814,9 MB. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO adicionales; el entrenamiento corresponde íntegramente al modelo base de OpenAI.

## Capacidades

- Reconocimiento automático de voz (ASR) con transcripción de audio a texto.
- Soporte multilingüe, con énfasis declarado en inglés, coreano, chino y japonés, además de la etiqueta multilingüe del modelo base.
- Procesamiento de ventanas de audio de 30 segundos con 128 bandas mel.
- Decodificación autorregresiva por fases sobre NPU Hexagon.
- Ejecución en hardware de borde Qualcomm (QCS6490 DragonWing, HTP v68) mediante onnxruntime-qnn.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción en dispositivos de borde: ejecutar ASR localmente en placas con NPU Qualcomm sin depender de la nube, usando el backend onnxruntime-qnn.
- Subtitulado de audio en tiempo casi real en equipos embebidos: procesar ventanas de 30 s y decodificar con la velocidad medida (~3,8 tokens/s).
- Aplicaciones de accesibilidad en hardware de bajo consumo: dictado y transcripción en dispositivos con NPU Hexagon.
- Procesamiento de audio multilingüe en kioscos o terminales: cubrir inglés, coreano, chino y japonés con un único modelo cuantizado.
- Pipelines de voz en IoT industrial: integrar transcripción local en dispositivos QCS6490 sin GPU dedicada.
- Evaluación y benchmarking de NPU: usar el modelo como referencia de paridad W8A16 frente a FP32 en el repositorio npu-benchmarks de Xylolabs.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (30 s, 2 shards) | QCS6490 DragonWing | W8A16 | 1,15 GB | 5695,1 ms | Char-exact vs FP32 |
| Decoder (32L, AR=1) | QCS6490 DragonWing | W8A16 | 814,9 MB | 3,79 tokens/s (EN) / 3,78 (KO) | 0,00 % diff WER vs FP32 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER absoluto) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing), con backend onnxruntime-qnn.
- Tamaño en disco: repositorio de 2,1 GB; encoder 1,15 GB y decoder 814,9 MB.
- VRAM: no aplica; el modelo está orientado a NPU, no a GPU.
- GPU recomendadas: no disponibles para esta build (los binarios QNN son específicos de Hexagon).
- Cabe en hardware de borde Qualcomm; no está pensado para GPU de consumo.
- Despliegue: onnxruntime con onnxruntime-qnn, numpy, tokenizers<1 y huggingface-hub; script `run_whisper_qc.py`.
- Latencia y throughput: encoder 5695,1 ms por ventana de 30 s; decoder ~3,8 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-QC | no disponible | 30 s audio, 128 mel | W8A16 (QNN) | Apache-2.0 | Hugging Face (onnxruntime) |
| openai/whisper-large-v3 | ~1.550 M (base) | 30 s audio, 128 mel | FP16/FP32 | Apache-2.0 | Hugging Face |
| Otras builds Whisper large-v3 cuantizadas (GGUF/ONNX) | ~1.550 M (base) | 30 s audio | variable (int8/int4) | Apache-2.0 | Hugging Face / llama.cpp |

No se dispone de datos comparativos de rendimiento frente a estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Velocidad de decodificación baja (~3,8 tokens/s), lo que limita el uso en tiempo real estricto.
- Dependencia de hardware Qualcomm Hexagon: los binarios QNN no son portables a GPU o CPU genéricas.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm.
- Paridad declarada frente a FP32, pero no se publican métricas absolutas de WER.
- La cuantización W8A16 puede introducir degradación en dominios de audio no evaluados.
- Licencia Apache-2.0 heredada del modelo base; revisar NOTICE para atribuciones.
- No se documentan sesgos específicos, pero el modelo base Whisper tiene sesgos conocidos en acentos y dominios.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-QC
- Modelo base: https://huggingface.co/openai/whisper-large-v3/tree/06f233fe06e710322aca913c1bc4249a0d71fce1
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/whisper-large-v3-qc/
- NPU benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
