# Xylolabs/whisper-large-v3-turbo-QC

## Resumen

Xylolabs/whisper-large-v3-turbo-QC es una cuantización de Whisper Large v3 Turbo de OpenAI empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm, ejecutables mediante ONNX Runtime con el proveedor de ejecución `onnxruntime-qnn`. El modelo resuelve el problema de desplegar reconocimiento automático de voz (ASR) de alta calidad en hardware embebido de Qualcomm sin recurrir a la CPU ni a la nube, aprovechando las unidades de aceleración neuronal del chip.

La cuantización emplea W8A16 (pesos en 8 bits, activaciones en 16 bits) tanto en el codificador de 32 capas como en el decodificador de 4 capas, con LayerNorm y GELU ejecutados como operaciones nativas de la NPU. El repositorio ocupa aproximadamente 1,2 GB y el binario principal pesa 1.090,9 MB. La licencia es MIT, heredada de Whisper Large v3 Turbo.

Es relevante porque demuestra una ruta concreta de inferencia ASR en NPU con tasas de error muy cercanas al modelo en FP32 (2,39 % de WER en inglés frente a 2,28 %, y 3,12 % de CER en coreano frente a 3,06 %) sobre un chip como el QCS6490 DragonWing, con un factor de tiempo real (RTF) de 0,105 en ventanas de 30 s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador tipo transformer (Whisper): codificador de 32 capas y decodificador de 4 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana log-mel de 30 s por segmento de audio (contexto de audio de Whisper); longitud de contexto textual no disponible |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) en codificador y decodificador |
| Idiomas soportados | Multilingue; etiquetados explicitamente en y ko |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN), compatibles con `onnxruntime-qnn`; scripts de ejemplo en `run_whisper_qc.py` |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper Large v3 Turbo, un modelo codificador-decodificador de reconocimiento de voz con codificador de 32 capas y decodificador de 4 capas, que procesa espectrogramas log-mel de 30 s. El repositorio de Xylolabs no reentrena el modelo: parte de la revision `41f01f3fe87f` de `openai/whisper-large-v3-turbo` y produce binarios de contexto QNN para ejecucion en la NPU Hexagon.

La cuantizacion aplicada es W8A16, con LayerNorm y GELU implementadas como operaciones nativas de la NPU. Los detalles de los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El autor advierte que deben usarse el codificador y el decodificador de la misma revision.

## Capacidades

- Reconocimiento automatico de voz multilingue a partir de audio en ventanas de 30 s.
- Transcripcion en ingles y coreano con tasas de error documentadas (WER y CER).
- Ejecucion en NPU Hexagon mediante ONNX Runtime QNN, con codificador y decodificador acelerados.
- Operaciones nativas de la NPU para LayerNorm y GELU en el grafo cuantizado.
- Inferencia local en hardware Qualcomm sin dependencia de CPU para las capas cuantizadas.
- Generacion de transcripciones con decodificacion autorregresiva (AR=1) a 27,24 tokens/s en el hardware de referencia.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un modelo ASR, no un modelo generativo general).
- Capacidades especiales como modo de razonamiento o vision/audio adicional: no disponibles.

## Casos de uso

- Transcripcion local en dispositivos de borde con NPU Qualcomm: ejecutar el modelo en placas como QCS6490 DragonWing permite transcribir audio en tiempo real (RTF 0,105) sin enviar datos a la nube, lo que es adecuado para privacidad y entornos sin conectividad.
- Asistencia por voz en dispositivos embebidos: integrar el decodificador en aplicaciones de comandos o dictado sobre hardware Qualcomm, aprovechando la baja huella de memoria (RSS de 256 MB) y la temperatura de 56,2 °C medida.
- Transcription de reuniones o notas de voz en inglés y coreano: el modelo soporta ambos idiomas de forma explicita con WER de 2,39 % en ingles y CER de 3,12 % en coreano, lo que permite subtitulado y actas automaticas en esos idiomas.
- Pipelines de procesamiento de audio por lotes en servidores con aceleradores Qualcomm: usar ONNX Runtime QNN para encadenar la transcripcion de clips de 30 s con throughput de 27,24 tokens/s en decodificacion.
- Sistemas de atencion al cliente con voz en kioscos o terminales: la ejecucion en NPU reduce la carga de CPU y permite transcripcion de entrada de voz con latencia baja en hardware dedicado.
- Automatizacion de subtitulado en produccion audiovisual: procesar audio de 30 s en 1.480 ms de codificador en el QCS6490, lo que permite transcripcion casi en tiempo real con requisitos de memoria moderados.
- Evaluacion comparativa de cuantizaciones ASR: usar este repositorio como referencia W8A16 frente a FP32 (2,39 % vs 2,28 % WER en LibriSpeech; 3,12 % vs 3,06 % CER en FLEURS coreano) para validar perdida de precision en NPU.

