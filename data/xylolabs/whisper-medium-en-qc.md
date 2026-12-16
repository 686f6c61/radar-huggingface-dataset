# Xylolabs/whisper-medium.en-QC

## Resumen

`Xylolabs/whisper-medium.en-QC` es una version cuantizada y empaquetada como binarios de contexto QNN del modelo `openai/whisper-medium.en` de OpenAI, preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm. Se trata de un modelo de reconocimiento automatico del habla (ASR) en ingles, con encoder y decoder de 24 capas cada uno y una ventana de mel de 30 segundos, cuantizado en formato W8A16.

El problema que resuelve es la inferencia de Whisper medium en hardware movil y de borde con acelerador NPU Qualcomm, evitando la ejecucion en CPU o GPU. Es relevante porque permite desplegar ASR de tamano medio en dispositivos con Hexagon HTP sin reentrenar ni reimplementar el modelo, usando el runtime `onnxruntime-qnn`.

El repositorio ocupa 1,1 GB e incluye los binarios QNN junto con un script de ejemplo (`run_whisper_qc.py`). La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium.en), 24 capas de encoder y 24 de decoder |
| Parametros totales | no disponible (el modelo base Whisper medium.en tiene aproximadamente 769 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s (ventana de mel); contexto de texto no disponible |
| Tipos de cuantizacion | W8A16 (pesos de 8 bits, activaciones de 16 bits) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | binarios de contexto QNN para Qualcomm Hexagon NPU, distribuidos via ONNX Runtime (`onnxruntime-qnn`) |

## Arquitectura y entrenamiento

El modelo subyacente es `openai/whisper-medium.en`, un transformer encoder-decoder de tipo secuencia-a-secuencia para reconocimiento de voz, con 24 capas en el encoder y 24 en el decoder, entrenado por OpenAI sobre datos de audio en ingles. La variante `.en` esta especializada exclusivamente en ingles, a diferencia de los modelos Whisper multilingues.

Xylolabs no ha reentrenado el modelo: ha tomado el checkpoint `2e98eb6279ed` de `openai/whisper-medium.en` y lo ha cuantizado a W8A16 y compilado a binarios de contexto QNN para la NPU Hexagon (HTP). No se proporciona informacion sobre el proceso de cuantizacion (calibracion, dataset, perdida de precision por capa) mas alla de la referencia a un archivo `BENCHMARKS.md` y al repositorio `tensix-bfp-gptq` del autor. No hay datos sobre RLHF, DPO ni composicion del dataset de entrenamiento original en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla en ingles sobre ventanas de audio de 30 segundos.
- Transcripcion de audio a texto mediante el pipeline `automatic-speech-recognition`.
- Ejecucion acelerada en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`.
- Inferencia en dispositivo (edge/movil) con el runtime ONNX Runtime.
- No se documentan capacidades de traduccion, tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.
- El modelo base Whisper soporta tareas de transcripcion y traduccion, pero esta variante esta restringida a ingles segun la model card.

## Casos de uso

- Transcripcion en dispositivos moviles con SoC Qualcomm: el modelo se ejecuta sobre la NPU Hexagon via `onnxruntime-qnn`, lo que permite transcribir audio localmente sin enviar datos a la nube y con un factor de tiempo real de 0,8815 medido en QCS6490.
- Aplicaciones de accesibilidad en tiempo real: subtitulado de conversaciones o audio ambiental en ingles sobre hardware de borde, aprovechando la ventana de 30 s del encoder.
- Asistentes de voz embebidos: integracion del decoder para generar transcripciones de comandos de voz en dispositivos IoT o automocion con plataformas DragonWing.
- Procesamiento de reuniones y notas en local: transcripcion por lotes de grabaciones en ingles en equipos con NPU Qualcomm, sin dependencia de servicios externos.
- Pipelines de analitica de audio en el borde: extraccion de texto de grabaciones de call center o campo en dispositivos con QCS6490 u otros SoC con Hexagon HTP v68.
- Prototipado de ASR en hardware Qualcomm: uso del script `run_whisper_qc.py` y del runtime `onnxruntime-qnn` para validar latencia y paridad numerica antes de llevar un sistema ASR a produccion.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder + Decoder (30 s) | QCS6490 DragonWing | W8A16 | 0,99 GB | 2819,6 ms encoder / 6,02 tokens por segundo decoder | factor de tiempo real 0,8815 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (WER, MMLU, etc.) ni comparativas con otros modelos.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP (validado en HTP v68, QCS6490 DragonWing). No se documenta ejecucion en CPU, GPU ni en NPU de otros fabricantes.
- Tamano de los binarios: 0,99 GB para encoder + decoder en W8A16; el repositorio completo ocupa 1,1 GB.
- No cabe en GPU consumer convencional en el sentido habitual porque el artefacto son binarios QNN, no pesos en safetensors o GGUF; requiere el runtime `onnxruntime-qnn` y hardware Qualcomm compatible.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con dependencias `numpy`, `soundfile`, `tokenizers` y `huggingface-hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 2819,6 ms de encoder y 6,02 tokens/s de decoder para una ventana de 30 s, con factor de tiempo real de 0,8815 en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/whisper-medium.en-QC | no disponible (base Whisper medium.en) | 30 s de audio | Binarios QNN (W8A16) | Apache-2.0 | Hugging Face, requiere NPU Hexagon |
| openai/whisper-medium.en | no disponible en la informacion | 30 s de audio | Safetensors / PyTorch | Apache-2.0 | Hugging Face, ejecucion en CPU/GPU |
| Otras variantes cuantizadas de Whisper medium.en | no disponible | 30 s de audio | GGUF / ONNX | Apache-2.0 | no disponible |

La comparativa se limita al modelo base y a variantes cuantizadas genericas; no se dispone de datos de rendimiento de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para audio en castellano u otros idiomas.
- El modelo esta acoplado a hardware Qualcomm Hexagon; no es portable a GPU, CPU u otras NPU sin reconversion.
- La cuantizacion W8A16 puede introducir degradacion de precision respecto al modelo original; no se documenta el WER resultante.
- Riesgo de alucinacion propio de Whisper en audio con ruido, silencios largos o dominios no vistos.
- La model card indica que es un proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- Licencia Apache-2.0 permite uso comercial, pero se debe revisar el archivo NOTICE incluido en el repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni soporte activo.
- No se documentan sesgos especificos del modelo en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-medium.en-QC
- Modelo base: https://huggingface.co/openai/whisper-medium.en/tree/2e98eb6279edf5095af0c8dedb36bdec0acd172b
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa en la informacion proporcionada)
