# NeuralCodecs/Qwen3-TTS-12Hz-1.7B-Base-ONNX

## Resumen

Qwen3-TTS-12Hz-1.7B-Base-ONNX es una exportación a ONNX Runtime del modelo de síntesis de voz Qwen3-TTS-12Hz-1.7B-Base, desarrollado originalmente por el equipo Qwen de Alibaba y empaquetado para inferencia portátil por NeuralCodecs. El modelo resuelve el problema de la generación de voz neuronal de alta calidad con clonación de voz zero-shot: a partir de una grabación de referencia y su transcripción, reproduce el timbre y el estilo del hablante para generar audio nuevo en diez idiomas. La relevancia de esta versión concreta radica en que elimina la dependencia de PyTorch y permite desplegar TTS en entornos .NET/C#, servidores sin GPU o pipelines de producción que ya usan ONNX Runtime.

Arquitectura de tipo transformer autorregresivo con un componente "talker" que predice tokens de audio y un "code predictor" que completa los códigos residuales de cada trama, junto con un codificador de hablante y un códec neuronal separado. El modelo base tiene 1.700 millones de parámetros, genera audio mono a 24 kHz y se distribuye en tres variantes de precisión: `cuda_fp16` para GPU, `cpu_fp32` y `cpu_int8` para CPU.

El repositorio ocupa 13,7 GB e incluye los grafos ONNX, el `config.json` con los ajustes del checkpoint y los metadatos de exportación. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque conviene revisar las condiciones del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (talker con GroupQueryAttention) + code predictor + speaker encoder + codec neuronal |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | limitada por `max_position_embeddings` de `talker_config` (valor concreto no disponible) |
| Tipos de cuantizacion | fp16 (cuda_fp16), fp32 (cpu_fp32), int8 MatMulNBits en el talker con code predictor en fp32 (cpu_int8) |
| Idiomas soportados | chino, ingles, aleman, italiano, portugues, espanol, japones, coreano, frances, ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos `.onnx` con pesos embebidos; variantes en subcarpetas) |

## Arquitectura y entrenamiento

El modelo se compone de varios grafos ONNX independientes que colaboran en la generación. El `talker.onnx` es un transformer con atención de consultas agrupadas (GroupQueryAttention, 8 cabezas KV, dimensión 128) que unifica prefill y decode en un único grafo con caché KV explícita: el consumidor asigna buffers `[B,8,C,128]` por capa y los enlaza como entrada `past_key_values` y salida `present` simultáneamente, de modo que el operador escribe las nuevas posiciones in situ. El `code_predictor.onnx` predice los 15 códigos residuales de cada trama con su propio caché KV y soporta muestreo por fila (temperatura, top-k, top-p y números aleatorios independientes vía `uniforms`). Los grafos `text_embed`, `codec_embed`, `residual_embed` y `speaker_encoder` completan el pipeline; este último calcula el espectrograma mel con FFT de 1024 puntos, ventana de 1024, hop 256 y 128 bins mel de 0 a 12 kHz sobre audio de 24 kHz.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada; esos detalles corresponden al modelo base original de Qwen. La innovación técnica destacable de esta exportación es la gestión manual del caché KV con buffers de capacidad fija, que permite reutilizar grafos CUDA capturados durante los pasos de decode y admite prompts de distinta longitud prefijando cada fila por separado. La variante `cuda_fp16` mantiene en fp32 las capas cuyas activaciones se acercan a 16 veces el máximo representable en fp16, una precaución de estabilidad numérica.

## Capacidades

- Síntesis de voz (text-to-speech) con salida mono float32 a 24 kHz.
- Clonación de voz zero-shot a partir de una grabación de referencia y su transcripción (modo in-context) o solo con el vector de hablante (x-vector-only).
- Generación multilingüe en diez idiomas: chino, inglés, alemán, italiano, portugués, español, japonés, coreano, francés y ruso.
- Muestreo configurable por fila: temperatura, top-k, top-p y semillas independientes, lo que permite generar varias locuciones en un mismo lote.
- Procesamiento por lotes con `max_batch` de 64 en esta exportación.
- Inferencia en CPU (fp32 o int8) y en GPU CUDA (fp16), sin dependencia de PyTorch.
- Integración con .NET/C# mediante la librería NeuralCodecs 0.5.0.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de voz para clonación.

## Casos de uso

