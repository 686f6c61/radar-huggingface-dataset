# Xylolabs/distil-medium.en-QC

## Resumen

Xylolabs/distil-medium.en-QC es una version cuantizada del modelo de reconocimiento automatico del habla distil-whisper/distil-medium.en, empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y su proposito es ejecutar transcripcion de voz en ingles sobre hardware con acelerador Hexagon (por ejemplo, plataformas DragonWing como el QCS6490) mediante ONNX Runtime con el proveedor de ejecucion QNN.

El modelo base es un Whisper destilado en ingles con un encoder de 24 capas y un decoder de 2 capas, ventana de mel de 30 segundos y cuantizacion W8A16. El repositorio ocupa 0.7 GB y el binario principal medido en benchmarks pesa 626.5 MB. Es relevante para desarrolladores que necesitan ASR local de baja latencia en dispositivos edge con NPU Qualcomm, donde las alternativas en formato PyTorch o GGUF no aprovechan el acelerador.

La ficha se basa unicamente en la informacion publicada en Hugging Face; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper destilado (24 capas encoder, 2 capas decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (mel window); contexto de texto no disponible |
| Tipos de cuantizacion | W8A16 (pesos int8, activaciones int16) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN para Hexagon NPU, empaquetados para onnxruntime-qnn (tamano de repo 0.7 GB) |

## Arquitectura y entrenamiento

El modelo es una destilacion de Whisper medium en ingles: encoder de 24 capas y decoder de 2 capas, con ventana de entrada de 30 segundos de audio convertido a espectrograma mel. La destilacion reduce el coste computacional del decoder respecto al Whisper medium original, manteniendo la tarea de transcripcion en ingles.

Sobre esa base, Xylolabs aplica una cuantizacion W8A16 y compila los grafos a binarios de contexto QNN para la Hexagon Tensor Processor (HTP v68 en el hardware medido). No se dispone de informacion sobre el dataset de destilacion, el numero de tokens de entrenamiento ni si hubo tecnicas de ajuste adicionales como RLHF o DPO; esos datos corresponden al modelo base y no se detallan en esta ficha.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles con ventana de audio de 30 segundos.
- Transcripcion de audio a texto mediante ONNX Runtime con el proveedor QNN.
- Ejecucion en NPU Hexagon de Qualcomm, con el modo `burst` documentado en los benchmarks.
- Inferencia local en dispositivos edge sin dependencia de la nube.
- No se documentan capacidades de traduccion, diarizacion, tool calling, agentes ni procesamiento multimodal adicional.

## Casos de uso

- Transcripcion en tiempo real en dispositivos edge con NPU Qualcomm: el modelo procesa ventanas de 30 s con un factor de tiempo real de 0.3072 en QCS6490, lo que permite transcribir audio en directo con margen sobrado sobre la velocidad de reproduccion.
- Subtitulado local de video o reuniones en ingles: al ejecutarse en la NPU sin conexion, se puede integrar en aplicaciones de escritorio o embebidas que generan subtitulos sin enviar audio a servidores externos.
- Asistentes de voz embebidos en hardware industrial o IoT: el bajo consumo de una NPU Hexagon y el tamano de 626.5 MB del binario lo hacen adecuado para dispositivos con memoria limitada que necesitan comandos o dictado en ingles.
- Dictado y notas de voz en aplicaciones moviles o de escritorio: la latencia de 2503.9 ms para el encoder en una ventana de 30 s y 59.84 tokens por segundo en el decoder permiten transcripciones interactivas.
- Pipelines de accesibilidad en tiempo real: generacion de subtitulos para personas con discapacidad auditiva en entornos donde no se permite salida a internet.
- Procesamiento por lotes de grabaciones en ingles en gateways edge: transcripcion de llamadas o audios almacenados localmente antes de enviar solo el texto a sistemas centrales, reduciendo el volumen de datos transmitidos.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---:|---|---:|
| Encoder + Decoder (30 s) | QCS6490 DragonWing | W8A16 | 626.5 MB | 2503.9 ms encoder / 59.84 tokens por segundo decoder | Factor de tiempo real 0.3072 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que ademas no aplican a un modelo ASR. El detalle completo de precision y desglose se remite a BENCHMARKS.md en el repositorio.

## Requisitos de hardware

- VRAM/RAM: el binario principal ocupa 626.5 MB en W8A16; el repositorio completo ocupa 0.7 GB. No se especifica el pico de memoria en ejecucion.
- GPU/NPU recomendadas: NPU Qualcomm Hexagon, con HTP v68 validado en QCS6490 DragonWing. No se documenta soporte en GPU NVIDIA, AMD ni Apple Silicon.
- Cabe en hardware consumer: si, en plataformas con NPU Hexagon; no hay datos de ejecucion en GPUs de consumo convencionales.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn; el repositorio incluye el script `run_whisper_qc.py` y dependencias `onnxruntime`, `onnxruntime-qnn`, `numpy`, `soundfile`, `tokenizers` y `huggingface-hub`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 2503.9 ms de encoder y 59.84 tokens por segundo de decoder para ventanas de 30 s en QCS6490; factor de tiempo real 0.3072.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/distil-medium.en-QC | no disponible (base destilada de Whisper medium) | Ventana de audio de 30 s | 2503.9 ms encoder / 59.84 tok/s decoder en QCS6490 | MIT | Hugging Face, formato QNN |
| distil-whisper/distil-medium.en | no disponible | Ventana de audio de 30 s | no disponible en esta ficha | MIT | Hugging Face, formato original |
| Whisper medium (OpenAI) | no disponible | Ventana de audio de 30 s | no disponible en esta ficha | MIT | Hugging Face / OpenAI |

La comparativa se limita a los datos disponibles; no se han encontrado cifras de rendimiento de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- La ventana de audio es de 30 segundos, por lo que audios mas largos requieren segmentacion y ensamblado externo.
- La cuantizacion W8A16 puede introducir degradacion de precision frente al modelo base; no se publican metricas de WER comparativas en la informacion disponible.
- El modelo esta compilado especificamente para NPU Qualcomm Hexagon; no es portable a otros aceleradores sin reconversion.
- Riesgo de alucinacion y errores en audio con ruido, acentos marcados o vocabulario tecnico, comun en modelos Whisper destilados; no se documentan evaluaciones especificas.
- Licencia MIT heredada del modelo base; se recomienda revisar NOTICE para atribuciones.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/distil-medium.en-QC
- Modelo base: https://huggingface.co/distil-whisper/distil-medium.en
- Revision del modelo base referenciada: https://huggingface.co/distil-whisper/distil-medium.en/tree/6e61418885eaf4d5cc9f64e508e80ac5b4c052b7
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia y atribuciones: NOTICE dentro del repositorio de Hugging Face
