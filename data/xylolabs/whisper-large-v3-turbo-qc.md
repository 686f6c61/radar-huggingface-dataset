# Xylolabs/whisper-large-v3-turbo-QC

## Resumen

whisper-large-v3-turbo-QC es una version cuantizada del modelo de reconocimiento automatico del habla openai/whisper-large-v3-turbo, publicada por el usuario Xylolabs. No se distribuye como pesos en formato safetensors o GGUF, sino como binarios de contexto QNN (Qualcomm Neural Network) empaquetados para ONNX Runtime con el ejecutor QNN, disenados para ejecutarse sobre la NPU Hexagon de Qualcomm. La cuantizacion aplicada es W8A16 (pesos en 8 bits, activaciones en 16 bits) tanto en el codificador de 32 capas como en el decodificador de 4 capas, con LayerNorm y GELU ejecutados como operaciones nativas de la NPU.

El modelo hereda la arquitectura Whisper turbo de OpenAI: un transformer encoder-decoder de tipo secuencia-a-secuencia para transcripcion (y tareas relacionadas como traduccion) sobre ventanas de audio de 30 segundos representadas como espectrogramas log-mel. La relevancia de esta publicacion radica en que permite inferencia de ASR de calidad cercana a FP32 en hardware de borde con NPU Hexagon (por ejemplo, QCS6490 DragonWing) sin GPU dedicada, con un error practicamente identico al de la version en coma flotante y un tamano de binario de alrededor de 1,09 GB.

El repositorio ocupa 2,4 GB, tiene licencia MIT (heredada del modelo base) y, segun los tags de la model card, declara soporte multilingue con enfasis en ingles y coreano. Las mediciones publicadas por el autor reportan WER de 2,39 % en ingles (207 clips de LibriSpeech) y CER de 3,12 % en coreano (100 clips de FLEURS), frente a 2,28 % y 3,06 % respectivamente en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de Whisper (32 capas de encoder, 4 capas de decoder), exportado a ONNX Runtime QNN para NPU Hexagon |
| Parametros totales | No disponible (el repo indica ~1.090,9 MB de binario W8A16); el modelo base whisper-large-v3-turbo ronda 809 M de parametros en FP32 segun la documentacion de OpenAI, aunque la cifra exacta no figura en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por segmento (espectrograma log-mel estandar de Whisper); la longitud en tokens no se indica en la informacion disponible |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) en encoder y decoder; binarios de contexto QNN de 1.090,9 MB |
| Idiomas soportados | Multilingue; tags explicitos: en (ingles) y ko (coreano) |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN empaquetados para ONNX Runtime (onnxruntime-qnn); sin safetensors ni GGUF publicados en esta informacion |
| Biblioteca | onnxruntime (variante onnxruntime-qnn) |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68, modo `burst`), probado en QCS6490 DragonWing |
| Tamano del repositorio | 2,4 GB |
| Revision del modelo base | 41f01f3fe87f de openai/whisper-large-v3-turbo |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base whisper-large-v3-turbo, un transformer encoder-decoder de reconocimiento de voz de OpenAI. El encoder procesa espectrogramas log-mel de ventanas de 30 segundos y el decoder autoregresivo genera tokens de transcripcion. En esta publicacion los pesos se han cuantizado a W8A16 y se han empaquetado como binarios de contexto QNN para su ejecucion en la NPU Hexagon (HTP v68) a traves de ONNX Runtime QNN. Segun la model card, se preservan LayerNorm y GELU como operaciones nativas de la NPU en el encoder, lo que sugiere un flujo de cuantizacion orientado a compatibilidad con el compilador QNN.

No se proporcionan detalles sobre el proceso de entrenamiento original (tokens de audio, composicion del corpus, uso de RLHF/DPO), ya que esta ficha hereda el entrenamiento de whisper-large-v3-turbo y no se documenta informacion adicional al respecto en la model card. El modelo base reviste la caracteristica "turbo" de Whisper, que en la documentacion oficial de OpenAI corresponde a un decoder recortado a 4 capas frente a las 32 del large-v3 completo, buscando menor latencia de decodificacion. La informacion proporcionada solo confirma la estructura 32/4 capas y la cuantizacion W8A16, sin mas detalles sobre el entrenamiento.

## Capacidades

