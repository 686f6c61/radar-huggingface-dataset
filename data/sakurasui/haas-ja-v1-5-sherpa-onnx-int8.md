# sakurasui/Haas-ja-v1.5-sherpa-onnx-int8

## Resumen

Haas-ja-v1.5-sherpa-onnx-int8 es una conversion no oficial a ONNX con cuantizacion INT8 del modelo de reconocimiento automatico del habla en japones Haas-ja-v1.5, desarrollado por Third Intelligence. La conversion la mantiene el usuario de Hugging Face sakurasui y esta pensada para inferencia en CPU con la libreria sherpa-onnx sin modificaciones, lo que permite ejecutar un modelo de 629 millones de parametros en equipos x86_64 sin GPU.

El modelo original es un encoder FastConformer con decoder Token-and-Duration Transducer (TDT) cuya red de prediccion emplea Kimi Delta Attention. Segun la model card del autor original, alcanza un CER estricto ponderado del 5,11 % en asr-ja-bench v2.0 (frente al 6,00 % de la version 1.0), con una mejora notable en puntuacion (F1 de 44,8 a 81,2) y mayor robustez frente a ruido.

La relevancia de este paquete concreto radica en que reduce el encoder a un unico fichero ONNX cuantizado a INT8 de 839 MB y expone la misma interfaz que la version 1.0, por lo que actua como reemplazo directo en pipelines existentes de sherpa-onnx. Es un artefacto de comunidad, no respaldado por Third Intelligence.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + Token-and-Duration Transducer (TDT); red de prediccion con Kimi Delta Attention |
| Parametros totales | 629,0 M (modelo original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (inferencia offline sobre segmentos; el autor recomienda dividir audio largo con VAD) |
| Tipos de cuantizacion | INT8 (encoder, cuantizacion MatMul en un unico fichero); decoder y joiner en float32 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.onnx, joiner.onnx) + tokens.txt |

## Arquitectura y entrenamiento

El modelo original combina un encoder FastConformer con un decoder TDT (Token-and-Duration Transducer), un esquema que predice de forma conjunta el token y su duracion, lo que permite saltar frames y reducir el coste de decodificacion frente a un transducer clasico. La red de prediccion utiliza Kimi Delta Attention, una variante de atencion con estado eficiente en memoria. El vocabulario consta de 3.072 tokens mas el token especial `<blk>`, y la extraccion de caracteristicas usa log-mel de 128 dimensiones.

Los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La conversion realizada por sakurasui sigue la receta de oboroge0/Haas-ja-v1.0-onnx-quantized: ruta de metadatos `nemo_transducer` / `#tdt` de sherpa-onnx con estado aplanado de forma `(2, B, 20480)` y cuantizacion INT8 de las operaciones MatMul del encoder. Como verificacion, sobre 129 clips (40 frases leidas y 89 segmentos de streaming en directo) las transcripciones difieren del modelo PyTorch/NeMo original en float32 en un 0,83 % de caracteres tras eliminar puntuacion, con 114 de 129 identicas.

## Capacidades

- Reconocimiento automatico del habla en japones sobre audio de 16 kHz mono.
- Salida con puntuacion: en el conjunto de prueba del autor se generaron 780 marcas de puntuacion en los segmentos de 6 s, frente a 122 en la version 1.0.
- Modo `verbatim` (transcripcion literal con muletillas y reinicios); el modo `intended` del modelo original no esta incluido en este export.
- Inferencia offline sobre contexto completo; el streaming con buffer del modelo original no forma parte de este paquete.
- No incluye modo de enfoque por hablante (red de speaker y condicionamiento), ni phrase boosting con vocabulario personalizado.
- No dispone de tool calling, generacion de texto, vision ni razonamiento multi-paso: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion de podcasts y directos en japones: se segmenta el audio con un VAD y se decodifica cada fragmento en CPU; en el conjunto de prueba del autor (421 segmentos de videos de directo con musica de fondo) se obtiene un CER del 14,1 % en segmentos de hasta 15 s con una latencia mediana de 50 ms por segmento en un Ryzen 9 9950X con 4 hilos.
- Subtitulado por lotes de contenido audiovisual japones: al ser offline y admitir segmentos de hasta 15 s, encaja en pipelines de procesado nocturno donde no se requiere baja latencia y se prioriza el coste cero de GPU.
- Servicios de transcripcion en servidores x86_64 sin GPU: el encoder INT8 de 839 MB permite desplegar en infraestructura CPU convencional mediante sherpa-onnx 1.13.4 o 2.0.4, con 4 hilos como configuracion probada.
- Analisis de grabaciones de atencion al cliente o reuniones en japones: la salida puntuada y la menor tasa de alucinacion en ruido (1 de 24 clips solo de ruido genero texto, frente a 4 de 24 en la v1.0) facilitan el postprocesado y la indexacion.
- Integracion en aplicaciones de escritorio o edge en Windows x86_64: es el entorno donde el autor ha probado el paquete, con la misma interfaz que la version 1.0, lo que permite sustituirla sin cambios de codigo.
- Generacion de conjuntos de datos etiquetados a partir de audio japones: la cuantizacion introduce solo un 0,83 % de diferencia de caracteres respecto al modelo float32, suficiente para etiquetado automatico a gran escala con revision posterior.

