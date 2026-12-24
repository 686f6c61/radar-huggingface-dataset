# tonythethompson/diar-streaming-sortformer-4spk-v2.1-onnx

## Resumen
`tonythethompson/diar-streaming-sortformer-4spk-v2.1-onnx` es un export a ONNX del modelo de diarizacion de hablantes en streaming `nvidia/diar_streaming_sortformer_4spk-v2.1` de NVIDIA. La diarizacion de hablantes responde a la pregunta de "quien habla y cuando" en una grabacion de audio; Sortformer aborda esta tarea de forma conjunta frente a los pipelines clasicos de segmentacion, clustering y reasignacion.

El repositorio lo mantiene un empaquetador de la comunidad (tonythethompson) y no NVIDIA. Su interes esta en ofrecer un fichero `onnx/model.onnx` en FP32 que puede ejecutarse con ONNX Runtime en distintos proveedores de ejecucion, ademas de dos paquetes FP16 candidatos producidos con NVIDIA ModelOpt y limpios con ONNX GraphSurgeon.

El modelo base esta disenado para diarizacion en streaming con un maximo de cuatro hablantes. El repo pesa 1,5 GB y no documenta paridad numerica frente al checkpoint original, por lo que debe validarse en el proveedor de ejecucion de destino antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sortformer (diarizacion end-to-end de NVIDIA); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible; funciona en modo streaming por segmentos |
| Tipos de cuantizacion | FP32 (ONNX base) y FP16 candidato (ModelOpt / GraphSurgeon) |
| Idiomas soportados | no disponible; la model card advierte de degradacion con voz no inglesa |
| Licencia | NVIDIA Open Model License Agreement |
| Formato de pesos | ONNX (`onnx/model.onnx`), con sidecar `.onnx.data` en el bundle GraphSurgeon |

## Arquitectura y entrenamiento
El modelo es un diarizador Sortformer de NVIDIA, exportado a ONNX en FP32. Sortformer plantea la diarizacion como una tarea de etiquetado secuencial por hablante, lo que permite inferencia en streaming sin el clustering posterior que requieren los pipelines tradicionales. El repositorio no publica hiperparametros de arquitectura (numero de capas, dimension del encoder, atencion) ni el presupuesto de tokens de entrenamiento.

Los datos de entrenamiento indicados en la model card upstream son: Fisher English, NIST SRE 2004-2010, LibriSpeech, AMI Meeting Corpus, VoxConverse v0.3, ICSI, AISHELL-4, DIHARD Challenge 3 (dev), NIST SRE 2000 Disc8 split1, NOTSOFAR1, AliMeeting-train y DiPCo. Es una mezcla de conversaciones telefonicas, reuniones multilingues (incluido chino via AISHELL-4 y AliMeeting), corpus de conferencias y audio in-the-wild. No se indica si hubo etapas de RLHF o DPO, algo poco frecuente en tareas de diarizacion. Los candidatos FP16 se obtuvieron con NVIDIA ModelOpt y se validaron con ONNX Runtime CUDA Execution Provider; no se probo ejecucion con TensorRT-RTX EP.

## Capacidades
- Diarizacion de hablantes en streaming, con hasta cuatro hablantes simultaneos.
- Segmentacion temporal por hablante (quien habla en cada instante) sobre audio continuo.
- Integracion en pipelines de ASR como paso previo o posterior para etiquetar transcripciones por hablante.
- Exportacion a ONNX: ejecutable con ONNX Runtime en CPU, CUDA EP y otros proveedores compatibles.
- Empaquetado ligero en FP32 con opciones FP16 para reducir memoria y mejorar throughput en GPU RTX.
- Reconocimiento de hablante a nivel de diarizacion (tags `speaker-recognition`), sin embeddings externos.
- No dispone de generacion de texto, razonamiento, codigo, vision ni tool calling: es un modelo estrictamente de audio.

## Casos de uso
- Transcripcion de reuniones: procesar audio de sala en tiempo real y etiquetar cada turno con un identificador de hablante (hasta cuatro) para alimentar actas automaticas.
- Atencion al cliente con agentes: separar voz del cliente y del agente en llamadas grabadas para analitica posterior o en directo, con inferencia ONNX desplegada en CPU o GPU ligera.
- Analisis de entrevistas y focus groups: generar pistas separadas por hablante para revision manual sin segmentacion previa.
- Pipelines de ASR a escala: combinar el diarizador con Whisper u otro ASR para producir transcripciones con marcas de hablante; el formato ONNX facilita despliegue homogeneo con ONNX Runtime.
- Moderacion y compliance en call centers: detectar si en una llamada intervienen mas de los hablantes declarados, identificando anomalias con la salida de diarizacion.
- Investigacion en reunion multilingue: usar el modelo junto a corpus AMI/ICSI/AliMeeting como linea base de streaming frente a sistemas offline de clustering.
- Edge y dispositivos sin GPU: aprovechar el fichero FP32 ONNX en EP de CPU o soluciones embebidas donde no es viable cargar checkpoints PyTorch grandes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible para este repositorio ONNX. La model card upstream indica que NVIDIA publica DER (Diarization Error Rate) sobre DIHARD III, CALLHOME, AliMeeting, AMI, NOTSOFAR1 y CH109, pero este empaquetado no documenta paridad numerica ONNX ni latencias medidas. El `verification_report.json` del repo registra verificaciones de los candidatos FP16 con ONNX Runtime CUDA EP, sin resultados cuantitativos reproducidos aqui.

