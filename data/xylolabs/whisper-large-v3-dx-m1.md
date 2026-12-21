# Xylolabs/whisper-large-v3-DX-M1

## Resumen

whisper-large-v3-DX-M1 es una version cuantizada a INT8 de openai/whisper-large-v3, el modelo de reconocimiento automatico del habla de OpenAI, publicada por Xylolabs para ejecutarse en la NPU DEEPX DX-M1 mediante grafos DXNN y el runtime dx-open-runtime. No se trata de un modelo nuevo, sino de un artefacto de despliegue: el encoder, las proyecciones del decoder y la cabeza de vocabulario se ejecutan en la NPU, mientras que el host se encarga del log-mel, las LayerNorm, la atencion del decoder y la decodificacion greedy.

El modelo esta pensado para inferencia en el borde (edge) sobre hardware especializado de bajo consumo, con un peso de repositorio de 2,1 GB y un uso de memoria de dispositivo de 1920,2 MB repartidos en 237 grafos. Su relevancia radica en que permite ejecutar un modelo ASR de gran tamano en una NPU embebida con una tasa de error por palabra (WER) de 2,84% en 100 clips de LibriSpeech test-clean, ligeramente mejor que la referencia PyTorch FP32 (3,06%) segun los datos del autor.

La model card es muy escueta: no documenta la arquitectura interna, el proceso de cuantizacion ni el conjunto de entrenamiento mas alla de la relacion con el modelo base. Los datos disponibles se limitan a especificaciones de despliegue, uso y benchmarks de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer, modelo base openai/whisper-large-v3); no se detalla la configuracion exacta en la model card |
| Parametros totales | no disponible (el modelo base whisper-large-v3 tiene ~1.550 M, dato no explicito en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; admite audio de hasta 30 s a 16 kHz mono |
| Tipos de cuantizacion | INT8 (grafos DXNN) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 (heredada de openai/whisper-large-v3) |
| Formato de pesos | Grafos DXNN para NPU DX-M1, empaquetados en el repositorio (2,1 GB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto deriva de openai/whisper-large-v3 (commit 06f233fe06e7), un modelo encoder-decoder transformer para reconocimiento automatico del habla. En esta version, el encoder, las proyecciones del decoder y la cabeza de vocabulario se compilan como grafos DXNN en INT8 para la NPU DX-M1, mientras que el host ejecuta el preprocesado log-mel, las LayerNorm, la atencion del decoder y la decodificacion greedy. La model card no detalla el metodo de cuantizacion (calibracion, granularidad por canal o por tensor) ni los datos de entrenamiento o ajuste del modelo original.

No se documenta ningun proceso de RLHF, DPO ni entrenamiento adicional; el modelo es una conversion de despliegue del checkpoint original. El autor indica que el numero de tokens generados en el clip de benchmark coincide con el de la version PyTorch FP32, lo que sugiere que la cuantizacion no altera la longitud de la salida en ese caso concreto.

## Capacidades

- Reconocimiento automatico del habla en ingles para audio de hasta 30 s, 16 kHz, mono.
- Transcripcion sin marcas de tiempo (la model card indica "English without timestamps").
- Inferencia acelerada en NPU DEEPX DX-M1 mediante grafos DXNN y el runtime dx-open-runtime.
- Ejecucion hibrida: parte del grafo en NPU y parte en CPU host.
- Decodificacion greedy en el host.
- No se documentan capacidades de traduccion, deteccion de idioma, tool calling, agentes, vision, audio bidireccional ni modo de razonamiento.

## Casos de uso

- Transcripcion de voz en dispositivos embebidos: el modelo cabe en 1920,2 MB de memoria de dispositivo en una NPU DX-M1, lo que permite transcribir audio localmente sin depender de la nube en equipos con restricciones de consumo.
- Subtitulado o dictado en tiempo casi real: con un RTF de 0,4070 sobre un clip de 11,065 s (4,504 s de procesamiento), es adecuado para aplicaciones de dictado o notas de voz donde no se exige transcripcion instantanea pero si baja latencia.
- Procesado por lotes en el borde: el binario C++ `whisper_dx` acepta ficheros de audio y escribe `ids.txt` y `timing.json`, lo que facilita integrarlo en pipelines de transcripcion masiva en dispositivos locales.
- Asistentes de voz locales en ingles: al ejecutarse sobre hardware dedicado y no requerir GPU, puede integrarse en asistentes de escritorio o industriales que necesitan privacidad de datos.
- Evaluacion de calidad ASR en hardware DEEPX: el artefacto incluye benchmarks reproducibles (WER 2,84% en 100 clips de LibriSpeech test-clean) utiles para validar despliegues en NPU.
- Prototipado de pipelines ASR con runtime dx-open-runtime: el ejemplo de compilacion con `g++ -O3 -std=c++20` y la integracion con `WhisperTokenizer` de Transformers permiten construir pruebas de extremo a extremo en Linux.
- Analisis de audio en entornos con CPU limitada: al descargar el encoder, las proyecciones y la cabeza de vocabulario en la NPU, libera carga de CPU en sistemas como el Ryzen 5 9600X usado en el benchmark.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (DX-M1 M.2, PCIe 3.0 x4, firmware 2.7.6, Ryzen 5 9600X, `dxm1-open 3.2.2`; mediana de 10 ejecuciones sobre el clip de 11,065 s `6930-75918-0004` de LibriSpeech test-clean y WER sobre 100 clips adicionales, 2.186 palabras):

| Metrica | Valor |
|---|---|
| Tiempo del clip de 11,065 s | 4,504 s (RTF 0,4070) |
| Tiempo del encoder | 2,682 s |
| Memoria de dispositivo | 1920,2 MB (237 grafos) |
| Tokens del clip de benchmark | igual que PyTorch FP32 |
| WER, 100 clips test-clean | 2,84% (PyTorch FP32: 3,06%) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo es un ASR y no un modelo de lenguaje general.

## Requisitos de hardware

- NPU DEEPX DX-M1 (modulo M.2, PCIe 3.0 x4, firmware 2.7.6) con driver `dxm1-open` y runtime `dx-open-runtime` (version `dxm1-open 3.2.2` en el benchmark).
- Memoria de dispositivo: 1920,2 MB para los 237 grafos DXNN.
- CPU host: el benchmark usa un Ryzen 5 9600X; la model card no fija minimos, pero el host ejecuta log-mel, LayerNorm, atencion del decoder y decodificacion greedy.
- Memoria DMA: con `WHISPER_MODE=fast` se reservan aproximadamente 24 MiB de DMA, sujeto a `ulimit -l`.
- No cabe en GPU consumer ni en GPU de datacenter: no es un formato GGUF ni safetensors ejecutable en CUDA; requiere la NPU DX-M1.
- Opciones de despliegue: binario C++20 `whisper_dx` compilado con `g++ -O3 -std=c++20 -march=native -fopenmp` sobre Linux con `dxm1-open`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Preprocesado: `ffmpeg -i speech.wav -ac 1 -ar 16000 -f f32le speech.f32`.
- Latencia y throughput: RTF 0,4070 en el clip de 11,065 s; encoder en 2,682 s; no se proporcionan cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-DX-M1 | no disponible (~1.550 M en el base) | hasta 30 s, 16 kHz mono | WER 2,84% en 100 clips test-clean (benchmark del autor) | Apache 2.0 | Hugging Face, requiere NPU DEEPX DX-M1 |
| openai/whisper-large-v3 | ~1.550 M (dato no explicito en la ficha) | hasta 30 s, 16 kHz mono | PyTorch FP32: WER 3,06% en los mismos 100 clips | Apache 2.0 | Hugging Face, ejecutable en GPU/CPU |
| whisper-large-v3-turbo | no disponible | hasta 30 s | no disponible | Apache 2.0 | Hugging Face, ejecutable en GPU/CPU |

La comparativa se limita al modelo base y a la variante turbo de la familia Whisper; no se dispone de datos de rendimiento de otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta traduccion ni deteccion de idioma.
- Salida sin marcas de tiempo, lo que limita casos de uso que requieran alineamiento temporal.
- Audio limitado a 30 s, 16 kHz, mono; clips mas largos deben segmentarse externamente.
- La cuantizacion INT8 puede introducir degradaciones en dominios distintos al benchmark (LibriSpeech test-clean); el WER de 2,84% corresponde a ese corpus concreto.
- Riesgo de alucinacion propio de los modelos Whisper en audio ruidoso, silencios o dominios no vistos; la model card no aporta evaluaciones fuera de test-clean.
- Dependencia estricta de hardware DEEPX DX-M1, firmware 2.7.6 y runtime `dxm1-open`; no es portable a otras plataformas sin reconversion.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y se recomienda revisar el fichero NOTICE del repositorio.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.
- No se documenta el metodo de cuantizacion ni la calibracion, lo que dificulta reproducir el proceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-DX-M1
- Modelo base: https://huggingface.co/openai/whisper-large-v3/tree/06f233fe06e710322aca913c1bc4249a0d71fce1
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de referencia del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa en la informacion disponible)
- Licencia: LICENSE (referenciado en la model card, sin URL directa en la informacion disponible)
- Aviso legal: NOTICE (referenciado en la model card, sin URL directa en la informacion disponible)
