# sakurasui/Haas-ja-v1.0-sherpa-onnx-int8

## Resumen

Haas-ja-v1.0-sherpa-onnx-int8 es un paquete de reconocimiento automatico del habla (ASR) en japones distribuido como exportacion ONNX cuantizada a INT8 del modelo original third-intelligence/Haas-ja-v1.0, listo para funcionar sin modificaciones en sherpa-onnx. Se trata de una conversion no oficial de la comunidad (autor sakurasui), no avalada por Third Intelligence, que empaqueta el encoder, decoder, joiner y vocabulario en un repositorio de 0,9 GB.

El modelo subyacente es un transductor Parakeet-TDT de 615,8 M de parametros con encoder FastConformer y red de prediccion basada en Kimi Delta Attention en lugar de LSTM, entrenado sobre ReazonSpeech, YODAS y datos internos. En la evaluacion asr-ja-bench del autor original reporta un CER estricto del 6,12 %, el mejor entre los modelos abiertos que evaluaron.

Su relevancia actual radica en que permite ejecutar ASR japones de alta calidad en CPU x86_64 sin GPU: la cuantizacion MatMul INT8 del encoder consigue un CER comparable al build de 4 bits (~19,5 % frente a 19,6 % en un conjunto interno de pruebas) con una latencia mediana por segmento de 45 ms frente a 180 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor Parakeet-TDT (encoder FastConformer + red de prediccion con Kimi Delta Attention + joint network); exportado a ONNX |
| Parametros totales | 615,8 M (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo offline de contexto completo; se recomienda segmentar audio largo con VAD) |
| Tipos de cuantizacion | INT8 (MatMul, archivo unico) en el encoder; decoder y joiner en float32 |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.onnx, joiner.onnx) + tokens.txt |

## Arquitectura y entrenamiento

El modelo sigue el diseno de NVIDIA Parakeet-TDT: un encoder FastConformer (convoluciones y atencion) seguido de un decoder Token-and-Duration Transducer que predice tanto tokens como duraciones, y una joint network que combina ambos. La particularidad de Haas-ja-v1.0 es que la red de prediccion sustituye el LSTM habitual por Kimi Delta Attention, un mecanismo de atencion lineal. El paquete exportado mantiene el decoder y el joiner en float32 y cuantiza solo el encoder a INT8 mediante cuantizacion MatMul en un unico archivo, usando el pipeline de conversion de oboroge0/Haas-ja-v1.0-onnx-quantized compatible con sherpa-onnx 1.13.4+ (ruta de metadatos nemo_transducer / #tdt con estado aplanado (2, B, 20480)).

El entrenamiento del modelo original se realizo sobre ReazonSpeech, espnet/yodas y datos internos de Third Intelligence. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, composicion detallada del dataset ni si se aplico RLHF/DPO (en un modelo ASR estos ultimos no son aplicables de forma estandar). La conversion comunitaria no reentrena pesos: solo transforma y cuantiza.

## Capacidades

- Reconocimiento automatico del habla en japones, en modo offline (procesa la totalidad del audio de entrada).
- Entrada de audio de 16 kHz mono, con extraccion de caracteristicas log-mel de 128 dimensiones mediante kaldi-native-fbank.
- Transcripcion con puntuacion y simbolos, normalizable mediante NFKC.
- Vocabulario de 3.072 tokens mas el token `<blk>`.
- Ejecucion en CPU x86_64 con sherpa-onnx (probado en Windows x86_64 con 4 hilos).
- No soporta phrase boosting ni vocabulario personalizado en esta exportacion.
- No es un modelo de texto generativo: no tiene tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Transcripcion de reuniones y entrevistas en japones: el modelo procesa audio de 16 kHz mono offline; para grabaciones largas se segmenta el audio en silencios con un VAD y se decodifica cada segmento, obteniendo transcripciones con CER bajo en habla formal.
- Subtitulado de videos y directos: con una latencia mediana de 45 ms por segmento en CPU, es viable generar subtitulos casi en tiempo real sobre segmentos cortos (hasta 6 s) en equipos sin GPU.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en CPU x86_64 con sherpa-onnx, permite transcribir grandes volumenes de audio archivado en infraestructura estandar sin coste de GPU.
- Aplicaciones de escritorio y edge en japones: el paquete de 0,9 GB y la inferencia en CPU lo hacen adecuado para integrarse en herramientas locales de dictado o notas de voz.
- Analisis de contenido audiovisual japonés: transcripcion de podcasts, clases o streams para posterior indexacion y busqueda textual.
- Pipelines de accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en contenido en japones, ejecutandose en el propio dispositivo o en un servidor modesto.

## Benchmarks y rendimiento

Evaluacion interna del exportador sobre 421 segmentos VAD de cuatro videos de highlights en japones (habla informal y rapida, con musica de fondo y algo de canto). CER frente a transcripciones ciegas de referencia, tras normalizacion NFKC y eliminacion de puntuacion, espacios y simbolos. sherpa-onnx 1.13.4, AMD Ryzen 9 9950X, 4 hilos.

| Build | CER, segmentos hasta 6 s / 15 s | Latencia mediana por segmento |
|---|---:|---:|
| Este repositorio (encoder MatMul int8) | 19,5 % / 16,2 % | 45 ms |
| Build de 4 bits de oboroge0 | 19,6 % / 16,3 % | 180 ms |

El autor advierte que este es un conjunto de prueba interno pequeno (diez ventanas), no un benchmark, y que la velocidad se midio en una sola CPU. Este build no se reevaluo en asr-ja-bench. El modelo original reporta un CER estricto del 6,12 % en asr-ja-bench (cinco conjuntos de prueba publicos japoneses), el mejor de los modelos abiertos evaluados por Third Intelligence.

## Requisitos de hardware

- VRAM: no requiere GPU; pensado para inferencia en CPU. El repositorio ocupa 0,9 GB en disco (encoder.int8.onnx 839 MB, decoder.onnx 15 MB, joiner.onnx 12 MB, tokens.txt 28 KB).
- GPU recomendadas: no aplica para este export; el modelo original en PyTorch/NeMo puede ejecutarse en GPU, pero esta conversion esta orientada a CPU.
- Cabe en cualquier CPU x86_64 moderna; probado en AMD Ryzen 9 9950X con 4 hilos. No se han publicado requisitos minimos de RAM.
- Opciones de despliegue: sherpa-onnx 1.13.4+ (libreria sherpa_onnx, API OfflineRecognizer.from_transducer con model_type="nemo_transducer" y feature_dim=128). No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un modelo ASR ONNX).
- Latencia y throughput: latencia mediana de 45 ms por segmento (hasta 6 s de audio) en Ryzen 9 9950X con 4 hilos; aproximadamente 4 veces mas rapido que el build de 4 bits en CPU x86_64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modo | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haas-ja-v1.0-sherpa-onnx-int8 (este) | 615,8 M | Offline, contexto completo, requiere VAD para audio largo | CER 19,5 %/16,2 % en prueba interna; 45 ms/segmento en CPU | Apache-2.0 | Hugging Face, ONNX para sherpa-onnx |
| oboroge0/Haas-ja-v1.0-onnx-quantized (4 bits) | 615,8 M | Offline, mismo pipeline | CER 19,6 %/16,3 % en la misma prueba; 180 ms/segmento en CPU | Apache-2.0 | Hugging Face, ONNX para sherpa-onnx |
| third-intelligence/Haas-ja-v1.0 (original) | 615,8 M | Offline, NeMo/PyTorch | CER estricto 6,12 % en asr-ja-bench | Apache-2.0 | Hugging Face, pesos PyTorch/NeMo |