## Requisitos de hardware
- VRAM: el repo pesa 1,5 GB; con pesos FP32 las necesidades de memoria rondaran ese orden de magnitud mas activaciones y el sidecar `.onnx.data`. El bundle FP16 reduce aproximadamente a la mitad el peso de los pesos, pero no se publican cifras exactas.
- GPU recomendadas: NVIDIA con soporte CUDA EP (A100, H100, L40S, RTX 4090, RTX A6000). Los bundles FP16 se generaron pensando en GPUs RTX.
- Consumer GPU: por tamano de pesos (entorno a 1-1,5 GB) cabe previsiblemente en GPUs de 8 GB o superiores; no se documenta VRAM pico medida.
- Despliegue: ONNX Runtime (CPU EP, CUDA EP), con TensorRT-ROP no verificado; el bundle `trt_rtx_fp16_graphsurgeon` debe mantener el `.onnx.data` junto al grafo. No hay soporte oficial de llama.cpp ni Ollama (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles. Al ser streaming, la latencia dependera del tamano del segmento y del proveedor de ejecucion; debe medirse en el hardware objetivo.

## Comparativa con modelos similares

| Modelo | Tipo | Hablantes | Contexto / modo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tonythethompson/diar-streaming-sortformer-4spk-v2.1-onnx | ONNX export Sortformer | max. 4 | streaming | NVIDIA Open Model License | HF, 1,5 GB |
| nvidia/diar_streaming_sortformer_4spk-v2.1 | Sortformer original (PyTorch) | max. 4 | streaming | NVIDIA Open Model License | HF oficial de NVIDIA |
| nvidia/diar_sortformer_4spk-v1 (variante offline) | Sortformer original | max. 4 | offline | NVIDIA Open Model License | HF oficial de NVIDIA |
| Pipelines clasicos tipo pyannote | Segmentacion + clustering | variable | offline/streaming | depende del pipeline | Hugging Face / PyPI |

Las diferencias clave frente al original de NVIDIA son el formato (ONNX frente a PyTorch) y que este repo es un empaquetado comunitario sin paridad documentada. Frente a pipelines como pyannote, Sortformer no requiere etapa de clustering, a costa de fijar el maximo de hablantes. Los datos de DER comparativos estan en la model card upstream, no en este repo.

## Limitaciones y advertencias
- El modelo upstream esta disenado para streaming y un maximo de cuatro hablantes; con cinco o mas hablantes la calidad se degrada.
- La model card advierte de rendimiento degradado con voz no inglesa, audio ruidoso y datos fuera de dominio.
- Es un export comunitario: no se documenta el comando exacto de exportacion ni validacion de paridad numerica frente al checkpoint NVIDIA original.
- Los bundles FP16 no se probaron con TensorRT-RTX EP; compatibilidad TensorRT-RTX no reclamada.
- El sidecar `.onnx.data` del bundle GraphSurgeon debe permanecer junto al grafo o la carga fallara.
- Licencia NVIDIA Open Model License: revisar terminos antes de uso comercial y redistribucion; no equivale a Apache 2.0.
- Riesgo de confusion entre grabaciones con hablantes solapados o cambio de hablante frecuente; conviene monitorizar DER en tu dominio.
- No sirve para tareas de generacion de texto, ASR completo ni comprension semantica; su salida es solo diarizacion.
- Al ser diarizacion, una salida erronea propaga errores a transcripciones y actas; no usar sin revision humana en contextos sensibles.

## Enlaces
- Repositorio ONNX: https://huggingface.co/tonythethompson/diar-streaming-sortformer-4spk-v2.1-onnx
- Modelo base de NVIDIA: https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2.1
- Revision upstream referenciada: `fafaab5faa1617a0ca52d38dd3dc4bd636800d3d`
- Informe de verificacion: `verification_report.json` en el repositorio
- Bundle FP16 ModelOpt: `trt_rtx_fp16/README.md`
- Bundle FP16 GraphSurgeon: `trt_rtx_fp16_graphsurgeon/README.md`
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- DOI: 10.57967/hf/8990
