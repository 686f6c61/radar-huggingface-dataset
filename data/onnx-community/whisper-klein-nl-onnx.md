# onnx-community/whisper-klein-nl-ONNX

## Resumen

whisper-klein-nl (ONNX) es la version en formato ONNX del modelo LokaalHub/whisper-klein-nl, un modelo de reconocimiento automatico del habla (ASR) para neerlandes (`nl`) afinado a partir de `openai/whisper-tiny`. Lo publica la organizacion onnx-community, que realiza la conversion automatica desde el modelo original de LokaalHub, y esta pensado para ejecutarse en el dispositivo mediante Transformers.js.

El modelo resuelve la transcripcion de audio en neerlandes con un coste computacional muy bajo: parte de una arquitectura seq2seq tipo transformer de Whisper y se afina sobre aproximadamente 94,4 horas de Common Voice en neerlandes del dataset `LokaalHub/nl-asr-cv`. La ficha del modelo declara una reduccion del WER de alrededor del 44,03% (whisper-tiny base) a un 22,34% en su split de test retenido.

Su relevancia actual radica en el despliegue local: el formato ONNX y la libreria transformers.js permiten integrar ASR neerlandes en navegador, aplicaciones de escritorio o dispositivos sin GPU, con un tamano de repositorio de 2,1 GB que incluye las diferentes variantes exportadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper seq2seq (transformer encoder-decoder), variante tiny, exportada a ONNX |
| Parametros totales | 58M (segun la model card del modelo base); 38M en openai/whisper-tiny |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | No disponible en detalle; el repo ONNX suele incluir variantes cuantizadas, pero no se especifica en la informacion proporcionada |
| Idiomas soportados | Neerlandes (`nl`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo base `openai/whisper-tiny` emplea una arquitectura encoder-decoder de tipo transformer, orientada a tareas seq2seq de audio a texto. El afinado, realizado por LokaalHub con `Seq2SeqTrainer` de Hugging Face en precision bf16, se ejecuto sobre aproximadamente 94,4 horas de audio en neerlandes extraido de Common Voice (`LokaalHub/nl-asr-cv`). No se menciona el uso de RLHF ni DPO en la informacion disponible.

La version que nos ocupa es una conversion automatica a ONNX realizada mediante el Space `onnx-community/convert-to-onnx`, con el objetivo de habilitar su ejecucion en Transformers.js. El pipeline de entrenamiento y verificacion se denomina `tiny-asr-loop` segun la documentacion del autor.

## Capacidades

- Transcripcion de voz a texto en neerlandes mediante el pipeline `automatic-speech-recognition`.
- Ejecucion en dispositivo (on-device) gracias al formato ONNX y a Transformers.js, sin necesidad de servidor.
- Bajo factor de tiempo real en CPU (RTF de 0,163 segun la evaluacion del autor).
- Compatible con el pipeline estandar de Transformers.js para ASR.
- No se documentan capacidades de traduccion, deteccion de idioma, diarizacion ni tool calling en la informacion proporcionada.

## Casos de uso

- Transcripcion de notas de voz en aplicaciones moviles o web en neerlandes: al ser un modelo tiny exportado a ONNX, puede ejecutarse en el navegador con Transformers.js sin coste de servidor.
- Subtitulado offline en tiempo casi real: el RTF de 0,163 en CPU permite procesar audio mas rapido que en tiempo real en equipos modestos, adecuado para generar subtitulos locales.
- Asistentes de voz con procesamiento local: integrable en clientes de escritorio que requieran privacidad, ya que la inferencia se realiza enteramente en el dispositivo.
- Accesibilidad en aplicaciones para personas con discapacidad auditiva: transcripcion de conversaciones o reuniones en neerlandes en entornos sin conexion.
- Indexacion y busqueda de audio archivado: transcripcion masiva de grabaciones en neerlandes para generar indices consultables.
- Sistemas de atencion al cliente con reconocimiento de voz previo a un LLM: el modelo actua como capa ASR local y de bajo coste antes de enviar el texto a un modelo mayor.
- Prototipado rapido en entornos de investigacion: su pequeno tamano (58M parametros) permite experimentar con tecnicas de ASR en neerlandes sin grandes recursos de GPU.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (WER normalizado con `BasicTextNormalizer`):

| Modelo | Parametros | Tamano fp32 | RTF (CPU) | cv17-test | fleurs-test | WER medio | WER en LokaalHub/nl-asr-cv (test) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **LokaalHub/whisper-klein-nl** | 58M | 230,7 MB | 0,163 | 29,16 | 38,99 | 34,08% | 22,34% |
| openai/whisper-tiny | 38M | 151,0 MB | 0,091 | 46,15 | 49,14 | 47,64% | — |

Segun la model card, el afinado reduce el WER de aproximadamente 44,03% (base Whisper-tiny) a 22,34% (una caida relativa del 49,3%) en un split de test retenido con hablantes y frases disjuntos.

## Requisitos de hardware

- VRAM estimada: no disponible en detalle; con 58M parametros el modelo es muy ligero (230,7 MB en fp32) y cabe con holgura en cualquier GPU consumer o incluso en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. En caso de usar GPU, cualquier tarjeta moderna (RTX 3060 o superior) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU y navegador.
- Opciones de despliegue: Transformers.js (via ONNX Runtime), ONNX Runtime directo, y el pipeline de Hugging Face Transformers sobre el modelo base en safetensors.
- Latencia y throughput estimados: RTF de 0,163 en CPU para el modelo base, segun el autor; no se reportan cifras especificas para la version ONNX.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano fp32 | RTF (CPU) | cv17-test WER | fleurs-test WER | Licencia |
|---|---:|---:|---:|---:|---:|---|
| LokaalHub/whisper-klein-nl (ONNX) | 58M | 230,7 MB | 0,163 | 29,16 | 38,99 | Apache 2.0 |
| openai/whisper-tiny | 38M | 151,0 MB | 0,091 | 46,15 | 49,14 | Apache 2.0 |
| whisper-tiny neerlandes generico | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre habla leida de Common Voice; el rendimiento en dominios fuera de dominio (por ejemplo, FLEURS con WER de 38,99) es notablemente peor que en los datos internos.
- El split de test interno es pequeno y disjunto por hablantes; las cifras pueden no generalizar a dominios muy distintos.
- Solo soporta neerlandes; no se documenta soporte multilingue.
- Riesgo de alucinacion en audio ruidoso o con acentos no representados, comun en modelos Whisper de tamano tiny.
- No se detalla la calidad de la cuantizacion aplicada en la exportacion ONNX; conviene validar el WER de la variante ONNX concreta antes de desplegar en produccion.
- Licencia Apache 2.0, permisiva para uso comercial, pero conviene revisar los terminos del dataset de entrenamiento (Common Voice) por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onnx-community/whisper-klein-nl-ONNX
- Modelo base: https://huggingface.co/LokaalHub/whisper-klein-nl
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-tiny
- Dataset de entrenamiento: https://huggingface.co/datasets/LokaalHub/nl-asr-cv
- Space de conversion a ONNX: https://huggingface.co/spaces/onnx-community/convert-to-onnx
- Documentacion de Transformers.js (ASR): https://huggingface.co/docs/transformers.js/api/pipelines#module_pipelines.AutomaticSpeechRecognitionPipeline
- Organizacion LokaalHub: https://huggingface.co/LokaalHub
