# NeuralCodecs/Qwen3-TTS-12Hz-0.6B-Base-ONNX

## Resumen

Qwen3-TTS-12Hz-0.6B-Base-ONNX es la exportación a formato ONNX del modelo de síntesis de voz Qwen3-TTS-12Hz-0.6B-Base, desarrollado originalmente por el equipo Qwen de Alibaba y convertido a ONNX Runtime por el proyecto NeuralCodecs. El modelo resuelve la generación de voz natural a partir de texto con capacidad de clonación de voz zero-shot: a partir de una grabación de referencia y su transcripción, reproduce el timbre y el estilo del hablante en el audio generado. Su relevancia radica en que ofrece esta funcionalidad en un paquete de 0,6 mil millones de parámetros que puede ejecutarse tanto en GPU CUDA como en CPU, con una variante cuantizada a int8, lo que lo hace desplegable en entornos sin acelerador dedicado.

La exportación incluye tres variantes (cuda_fp16, cpu_fp32 y cpu_int8) y separa el modelo en varios grafos ONNX: un talker autorregresivo con GroupQueryAttention y caché KV, un code predictor que genera los 15 códigos residuales de cada trama, y grafos auxiliares de embeddings y de codificador de hablante. El códec de audio se distribuye en un repositorio aparte. El modelo soporta diez idiomas, entre ellos el español, y se publica bajo licencia Apache 2.0.

El modelo está pensado para desarrolladores que quieran integrar TTS con clonación de voz en aplicaciones .NET o en pipelines basados en ONNX Runtime, evitando la dependencia de PyTorch en producción. La exportación está verificada contra la generación greedy en fp32 de PyTorch, con métricas de coincidencia de códigos y similitud de logits documentadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (talker) con GroupQueryAttention y caché KV, más code predictor para códigos residuales; exportado a grafos ONNX |
| Parametros totales | 0,6 mil millones (aproximado, según el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la caché KV está limitada por max_position_embeddings de talker_config, valor no publicado) |
| Tipos de cuantizacion | fp16 (cuda_fp16), fp32 (cpu_fp32), int8 con MatMulNBits en el talker (cpu_int8) |
| Idiomas soportados | chino, inglés, alemán, italiano, portugués, español, japonés, coreano, francés, ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos talker.onnx, code_predictor.onnx, text_embed.onnx, codec_embed.onnx, residual_embed.onnx, speaker_encoder.onnx) |

## Arquitectura y entrenamiento

El modelo original Qwen3-TTS-12Hz-0.6B-Base es un sistema de síntesis de voz de dos etapas. La primera etapa, el talker, es un transformer autorregresivo que opera sobre embeddings de texto y de códec y produce tokens de audio; la exportación ONNX lo implementa como un único grafo que combina prefill y decode mediante el operador GroupQueryAttention, con caché KV de 8 cabezas y dimensión 128 por cabeza. La segunda etapa, el code predictor, predice los 15 códigos residuales de cada trama con su propia caché KV, aplicando muestreo configurable (temperatura, top-k y top-p) por fila del lote. El códec de audio, que convierte los códigos en forma de onda a 24 kHz, se distribuye por separado en NeuralCodecs/Qwen3-TTS-12Hz-Codec-ONNX.

La clonación de voz se implementa mediante un codificador de hablante que procesa un espectrograma mel (FFT de 1024 puntos, hop de 256, 128 bins entre 0 y 12 kHz) y produce un embedding de hablante, que puede combinarse con clonación en contexto a partir de la transcripción de referencia. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineamiento o RLHF en la información proporcionada. La exportación soporta lotes de hasta 64 filas (max_batch), posiciones de caché independientes por fila y replay de grafos CUDA capturados para los pasos de decode.

## Capacidades

- Síntesis de voz a partir de texto con salida mono float32 a 24 kHz.
- Clonación de voz zero-shot a partir de una grabación de referencia y su transcripción (clonación en contexto) o solo con el embedding de hablante (x-vector).
- Soporte multilingüe en diez idiomas: chino, inglés, alemán, italiano, portugués, español, japonés, coreano, francés y ruso.
- Muestreo configurable por fila en el code predictor: temperatura, top-k, top-p y números aleatorios por lote.
- Procesamiento por lotes de hasta 64 secuencias con longitudes de prompt distintas mediante prefill individual y decode conjunto.
- Ejecución en GPU CUDA (fp16) y en CPU (fp32 e int8) sin dependencia de PyTorch.
- Integración con la librería NeuralCodecs 0.5.0 para C#/.NET, que descarga automáticamente el modelo y el códec.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de voz para clonación.

## Casos de uso

