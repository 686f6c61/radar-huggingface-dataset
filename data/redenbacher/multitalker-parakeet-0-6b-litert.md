# redenbacher/multitalker-parakeet-0.6b-litert

## Resumen

Multitalker Parakeet Streaming 0.6B v1 para telefonos es una conversion a LiteRT del modelo de reconocimiento automatico del habla (ASR) multihablante de NVIDIA, `nvidia/multitalker-parakeet-streaming-0.6b-v1`. La desarrolla el usuario redenbacher sobre los pesos originales de NVIDIA y su objetivo es ejecutar transcripcion selectiva por hablante directamente en el NPU o la GPU de un telefono, sin depender de la nube. El modelo transcribe a una sola persona a la vez, incluso cuando otros hablan por encima de ella: se ejecuta una vez por hablante, alimentado con las marcas de un modelo de diarizacion.

Tecnicamente es un modelo RNN-T de aproximadamente 0,6 mil millones de parametros con arquitectura de streaming y atencion con cache. Se distribuye como grafos LiteRT de tamano fijo (`.tflite`) con dos firmas bien definidas: `encode`, que procesa fragmentos de 1,12 segundos, y `decode`, que genera un token por paso. Incluye variantes compiladas por adelantado para el NPU del Snapdragon 8 Elite (SM8750) y del Exynos 2500 (E9955), ademas de una version generica para GPU.

