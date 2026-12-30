# Xylolabs/distil-large-v3.5-QC

## Resumen

Xylolabs/distil-large-v3.5-QC es una version cuantizada de distil-whisper/distil-large-v3.5, el modelo de reconocimiento automatico del habla (ASR) destilado de Whisper large-v3. El autor, Xylolabs, ha convertido los pesos originales de PyTorch a binarios de contexto QNN (Qualcomm Neural Network) ejecutables sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime con el ejecution provider QNN.

El modelo conserva la arquitectura encoder-decoder de Whisper destilado (32 capas en el encoder y 2 en el decoder) y cuantiza ambos bloques a W8A16, es decir, pesos en 8 bits y activaciones en 16 bits. La cuantizacion habilita la ejecucion en hardware de bajo consumo como el QCS6490 DragonWing, donde el binario ocupa 1.134,9 MB y alcanza un factor de tiempo real (RTF) de 0,211 para ventanas de 30 segundos.

Su relevancia practica esta en el despliegue de ASR en dispositivos edge con NPU Qualcomm sin GPU dedicada: permite transcripcion en tiempo real de audio en ingles con un consumo de memoria de 171 MB y temperaturas de 48,5 °C en el SoC de referencia, algo que los pesos originales en punto flotante no permiten en ese hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper destilado, encoder-decoder transformer (32 capas encoder, 2 capas decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s (log-mel), segun benchmark |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | binarios de contexto QNN sobre ONNX Runtime (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de distil-whisper/distil-large-v3.5: un encoder de 32 capas que procesa espectrogramas log-mel de 30 segundos y un decoder de 2 capas que genera tokens de transcripcion. La destilacion de Whisper reduce las capas del decoder de 32 a 2 respecto de Whisper large-v3, lo que baja sustancialmente el coste de decodificacion manteniendo el encoder completo. Xylolabs ha cuantizado ambos bloques a W8A16 para generar binarios QNN ejecutables en el Hexagon HTP.

No se describen en la informacion disponible los datos de entrenamiento originales del modelo base (composicion del dataset, numero de tokens, uso de RLHF o DPO). La cuantizacion es post-entrenamiento y no altera los pesos originales, segun la nota del changelog que indica que los pesos permanecen sin cambios tras la actualizacion del script de ejecucion.

## Capacidades

- Reconocimiento automatico del habla (ASR) para audio en ingles, con ventanas de 30 segundos.
- Transcripcion de audio a texto con el pipeline automatic-speech-recognition.
- Ejecucion sobre NPU Qualcomm Hexagon via onnxruntime-qnn.
- No dispone de capacidades de generacion de texto general, razonamiento, codigo ni tool calling: es un modelo especifico de ASR.
- Soporte multilingue limitado al ingles (en).
- Uso mediante script CLI (`run_whisper_qc.py`) con parametros `--wav` y `--language`.

## Casos de uso

- Transcripcion en tiempo real en dispositivos edge: el modelo puede procesar ventanas de 30 s con RTF de 0,211 en QCS6490, lo que permite transcripcion continua en dispositivos sin GPU.
- Asistentes de voz en hardware embebido: integracion de ASR local en dispositivos con NPU Qualcomm para reducir dependencia de la nube.
- Subtitulado de audio en ingles en dispositivos moviles: el tamano de 1,13 GB y el consumo de 171 MB de memoria permiten ejecucion en plataformas moviles Qualcomm.
- Procesamiento de llamadas y reuniones en ingles: transcripcion por lotes o en streaming usando el script CLI sobre NPU.
- Aplicaciones industriales de audio: reconocimiento de comandos o transcripcion en entornos con SoC Qualcomm (QCS6490 DragonWing y similares).
- Prototipado de pipelines ASR en edge: validacion de precision W8A16 frente a los pesos originales para decidir despliegue en produccion.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ventana log-mel de 30 s):

| Hardware | Precision | Binario | Encoder (30 s) | Decoder (AR=1, tokens/s) | RTF 30 s | RSS / Temp |
|---|---|---:|---:|---:|---:|---|
| QCS6490 DragonWing | W8A16 | 1.134,9 MB | 5.275 ms | 31,62 | 0,211 | 171 MB / 48,5 °C |

No se han publicado resultados de benchmarks de calidad (WER, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing); no se indican otros SoC compatibles.
- Memoria: 171 MB de RSS en el benchmark sobre QCS6490, con un binario de 1.134,9 MB en disco.
- No se especifica VRAM para GPU; el modelo esta orientado exclusivamente a NPU Qualcomm mediante onnxruntime-qnn.
- Necesario `fastrpc` 1.0.7 en la placa y `fastrpc-dev` (`sudo apt install fastrpc-dev`).
- Despliegue mediante `onnxruntime` y `onnxruntime-qnn`, con Python, `numpy`, `tokenizers<1` y `huggingface-hub`.
- Latencia y throughput: encoder de 30 s en 5.275 ms; decoder a 31,62 tokens/s con AR=1; RTF de 0,211.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/distil-large-v3.5-QC | no disponible | 30 s audio | RTF 0,211 en QCS6490 | MIT | Hugging Face, ONNX Runtime QNN |
| distil-whisper/distil-large-v3.5 | no disponible | 30 s audio | no disponible | MIT | Hugging Face, PyTorch |
| Whisper large-v3 | no disponible | 30 s audio | no disponible | MIT | Hugging Face, PyTorch |

## Limitaciones y advertencias

- Solo soporta ingles; no cubre otros idiomas.
- Es un modelo de ASR: no genera texto libre ni resuelve tareas de razonamiento.
- La cuantizacion W8A16 puede degradar la precision frente a los pesos originales en punto flotante; no se publican metricas de WER comparativas.
- Requiere hardware Qualcomm Hexagon; no se indica compatibilidad con GPU o CPU.
- El script de ejecucion se actualizo el 2026-12-29: si la NPU rechaza un fichero de pesos, termina con error; la version anterior podia colgar la placa.
- Restricciones de licencia: MIT, con aviso de que es un proyecto comunitario no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son de Qualcomm Incorporated.
- Uso comercial permitido por la licencia MIT, pero sujeto a las patentes y condiciones de uso del hardware Qualcomm.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/distil-large-v3.5-QC
- Modelo base: https://huggingface.co/distil-whisper/distil-large-v3.5
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/distil-large-v3.5-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
