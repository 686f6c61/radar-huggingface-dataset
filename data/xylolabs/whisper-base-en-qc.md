# Xylolabs/whisper-base.en-QC

## Resumen

`Xylolabs/whisper-base.en-QC` es una version cuantizada del modelo de reconocimiento automatico del habla `openai/whisper-base.en` de OpenAI, empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El autor, Xylolabs, toma el checkpoint original (`911407f4214e`) y lo convierte a ONNX Runtime con el proveedor de ejecucion `onnxruntime-qnn`, aplicando cuantizacion W8A16 (pesos en 8 bits, activaciones en 16 bits) para ejecucion en hardware Qualcomm.

El modelo conserva la arquitectura original de Whisper base en su variante solo-ingles: un encoder de 6 capas y un decoder de 6 capas, con una ventana de mel de 30 segundos. El objetivo es ofrecer inferencia de ASR de baja latencia en dispositivos con NPU Qualcomm (por ejemplo, QCS6490 DragonWing con Hexagon HTP v68), donde el modelo completo ocupa 107,4 MB en disco y alcanza un factor de tiempo real de 0,1152.

Es relevante para desarrolladores que despliegan transcripcion de voz en el borde (edge), en equipos con aceleradores Hexagon, donde las alternativas basadas en GPU o CPU no son viables por consumo o latencia. La licencia Apache-2.0 heredada de OpenAI facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base), 6 capas encoder + 6 capas decoder |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (mel spectrogram) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries (ONNX Runtime) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper base en su variante `.en`, un modelo seq2seq transformer con encoder de 6 capas y decoder de 6 capas que procesa espectrogramas mel de 30 segundos y genera tokens de texto autoregresivamente. El checkpoint base es `openai/whisper-base.en` (revision `911407f4214e`), entrenado por OpenAI sobre datos de audio-transcripcion en ingles; los detalles de composicion del dataset y del proceso de entrenamiento no se especifican en la informacion disponible.

La innovacion tecnica de esta ficha es el proceso de cuantizacion y empaquetado: los pesos se convierten a formato ONNX y se compilan como binarios de contexto QNN para ejecutarse en la NPU Hexagon mediante `onnxruntime-qnn`. La cuantizacion W8A16 reduce el tamano del binario a 107,4 MB y permite aceleracion por hardware en el HTP de Qualcomm. No se documenta en la informacion disponible si hubo calibracion especifica, fine-tuning o destilacion adicional.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles, con ventana de audio de 30 segundos.
- Transcripcion de audio a texto en modo offline sobre NPU Qualcomm Hexagon.
- Ejecucion mediante ONNX Runtime con el execution provider `onnxruntime-qnn`.
- Inferencia de baja latencia en hardware de borde (QCS6490 DragonWing, HTP v68).
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo ASR puro).
- No soporta vision, audio generativo ni salida multimodal; solo entrada de audio y salida de texto.
- Capacidad multilingue limitada: exclusivamente ingles.

## Casos de uso

- Transcripcion en tiempo real en dispositivos de borde: el modelo procesa ventanas de 30 s con un factor de tiempo real de 0,1152 en QCS6490, lo que permite transcripcion en directo en equipos embebidos con NPU Hexagon sin depender de la nube.
- Asistentes de voz offline en dispositivos IoT o industriales: al ejecutarse sobre `onnxruntime-qnn` en la NPU, libera la CPU y reduce el consumo energetico en equipos alimentados por bateria.
- Subtitulado local de reuniones o grabaciones en ingles: el binario de 107,4 MB cabe en almacenamiento flash reducido y puede integrarse en aplicaciones de escritorio o moviles con acelerador Qualcomm.
- Pipelines de transcripcion por lotes en servidores edge: la latencia de 357,4 ms para el encoder y 48,34 tokens/s en el decoder permite procesar horas de audio en minutos sobre hardware QCS6490.
- Integracion en sistemas de atencion al cliente con reconocimiento de voz en ingles: el modelo puede alimentar un modulo de ASR local previo a un LLM, reduciendo la exposicion de audio a servicios externos.
- Prototipado y validacion de despliegues QNN: sirve como referencia para equipos que quieran portar otros modelos Whisper a NPU Hexagon, ya que incluye script de ejecucion (`run_whisper_qc.py`) y binarios listos para usar.
- Aplicaciones de accesibilidad en ingles: transcripcion de voz a texto en dispositivos con Qualcomm Hexagon para personas con discapacidad auditiva, con procesamiento local que preserva la privacidad.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder + Decoder (30 s) | QCS6490 DragonWing | W8A16 | 107,4 MB | 357,4 ms enc / 48,34 tokens por segundo dec | factor de tiempo real 0,1152 |

No se han publicado resultados de benchmarks estandar (por ejemplo, WER en LibriSpeech) en la informacion disponible. El autor remite a `BENCHMARKS.md` para el desglose completo de precision y detalles.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo se ejecuta en NPU Hexagon con un binario de 107,4 MB en W8A16.
- GPU recomendadas: no aplica; el objetivo es la NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing).
- Compatibilidad con GPU consumer: no disponible; el modelo esta empaquetado para `onnxruntime-qnn`, no para CUDA o ROCm.
- Opciones de despliegue: ONNX Runtime con el execution provider `onnxruntime-qnn`; el repositorio incluye `run_whisper_qc.py` y requiere `onnxruntime`, `onnxruntime-qnn`, `numpy`, `soundfile`, `tokenizers` y `huggingface-hub`.
- Latencia y throughput estimados: 357,4 ms para el encoder y 48,34 tokens/s en el decoder sobre QCS6490 DragonWing en modo `burst`; factor de tiempo real de 0,1152.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/whisper-base.en-QC | no disponible (base Whisper base) | 30 s de audio | RTF 0,1152 en QCS6490 (W8A16) | Apache-2.0 | Hugging Face, ONNX/QNN |
| openai/whisper-base.en | no disponible | 30 s de audio | no disponible en esta ficha | Apache-2.0 | Hugging Face, PyTorch |
| whisper-small.en (OpenAI) | no disponible | 30 s de audio | no disponible en esta ficha | Apache-2.0 | Hugging Face, PyTorch |

La comparativa se limita a variantes de la familia Whisper en ingles; no se dispone de datos de rendimiento de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no transcribe otros idiomas.
- Ventana de audio fija de 30 segundos; audios mas largos requieren segmentacion previa.
- La cuantizacion W8A16 puede introducir degradacion de precision frente al modelo original en PyTorch; no se publican metricas de WER comparativas en la informacion disponible.
- Dependencia fuerte de hardware Qualcomm Hexagon y de `onnxruntime-qnn`; no es portable a GPU o CPU sin reconversion.
- Riesgo de alucinacion tipico de Whisper en segmentos de silencio o audio ruidoso.
- Sesgos heredados del dataset de entrenamiento de `openai/whisper-base.en` (no documentados en esta ficha).
- Licencia Apache-2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria no afiliada a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-base.en-QC
- Modelo base: https://huggingface.co/openai/whisper-base.en
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Licencia y avisos: `NOTICE` dentro del repositorio de Hugging Face