## Benchmarks y rendimiento

Resultados medidos por el autor de la conversion sobre 421 segmentos VAD de cuatro videos de directo en japones (habla informal y rapida, musica de fondo y algo de canto), CER contra transcripciones de referencia ciegas tras normalizacion NFKC sin puntuacion, espacios ni simbolos, con sherpa-onnx 2.0.4 en un AMD Ryzen 9 9950X a 4 hilos:

| Build | CER, segmentos hasta 6 s / 15 s | Latencia mediana por segmento |
|---|---:|---:|
| Este repositorio (Haas-ja-v1.5, encoder MatMul int8) | 16,3 % / 14,1 % | 50 ms |
| Haas-ja-v1.0 int8 | 19,5 % / 16,3 % | 48 ms |

El autor advierte de que se trata de un conjunto de prueba pequeno de dominio especifico (diez ventanas), no de un benchmark, y que la velocidad se midio en una sola CPU. Este build no se ha reevaluado en asr-ja-bench; para la precision del modelo original, la model card de Third Intelligence reporta un CER estricto ponderado del 5,11 % en asr-ja-bench v2.0 (v1.0: 6,00 %) y un F1 de puntuacion de 81,2 (v1.0: 44,8).

## Requisitos de hardware

- VRAM: no aplica en el caso previsto; el paquete esta disenado para CPU. En GPU, el encoder INT8 de 839 MB mas decoder (15 MB) y joiner (12 MB) en float32 ocuparian del orden de 1 GB, aunque no se documenta soporte GPU para este export.
- GPU recomendadas: no disponible; el autor solo ha probado CPU x86_64.
- Cabe en cualquier CPU x86_64 moderna; el rendimiento de referencia (50 ms medianos por segmento) se obtuvo en un AMD Ryzen 9 9950X con 4 hilos.
- Opciones de despliegue: sherpa-onnx (versiones probadas 1.13.4 y 2.0.4) mediante `OfflineRecognizer.from_transducer` con `model_type="nemo_transducer"` y `feature_dim=128`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 50 ms medianos por segmento en el conjunto de prueba citado; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modo | CER en el conjunto del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haas-ja-v1.5-sherpa-onnx-int8 (este) | 629,0 M (original) | Offline, segmentos via VAD | 16,3 % / 14,1 % (6 s / 15 s) | Apache 2.0 | Hugging Face, sherpa-onnx |
| Haas-ja-v1.0-sherpa-onnx-int8 | no disponible | Offline, segmentos via VAD | 19,5 % / 16,3 % (6 s / 15 s) | Apache 2.0 | Hugging Face, sherpa-onnx |
| Haas-ja-v1.5 (original PyTorch/NeMo) | 629,0 M | Offline, streaming con buffer, modo `intended`, focus mode | no disponible en este conjunto; 5,11 % CER en asr-ja-bench v2.0 | Apache 2.0 | Hugging Face, GitHub |

No se dispone de datos de otros modelos ASR en japones en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Solo inferencia offline con contexto completo: hay que dividir el audio largo en silencios (por ejemplo con un VAD) antes de decodificar; el streaming con buffer del modelo original no esta incluido.
- Solo modo `verbatim`: el estilo `intended` (sin muletillas ni reinicios) no forma parte del export.
- Sin modo de enfoque por hablante ni phrase boosting con vocabulario personalizado.
- Las caracteristicas log-mel se calculan con `kaldi-native-fbank` en sherpa-onnx, por lo que las transcripciones pueden diferir ligeramente del modelo PyTorch/NeMo original aunque el CER global sea comparable.
- Los backchannels muy cortos (`うん`, `あっ`, menos de aproximadamente 1 s) a veces se devuelven como texto vacio.
- La evaluacion del autor es un conjunto pequeno de dominio especifico y no un benchmark; la velocidad se midio en una unica CPU.
- Conversion no oficial de la comunidad: no esta hecha ni respaldada por Third Intelligence.
- Aplican todas las limitaciones de la model card del modelo original, incluidos posibles sesgos del dataset de entrenamiento y riesgo de alucinacion en audio ruidoso (1 de 24 clips solo de ruido genero texto en este build).
- Licencia Apache 2.0: permite uso comercial con atribucion; el repositorio incluye ficheros LICENSE y NOTICE con la atribucion y la lista de cambios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sakurasui/Haas-ja-v1.5-sherpa-onnx-int8
- Modelo original: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Repositorio GitHub del modelo original: https://github.com/third-intelligence/Haas-ASR
- Nota de version: https://third-intelligence.com/ja/posts/haas-ja-v1-5-release
- Demo: https://third-intelligence-haas-ja-v1-5.hf.space/longform
- Dataset de evaluacion: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Conversion previa v1.0: https://huggingface.co/sakurasui/Haas-ja-v1.0-sherpa-onnx-int8
- Receta de conversion de referencia: https://huggingface.co/oboroge0/Haas-ja-v1.0-onnx-quantized