- Reconocimiento automatico del habla (ASR): transcripcion de audio a texto, incluyendo tareas heredadas del pipeline de Whisper (transcripcion, traduccion integrada y deteccion de idioma) en la medida que las soporte el modelo base.
- Procesamiento multilingue: la model card declara soporte multilingue con tags especificos para ingles y coreano, y benchmarks publicados para ambos idiomas.
- Ejecucion en NPU Hexagon: la cuantizacion W8A16 y los binarios QNN permiten inferencia en hardware de Qualcomm sin GPU dedicada.
- Inferencia con ONNX Runtime: soporte mediante el proveedor `onnxruntime-qnn`, con un script de ejecucion `run_whisper_qc.py` incluido para uso inmediato.
- Decodificacion autoregresiva del decoder con velocidad medida de 27,24 tokens/s en QCS6490 DragonWing con AR=1.
- Funcionamiento sobre ventanas de audio de 30 s con un factor de tiempo real (RTF) de 0,105 en el hardware de referencia, lo que implica transcripcion mas rapida que la reproduccion en tiempo real.
- No se documenta soporte de vision, audio-audio, tool calling, function calling, agentes ni modo de razonamiento prolongado; estas capacidades no son propias de un modelo ASR como Whisper.

## Casos de uso

- Transcripcion en dispositivos de borde sin GPU: en un dispositivo con SoC Qualcomm como el QCS6490, el modelo permite transcribir audio localmente con un RTF de 0,105 y un pico de memoria de 256 MB, lo que lo hace apto para camaras, grabadoras o dispositivos IoT con NPU Hexagon y restricciones termicas de ~56 °C.
- Notas de reunion o dictado con privacidad estricta: al ejecutarse en la NPU local, el audio no sale del dispositivo; la ventana de 30 s cubre segmentos tipicos de conversacion, y la precision W8A16 mantiene un WER de 2,39 % en ingles frente a 2,28 % en FP32.
- Subtitulado y transcripcion para contenido en ingles y coreano: los benchmarks publicados cubren LibriSpeech (ingles) y FLEURS (coreano), por lo que el modelo puede usarse en flujos de generacion de subtitulos o transcripcion de videos para esos mercados con calidad medida.
- Asistentes de voz en automocion o domotica industrial: la integracion mediante ONNX Runtime QNN permite incrustar la inferencia en el firmware de un sistema empotrado con NPU Hexagon y un presupuesto de memoria de 256 MB de RSS.
- Evaluacion y prototipado de aceleraciones en NPU: el repositorio incluye el script `run_whisper_qc.py` y la model card enlaza a `XylolabsInc/npu-benchmarks`, lo que facilita reproducir el rendimiento en modo `burst` y comparar con FP32 en el mismo dispositivo.
- Pipeline de transcripcion por lotes en hardware de bajo consumo: con 30 s de audio por ventana y decodificacion a 27,24 tokens/s, se puede procesar grabaciones largas troceando en segmentos de 30 s y obteniendo transcripciones con eficiencia energetica adecuada para despliegues sin servidor.
- Traduccion de voz a texto en ingles o coreano: heredando la tarea de traduccion de Whisper, puede usarse para generar subtitulos en ingles de audio en coreano (y viceversa) en el mismo dispositivo, aunque esta capacidad especifica no ha sido medida en los benchmarks publicados.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ventana log-mel de 30 s):

| Hardware | Precision | Binario | Encoder (30 s) | Decoder (AR=1, tokens/s) | RTF 30 s | RSS / Temp |
|---|---|---:|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A16 | 1.090,9 MB | 1.480 ms | 27,24 | 0,105 | 256 MB / 56,2 °C |

| Tasa de error | Estos ficheros | FP32 |
|---|---:|---:|
| WER en ingles, 207 clips de LibriSpeech | 2,39 % | 2,28 % |
| CER en coreano, 100 clips de FLEURS | 3,12 % | 3,06 % |

No hay en la informacion proporcionada resultados de benchmarks comparativos con otros modelos ASR como MMLU, HumanEval o GSM8K, que tampoco aplican a un modelo de reconocimiento del habla. Las tasas WER/CER y las metricas de latencia y throughput anteriores son los unicos datos cuantitativos disponibles. El autor indica que se deben usar encoder y decoder de la misma revision, y remite a `BENCHMARKS.md` para mas mediciones.

## Requisitos de hardware

