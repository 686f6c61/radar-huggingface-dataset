# ramblingpolymath/rewind-qwen3-onnx-int8

## Resumen

Rewind Qwen3 ONNX INT8 es un paquete de conversión de formato que empaqueta dos modelos de Qwen en ONNX cuantizado a INT8: Qwen3-ASR-0.6B (reconocimiento automático del habla) y Qwen3-ForcedAligner-0.6B (alineamiento forzado entre audio y transcripción). Lo publica el usuario ramblingpolymath como parte del proyecto Rewind para Windows, y no introduce ningún entrenamiento ni ajuste fino: son exclusivamente conversiones de los pesos originales de Qwen a un formato ejecutable con ONNX Runtime 1.28 o superior.

El interés práctico está en que permite ejecutar ASR y alineamiento temporal de audio en Windows sobre CPU y GPU (DirectML, TensorRT-RTX) sin depender de PyTorch, con pesos de 8 bits en bloques de 32 con una escala por bloque (`MatMulNBits` de com.microsoft). El paquete incluye además una variante FP16 del encoder pensada para proveedores de GPU, y una tabla de embeddings en GGUF Q8_0 que el decoder necesita como entrada.

El tamaño real de los pesos safetensors declarados es de 155.582.464 parámetros (aproximadamente 0,6B), coherente con los modelos base. El repositorio ocupa 3,0 GB e incluye tanto los grafos ONNX como los ficheros auxiliares (config, vocab, merges, tokenizer). Es un artefacto muy especializado: útil si ya se trabaja con el stack de Rewind o con ONNX Runtime en Windows, y poco relevante fuera de ese contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) para ASR y para alineamiento forzado; exportado a grafos ONNX |
| Parametros totales | 155.582.464 (pesos safetensors declarados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`MatMulNBits`, bloques de 32, una escala por bloque); encoder tambien en FP16; embeddings en GGUF Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`.onnx` + `.data`), GGUF (tabla de embeddings) y safetensors (pesos de referencia) |

## Arquitectura y entrenamiento

El paquete contiene dos modelos independientes. Por un lado, Qwen3-ASR-0.6B se divide en un encoder de audio (entrada `mel` de forma [1,128,T], salida `audio_features` de forma [1,N,1024]) y un decoder de texto autorregresivo que recibe `inputs_embeds`, `attention_mask` y `past_key_values.*`, y devuelve logits de la última posición y las claves/valores presentes. Por otro, Qwen3-ForcedAligner-0.6B se exporta como un grafo único que recibe `input_ids`, `input_features`, `attention_mask` y `feature_attention_mask`, y produce logits de forma [1,T,5000] para alinear tokens con tramos de audio.

No hay entrenamiento ni ajuste fino: el autor lo declara explícitamente como conversión de formato. El encoder INT8 deriva de una exportación FP32 de andrewleech/qwen3-asr-0.6b-onnx (commit 4fc24a14) y se cuantiza; la variante FP16 se obtiene expandiendo las operaciones fusionadas de ONNX Runtime y convirtiendo con onnxconverter-common 1.16.0, de modo que usa solo operadores estándar y carga también en TensorRT-RTX. El decoder se construye con onnxruntime-genai 0.20.0 (`-p int8 -e cpu`, `exclude_embeds`) a partir del checkpoint de Qwen3-ASR-0.6B (commit 5eb14417), con ediciones para emitir logits de la última posición y calcular la longitud total a partir de la suma de la máscara. El alineador se cuantiza desde una exportación FP32 de valoomba/Qwen3-ForcedAligner-0.6B-ONNX (commit 261c9ed1).

## Capacidades

- Reconocimiento automático del habla (ASR) a partir de características mel, mediante el encoder y el decoder de Qwen3-ASR-0.6B.
- Alineamiento forzado entre audio y transcripción, con salida de logits por token sobre 5000 clases, útil para obtener marcas temporales.
- Ejecución sobre ONNX Runtime 1.28+ en Windows, con proveedores CPU y DirectML, y compatibilidad con TensorRT-RTX para la variante FP16 del encoder.
- Inferencia con caché KV explícita (`past_key_values.*` / `present.*`), adecuada para decodificación incremental.
- Paquete autocontenido: cada carpeta incluye `config.json`, `vocab.json`, `merges.txt` y `tokenizer_config.json`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes, visión o audio más allá del pipeline ASR: no disponible.

## Casos de uso

