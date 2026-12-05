# SIXlabdesign/cctype-seaco-paraformer-zh

## Resumen

SeACo-Paraformer (Core ML) es una conversion al formato Core ML del modelo de reconocimiento automatico del habla SeACo-Paraformer desarrollado por Tongyi Lab dentro del ecosistema FunASR. Lo publica Sixlab, que lo ha adaptado para ccVox, una aplicacion nativa de dictado para macOS. Se trata de un reconocedor de mandarin no autorregresivo (Paraformer) con mecanismo SeACo de sesgo por hotwords, pensado para transcribir lo que se dicta con especial atencion a nombres propios y terminos tecnicos.

El modelo resuelve el problema de la transcripcion de voz en local sobre hardware Apple, sin depender de servicios en la nube. La conversion mantiene la arquitectura original de 50 capas en el encoder, con un decoder CIF y un encoder de hotwords basado en LSTM, y se distribuye en dos variantes de pesos: FP32 (unos 930 MB) y 8 bits con cuantizacion lineal simetrica (unos 240 MB), ambas con computo en FP32.

Es relevante ahora porque permite integrar ASR de calidad en aplicaciones de escritorio macOS con latencia baja: en mediciones del autor sobre un Apple M3, procesa frases de 4 a 8 segundos en unos 290 ms por frase, con una tasa de error de caracteres del 0,5% en chino puro y del 7,6% en habla mixta chino-ingles. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paraformer no autorregresivo con decoder CIF y sesgo SeACo por hotwords; encoder de 50 capas, decoder y HotwordEncoder LSTM, convertidos a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 3000 frames de caracteristicas (aproximadamente 3 minutos de audio); audio mas largo debe dividirse |
| Tipos de cuantizacion | FP32 (variante `original/`) y 8 bits lineal simetrica con computo FP32 (variante `8bit/`) |
| Idiomas soportados | chino (mandarin) y ingles (mezclado dentro de habla china) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlpackage`): `Encoder.mlpackage`, `Decoder.mlpackage`, `HotwordEncoder.mlpackage`, mas `tokens.json`, `seg_dict` y `am.mvn` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Paraformer: un encoder transformer de 50 capas que procesa caracteristicas fbank de Kaldi (80 bins, LFR 7/6, CMVN) y genera representaciones de 512 dimensiones junto con pesos CIF. El decoder es no autorregresivo y usa Continuous Integrate-and-Fire (umbral 1.0, cola 0.45) para alinear la salida con la duracion del audio, evitando la decodificacion secuencial token a token. Sobre esa base, el mecanismo SeACo introduce un sesgo en el decoder que incorpora embeddings de hotwords codificados por un LSTM independiente (`HotwordEncoder`), de modo que los terminos configurados como hotwords ganan probabilidad en la salida.

La extraccion de caracteristicas, el CIF y el postprocesado de texto se ejecutan fuera de los modelos Core ML; en ccVox estan implementados en Swift dentro de `ccVoxCore`. El decoder incluye la regla de fusion de FunASR y la ultima entrada de la lista de hotwords debe ser `[1]` (token `<s>`, equivalente a "sin hotword"), de forma que con solo esa entrada el resultado coincide con la decodificacion plana. No se dispone de informacion sobre el volumen de tokens, la composicion del dataset de entrenamiento original ni sobre etapas de RLHF o DPO; esos datos corresponden al modelo base publicado por Tongyi Lab y no se detallan en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla en mandarin con salida de texto en caracteres chinos.
- Manejo de habla mixta chino-ingles, con limitaciones en palabras inglesas que se fragmentan en muchos word pieces.
- Soporte de hotwords para mejorar la precision en nombres propios, identificadores y terminos tecnicos.
- Decodificacion no autorregresiva, lo que reduce la latencia frente a modelos autoregresivos equivalentes.
- Procesamiento de audio de hasta aproximadamente 3 minutos por inferencia (3000 frames de caracteristicas).
- Ejecucion local en macOS mediante Core ML, con recomendacion de `MLComputeUnits.cpuOnly` para evitar recompilaciones del grafo en GPU ante formas de entrada variables.
- No incluye puntuacion: esta se obtiene de un modelo complementario separado (`ccvox-ct-punc-zh`).
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Dictado en aplicaciones de escritorio macOS: el modelo se integra en ccVox para transcribir voz a texto en local, con latencia de unos 290 ms por frase de 4 a 8 segundos en un Apple M3 y sin enviar audio a la nube.
- Transcripcion de reuniones y notas de voz en mandarin: con ventana de hasta 3 minutos por inferencia, permite procesar intervenciones completas y dividir el audio en segmentos para grabaciones mas largas.
- Reconocimiento de nombres y terminos tecnicos en entornos profesionales: el sesgo SeACo con hotwords permite cargar listas de nombres de personas, productos o identificadores para reducir errores en jerga especifica.
- Subtitulado o indexacion de contenido en chino: la salida de texto por caracteres y la velocidad de inferencia permiten generar transcripciones para busqueda o archivo en pipelines por lotes.
- Asistentes de voz locales para macOS: al ejecutarse con Core ML sobre CPU, puede formar parte de aplicaciones que requieren privacidad y funcionamiento sin conexion.
- Prototipado de interfaces de voz en investigacion: la disponibilidad de scripts de conversion (`convert.py`, `quantize.py`, `verify.py`, `package.py`) en el repositorio ccVox facilita experimentar con variantes de cuantizacion y comparar con FunASR.
- Evaluacion de ASR en habla bilingue chino-ingles: util para medir el comportamiento del modelo en escenarios de code-switching, aunque para nombres ingleses conviene valorar alternativas como `ccvox-qwen3-asr-0.6b`.

## Benchmarks y rendimiento

El autor publica mediciones propias sobre 10 frases dictadas en chino y 10 en chino-ingles mixto, con un solo hablante, en un Apple M3 y usando el vocabulario como hotwords. Con solo 10 frases, un caracter de diferencia altera la tasa de error en aproximadamente 0,8 puntos, por lo que los resultados deben interpretarse con cautela.

| Variante | Chino, CER | Mixto, CER | Tiempo por frase (4-8 s de audio) |
|---|---|---|---|
| `original/` (FP32) | 0,5% | 7,6% | 290 ms |
| `8bit/` | 0,5% | 7,6% | 290 ms |

No se han publicado resultados de benchmarks estandar (por ejemplo MMLU, HumanEval o GSM8K, no aplicables a ASR) ni comparaciones con otros modelos ASR en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 930 MB para la variante FP32 y unos 240 MB para la variante de 8 bits, solo para los pesos; el consumo real depende del runtime y de las caracteristicas intermedias.
- Hardware objetivo: equipos Apple con soporte Core ML; las mediciones del autor se realizaron en un Apple M3.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, ya que el formato es Core ML para macOS y no se distribuyen pesos en safetensors ni GGUF.
- Cabe en equipos de consumo Apple: si, tanto la variante FP32 como la de 8 bits.
- Opciones de despliegue: Core ML en macOS, con recomendacion de `MLComputeUnits.cpuOnly`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: unos 290 ms por frase de 4 a 8 segundos en Apple M3 segun el autor; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto o duracion | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SeACo-Paraformer (Core ML), este repositorio | no disponible | hasta 3000 frames (aprox. 3 min) | zh, en | Apache 2.0 | Core ML |
| SeACo-Paraformer original (iic/speech_seaco_paraformer_large_asr_nat-zh-cn-16k-common-vocab8404-pytorch) | no disponible | no disponible | zh, en | Apache 2.0 (segun modelo base) | PyTorch |
| ccvox-qwen3-asr-0.6b | 0,6 mil millones (segun nombre) | no disponible | no disponible | no disponible | no disponible |
| ccvox-ct-punc-zh | no disponible | no disponible | zh | no disponible | no disponible |

La comparativa se limita a los modelos mencionados en la informacion disponible; no se dispone de datos de rendimiento comparables entre ellos salvo la indicacion del autor de que `ccvox-qwen3-asr-0.6b` es preferible para habla mixta con nombres ingleses.

## Limitaciones y advertencias

- El habla mixta chino-ingles presenta una tasa de error notablemente superior (7,6% CER en las pruebas del autor) que el chino puro (0,5% CER).
- Las palabras inglesas se fragmentan en numerosos word pieces (por ejemplo, Claude se convierte en c@@ la@@ u@@ de), lo que impide que los hotwords alineados por silaba las corrijan; el autor recomienda otro modelo para ese caso.
- El audio debe dividirse en segmentos de como maximo unos 3 minutos (3000 frames de caracteristicas).
- La variante de 8 bits puede producir diferencias puntuales en habla rapida mixta chino-ingles respecto a FunASR.
- En FP16 el encoder de 50 capas se desborda, por lo que el computo debe mantenerse en FP32.
- No incluye puntuacion; requiere un modelo complementario para anadirla.
- Las metricas publicadas proceden de solo 10 frases por categoria y un unico hablante, por lo que su robustez estadistica es limitada.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones con hablantes diversos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es obra de Tongyi Lab y este repositorio solo realiza la conversion; conviene revisar las condiciones del modelo original.
- El despliegue esta restringido al ecosistema Core ML de Apple; no hay pesos en otros formatos en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SIXlabdesign/cctype-seaco-paraformer-zh
- Modelo base en ModelScope: https://modelscope.cn/models/iic/speech_seaco_paraformer_large_asr_nat-zh-cn-16k-common-vocab8404-pytorch
- Modelo complementario de puntuacion: https://huggingface.co/SIXlabdesign/ccvox-ct-punc-zh
- Alternativa para habla mixta con nombres ingleses: https://huggingface.co/SIXlabdesign/ccvox-qwen3-asr-0.6b
- Scripts de conversion: repositorio ccVox, carpeta `Tools/paraformer` (`convert.py`, `quantize.py`, `verify.py`, `package.py`); no se proporciona URL directa en la informacion disponible.