- Clonación de voz para audiolibros y narración: el modelo permite registrar la voz de un narrador con una muestra corta y su transcripción, y generar capítulos completos en español manteniendo el timbre, sin reentrenamiento.
- Atención al cliente con voz sintética personalizada: se puede generar una voz corporativa consistente a partir de una grabación de referencia y desplegarla en servidores CPU con la variante `cpu_int8`, reduciendo costes de GPU en picos de llamadas.
- Doblaje y localización de vídeo: gracias al soporte de diez idiomas, un mismo pipeline puede generar pistas de voz en español, francés o alemán a partir de guiones de texto, con el hablante clonado de la versión original.
- Integración en aplicaciones .NET de escritorio o empresariales: la API de NeuralCodecs permite crear un objeto de voz y llamar a `Generate` directamente desde C#, útil para sistemas de accesibilidad o avisos por voz sin salir del ecosistema .NET.
- Generación de avisos y notificaciones en lote: el soporte de batch de hasta 64 filas con muestreo independiente permite sintetizar muchos mensajes cortos en una sola pasada, adecuado para sistemas de megafonía o alertas automatizadas.
- Prototipado de asistentes conversacionales: la variante `cuda_fp16` con grafos CUDA capturados ofrece baja latencia por paso de decode, lo que facilita la integración en bucles de diálogo en tiempo casi real.
- Investigación en evaluación de TTS: la verificación incluida (comparación teacher-forced contra PyTorch fp32) y las tres variantes de precisión permiten medir el impacto de la cuantización en la calidad de la voz clonada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MOS, WER, MMLU u otros) en la información disponible. La model card incluye una verificación de fidelidad frente a la generación greedy en PyTorch fp32, con el peor valor observado entre todos los casos probados (dos textos, con clonación in-context y x-vector-only, sobre prompts no usados para calibración):

| Variante | Primer código del talker | Coseno de logits del talker | Códigos greedy del predictor | Códigos muestreados del predictor |
|---|---|---|---|---|
| `cuda_fp16` | 100% | 1.00000 | 95,52% | 96,14% |
| `cpu_fp32` | 100% | 1.00000 | 100% | 99,99% |
| `cpu_int8` | 100% | 0,99986 | 100% | 99,99% |

En `cpu_int8` el primer código del talker difiere cuando los dos logits más altos están muy próximos. Los códigos greedy del predictor no están teacher-forced dentro de una trama; los muestreados cuentan como coincidentes cuando PyTorch, teacher-forced sobre ellos, muestrearía el mismo código con el mismo número aleatorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 1.700 millones de parámetros, la variante `cuda_fp16` requiere del orden de 3,4 GB solo para pesos, más buffers de caché KV y activaciones, por lo que se recomienda un mínimo de 6-8 GB de VRAM.
- GPU recomendadas: cualquier GPU CUDA compatible con CUDA 13 y cuDNN 9; tarjetas consumer como RTX 4090 o RTX 3090 son suficientes para la variante fp16. Para lotes grandes conviene A100 o H100.
- Cabe en GPU consumer: sí, la variante `cuda_fp16` está pensada para GPUs de consumo con al menos 6-8 GB de VRAM.
- Opciones de despliegue: ONNX Runtime 1.32.0 (probado), con la librería NeuralCodecs 0.5.0 para .NET/C#; también puede consumirse desde Python u otros lenguajes mediante la API de ONNX Runtime. El códec se descarga por separado desde NeuralCodecs/Qwen3-TTS-12Hz-Codec-ONNX.
- Latencia y throughput: no disponibles. La captura de grafos CUDA en los pasos de decode sugiere una latencia reducida por token, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-Base-ONNX (este) | 1,7B | limitado por `max_position_embeddings` | 10 | Apache 2.0 | ONNX, CPU y GPU |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | 1,7B | no disponible | 10 | no disponible en la informacion | PyTorch (checkpoint original) |
| NeuralCodecs/Qwen3-TTS-12Hz-Codec-ONNX | no disponible | no disponible | no disponible | no disponible en la informacion | ONNX (códec complementario) |

No se dispone de datos de benchmarks ni de otros modelos TTS comparables en la información proporcionada, por lo que la comparación se limita a parámetros, idiomas, licencia y formato de distribución.

## Limitaciones y advertencias

- Riesgo de alucinación y artefactos de audio: la model card reporta que en `cpu_int8` el primer código del talker puede diferir cuando los dos logits superiores están próximos, lo que puede introducir variaciones audibles en la voz.
- La clonación de voz exige una grabación de referencia y su transcripción para el modo in-context; la calidad del clon depende de la calidad y duración de esa muestra.
- Sesgos conocidos: no se documentan en la información disponible; al ser una exportación del modelo base de Qwen, hereda los sesgos de sus datos de entrenamiento, no detallados aquí.
- Limitaciones de contexto: la longitud máxima de secuencia está acotada por `max_position_embeddings` de `talker_config`, cuyo valor concreto no se indica; los textos muy largos deben trocearse.
- Restricciones de licencia: la exportación es Apache 2.0, pero conviene verificar las condiciones del modelo base original y del códec antes de un uso comercial a gran escala.
- Dependencia de versiones concretas: probado con ONNX Runtime 1.32.0; `cuda_fp16` requiere CUDA 13 y cuDNN 9, lo que puede complicar despliegues en entornos con versiones anteriores.
- El códec no está incluido en este repositorio y debe descargarse por separado; la estructura de carpetas (códec en una carpeta `codec` junto al modelo) es un requisito para la carga local.
- El número de descargas y likes es cero en el momento de la consulta, lo que indica que es una exportación reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NeuralCodecs/Qwen3-TTS-12Hz-1.7B-Base-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Códec ONNX complementario: https://huggingface.co/NeuralCodecs/Qwen3-TTS-12Hz-Codec-ONNX
- Repositorio de la librería NeuralCodecs: https://github.com/DillionLowry/NeuralCodecs
