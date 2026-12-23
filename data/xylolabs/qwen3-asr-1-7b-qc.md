# Xylolabs/Qwen3-ASR-1.7B-QC

## Resumen

Qwen3-ASR-1.7B-QC es una version cuantizada y empaquetada para el NPU Hexagon de Qualcomm del modelo de reconocimiento automatico del habla Qwen/Qwen3-ASR-1.7B, publicada por Xylolabs. El artefacto contiene los binarios de contexto QNN (Qualcomm Neural Network) listos para ejecutarse sobre el Hexagon Tensor Processor (HTP) mediante `onnxruntime-qnn`, de modo que el modelo pueda correr en dispositivos con SoC Qualcomm sin depender de GPU o CPU de forma intensiva.

La arquitectura combina un codificador de audio de 24 capas que procesa ventanas de 8 segundos con un decodificador Qwen3 de 28 capas, ambos en precision W8A16, con KV cache en UINT8 y una longitud de contexto de 512 tokens. El modelo base esta pensado para transcripcion multilingue (ingles, coreano, chino, japones y otros idiomas), y esta version cuantizada busca habilitar inferencia local en hardware de bajo consumo.

Su relevancia actual radica en que demuestra un flujo de despliegue de ASR de ~1.7B parametros en NPU de Qualcomm con cifras concretas de latencia y paridad numerica frente a FP32, algo poco habitual en el ecosistema open source, donde la mayoria de los modelos ASR se distribuyen en formatos orientados a GPU (safetensors, GGUF) y no a aceleradores integrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio de 24 capas (ventana de 8 s) + decodificador Qwen3 de 28 capas |
| Parametros totales | ~1.7B (segun nombre del modelo base Qwen3-ASR-1.7B); desglose exacto no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (ctx_len=512 en el decodificador) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) en codificador y decodificador; KV cache en UINT8 |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (Qualcomm Hexagon NPU); libreria onnxruntime / onnxruntime-qnn |
| Tamano del repo | 4.2 GB |
| Modelo base | Qwen/Qwen3-ASR-1.7B (commit 7278e1e70fe2) |
| Libreria | onnxruntime |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder para ASR. El codificador de audio tiene 24 capas y opera sobre ventanas de 8 segundos en precision W8A16; el decodificador es un transformer Qwen3 de 28 capas, tambien en W8A16, con KV cache cuantizada a UINT8 y una ventana de contexto de 512 tokens. Esta configuracion reduce la huella de memoria y el ancho de banda necesario para ejecutar el modelo sobre el Hexagon HTP, a costa de un contexto de decodificacion relativamente corto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo base Qwen/Qwen3-ASR-1.7B y no se detallan en la model card de esta version cuantizada. La innovacion tecnica destacable de esta publicacion es el propio proceso de cuantizacion y empaquetado a binarios QNN: el codificador ocupa 371.8 MB y el decodificador entre 1.42 GB y 1.73 GB segun la configuracion (AR=1 o AR=64), con una paridad coseno de 0.9962 frente a FP32 en el codificador.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en ingles, coreano, chino, japones y otros idiomas multilingues.
- Procesamiento de audio en ventanas de 8 segundos mediante el codificador dedicado.
- Decodificacion autoregresiva de texto con el decodificador Qwen3 de 28 capas.
- Ejecucion sobre NPU Qualcomm Hexagon (HTP v68 en el hardware de referencia) mediante `onnxruntime-qnn`.
- Inferencia local en dispositivos con SoC Qualcomm, sin requerir GPU dedicada.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo en esta version; el pipeline es exclusivamente ASR.

## Casos de uso