- Clonación de voz para locuciones personalizadas: a partir de una grabación de referencia y su transcripción, el modelo genera audio nuevo con el timbre del hablante, útil para doblaje o contenido editorial con voces consistentes.
- Generación de audiolibros y contenido largo en español: el modelo sintetiza texto en castellano a 24 kHz con una voz clonada, y el procesamiento por lotes permite encadenar fragmentos manteniendo la misma identidad de voz.
- Asistentes de voz en aplicaciones .NET: la librería NeuralCodecs permite integrar el TTS en servicios C# sin PyTorch, llamando a OnnxModels.CreateQwen3TtsAsync con la variante cuda_fp16 o cpu_int8 según el hardware disponible.
- Sistemas de respuesta de voz interactiva (IVR) en CPU: la variante cpu_int8 ejecuta el talker con pesos de 8 bits y mantiene el code predictor en fp32, lo que permite desplegar TTS en servidores sin GPU con una calidad verificada frente a PyTorch.
- Localización de contenido multimedia: con soporte para diez idiomas, el modelo puede generar pistas de voz en distintos idiomas a partir de un mismo guion, manteniendo el estilo del hablante de referencia.
- Prototipado e investigación en TTS: los grafos ONNX documentados y las métricas de verificación permiten comparar variantes de cuantización y estudiar el impacto del muestreo (top-k, top-p, temperatura) en la fidelidad de la clonación.
- Generación de voces para videojuegos o aplicaciones de accesibilidad: la clonación zero-shot y el procesamiento por lotes facilitan producir muchas líneas de diálogo con una voz de referencia coherente.

## Benchmarks y rendimiento

El autor publica una verificación teacher-forced contra la generación greedy en fp32 de PyTorch, sobre dos textos con clonación en contexto y solo x-vector, en prompts no usados para calibración. Se muestra el peor valor sobre todos los casos:

| Variante | Primer código del talker | Coseno de logits del talker | Códigos greedy del predictor | Códigos muestreados del predictor |
|---|---|---|---|---|
| cuda_fp16 | 100% | 1.00000 | 96,9% | 95,75% |
| cpu_fp32 | 100% | 1.00000 | 100% | 99,98% |
| cpu_int8 | 95,92% | 0,99981 | 100% | 99,98% |

En cpu_int8, el primer código del talker difiere cuando los dos logits más altos están próximos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 6,3 GB e incluye las tres variantes. La variante cuda_fp16 requiere pesos en fp16 con flujos residuales en fp32.
- GPU recomendadas: cualquier GPU compatible con CUDA 13 y cuDNN 9 para la variante cuda_fp16; no se especifican modelos concretos (A100, H100, RTX 4090) en la información proporcionada.
- CPU: las variantes cpu_fp32 y cpu_int8 están pensadas para ejecución en CPU; la variante int8 reduce el peso del talker a 8 bits manteniendo el code predictor en fp32.
- Despliegue: ONNX Runtime 1.32.0 (probado por el autor) y la librería NeuralCodecs 0.5.0 para C#/.NET. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que con buffers fijos los pasos de decode pueden reutilizar un grafo CUDA capturado, lo que reduce la sobrecarga por paso.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base Qwen/Qwen3-TTS-12Hz-0.6B-Base comparte arquitectura y licencia Apache 2.0, pero se distribuye en formato PyTorch; esta exportación ONNX se diferencia por su ejecución en ONNX Runtime y sus variantes de cuantización. No se conocen alternativas comparables con datos verificables en la información disponible.

## Limitaciones y advertencias

- El primer código del talker en cpu_int8 puede diferir del resultado de PyTorch cuando los dos logits más altos están próximos (95,92% de coincidencia en la verificación), lo que puede introducir variaciones audibles en casos límite.
- La clonación de voz exige una grabación de referencia y, para la clonación en contexto, su transcripción; la calidad del resultado depende de la calidad de ambas.
- No se documentan sesgos conocidos del modelo ni del dataset de entrenamiento en la información proporcionada.
- Riesgo de alucinación o artefactos en la síntesis no cuantificado; no hay datos publicados al respecto.
- La longitud de contexto y la capacidad máxima de la caché KV dependen de max_position_embeddings de talker_config, valor no publicado.
- El códec de audio se distribuye en un repositorio separado y debe colocarse en una carpeta codec junto al modelo para la carga local.
- La variante cuda_fp16 requiere CUDA 13 y cuDNN 9, lo que puede limitar su despliegue en entornos con versiones anteriores.
- Licencia Apache 2.0: permite uso comercial, pero el uso de clonación de voz debe cumplir la normativa aplicable sobre derechos de imagen y voz de terceros.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralCodecs/Qwen3-TTS-12Hz-0.6B-Base-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Códec ONNX: https://huggingface.co/NeuralCodecs/Qwen3-TTS-12Hz-Codec-ONNX
- Repositorio NeuralCodecs: https://github.com/DillionLowry/NeuralCodecs
