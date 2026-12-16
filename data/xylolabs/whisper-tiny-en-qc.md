# Xylolabs/whisper-tiny.en-QC

## Resumen

whisper-tiny.en-QC es una version cuantizada del modelo de reconocimiento automatico del habla openai/whisper-tiny.en, publicada por Xylolabs como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El modelo mantiene la arquitectura original de Whisper (encoder de 4 capas y decoder de 4 capas, entrenado solo para ingles) y se distribuye en formato ONNX Runtime con el backend onnxruntime-qnn, lo que permite ejecutarlo directamente sobre aceleradores Hexagon HTP.

La cuantizacion aplicada es W8A16 (pesos en 8 bits, activaciones en 16 bits) y el paquete completo ocupa aproximadamente 53,9 MB, con una ventana de mel de 30 segundos. Segun los datos del autor, en un SoC QCS6490 DragonWing (Hexagon HTP v68, modo burst) el encoder tarda 175,3 ms y el decoder alcanza 91,05 tokens por segundo, con un factor de tiempo real de 0,0618.

Su relevancia radica en que permite desplegar transcripcion de voz en ingles sobre hardware movil o embebido con NPU Qualcomm, sin depender de GPU dedicada, manteniendo la licencia Apache-2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny: 4 capas encoder, 4 capas decoder) |
| Parametros totales | no disponible (repo de 0,1 GB; binario QNN de 53,9 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s (mel) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / binarios de contexto QNN (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper tiny de OpenAI: un encoder y un decoder transformer de 4 capas cada uno, disenados para transcripcion de audio en ingles a partir de una representacion mel de 30 segundos. No se ha realizado un reentrenamiento desde cero; se trata de una cuantizacion del checkpoint openai/whisper-tiny.en (commit 87c7102498dc) orientada a ejecucion en la NPU Hexagon de Qualcomm.

La innovacion principal es el empaquetado como binarios de contexto QNN ejecutables mediante onnxruntime-qnn, con cuantizacion W8A16 para reducir el tamano y acelerar la inferencia en el Hexagon HTP. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se especifican en la informacion disponible y corresponden al modelo original de OpenAI.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles a partir de audio de hasta 30 segundos por ventana.
- Transcripcion de voz a texto con salida de tokens mediante el tokenizer de Whisper.
- Ejecucion acelerada en NPU Qualcomm Hexagon mediante el backend onnxruntime-qnn.
- Inferencia en tiempo real: factor de tiempo real de 0,0618 en QCS6490 DragonWing.
- No soporta tool calling, function calling ni modo de razonamiento explicito.
- No dispone de capacidades de vision, audio generativo ni traduccion multilingue (solo ingles).

## Casos de uso

- Transcripcion de voz en dispositivos moviles con NPU Qualcomm: el modelo se ejecuta sobre Hexagon HTP con un binario de 53,9 MB, adecuado para portatiles, moviles o dispositivos IoT que integren QCS6490 u otros SoC con Hexagon v68 o superior.
- Subtitulado en tiempo real en aplicaciones de video en ingles: con un factor de tiempo real de 0,0618, el modelo procesa audio mas rapido que la reproduccion, permitiendo generar subtitulos al vuelo en el propio dispositivo.
- Asistentes de voz embebidos sin conexion: al no requerir GPU dedicada ni servicio en la nube, se puede integrar en sistemas de control por voz con requisitos de privacidad y baja latencia.
- Dictado y notas de voz en aplicaciones de productividad: el modelo transcribe fragmentos de hasta 30 segundos por ventana, suficiente para dictado por frases en aplicaciones de escritorio o moviles.
- Procesamiento de llamadas y grabaciones en edge computing: permite transcribir audio localmente en dispositivos con NPU Qualcomm, reduciendo el envio de datos a servidores.
- Prototipado de pipelines ASR con ONNX Runtime: al distribuirse como ONNX/QNN, sirve como base para experimentar con cuantizacion y despliegue en hardware Qualcomm antes de escalar a modelos Whisper mayores.

## Benchmarks y rendimiento

Datos publicados por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo burst):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder + Decoder (30 s) | QCS6490 DragonWing | W8A16 | 53,9 MB | 175,3 ms encoder / 91,05 tokens por segundo decoder | factor de tiempo real 0,0618 |

No se han publicado resultados de benchmarks adicionales (WER, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo se ejecuta en NPU Hexagon. El binario QNN ocupa 53,9 MB, por lo que la memoria necesaria es reducida.
- GPU recomendadas: no requiere GPU; esta orientado a NPU Qualcomm Hexagon HTP v68 (por ejemplo, QCS6490 DragonWing).
- Compatibilidad con GPU consumer: no disponible; el formato QNN no esta pensado para RTX 4090 u otras GPU consumer.
- Opciones de despliegue: onnxruntime con backend onnxruntime-qnn; el script run_whisper_qc.py incluido en el repositorio facilita la ejecucion. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 175,3 ms para el encoder y 91,05 tokens por segundo en el decoder sobre QCS6490 DragonWing en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny.en-QC (este) | no disponible (tiny, ~39 M en el base) | 30 s de audio | ingles | Apache-2.0 | ONNX/QNN para Hexagon |
| openai/whisper-tiny.en | ~39 M | 30 s de audio | ingles | Apache-2.0 | PyTorch / Transformers |
| openai/whisper-tiny | ~39 M | 30 s de audio | multilingue | Apache-2.0 | PyTorch / Transformers |
| whisper-base.en | ~74 M | 30 s de audio | ingles | Apache-2.0 | PyTorch / Transformers |

La ventaja de whisper-tiny.en-QC frente al modelo base es el despliegue en NPU Qualcomm con cuantizacion W8A16 y un binario de 53,9 MB; frente a whisper-tiny o whisper-base.en, sacrifica multilingue y precision potencial a cambio de eficiencia en hardware Hexagon.

## Limitaciones y advertencias

- Solo soporta ingles; no transcribe ni traduce otros idiomas.
- La cuantizacion W8A16 puede degradar la precision respecto al modelo original en dominios ruidosos o con acentos marcados; no se han publicado datos de WER comparativos.
- La ventana de audio esta limitada a 30 segundos por inferencia; audios mas largos requieren segmentacion.
- El formato QNN esta atado a hardware Qualcomm Hexagon; no es portable a GPU o CPU sin conversion.
- Riesgo de alucinacion propio de Whisper en silencios, ruido o audio de baja calidad.
- Licencia Apache-2.0 heredada de openai/whisper-tiny.en; permite uso comercial, pero deben respetarse las condiciones de la licencia y el archivo NOTICE.
- Proyecto comunitario no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- No se han publicado datos de sesgos, evaluaciones de robustez ni resultados de benchmarks adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-tiny.en-QC
- Modelo base: https://huggingface.co/openai/whisper-tiny.en/tree/87c7102498dcde7456f24cfd30239ca606ed9063
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa disponible)
- Script de ejecucion: run_whisper_qc.py (incluido en el repositorio de Hugging Face)
