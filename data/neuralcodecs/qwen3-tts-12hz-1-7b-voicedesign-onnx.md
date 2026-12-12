# NeuralCodecs/Qwen3-TTS-12Hz-1.7B-VoiceDesign-ONNX

## Resumen

Qwen3-TTS-12Hz-1.7B-VoiceDesign-ONNX es la exportación a ONNX Runtime del modelo de síntesis de voz Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign, publicada por NeuralCodecs. El modelo original lo desarrolla el equipo Qwen de Alibaba y pertenece a la familia Qwen3-TTS, orientada a la generación de voz a partir de texto. La particularidad de esta variante VoiceDesign es que permite crear una voz nueva a partir de una descripción textual (por ejemplo, "una voz masculina grave y pausada"), sin necesidad de muestras de audio previas.

Esta exportación no es un checkpoint nuevo, sino una conversión del modelo base de PyTorch a grafos ONNX optimizados para inferencia en producción mediante ONNX Runtime. Se ofrecen tres variantes: `cuda_fp16` para GPU, `cpu_fp32` para CPU en precisión completa y `cpu_int8` con cuantización de 8 bits en el módulo talker. El repositorio ocupa 13,7 GB e incluye los grafos del talker, el code predictor y los módulos de embeddings, mientras que el códec neuronal se distribuye por separado.

Su relevancia radica en que facilita el despliegue multiplataforma (incluido .NET/C# mediante la librería NeuralCodecs) de un modelo TTS de 1.700 millones de parámetros con soporte para diez idiomas, licencia Apache 2.0 y verificación numérica frente a la implementación de referencia en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (talker) con code predictor y códec neuronal; exportado a grafos ONNX |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Limitada por `max_position_embeddings` de `talker_config`; valor concreto no disponible |
| Tipos de cuantizacion | fp16 (con flujos residuales fp32), fp32 e int8 (MatMulNBits de 8 bits en el talker) |
| Idiomas soportados | Chino, inglés, alemán, italiano, portugués, español, japonés, coreano, francés y ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos `talker.onnx`, `code_predictor.onnx`, `text_embed.onnx`, `codec_embed.onnx`, `residual_embed.onnx`) |

## Arquitectura y entrenamiento

El modelo base sigue un esquema de TTS autorregresivo en dos etapas. Un módulo "talker" de tipo transformer, con atención de consultas agrupadas (GroupQueryAttention), genera el primer código de cada trama de audio a partir de los embeddings de texto y de los códigos previos. Después, un code predictor predice los 15 códigos residuales de la trama con su propia caché KV, aplicando muestreo configurable (temperatura, top-k y top-p). Los códigos resultantes se decodifican a audio mediante un códec neuronal separado, que en este repositorio se referencia como NeuralCodecs/Qwen3-TTS-12Hz-Codec-ONNX. La frecuencia de trabajo es de 12 Hz por trama y el audio de salida es mono float32 a 24 kHz.

La exportación a ONNX fusiona prefill y decode en un único grafo con caché KV en memoria preasignada, lo que permite reutilizar buffers y, en CUDA, repetir grafos capturados. El talker admite lotes de hasta 64 filas (`max_batch`), con posiciones de caché independientes por fila para gestionar prompts de distinta longitud. La variante `cpu_int8` cuantiza los pesos MatMul del talker mientras mantiene el code predictor en fp32. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo original en la información proporcionada.

## Capacidades

- Síntesis de voz a partir de texto (text-to-speech) con salida mono a 24 kHz.
- Diseño de voz por descripción textual: el parámetro `Instruct` permite definir tono, género percibido, velocidad y estilo (por ejemplo, "una voz masculina grave y pausada").
- Generación autorregresiva de audio con muestreo configurable por fila (temperatura, top-k, top-p y números aleatorios propios).
- Soporte multilingüe para diez idiomas: chino, inglés, alemán, italiano, portugués, español, japonés, coreano, francés y ruso.
- Procesamiento por lotes de hasta 64 peticiones simultáneas en la exportación actual.
- Inferencia en GPU (CUDA) y CPU, con variantes específicas de precisión para cada entorno.
- Integración desde .NET/C# mediante la librería NeuralCodecs 0.5.0 y desde cualquier runtime compatible con ONNX Runtime 1.32.0.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada en la información disponible.

## Casos de uso

- Generación de voces personalizadas para audiolibros y narración: la capacidad VoiceDesign permite crear una voz coherente a partir de una descripción textual y reutilizarla en capítulos completos, sin necesidad de grabar locuciones.
- Doblaje y localización de contenidos: al cubrir diez idiomas, incluido el español, el modelo puede sintetizar pistas de voz para vídeos o cursos manteniendo un estilo definido por el prompt.
- Asistentes de voz en aplicaciones de escritorio .NET: la librería NeuralCodecs permite integrar el modelo en aplicaciones C# con una llamada asíncrona, descargando la variante adecuada en el primer uso.
- Servicios de accesibilidad: conversión de texto a voz para lectores de pantalla o interfaces para personas con discapacidad visual, con despliegue en CPU mediante `cpu_int8` cuando no hay GPU disponible.
- Prototipado de interfaces conversacionales: generación rápida de muestras de voz con distintos estilos para pruebas de usuario, aprovechando el procesamiento por lotes de hasta 64 peticiones.
- Generación de avisos y locuciones automatizadas: anuncios en aeropuertos, transporte público o sistemas de megafonía que requieren síntesis determinista y verificable, con la variante `cpu_fp32` como referencia exacta frente a PyTorch.
- Investigación en TTS: la exportación verificada numéricamente sirve como base para estudiar cuantización, latencia y calidad de audio en distintos backends sin depender de PyTorch.