- Transcripcion local en dispositivos Qualcomm: el modelo puede ejecutarse en el Hexagon NPU de un SoC como el QCS6490 DragonWing, permitiendo dictado o subtitulado sin conexion a la nube y con un consumo energetico reducido.
- Subtitulado en tiempo casi real de audio en ventanas de 8 segundos: el codificador procesa cada ventana en 204.2 ms en el hardware de referencia, lo que permite encadenar ventanas para transcripcion continua con una latencia por bloque conocida.
- Asistentes de voz embebidos en dispositivos IoT o edge: al caber en NPU y no requerir GPU, es adecuado para altavoces inteligentes, wearables o terminales industriales con SoC Qualcomm.
- Transcripcion multilingue en coreano, chino, japones e ingles: util en centros de atencion al cliente o aplicaciones de notas de voz para usuarios de esos idiomas, aprovechando el soporte multilingue del modelo base.
- Procesamiento de audio en entornos con privacidad estricta: al ejecutarse localmente sobre el NPU, el audio no sale del dispositivo, lo que encaja en escenarios sanitarios, legales o corporativos con requisitos de confidencialidad.
- Evaluacion y prototipado de pipelines ASR sobre hardware Qualcomm: el repositorio incluye un script de ejecucion (`run_qwen3_asr_qc.py`) y benchmarks publicados, lo que facilita validar latencia y paridad numerica antes de integrar el modelo en un producto.
- Investigacion en cuantizacion W8A16 para ASR: los datos de paridad coseno (0.9962) y las tasas de decodificacion (7.92 tokens/s en KO, 7.83 en EN) sirven como referencia para estudiar el impacto de la cuantizacion en modelos encoder-decoder de habla.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Codificador de audio (8 s) | QCS6490 DragonWing | W8A16 | 371.8 MB | 204.2 ms | 0.9962 cos vs FP32 |
| Decodificador (AR=1 / AR=64) | QCS6490 DragonWing | W8A16 + UINT8 KV | 1.73 GB / 1.42 GB | 7.92 tokens/s (KO) / 7.83 (EN) | Exacta en clips KO y EN |

No se han publicado resultados de benchmarks estandar (WER, MMLU, etc.) en la informacion disponible; los datos anteriores son medidas de latencia, velocidad y paridad numerica frente a FP32.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo se ejecuta sobre NPU Qualcomm Hexagon. El tamano de los binarios es de 371.8 MB (codificador) y 1.42-1.73 GB (decodificador), con un repo total de 4.2 GB.
- GPU recomendadas: no aplica; el artefacto esta orientado a NPU Qualcomm Hexagon (HTP v68 en el hardware de referencia QCS6490 DragonWing).
- Cabe en consumer GPU: no es el objetivo de esta distribucion; no se documenta soporte para GPU consumer.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` con Python, mediante el script `run_qwen3_asr_qc.py` incluido en el repo. Requiere `numpy`, `tokenizers<1` y `huggingface-hub`.
- Latencia y throughput estimados: 204.2 ms por ventana de 8 s en el codificador; 7.92 tokens/s en coreano y 7.83 tokens/s en ingles en el decodificador, medidos en QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-ASR-1.7B-QC | ~1.7B | 512 tokens | Binarios QNN para NPU Qualcomm Hexagon | Apache-2.0 | Hugging Face (29 descargas, 0 likes) |
| Qwen/Qwen3-ASR-1.7B (base) | ~1.7B | no disponible en esta ficha | Pesos originales del modelo base | Apache-2.0 | Hugging Face |
| Otros ASR open source (p. ej. Whisper) | no disponible en esta ficha | no disponible | safetensors / GGUF orientados a GPU/CPU | no disponible en esta ficha | Hugging Face |

La comparativa se limita a lo documentado en la informacion proporcionada; no se dispone de datos de rendimiento (WER) de alternativas para una comparacion cuantitativa.

## Limitaciones y advertencias

- Contexto de decodificacion limitado a 512 tokens, lo que restringe la longitud de transcripciones continuas sin segmentacion adicional.
- La cuantizacion W8A16 y la KV cache en UINT8 introducen una perdida de precision frente a FP32 (paridad coseno de 0.9962 en el codificador); no se documenta el impacto en WER.
- El artefacto esta especificamente empaquetado para NPU Qualcomm Hexagon; no es portable a GPU o CPU sin reconvertir el modelo base.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- Licencia Apache-2.0 heredada del modelo base; se recomienda revisar el archivo NOTICE para obligaciones de atribucion.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible; al ser un modelo ASR, los errores tipicos serian transcripciones incorrectas en audio ruidoso o acentos no representados.
- El soporte de idiomas se limita a los indicados (en, ko, zh, ja y multilingue generico); no se garantiza cobertura de otros idiomas.
- El repo tiene un uso muy bajo (29 descargas, 0 likes) y fue creado en diciembre de 2026; la madurez y el soporte a largo plazo no estan contrastados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-ASR-1.7B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B/tree/7278e1e70fe206f11671096ffdd38061171dd6e5
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-asr-1.7b-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-ASR-1.7B-QC/blob/main/BENCHMARKS.md
- NOTICE: https://huggingface.co/Xylolabs/Qwen3-ASR-1.7B-QC/blob/main/NOTICE