## Limitaciones y advertencias

- Solo offline (contexto completo): el audio largo debe dividirse en silencios (por ejemplo con un VAD) antes de decodificar.
- Las caracteristicas difieren de NeMo: sherpa-onnx calcula log-mel con kaldi-native-fbank, por lo que las transcripciones pueden diferir ligeramente del modelo original en PyTorch/NeMo aunque el CER global sea comparable.
- Sin phrase boosting: el vocabulario personalizado del modelo original no forma parte de esta exportacion.
- Conversion no oficial de la comunidad: Third Intelligence no avala este paquete; todas las limitaciones de la model card original aplican tambien.
- Solo japones: no soporta otros idiomas.
- Riesgo de errores en habla informal, rapida, con musica de fondo o canto: el CER en la prueba interna con esas condiciones sube hasta el 19,5 % (segmentos hasta 6 s).
- La evaluacion interna es pequena (421 segmentos, diez ventanas) y no sustituye a un benchmark; la velocidad se midio en una unica CPU.
- Licencia Apache-2.0: permite uso comercial, pero exige atribucion a Third Intelligence y conservar LICENSE y NOTICE.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sakurasui/Haas-ja-v1.0-sherpa-onnx-int8
- Modelo original: https://huggingface.co/third-intelligence/Haas-ja-v1.0
- Organizacion Third Intelligence: https://huggingface.co/third-intelligence
- Repositorio GitHub: https://github.com/third-intelligence/Haas-ASR
- Blog de lanzamiento: https://third-intelligence.com/ja/posts/haas-ja-v1-release
- Demo: https://third-intelligence-haas-ja-v1-0.hf.space/longform
- Pipeline de conversion de referencia: https://huggingface.co/oboroge0/Haas-ja-v1.0-onnx-quantized
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Dataset de evaluacion: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