Su relevancia actual esta en que demuestra ASR multihablante de calidad razonable en hardware movil de consumo: 20,4 % de tasa de error en el NPU de un Galaxy Z Fold7 frente al 20,7 % del modelo original en PyTorch, con un coste de unos 50 ms por fragmento de codificacion. Es, por tanto, una pieza util para aplicaciones de transcripcion en tiempo real y en local en dispositivos Android de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (encoder Transformer con cache de claves/valores y decoder LSTM), streaming |
| Parametros totales | aproximadamente 0,6 mil millones (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | fragmentos de 1,12 s con cache de 70 posiciones y lookahead de 13 frames |
| Tipos de cuantizacion | f32 en los grafos publicados; no se incluyen variantes int8/int4 |
| Idiomas soportados | ingles (en) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | LiteRT / TFLite (`.tflite`) con firmas `encode` y `decode`; vocabulario en `vocab.txt` |

## Arquitectura y entrenamiento

El modelo base es un RNN-T de NVIDIA orientado a streaming y multihablante. El encoder procesa log-mel de 128 bandas (16 kHz, pre-enfasis 0,97, ventana Hann simetrica de 400 en FFT de 512, hop 160, centrado, potencia, mels Slaney, `ln(x + 2^-24)`, sin normalizar) y mantiene caches de claves, valores y convolucion de dimensiones `[24,8,70,128]` y `[24,1024,8]`. El decoder es una LSTM de dos capas con estado `[2,1,640]` que emite logits sobre un vocabulario de 1.025 piezas (1.024 tokens mas el blank). La decodificacion es greedy: el blank avanza al siguiente frame y cualquier otro token se escribe y se realimenta.

La conversion a LiteRT introduce dos cambios tecnicos sobre los pesos originales de NVIDIA: el encoder cachea claves y valores en lugar de las entradas de las capas, y cada LayerNorm escala su entrada por una potencia de dos (ajustando tambien su epsilon) para evitar desbordamientos en aritmetica de 16 bits. El lookahead es de 13 frames. Los grafos se construyen sobre la conversion de Nemotron streaming ASR de `john-rocky/hf-to-litertlm` (Apache 2.0). No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni si hubo RLHF o DPO; NVIDIA lista AMI como datos de entrenamiento.

## Capacidades

- Transcripcion de voz a texto en ingles con salida por hablante: dado un vector `spk` que marca cuando habla la persona objetivo y un vector `bg` para el resto, el modelo escribe solo lo que dice esa persona.
- Robustez ante solapamiento de voces: transcribe al hablante objetivo aunque otros hablen por encima.
- Streaming por fragmentos de 1,12 s con caches persistentes entre fragmentos, apto para inferencia en tiempo real.
- Control de contexto mediante la mascara `mask`, que ignora las posiciones de cache aun no rellenadas.
- Salida de vocabulario cerrado de 1.024 piezas definidas en `vocab.txt`.
- Ejecucion en NPU (Qualcomm Hexagon en SM8750, Exynos AI LiteCore en E9955) y en GPU movil mediante LiteRT.
- No soporta tool calling, function calling, agentes, vision ni audio mas alla de la propia entrada de voz; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion de reuniones en el propio telefono: el modelo procesa cada fragmento de 1,12 s con caches persistentes y permite transcribir reuniones de forma local combinando la salida con un diarizador que genere los vectores `spk` y `bg`.
- Notas de voz con multiples interlocutores: en una grabacion donde varias personas hablan a la vez, se ejecuta el modelo una vez por hablante para obtener una transcripcion limpia de cada uno, sin mezclar palabras.
- Subtitulado en directo en dispositivos moviles: la latencia de codificacion de unos 50 ms por fragmento en el NPU de un Galaxy Z Fold7 permite generar subtitulos con retardo bajo en ingles.
- Asistentes de voz sin conexion: al ejecutarse integramente en el dispositivo, es adecuado para aplicaciones que requieren privacidad y no pueden enviar audio a la nube.
- Investigacion en ASR multihablante sobre movil: sirve como referencia reproducible para medir el rendimiento de modelos RNN-T en NPUs de Qualcomm y Samsung frente a la implementacion en PyTorch.
- Analisis de llamadas o entrevistas grabadas: con las marcas de diarizacion, se puede separar la transcripcion del entrevistador y del entrevistado en un solo paso por hablante.
- Prototipado de pipelines de diarizacion mas ASR: al exponer firmas `encode` y `decode` bien definidas, facilita integrar el modelo en aplicaciones Android con LiteRT.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 10 minutos de dos reuniones AMI (IS1009a y TS3003a, un microfono de mesa), con tasa de error por persona incluyendo palabras atribuidas al hablante equivocado, sin muletillas y con las marcas de Nemotron-3-Diarization:

| Entorno | Tasa de error (WER por persona) | Codificacion por fragmento | Paso de decodificacion |
|---|---|---|---|
| PyTorch (modelo original) | 20,7 % | no disponible | no disponible |
| NPU Galaxy Z Fold7 (SM8750) | 20,4 % | aproximadamente 50 ms | 1,2 ms |
| NPU Galaxy Z Flip7 (E9955) | no disponible | aproximadamente 54 ms | 5,6 ms |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM/espacio en disco: el repositorio ocupa 4,9 GB e incluye tres grafos f32; cada `.tflite` es de varios cientos de MB a pocos GB segun la variante.
- NPUs soportadas de forma nativa: Qualcomm Snapdragon 8 Elite (SM8750) con QAIRT 2.52 y LiteRT 2.4.1, y Samsung Exynos 2500 (E9955) con Exynos AI LiteCore 1.3.0.
- GPU moviles: la variante generica `multitalker_parakeet_0.6b_f32.tflite` esta pensada para GPUs de otros telefonos con LiteRT 2.4.1.
- GPU de escritorio: no se documenta soporte para A100, H100 ni RTX 4090; el modelo esta empaquetado para LiteRT movil, no para vLLM, llama.cpp, Ollama ni TGI.
- Despliegue: LiteRT (anteriormente TensorFlow Lite) con las firmas `encode` y `decode`; requiere gestion manual de caches y de la mascara de contexto.
- Latencia: aproximadamente 50 ms por fragmento de codificacion en Fold7 y 54 ms en Flip7; 1,2 ms y 5,6 ms por paso de decodificacion respectivamente.
- No cabe en GPUs de consumo de escritorio en el sentido habitual porque no se distribuyen pesos en safetensors ni GGUF; el unico formato disponible es TFLite.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| redenbacher/multitalker-parakeet-0.6b-litert | aproximadamente 0,6 B | fragmentos de 1,12 s, caches de 70 posiciones | en | NVIDIA Open Model License | TFLite |
| nvidia/multitalker-parakeet-streaming-0.6b-v1 | aproximadamente 0,6 B | streaming, mismo esquema | en | NVIDIA Open Model License | safetensors (PyTorch) |
| Nemotron streaming ASR (referencia de conversion) | no disponible | streaming | en | Apache 2.0 (conversion) | LiteRT |
| Whisper small (referencia generica) | aproximadamente 0,24 B | ventanas de 30 s, no streaming nativo | multilingue | MIT | safetensors, GGUF, etc. |

La comparativa con Whisper es orientativa: Whisper no ofrece separacion por hablante ni streaming nativo, mientras que este modelo esta especializado en ASR multihablante en dispositivo. No se dispone de datos de WER comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- Requiere un modelo de diarizacion externo que genere los vectores `spk` y `bg`; sin esas marcas el modelo no puede seleccionar al hablante.
- Los resultados de calidad se han medido en solo dos reuniones AMI con un microfono de mesa; el rendimiento en condiciones acusticas distintas (movil en mano, ruido de calle, varios microfonos) no esta documentado.
- La licencia NVIDIA Open Model License impone condiciones para uso comercial; es necesario revisar el archivo `LICENSE` antes de desplegar en produccion.
- Los grafos estan compilados por adelantado para dos SoCs concretos; en otros dispositivos hay que usar la variante generica con posible menor rendimiento.
- El modelo es de diciembre de 2026 y tiene muy poca adopcion (32 descargas, 0 likes), por lo que la validacion comunitaria es practicamente nula.
- Riesgo de errores en nombres propios y terminos tecnicos por el vocabulario cerrado de 1.024 piezas.
- No es un modelo de lenguaje: no genera texto libre, no razona, no hace tool calling y no debe evaluarse con benchmarks de LLM.
- La aritmetica en 16 bits exige los ajustes de LayerNorm introducidos en la conversion; reimplementar los grafos sin esos ajustes puede provocar desbordamientos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/redenbacher/multitalker-parakeet-0.6b-litert
- Modelo base: https://huggingface.co/nvidia/multitalker-parakeet-streaming-0.6b-v1
- Repositorio de conversion de referencia: https://github.com/john-rocky/hf-to-litertlm
- Licencia NVIDIA Open Model License: incluida en el repositorio como `LICENSE`