- Transcripción por lotes en Windows: usar el encoder INT8 y el decoder en el proveedor CPU para convertir ficheros de audio en texto sin instalar PyTorch, aprovechando el grafo ya cuantizado.
- Subtitulado con marcas temporales: combinar el ASR con el alineador forzado para obtener los límites temporales de cada token o palabra a partir de la transcripción y el audio.
- Aplicaciones de escritorio nativas: integrar los grafos ONNX en una app Windows que distribuya el modelo dentro del propio instalador, dado que el paquete es autocontenido y pesa 3,0 GB.
- Aceleración en GPU con DirectML: usar `encoder-fp16.onnx` en equipos con GPU compatible (por ejemplo, RTX Spark N1X en ARM64), validando antes la corrección frente al proveedor CPU.
- Aceleración con TensorRT-RTX: desplegar el encoder FP16 en pipelines NVIDIA que exijan operadores ONNX estándar y no admitan operadores fusionados de com.microsoft.
- Búsqueda y análisis de audio a escala: transcribir y alinear entrevistas, reuniones o archivos de archivo para indexar por fragmentos temporales, ejecutando el decoder en CPU y el encoder en GPU.
- Prototipado de investigación en ASR: usar los grafos como referencia reproducible de Qwen3-ASR-0.6B para experimentos de cuantización o comparación de proveedores de ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numérica; el paquete ocupa 3,0 GB en disco y los pesos declarados son 155,6M de parámetros, por lo que la huella en memoria es moderada.
- GPU probadas por el autor: NVIDIA RTX Spark N1X (ARM64) con DirectML y TensorRT-RTX; en esa máquina el encoder INT8 produjo resultados incorrectos y el encoder FP16 funcionó correctamente.
- Cabe en GPU de consumo: no hay lista oficial, pero el tamaño del modelo (0,6B) sugiere que sí; el autor no lo confirma.
- CPU probada: Intel Core Ultra 7 355 con gráficos integrados Intel, Windows 11.
- Proveedores de ejecución: CPU y DirectML; el decoder es solo para CPU porque DirectML calcula mal sus pesos de 8 bits.
- Opciones de despliegue: ONNX Runtime 1.28+ (y onnxruntime-genai 0.20.0 para construir el decoder); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ramblingpolymath/rewind-qwen3-onnx-int8 | 155,6M | no disponible | ONNX INT8/FP16, GGUF Q8_0 | Apache-2.0 | Conversion para Windows, sin entrenamiento |
| Qwen/Qwen3-ASR-0.6B | no disponible | no disponible | safetensors | no disponible | Modelo base original de ASR |
| Qwen/Qwen3-ForcedAligner-0.6B | no disponible | no disponible | safetensors | no disponible | Modelo base original de alineamiento forzado |
| andrewleech/qwen3-asr-0.6b-onnx | no disponible | no disponible | ONNX FP32 | no disponible | Exportacion FP32 de origen del encoder |
| valoomba/Qwen3-ForcedAligner-0.6B-ONNX | no disponible | no disponible | ONNX FP32 | no disponible | Exportacion FP32 de origen del alineador |

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo nuevo: hereda los sesgos y errores de Qwen3-ASR-0.6B y Qwen3-ForcedAligner-0.6B.
- El decoder solo funciona con el proveedor CPU; DirectML calcula incorrectamente sus pesos de 8 bits.
- En la máquina NVIDIA probada, el encoder INT8 con DirectML produjo salidas erróneas que hacían entrar en bucle al decoder; hay que validar cada GPU frente al proveedor CPU antes de usarla.
- `encoder-fp16.onnx` no es apto para el proveedor CPU: ONNX Runtime vuelve a fusionar GELU en una operación sin kernel FP16 de CPU.
- El decoder recibe embeddings, no ids de token; hay que cargar `embed_tokens.gguf` (Q8_0) por separado.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe sin verificar el modelo base.
- Riesgo de alucinación y de transcripciones incorrectas en audio con ruido o solapamiento de hablantes: no hay evaluación publicada en la información disponible.
- Licencia Apache-2.0, permisiva para uso comercial, pero conviene revisar también las condiciones de los modelos base y de las exportaciones de origen.
- Dependencia de ONNX Runtime 1.28+ y de Windows como entorno probado; otros sistemas no están validados.

## Enlaces

- https://huggingface.co/ramblingpolymath/rewind-qwen3-onnx-int8
- https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- https://huggingface.co/andrewleech/qwen3-asr-0.6b-onnx
- https://huggingface.co/valoomba/Qwen3-ForcedAligner-0.6B-ONNX
