# sakurasui/cohere-transcribe-2.0-sherpa-onnx-int8

## Resumen

`cohere-transcribe-2.0-sherpa-onnx-int8` es una conversion no oficial a ONNX int8 del modelo de reconocimiento automatico del habla `cohere-transcribe-2.0` de Cohere Labs (2.000 millones de parametros, 14 idiomas), empaquetada para cargarse directamente con el reconocedor offline `cohere_transcribe` de sherpa-onnx sin necesidad de PyTorch ni operadores personalizados. La publica el usuario de Hugging Face `sakurasui` bajo licencia Apache 2.0 y esta pensada para inferencia en CPU.

El paquete ocupa unos 2,15 GB en disco (`encoder.onnx` de 48 capas mas `decoder.onnx` de 8 capas y `tokens.txt` con un vocabulario de 16.384 tokens) y requiere sherpa-onnx 2.0.0 o superior con un ONNX Runtime que soporte el operador `MatMulNBits`. El autor reporta unos 2,5 GB de memoria pico y una latencia mediana de unos 150 ms por segmento corto con 4 hilos de CPU en un AMD Ryzen 9 9950X.

Su relevancia practica es que permite desplegar un ASR multilingue de 2B en servidores sin GPU, con cuantizacion mixta (int8 en la mayoria de matrices, 4 bits en las ocho `gate_proj` SwiGLU del decoder y pesos int8 limitados a 7 bits en el decoder para funcionar en CPUs sin VNNI como Zen 2 y Zen 3).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer encoder (48 capas) + Transformer decoder (8 capas) |
| Parametros totales | 2B (modelo base); el conteo del paquete cuantizado no se detalla |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 per-channel en pesos MatMul, int8 limitado a 7 bits en el decoder, 4 bits en las ocho `gate_proj` del decoder (`MatMulNBits`) |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.onnx` + `encoder.onnx.data`, `decoder.onnx` + `decoder.onnx.data`, `tokens.txt`) |
| Tamano en disco | 2,15 GB (repo de 2,5 GB) |
| Entrada de audio | 16 kHz mono |
| Libreria de inferencia | sherpa-onnx >= 2.0.0 (probado con 2.0.4, ONNX Runtime 1.28.2) |
| Hardware objetivo | CPU (x86_64 probado en Windows) |

## Arquitectura y entrenamiento

El modelo base es `CohereLabs/cohere-transcribe-2.0`, un sistema ASR de tipo encoder-decoder con un encoder Conformer de 48 capas y un decoder Transformer de 8 capas con 16.384 tokens de vocabulario. Los pesos originales fueron entrenados por Cohere Labs; esta publicacion es una conversion de la comunidad, sin reentrenamiento ni ajuste fino.

El proceso de construccion tiene tres pasos documentados: exportacion a ONNX y cuantizacion dinamica int8 per-channel (tomada de `LucaR84/cohere-transcribe-2.0-onnx`, revision `d629711`), envoltura con la interfaz de sherpa-onnx (`export_sherpa.py`, procedente de `Sporer/sherpa-onnx-cohere-transcribe-2.0-nano-int8`) y dos ajustes propios: escalado de activaciones por filas en el encoder (revision `5a0284f`), que recupera parte de la precision perdida por int8 sin coste de velocidad, y limitacion de los pesos int8 del decoder a 7 bits (revision `4c63cb8`) para evitar texto corrupto en CPUs sin VNNI. Ademas, las ocho matrices `gate_proj` SwiGLU del decoder se recuantizaron a 4 bits desde los pesos bf16 originales, lo que redujo ligeramente el CER.

## Capacidades

- Reconocimiento automatico del habla offline (no streaming) sobre audio de 16 kHz mono.
- Multilingue: 14 idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino), con el idioma seleccionado obligatoriamente mediante el parametro `language`.
- Buen comportamiento en japones conversacional rapido con musica de fondo, segun las pruebas del autor.
- Ejecucion en CPU con sherpa-onnx estandar, sin PyTorch ni operadores personalizados.
- Compatibilidad con CPUs sin VNNI (Zen 2/Zen 3) gracias a los pesos de 7 bits del decoder.
- No dispone de tool calling, modo thinking, vision ni capacidades de agente: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion de directos y videos en japones: el autor lo evaluo sobre 421 segmentos VAD de cuatro videos de highlights con habla rapida y musica de fondo, con CER del 16,6% en segmentos de hasta 6 s y 14,5% en segmentos de hasta 15 s, lo que lo hace adecuado para subtitulado automatico de contenido informal.
- Servicio de transcripcion en servidores sin GPU: con 2,5 GB de memoria pico y unos 150 ms por segmento en 4 hilos de CPU, cabe en instancias modestas y evita el coste de GPU para cargas por lotes o de baja concurrencia.
- Pipelines de subtitulado y actas de reunion multilingues: el soporte de 14 idiomas con seleccion explicita de idioma permite procesar audio en espanol, frances, aleman, ingles, etc. con un unico binario y sin dependencias de Python pesadas.
- Integracion en aplicaciones de escritorio o edge en Windows x86_64: el autor lo probo en esa plataforma con sherpa-onnx 2.0.4, y el formato ONNX con ONNX Runtime facilita el empaquetado junto a la aplicacion.
- Filtrado y moderacion de audio: en las pruebas del autor, 0 de 24 clips solo de ruido produjeron texto, frente a 8 de 24 en el modelo comparado Haas-ja-v1.0 int8, lo que reduce falsos positivos al procesar audio sin voz.
- Procesamiento por lotes de archivos ya grabados: al ser un reconocedor offline, encaja en trabajos nocturnos de transcripcion masiva de archivos WAV de 16 kHz mono donde la latencia por segmento no es critica.
- Transcripcion de contenido en arabe, coreano, vietnamita o griego: cubre idiomas menos habituales en modelos ASR ligeros, siempre que se indique el codigo de idioma correcto en la llamada.

## Benchmarks y rendimiento

El autor publica una evaluacion propia en japones sobre 421 segmentos VAD de cuatro videos de directos (conjunto pequeno y en dominio, no un benchmark), con CER tras normalizacion NFKC y eliminacion de puntuacion, espacios y simbolos, en CPU AMD Ryzen 9 9950X con 4 hilos:

| Modelo | CER hasta 6 s | CER hasta 15 s | Latencia mediana | Clips solo ruido con texto (de 24) |
|---|---:|---:|---:|---:|
| Este modelo, revision actual | 16,6% | 14,5% | 152 ms | 0 |
| Este modelo, revision `3f1d9ac` (decoder 8 bits) | 16,3% | 14,1% | 147 ms | 0 |
| Este modelo, revision `5a0284f` (escalado por filas, decoder todo int8) | 16,4% | 14,2% | 148 ms | 0 |
| Este modelo, primera revision `1805da4` | 17,2% | 15,1% | 144 ms | 0 |
| Original 2B (transformers, GPU RTX 4060 Ti, bf16) | 16,2% | 14,0% | 203 ms | 0 |
| Haas-ja-v1.0 int8 (sherpa-onnx, CPU) | 19,6% | 16,3% | 180 ms | 8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; para las evaluaciones oficiales de Cohere hay que consultar la model card del modelo base.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para CPU. Memoria pico estimada de unos 2,5 GB en RAM.
- GPU: no es el objetivo de esta conversion, aunque el modelo base de 2B en bf16 se ejecuto en una RTX 4060 Ti segun la tabla del autor.
- CPU: funciona en x86_64; probado en Windows con AMD Ryzen 9 9950X y 4 hilos. Compatible con CPUs sin VNNI (Zen 2/Zen 3) gracias a los pesos de 7 bits del decoder.
- Despliegue: sherpa-onnx >= 2.0.0 (probado con 2.0.4 y ONNX Runtime 1.28.2), mediante `OfflineRecognizer.from_cohere_transcribe`. No requiere PyTorch.
- Latencia: mediana de 144 a 152 ms por segmento corto segun revision, con 4 hilos de CPU.
- Almacenamiento: 2,15 GB para los ficheros del modelo; cada `.onnx.data` debe permanecer junto a su `.onnx`.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Rendimiento (CER ja, hasta 15 s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (cohere-transcribe-2.0 sherpa-onnx int8) | 2B | 14 | No disponible | 14,5% | Apache 2.0 | Hugging Face, ONNX para sherpa-onnx |
| CohereLabs/cohere-transcribe-2.0 (original bf16) | 2B | 14 | No disponible | 14,0% | No disponible en la informacion | Hugging Face, transformers |
| Haas-ja-v1.0 sherpa-onnx int8 | No disponible | No disponible (japones en la evaluacion) | No disponible | 16,3% | No disponible en la informacion | Hugging Face, ONNX para sherpa-onnx |

La comparativa se limita a los datos de la evaluacion en japones del autor; no hay datos de contexto ni de otros benchmarks para estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Conversion no oficial de la comunidad: no esta hecha ni respaldada por Cohere; para produccion conviene validar la precision frente al modelo original en el dominio propio.
- La evaluacion publicada es un conjunto pequeno en dominio (421 segmentos de cuatro videos de directos en japones), no un benchmark representativo.
- El parametro `language` es obligatorio; no hay deteccion automatica de idioma documentada.
- La cuantizacion int8 introduce una perdida pequena pero medible de precision (CER 16,6% frente a 16,2% del original bf16 en segmentos de hasta 6 s).
- Revisiones anteriores a `4c63cb8` producen texto corrupto en CPUs sin VNNI; hay que fijar una revision reciente.
- En el binding de Python, leer `stream.result.tokens` puede lanzar `UnicodeDecodeError` si un token de byte-fallback contiene solo parte de un caracter UTF-8; `stream.result.text` siempre es completo.
- La entrada debe ser audio de 16 kHz mono; no se documenta soporte de streaming.
- Licencia Apache 2.0 en el paquete; no se detallan restricciones adicionales del modelo base en la informacion disponible.
- No se han documentado sesgos concretos del modelo en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sakurasui/cohere-transcribe-2.0-sherpa-onnx-int8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Conversion ONNX de referencia: https://huggingface.co/LucaR84/cohere-transcribe-2.0-onnx
- Script de interfaz sherpa-onnx: https://huggingface.co/Sporer/sherpa-onnx-cohere-transcribe-2.0-nano-int8
- Modelo comparado Haas-ja-v1.0 int8: https://huggingface.co/sakurasui/Haas-ja-v1.0-sherpa-onnx-int8
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
