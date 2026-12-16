# Xylolabs/distil-large-v3.5-QC

## Resumen

`Xylolabs/distil-large-v3.5-QC` es una distribucion cuantizada en formato QNN context binary del modelo de reconocimiento automatico del habla `distil-whisper/distil-large-v3.5`, publicada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm mediante `onnxruntime-qnn`. El modelo base es una version destilada de Whisper large-v3.5 con un encoder de 32 capas y un decoder de 2 capas, orientada a transcripcion de audio en ingles con ventanas mel de 30 segundos.

La relevancia de esta publicacion radica en que empaqueta los binarios precompilados para el Hexagon Tensor Processor (HTP v68 en el caso de la placa de referencia QCS6490 DragonWing), de modo que el desarrollador no necesita compilar el grafo ONNX ni calibrar la cuantizacion W8A16 en el dispositivo. El repositorio ocupa 1.3 GB e incluye un script de inferencia (`run_whisper_qc.py`) que descarga el modelo y transcribe un WAV indicando el idioma.

Se trata de un proyecto comunitario independiente, sin afiliacion ni patrocinio de Qualcomm, con licencia MIT heredada del modelo base. Su interes practico esta en el despliegue de ASR en dispositivos edge con aceleracion NPU, donde el consumo energetico y la latencia importan mas que la precision absoluta de un large-v3 sin destilar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper destilado (encoder transformer de 32 capas + decoder de 2 capas), ventana mel de 30 s |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por segmento (no disponible el numero de tokens) |
| Tipos de cuantizacion | W8A16 (pesos int8, activaciones 16 bits) compilado a QNN context binary |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX / QNN context binary para `onnxruntime-qnn` (tamano de repo 1.3 GB) |

## Arquitectura y entrenamiento

El modelo es una destilacion de Whisper large-v3.5 realizada por el proyecto Distil-Whisper. Conserva el encoder completo de 32 capas del modelo original y reduce el decoder a 2 capas, lo que recorta de forma sustancial el coste computacional en la fase autoregresiva de decodificacion de tokens. La entrada es un espectrograma mel de 30 segundos, coherente con el formato estandar de Whisper.

Sobre ese modelo base, Xylolabs aplica una cuantizacion W8A16 y exporta el grafo a ONNX, compilando despues los context binaries especificos para la NPU Hexagon (HTP v68, modo `burst`). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de destilacion ni si hubo etapas de ajuste fino con RLHF o DPO; esos datos corresponden a la model card de `distil-whisper/distil-large-v3.5`, que no se reproduce aqui.

## Capacidades

- Reconocimiento automatico del habla en ingles sobre audio de hasta 30 segundos por ventana mel.
- Transcripcion de audio con marcas de tiempo por segmento, segun el pipeline `automatic-speech-recognition` de Whisper.
- Ejecucion acelerada en NPU Hexagon de Qualcomm via `onnxruntime-qnn`, sin necesidad de compilar el modelo en el dispositivo.
- Inferencia en modo `burst` sobre HTP v68, pensada para dispositivos con presupuesto termico y energetico limitado.
- No soporta otros idiomas distintos del ingles segun los metadatos del repositorio.
- No se documentan capacidades de traduccion, deteccion de idioma, tool calling ni agentes; el modelo es exclusivamente ASR.

## Casos de uso

- Transcripcion en tiempo casi real en dispositivos edge: con un factor de tiempo real de 0.6223 sobre QCS6490, el modelo procesa audio mas rapido que la reproduccion, lo que permite transcripcion continua por streaming en equipos embebidos.
- Asistentes de voz locales sin conexion: al ejecutarse en la NPU del SoC, la transcripcion no requiere enviar audio a la nube, lo que reduce latencia y evita problemas de privacidad en aplicaciones de dictado o control por voz.
- Subtitulado de grabaciones en ingles en camaras, grabadoras o equipos industriales: el pipeline ASR con marcas de tiempo permite generar subtitulos sin depender de un servidor externo.
- Procesamiento por lotes de llamadas o reuniones en ingles en un gateway edge: el throughput de 46.53 tokens por segundo en decodificacion permite encolar varios ficheros de audio en un dispositivo con NPU.
- Integracion en sistemas de atencion al cliente telefonicos en el borde de la red: la transcripcion local alimenta un modulo de analisis posterior sin exponer el audio bruto.
- Prototipado de aplicaciones de accesibilidad (dictado para personas con movilidad reducida) sobre placas QCS6490 DragonWing o similares con Hexagon HTP v68.
- Evaluacion comparativa de cuantizacion W8A16 frente al modelo en fp32 en tareas de ASR, usando el script `run_whisper_qc.py` como referencia reproducible.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden a la placa QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder + Decoder (30 s) | QCS6490 DragonWing | W8A16 | 1.11 GB | 5499.7 ms encoder / 46.53 tokens por segundo en decoder | factor de tiempo real 0.6223 |