- NPU Qualcomm Hexagon obligatoria para el despliegue previsto: binarios QNN para QNN/QNN-EP en ONNX Runtime; no se garantiza ejecucion en CPU, GPU NVIDIA o Apple Silicon con estos mismos ficheros.
- Hardware validado: QCS6490 DragonWing con Hexagon HTP v68 en modo `burst`; no hay datos de otros SoC en la informacion disponible.
- Memoria: binario de 1.090,9 MB y RSS reportado de 256 MB durante la inferencia; temperatura estable de 56,2 °C en el dispositivo de prueba.
- Latencia: encoder 1.480 ms para 30 s de audio; decoder a 27,24 tokens/s con AR=1; RTF global de 0,105 (mas rapido que tiempo real).
- Capacidad para GPU de consumo: no disponible en la informacion; los ficheros QNN no estan pensados para RTX, A100, H100 ni similares.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn` (requiere instalar `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1` y `huggingface-hub`), usando el script `run_whisper_qc.py` incluido en el repo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a binarios QNN.
- Proceso de arranque recomendado por el autor: descargar con `hf download Xylolabs/whisper-large-v3-turbo-QC --local-dir whisper-qc` y ejecutar `python3 whisper-qc/run_whisper_qc.py --wav sample.wav --language en`.

## Comparativa con modelos similares

| Modelo | Tipo/formato | Parametros | Contexto | Precision/rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/whisper-large-v3-turbo-QC | Binarios QNN W8A16 para ONNX Runtime QNN, NPU Hexagon | No disponible en la card (base whisper-large-v3-turbo) | Ventana 30 s | WER 2,39 % en LibriSpeech (207 clips); CER 3,12 % en FLEURS coreano; RTF 0,105 en QCS6490 | MIT | Hugging Face, 145 descargas; script `run_whisper_qc.py` |
| openai/whisper-large-v3-turbo (modelo base) | Pesos safetensors/transformers, FP32 | Aproximadamente 809 M (dato de la documentacion publica de OpenAI, no confirmado en la informacion proporcionada) | Ventana 30 s | Referencia FP32: WER 2,28 % y CER 3,06 % | MIT | Hugging Face y libreria `transformers`; ejecucion en GPU/CPU |
| openai/whisper-large-v3 | Pesos safetensors/transformers, FP32 | No disponible en la informacion | Ventana 30 s | No disponible en la informacion | MIT | Hugging Face |
| Otras variantes cuantizadas de Whisper para NPU/CPU | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa realizada con datos en la informacion proporcionada es frente al modelo base en FP32, con diferencias de 0,11 puntos de WER en ingles y 0,06 puntos de CER en coreano. No hay datos comparativos con otros modelos ASR de la misma categoria en la model card.

## Limitaciones y advertencias

- Cuantizacion W8A16: introduce una perdida ligera pero medible de precision (WER 2,39 % frente a 2,28 % y CER 3,12 % frente a 3,06 %). Cualquier uso que requiera maxima fidelidad deberia validar sobre el dominio concreto.
- Dependencia dura de hardware: los binarios son especificos para QNN/NPU Hexagon HTP v68; no hay formatos alternativos (GGUF, safetensors, ONNX generico) publicados en la informacion disponible, lo que dificulta su uso fuera de plataformas Qualcomm.
- Debe usarse encoder y decoder de la misma revision; mezclar revisiones no esta soportado segun la model card.
- Ventana de 30 s por segmento: audio mas largo requiere trocear y concatenar; no hay informacion sobre mecanismos de contexto extendido en esta publicacion.
- Idiomas: los benchmarks publicados solo cubren ingles y coreano; aunque el tag es `multilingual`, no hay evidencia cuantitativa de calidad en otros idiomas.
- Sesgos y alucinaciones: no se documentan evaluaciones de sesgo ni de alucinacion en la model card; como todo modelo Whisper, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o con silencios, por lo que se recomienda validacion en produccion.
- Licencia MIT heredada del modelo base, que permite uso comercial y modificaciones; no obstante, el proyecto es una iniciativa comunitaria independiente no afiliada ni patrocinada por Qualcomm, y `Qualcomm`, `Dragonwing` y `Hexagon` son marcas registradas de Qualcomm Incorporated.
- Repositorio con 145 descargas y 0 likes en la fecha de actualizacion: adopcion y soporte comunitario muy limitados, sin garantia de mantenimiento a largo plazo.
- Revision fijada a `41f01f3fe87f` del modelo base: futuras cambios en el repositorio podrian romper compatibilidad con el script de ejecucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-QC
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo (revision citada: https://huggingface.co/openai/whisper-large-v3-turbo/tree/41f01f3fe87f28c78e2fbf8b568835947dd65ed9)
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/whisper-large-v3-turbo-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Recursos visuales del repositorio del autor: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Fichero de benchmarks (referenciado en la card, sin URL completa): `BENCHMARKS.md`
- Fichero NOTICE (referenciado en la card, sin URL completa): `NOTICE`
- Script de ejecucion (referenciado en la card, sin URL completa): `run_whisper_qc.py`
