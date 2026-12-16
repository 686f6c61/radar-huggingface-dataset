# Xylolabs/distil-large-v2-QC

## Resumen

Xylolabs/distil-large-v2-QC es una version cuantizada del modelo de reconocimiento automatico del habla distil-whisper/distil-large-v2, empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. Lo desarrolla Xylolabs como proyecto comunitario independiente, sin afiliacion con Qualcomm, y su proposito es ejecutar reconocimiento de voz en ingles sobre hardware Qualcomm (por ejemplo, el SoC QCS6490 DragonWing con Hexagon HTP v68) usando el runtime onnxruntime-qnn.

El modelo hereda la arquitectura destilada de Whisper large-v2: un encoder de 32 capas y un decoder de 2 capas, con una ventana de mel de 30 segundos. La cuantizacion aplicada es W8A16 (pesos de 8 bits, activaciones de 16 bits), lo que reduce el peso de los binarios a unos 1,13 GB. Es relevante porque permite desplegar ASR de calidad Whisper en dispositivos con NPU Qualcomm y presupuesto de memoria y potencia limitado, sin depender de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper destilado: 32 capas encoder, 2 capas decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (mel) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN (QNN context binaries) para onnxruntime-qnn; repo de 1,3 GB |

## Arquitectura y entrenamiento

El modelo base distil-whisper/distil-large-v2 es una destilacion de Whisper large-v2 en la que el decoder se reduce a 2 capas frente a las 32 del original, manteniendo el encoder de 32 capas. Esta ficha corresponde a la version cuantizada por Xylolabs a W8A16 y exportada a binarios de contexto QNN para la NPU Hexagon (HTP v68). No se dispone de informacion sobre el proceso de destilacion, el numero de tokens de entrenamiento ni la composicion del dataset en la informacion proporcionada; esos datos corresponden al modelo base y no se detallan aqui.

La innovacion tecnica principal de esta variante es el empaquetado para ejecucion en NPU Qualcomm mediante onnxruntime-qnn, con un script de inferencia incluido (run_whisper_qc.py) que acepta un fichero WAV y el idioma. El modelo se ejecuta en modo burst sobre el Hexagon HTP.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles a partir de audio de hasta 30 segundos por ventana.
- Transcripcion de audio con el pipeline automatic-speech-recognition de Hugging Face.
- Ejecucion en NPU Qualcomm Hexagon mediante onnxruntime-qnn.
- Soporte de cuantizacion W8A16 para reducir huella de memoria.
- No se documentan capacidades de traduccion, vision, tool calling, agentes ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Transcripcion en dispositivos moviles o embebidos con NPU Qualcomm: el modelo se ejecuta sobre el Hexagon HTP del SoC, evitando el coste de una GPU dedicada y con un factor de tiempo real de 0,6154 en QCS6490, lo que permite transcripcion en tiempo real o casi real.
- Asistentes de voz en el borde: integracion en dispositivos con QCS6490 u otros SoC Qualcomm para convertir comandos de voz en texto antes de pasarlos a un modulo de intenciones o a un LLM local.
- Subtitulado de audio grabado en ingles: procesamiento por ventanas de 30 s con el encoder y decoder QNN, adecuado para generar subtitulos de reuniones o notas de voz.
- Pipelines de transcripcion por lotes en hardware Qualcomm: el script run_whisper_qc.py permite automatizar la transcripcion de ficheros WAV en un flujo de CI o de procesamiento de datos.
- Prototipado de ASR en placas de desarrollo DragonWing: util para evaluar latencia y consumo en hardware real antes de portar a produccion.
- Investigacion en cuantizacion y despliegue en NPU: sirve como referencia reproducible de un Whisper destilado en W8A16 sobre QNN, con benchmarks publicados en BENCHMARKS.md.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder + Decoder (30 s) | QCS6490 DragonWing | W8A16 | 1,13 GB | 5296,4 ms encoder / 46,18 tokens por segundo decoder | Factor de tiempo real 0,6154 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, WER) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: binario de 1,13 GB en W8A16; el repo completo ocupa 1,3 GB.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing); no se documenta soporte en GPU NVIDIA ni en CPU generica.
- No cabe en GPU consumer en el sentido habitual: el despliegue previsto es en NPU Qualcomm, no en CUDA.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn; script incluido run_whisper_qc.py; dependencias numpy, soundfile, tokenizers y huggingface-hub.
- Latencia y throughput: 5296,4 ms para el encoder y 46,18 tokens por segundo en el decoder sobre QCS6490, con factor de tiempo real 0,6154.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/distil-large-v2-QC | no disponible | 30 s de audio | RTF 0,6154 en QCS6490 (W8A16) | MIT | Hugging Face, formato QNN |
| distil-whisper/distil-large-v2 | no disponible | 30 s de audio | no disponible en esta ficha | MIT | Hugging Face, safetensors |
| Whisper large-v2 | no disponible | 30 s de audio | no disponible en esta ficha | MIT | Hugging Face, safetensors |

No se dispone de datos comparativos de rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta multilingue.
- Ventana de audio limitada a 30 s por segmento, heredada de Whisper.
- El modelo esta empaquetado especificamente para NPU Qualcomm Hexagon (QNN); no es portable directamente a CUDA, CPU o GPU consumer sin reconvertir.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Riesgo de alucinacion y errores de transcripcion propio de los modelos Whisper, especialmente en audio con ruido o acentos no representados en el entrenamiento.
- No se documentan sesgos especificos ni datos de evaluacion de WER en la informacion disponible.
- Licencia MIT heredada del modelo base; se recomienda revisar NOTICE para condiciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/distil-large-v2-QC
- Modelo base: https://huggingface.co/distil-whisper/distil-large-v2/tree/d40498c230e09709e98baad30dc0a6de44c67400
- Repositorio de assets de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa en la informacion disponible)
- Aviso legal: NOTICE (referenciado en la model card, sin URL directa en la informacion disponible)