## Benchmarks y rendimiento

La model card incluye una verificación numérica frente a la generación codiciosa en PyTorch fp32, sobre prompts no usados en la calibración. Se muestran los valores mínimos observados en todos los casos:

| Variante | Primer código del talker | Coseno de logits del talker | Códigos codiciosos del predictor | Códigos muestreados del predictor |
|---|---|---|---|---|
| `cuda_fp16` | 100 % | 1.00000 | 95,89 % | 96,8 % |
| `cpu_fp32` | 100 % | 1.00000 | 100 % | 100 % |
| `cpu_int8` | 97,62 % | 0,99985 | 100 % | 100 % |

Los grafos de embeddings coinciden con PyTorch con un coseno de 1.000000. El habla generada por todas las variantes se transcribe con una tasa de error de palabras inferior al 15 %. En lotes, las filas procesadas conjuntamente coinciden con las ejecuciones individuales en CPU, y en `cuda_fp16` con `ORT_CUDA_GEMM_OPTIONS=2` las filas por lotes coinciden con la exportación `cpu_fp32` con la misma frecuencia. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de audio.

## Requisitos de hardware

- VRAM estimada para inferencia en `cuda_fp16`: el repositorio completo ocupa 13,7 GB, pero la variante fp16 del talker y el code predictor requieren del orden de 3,5 a 4 GB de VRAM, más el códec neuronal en un modelo aparte; no se dispone de una cifra oficial desglosada.
- GPU recomendadas: cualquier GPU con soporte CUDA 13 y cuDNN 9; una RTX 4090 (24 GB) o A100/H100 ofrecen margen amplio para lotes grandes.
- En consumer GPU: cabe en tarjetas con 8 GB o más de VRAM en fp16; las variantes CPU no requieren GPU.
- Despliegue: ONNX Runtime 1.32.0 (runtime principal), librería NeuralCodecs 0.5.0 para .NET/C#, y cualquier entorno que cargue grafos ONNX (Python con onnxruntime, C++, etc.). No se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de texto.
- Latencia y throughput: no disponibles de forma oficial; la model card solo indica que la caché KV preasignada permite repetir grafos CUDA capturados, lo que reduce la sobrecarga por paso de decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-VoiceDesign-ONNX (este) | 1,7B | 10 | Apache 2.0 | ONNX | Exportación verificada, diseño de voz por texto, lotes de 64 |
| Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign (base) | 1,7B | 10 | Apache 2.0 | PyTorch (safetensors) | Referencia original en PyTorch |
| NeuralCodecs/Qwen3-TTS-12Hz-Codec-ONNX | No disponible | No aplica | No disponible | ONNX | Códec neuronal complementario, necesario para decodificar audio |

No se dispone de información sobre otros modelos TTS comparables (por ejemplo, de otras familias) en la documentación proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- La variante `cpu_int8` presenta discrepancias en el primer código del talker cuando los dos logits más altos están próximos (97,62 % de coincidencia), lo que puede introducir variaciones audibles en casos límite.
- En `cuda_fp16`, los códigos codiciosos del predictor coinciden al 95,89 % con PyTorch; no es una réplica exacta bit a bit.
- El códec neuronal se distribuye en un repositorio separado y debe descargarse junto al modelo; sin él no se puede generar audio.
- La longitud de contexto queda acotada por `max_position_embeddings` del talker, cuyo valor no se detalla; textos muy largos pueden requerir segmentación.
- No se documentan sesgos específicos del modelo ni evaluaciones de equidad; al ser un modelo de voz, existe riesgo de sesgos de género o acento en las voces generadas por descripción.
- Riesgo de alucinación o artefactos en la síntesis: la model card solo garantiza una tasa de error de palabras inferior al 15 % en la transcripción del habla generada, lo que implica que puede haber errores de pronunciación.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del códec por separado.
- `cuda_fp16` requiere CUDA 13 y cuDNN 9, lo que puede limitar entornos con versiones anteriores.
- No se documentan capacidades de clonación de voz a partir de muestras de audio; la variante VoiceDesign crea voces desde texto, no desde referencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NeuralCodecs/Qwen3-TTS-12Hz-1.7B-VoiceDesign-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Códec neuronal: https://huggingface.co/NeuralCodecs/Qwen3-TTS-12Hz-Codec-ONNX
- Librería NeuralCodecs (GitHub): https://github.com/DillionLowry/NeuralCodecs
