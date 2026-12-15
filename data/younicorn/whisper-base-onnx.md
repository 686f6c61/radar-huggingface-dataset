# Younicorn/whisper-base-ONNX

## Resumen

whisper-base-ONNX es una conversión a formato ONNX del modelo de reconocimiento automático de voz openai/whisper-base, publicada por el usuario Younicorn. El repositorio empaqueta el grafo del modelo en varias precisiones numéricas (fp16, fp8, int16 y q8f16), con los pesos externos en ficheros `*.onnx_data` adyacentes, de modo que cualquier programa basado en ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente sin necesidad de convertir el modelo original.

El modelo subyacente es Whisper base de OpenAI, un transformer encoder-decoder de 74 millones de parámetros orientado a transcripción de audio y traducción de voz. La aportación de esta publicación no es arquitectónica sino de despliegue: ofrece variantes cuantizadas con distintos compromisos de tamaño, calidad y plataforma objetivo (GPU con CUDA, CPU, NPU, WebGPU, WASM, TensorRT), lo que facilita la inferencia en entornos donde el stack de PyTorch no está disponible o resulta demasiado pesado.

Es relevante para desarrolladores que necesitan integrar transcripción de voz en aplicaciones de escritorio, web o embebidas con un footprint reducido (la variante fp8 ocupa 78 MB) y sin dependencias de frameworks de deep learning completos. La licencia Apache 2.0 del modelo original se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base) |
| Parametros totales | 74 millones (modelo base openai/whisper-base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (Whisper base procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8f16 (pesos 8 bits, computo fp16) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint openai/whisper-base, un transformer encoder-decoder de 74 millones de parámetros diseñado para tareas de reconocimiento automático de voz. El repositorio publica grafos ONNX separados por componente y precisión (`onnx/{component}_{precision}.onnx`), con los pesos externos almacenados en ficheros adyacentes `*.onnx_data`. No se proporcionan detalles sobre el entrenamiento del modelo original en la información disponible, más allá de que deriva de openai/whisper-base.

La innovación técnica de esta publicación reside en el empaquetado multiformato: se ofrecen cuatro precisiones con distintos compromisos. Las variantes fp16 (146 MB) y q8f16 (105 MB) están orientadas a GPU, CPU, WASM y WebGPU; fp8 (78 MB) requiere TensorRT o CUDA; int16 (289 MB) está pensada para NPU, CPU, WebNN y WASM. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas, y los grafos float32 de referencia no se publican. La variante fp8 no incluye `decoder_with_past_model`, por lo que debe combinarse con el de fp16.

## Capacidades

- Transcripción automática de voz (ASR) en inglés y francés, según las métricas reportadas (WER sobre fleurs-en, fleurs-fr y audio largo en francés).
- Traducción de voz a texto (capacidad inherente de la familia Whisper; no verificada en la información proporcionada para esta conversión).
- Inferencia multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, NPU y TensorRT.
- Ejecución con pesos externos, apta para entornos con memoria limitada.
- No se documentan capacidades de tool calling, agentes, visión ni audio generativo.

## Casos de uso

- Transcripción en aplicaciones web del navegador: la variante fp16 o q8f16 puede cargarse con ONNX Runtime Web (WebGPU o WASM) para transcribir audio sin backend, gracias a su tamaño reducido (105-146 MB).
- Subtitulado automático en aplicaciones de escritorio: integración en C++ o C# mediante ONNX Runtime, con la variante fp16 en GPU CUDA para transcripción en tiempo real (38,7x tiempo real en RTX 4070 Ti).
- Procesamiento por lotes en servidor con TensorRT: la variante fp8 (78 MB, W8A8) ofrece 39,1x tiempo real y 663 MB de memoria, adecuada para pipelines de transcripción de alto volumen en GPU NVIDIA.
- Inferencia en dispositivos embebidos o NPU: la variante int16 (A16W8, 289 MB) está pensada para NPU, CPU y WebNN, útil en dispositivos con aceleradores dedicados sin soporte CUDA.
- Aplicaciones de bajo consumo en CPU: la variante q8f16 (105 MB) mantiene calidad cercana a fp16 (WER 11,34 % en fleurs-en frente a 11,15 %) con menor tamaño, apta para equipos sin GPU.
- Integración en pipelines de transcripción de audio largo: el modelo reporta WER de 30,54 % en audio largo en francés con fp16, lo que permite segmentar y transcribir grabaciones extensas en entornos controlados.

## Benchmarks y rendimiento

| Precision | Tamano | Calidad | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 146 MB | fleurs-en WER 11,15 %; fleurs-fr WER 25,10 %; long-fr WER 30,54 % | 38,7x tiempo real (GPU) | 755 MB |
| fp8 | 78 MB | fidelidad a float32: 0,996 | 39,1x tiempo real (TensorRT) | 663 MB |
| int16 | 289 MB | fidelidad a float32: 0,999 | No medida | No medida |
| q8f16 | 105 MB | fleurs-en WER 11,34 %; fleurs-fr WER 25,63 %; long-fr WER 30,63 % | 44,8x tiempo real (GPU) | 721 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno frente al grafo float32. La velocidad y memoria de fp8 corresponden a la ganancia sobre fp16 en TensorRT aplicada a la fila fp16.

## Requisitos de hardware

- VRAM estimada: entre 663 MB (fp8 en TensorRT) y 755 MB (fp16) en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: NVIDIA RTX 4070 Ti (medida), cualquier GPU con CUDA para fp16/q8f16, TensorRT para fp8.
- Cabe en GPU consumer: sí, con menos de 1 GB de memoria en carga ligera.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT, WebGPU, WASM, WebNN, NPU.
- Latencia y throughput: 38,7x tiempo real (fp16, GPU), 39,1x (fp8, TensorRT), 44,8x (q8f16, GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| whisper-base-ONNX (esta ficha) | 74 M | No disponible | apache-2.0 | ONNX (fp16, fp8, int16, q8f16) | Conversion cuantizada de openai/whisper-base |
| openai/whisper-base | 74 M | No disponible | apache-2.0 | PyTorch/safetensors | Modelo original sin cuantizar |
| whisper-small | 244 M | No disponible | apache-2.0 | PyTorch | Mayor tamano y calidad, no disponible en este repo |

No se dispone de datos comparativos de rendimiento frente a whisper-small ni whisper-large en la información proporcionada.

## Limitaciones y advertencias

- La variante fp8 no incluye `decoder_with_past_model`; es obligatorio usar el de fp16 para decodificación con caché.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir las métricas de fidelidad sin el modelo original.
- Las métricas de WER solo cubren inglés y francés; el rendimiento en otros idiomas no está documentado.
- El WER en audio largo en francés (30,54 %) es notablemente alto, lo que limita su uso en grabaciones extensas sin segmentación.
- Riesgo de alucinación inherente a los modelos Whisper en audio con ruido o silencios.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo original y conviene verificar obligaciones de atribución.
- El repositorio tiene 35 descargas y 0 likes, lo que indica poca validación comunitaria de esta conversión concreta.
- No se documentan sesgos específicos de esta conversión.

## Enlaces

- https://huggingface.co/Younicorn/whisper-base-ONNX
- https://huggingface.co/openai/whisper-base
