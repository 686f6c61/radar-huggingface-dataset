# tawankri/icefall-asr-gigaspeech2-th-zipformer-2024-06-20-coreml

## Resumen

Este repositorio contiene una conversion no oficial a Core ML del modelo de reconocimiento automatico del habla (ASR) Zipformer Thai 2024-06-20, desarrollado originalmente por Yifan Yang con el framework k2/icefall y entrenado sobre el corpus GigaSpeech 2. La conversion la firma el usuario tawankri y su objetivo es permitir la inferencia offline de voz en tailandes directamente en dispositivos Apple (macOS 15 o superior) sin depender de frameworks de Python ni de servicios en la nube.

El modelo original es un transducer Zipformer (encoder, decoder y joiner) que procesa utterances completas de hasta 30 segundos. La version Core ML reorganiza el encoder en un paquete multifuncion con una funcion por ventana fija (5, 10, 20 y 30 segundos de tramas fbank) y agrupa decoder y joiner en un unico grafo de paso greedy. Se ofrecen dos variantes: pesos INT8 (245 MB) y FP16 (437 MB).

La relevancia de esta ficha radica en que demuestra el flujo de portabilidad de modelos ASR de k2/icefall hacia el ecosistema Core ML manteniendo una tasa de error de caracteres (CER) practicamente identica a la del modelo original. Es una pieza util para quienes necesitan ASR en tailandes en aplicaciones nativas de Apple con requisitos de privacidad y latencia estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer transducer (encoder + decoder + joiner), framework k2/icefall |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | utterances de hasta 30 s (ventanas fijas de 5, 10, 20 y 30 s) |
| Tipos de cuantizacion | INT8 (linear symmetric, per output channel) y FP16 |
| Idiomas soportados | tailandes (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `.mlpackage` (ML Program), front-end fbank Kaldi de 80 bins fuera del grafo |

## Arquitectura y entrenamiento

El modelo base es un transducer Zipformer entrenado con k2/icefall sobre GigaSpeech 2, un corpus multilingue de habla. La arquitectura transducer combina un encoder que procesa las tramas acusticas, un decoder que modela la secuencia de tokens previos y un joiner que combina ambas representaciones para producir la distribucion sobre el vocabulario en cada paso. La decodificacion es greedy, un simbolo por trama, igual que en la exportacion sherpa-onnx de referencia.

La conversion a Core ML se realizo con coremltools 9.0 generando un ML Program con objetivo minimo macOS 15 y computo FP16. El encoder se convirtio desde el ONNX FP32 y se verifico que la reconstruccion en PyTorch coincidia con ONNX Runtime dentro de 3.8e-6 en cada ventana. El audio mas corto que la ventana se rellena con el fbank de silencio digital y se enmascara mediante la longitud valida, replicando el comportamiento del modelo original. La variante INT8 se acepto solo cuando su CER se mantuvo dentro de 0.3 puntos del FP16. No hubo fine-tuning: los pesos originales se mantienen sin cambios.

## Capacidades

- Reconocimiento de voz offline en tailandes sobre utterances de hasta 30 segundos.
- Decodificacion greedy transducer con un simbolo por trama.
- Procesamiento por ventanas fijas de 5, 10, 20 y 30 segundos mediante funciones separadas del encoder multifuncion.
- Front-end fbank Kaldi de 80 bins documentado en `Assets/fbank.json`, ejecutado fuera de los grafos Core ML.
- Ejecucion en CPU y GPU de Apple; no soporta el Neural Engine en esta configuracion.
- No incluye capacidades de texto, codigo, vision, tool calling ni agentes: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion de reuniones y notas de voz en aplicaciones nativas de macOS: el modelo procesa utterances de hasta 30 s con una latencia de encoder de 116 ms en GPU (variante FP16) o 213 ms en CPU, adecuada para transcripcion casi en tiempo real por segmentos.
- Subtitulado offline de contenido audiovisual en tailandes: la decodificacion por ventanas fijas permite segmentar el audio en bloques de 5 a 30 s y transcribirlos secuencialmente sin conexion.
- Asistentes de voz embebidos con requisitos de privacidad: al ejecutarse integramente en el dispositivo mediante Core ML, el audio no sale del equipo, lo que encaja en entornos sanitarios, legales o corporativos con politicas estrictas de datos.
- Dictado en aplicaciones de productividad para macOS: la variante INT8 con 261 MB de pico de memoria y 213 ms de encoder en CPU permite integrar dictado en segundo plano en equipos con 8 GB de RAM.
- Indexacion y busqueda de archivos de audio en tailandes: transcripcion por lotes en un Mac para generar transcripciones buscables de archivos historicos.
- Prototipado de pipelines ASR en Swift: sirve como referencia para portar otros modelos de k2/icefall a Core ML, ya que documenta la separacion encoder/decoder/joiner, el manejo de ventanas y el front-end fbank.

## Benchmarks y rendimiento

Evaluacion sobre 100 clips del split de test de FLEURS en tailandes (th_th), con CER calculada tras el normalizador de texto VISAI. "Original" se refiere al modelo en su framework de origen (PyTorch/NeMo) sobre CPU Linux, con los mismos clips y scorer.

| Variante | Unidad de computo | CER original | CER Core ML | Encoder ms p50 | Memoria pico MB |
|---|---|---|---|---|---|
| w8 (INT8) | GPU | 9.83 | 9.85 | 651.51 | 1357 |
| w8 (INT8) | CPU | 9.83 | 9.84 | 212.86 | 261 |
| fp16 | GPU | 9.83 | 9.77 | 115.94 | 748 |
| fp16 | CPU | 9.83 | 9.84 | 213.07 | 261 |

Medido en un Apple M1 con 8 GB de RAM.

## Requisitos de hardware

- Entorno de ejecucion: macOS 15 o superior (objetivo minimo del ML Program).
- Memoria pico: 261 MB en CPU para ambas variantes; 1357 MB en GPU para INT8 y 748 MB para FP16.
- Cabe holgadamente en cualquier Mac con chip Apple Silicon; el ejemplo de referencia usa un M1 de 8 GB.
- GPU recomendadas: GPU integrada de Apple Silicon mediante `.cpuAndGPU`. No se recomienda `.cpuAndNeuralEngine` porque Core ML no puede cargar el encoder multifuncion en ese modo ("functionName must be nil").
- Configuracion recomendada: `.cpuOnly` para la variante INT8 (encoder 213 ms por llamada, 261 MB pico) y `.cpuAndGPU` para la variante FP16 (116 ms).
- Opciones de despliegue: Core ML nativo en aplicaciones Swift/Objective-C. Para el modelo original en otros entornos existen sherpa-onnx y el ecosistema k2/icefall, pero esta conversion concreta esta pensada para Core ML.
- Throughput y latencia: encoder de 116 ms (FP16, GPU) a 213 ms (CPU) por llamada de ventana en M1; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (Core ML, tawankri) | Zipformer transducer | 30 s | th | Apache 2.0 | Core ML `.mlpackage` |
| yfyeung/icefall-asr-gigaspeech2-th-zipformer-2024-06-20 | Zipformer transducer | 30 s | th | Apache 2.0 | pesos originales (PyTorch/k2) |
| sherpa-onnx-zipformer-thai-2024-06-20 | Zipformer transducer | 30 s | th | Apache 2.0 | ONNX |
| Whisper (variantes multilingues de OpenAI) | Transformer encoder-decoder | 30 s | multilingue (incluye th) | MIT | safetensors, GGUF, Core ML (conversiones de terceros) |

No se dispone de datos de benchmarks comparativos entre este modelo y Whisper en la informacion proporcionada; la unica comparacion documentada es frente al modelo original, con CER practicamente identica.

## Limitaciones y advertencias

- Conversion no oficial: no esta afiliada ni respaldada por los autores originales del modelo.
- Solo reconoce tailandes; no soporta otros idiomas ni traduccion.
- Limite de 30 segundos por utterance; audios mas largos requieren segmentacion externa.
- No funciona con el Neural Engine en esta configuracion: el encoder multifuncion no se carga con `.cpuAndNeuralEngine`.
- El front-end fbank Kaldi de 80 bins queda fuera de los grafos Core ML, por lo que la aplicacion debe implementarlo o portarlo correctamente.
- Riesgo de errores de transcripcion en audio ruidoso, acentos no vistos o vocabulario tecnico; la CER de referencia en FLEURS es de aproximadamente 9.8, lo que implica un margen de error no trivial.
- El repositorio original no incluye archivo LICENSE; el autor de esta conversion anade uno que declara Apache 2.0 y atribuye el credito, pero la cadena de licencia debe verificarse antes de uso comercial.
- Sin datos publicados sobre sesgos demograficos o dialectales del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tawankri/icefall-asr-gigaspeech2-th-zipformer-2024-06-20-coreml
- Modelo base: https://huggingface.co/yfyeung/icefall-asr-gigaspeech2-th-zipformer-2024-06-20
- Exportacion ONNX de referencia (sherpa-onnx ASR models): https://github.com/k2-fsa/sherpa-onnx/releases/tag/asr-models
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