No se han publicado en la informacion disponible resultados de benchmarks tipo WER, MMLU o similares frente al modelo base sin cuantizar.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (placa de referencia QCS6490 DragonWing); el repositorio esta compilado especificamente para esa generacion de HTP.
- Tamano del binario de encoder + decoder: 1.11 GB en W8A16; el repositorio completo ocupa 1.3 GB.
- No cabe en GPU consumer convencionales en el sentido habitual: el formato QNN context binary no es ejecutable en CUDA ni en CPU generica; requiere el runtime `onnxruntime-qnn` y hardware Hexagon compatible.
- Despliegue mediante `onnxruntime` + `onnxruntime-qnn` + `numpy`, `soundfile`, `tokenizers` y `huggingface-hub`, segun el script `run_whisper_qc.py` incluido.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia medida: 5499.7 ms para el encoder sobre una ventana de 30 s y 46.53 tokens por segundo en el decoder, con un factor de tiempo real de 0.6223.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/distil-large-v3.5-QC | no disponible (encoder 32 capas, decoder 2 capas) | 30 s de audio | en | MIT | ONNX / QNN para Hexagon |
| distil-whisper/distil-large-v3.5 | no disponible | 30 s de audio | en | MIT | safetensors / Transformers |
| openai/whisper-large-v3 | no disponible | 30 s de audio | multilingue | MIT | safetensors / Transformers |
| openai/whisper-large-v3-turbo | no disponible | 30 s de audio | multilingue | MIT | safetensors / Transformers |

La diferencia principal frente al modelo base es el formato y el backend de ejecucion (QNN context binary para Hexagon frente a safetensors para Transformers) y la precision W8A16. Frente a Whisper large-v3 y large-v3-turbo, este modelo sacrifica cobertura multilingue y algo de precision a cambio de un decoder de 2 capas y ejecucion en NPU.

## Limitaciones y advertencias

- Solo soporta ingles; no debe usarse para transcripcion en castellano ni en otros idiomas.
- La cuantizacion W8A16 puede degradar la calidad de transcripcion respecto al modelo en fp32; no se publican cifras de WER que permitan cuantificar la perdida.
- El binario esta compilado para HTP v68 (QCS6490 DragonWing); no es portable a otras generaciones de Hexagon sin recompilacion.
- No es ejecutable en GPU NVIDIA, CPU generica ni en el stack estandar de Transformers; requiere `onnxruntime-qnn`.
- Riesgo de alucinacion tipico de Whisper en silencios, ruido de fondo o audio muy corto; conviene aplicar deteccion de voz y filtros de segmentos vacios.
- Licencia MIT heredada del modelo base; se recomienda revisar el fichero `NOTICE` del repositorio para atribuciones.
- Proyecto comunitario sin afiliacion con Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/distil-large-v3.5-QC
- Modelo base: https://huggingface.co/distil-whisper/distil-large-v3.5
- Revision del modelo base referenciada: https://huggingface.co/distil-whisper/distil-large-v3.5/tree/728a7691f3ff1d3d971528d3203a6e9559165d41
- Benchmarks del repositorio: BENCHMARKS.md (en el propio repositorio de Hugging Face)
- Aviso de licencias y atribuciones: NOTICE (en el propio repositorio de Hugging Face)
- Script de inferencia: `run_whisper_qc.py` (incluido en el repositorio)