## Benchmarks y rendimiento

Medido por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ventana log-mel de 30 s):

| Hardware | Precision | Binario | Codificador (30 s) | Decodificador (AR=1, tokens/s) | RTF 30 s | RSS / Temp |
|---|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 1.090,9 MB | 1.480 ms | 27,24 | 0,105 | 256 MB / 56,2 °C |

| Tasa de error | Estos archivos | FP32 |
|---|---|---|
| WER en ingles, 207 clips de LibriSpeech | 2,39 % | 2,28 % |
| CER en coreano, 100 clips de FLEURS | 3,12 % | 3,06 % |

No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K en la informacion disponible, dado que el modelo es de reconocimiento automatico de voz. Las mediciones adicionales estan referenciadas en el archivo `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- NPU Hexagon de Qualcomm (HTP v68 en QCS6490 DragonWing) con soporte de paquetes QNN de ONNX Runtime.
- Memoria: RSS medido de 256 MB en el QCS6490 DragonWing durante la inferencia.
- Tamano del binario: 1.090,9 MB para el conjunto cuantizado W8A16; repositorio completo de 1,2 GB.
- GPU recomendadas: no disponible; el despliegue esta orientado a NPU Qualcomm, no a GPUs NVIDIA/AMD.
- Compatibilidad con GPU de consumo: no disponible; no es objetivo del repositorio.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn`, script `run_whisper_qc.py`, y en placa con `fastrpc` 1.0.7 instalar `fastrpc-dev`.
- Latencia y throughput: codificador 1.480 ms por ventana de 30 s; decodificador 27,24 tokens/s; RTF 0,105; temperatura 56,2 °C en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/whisper-large-v3-turbo-QC | no disponible | Ventana 30 s | MIT | Hugging Face, ONNX Runtime QNN | Cuantizacion W8A16 para NPU Hexagon; WER 2,39 % en LibriSpeech, CER 3,12 % en FLEURS coreano |
| openai/whisper-large-v3-turbo | no disponible | Ventana 30 s | MIT | Hugging Face | Modelo base del que deriva; referencia FP32 con WER 2,28 % y CER 3,06 % en las mismas pruebas |
| whisper-large-v3-turbo en cuantizacion generica (GGUF/ONNX CPU) | no disponible | Ventana 30 s | MIT | Fuera del ambito de esta busqueda | No disponible como comparativa cuantitativa en la informacion proporcionada |

No se dispone de datos comparativos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La model card solo documenta explicitamente evaluaciones en ingles y coreano; el soporte multilingue esta etiquetado, pero no hay metricas publicadas para otros idiomas.
- La cuantizacion W8A16 introduce una perdida de precision medida (WER 2,39 % frente a 2,28 % en FP32; CER 3,12 % frente a 3,06 %), por lo que no es equivalente al modelo original.
- Deben usarse codificador y decodificador de la misma revision; mezclar revisiones no esta garantizado.
- El script `run_whisper_qc.py` fue reemplazado el 2026-12-29; la version anterior podia colgar la placa si la NPU rechazaba un archivo de pesos. Los pesos no cambiaron. Se recomienda usar la version actual.
- Requiere `fastrpc` 1.0.7 y `fastrpc-dev` en placa para el despliegue correcto.
- No es un modelo para tool calling, agentes ni razonamiento multi-paso; su ambito es ASR.
- El proyecto es una iniciativa comunitaria independiente no afiliada a Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Riesgo de alucinacion en transcripciones con audio ruidoso o fuera de dominio: no disponible como dato cuantificado en la informacion proporcionada.
- Restricciones de licencia comercial: la licencia MIT permite uso comercial; debe revisarse el archivo `NOTICE` del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-QC
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/whisper-large-v3-turbo-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio TenSix BFP-GPTQ (activos y documentacion): https://github.com/XylolabsInc/tensix-bfp-gptq
