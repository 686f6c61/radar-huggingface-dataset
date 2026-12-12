# Younicorn/whisper-medium-ONNX

## Resumen

Younicorn/whisper-medium-ONNX es una distribucion en formato ONNX del modelo de reconocimiento automatico del habla openai/whisper-medium, publicada por el usuario Younicorn. No se trata de un modelo nuevo ni de un reentrenamiento: es una conversion del checkpoint original de OpenAI a grafos ONNX en multiples precisiones, agrupados en un unico repositorio. El objetivo es facilitar el despliegue de Whisper medium en entornos que no usan PyTorch, como aplicaciones en C++, C#, transformers.js o cualquier runtime compatible con ONNX Runtime.

El modelo base, Whisper medium, es un transformer encoder-decoder de 769 millones de parametros entrenado por OpenAI para transcripcion y traduccion de voz, con una ventana de audio de 30 segundos por segmento. Esta version ONNX conserva esa arquitectura y anade variantes cuantizadas (fp16, fp8, int16, q4, q4f16, q8f16) con pesos externos en ficheros `*.onnx_data`, lo que permite elegir el equilibrio entre calidad, velocidad y consumo de VRAM segun el hardware disponible.

La relevancia de esta ficha es practica: el autor publica mediciones de WER y de velocidad sobre una RTX 4070 Ti con ONNX Runtime 1.29, algo poco habitual en conversiones ONNX de terceros. No obstante, el repositorio tiene cero descargas y cero likes en el momento de la consulta, y no cuenta con pipeline declarado ni idiomas listados en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium, openai/whisper-medium) |
| Parametros totales | no disponible en la informacion proporcionada (el modelo base Whisper medium tiene 769 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), q4 (4 bits, computo fp32), q4f16 (4 bits, computo fp16), q8f16 (8 bits, computo fp16) |
| Idiomas soportados | no disponible en los metadatos del repositorio; el modelo base es multilingue |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es openai/whisper-medium, un transformer encoder-decoder disenado para tareas de voz: transcripcion multilingue, traduccion al ingles y deteccion de actividad de voz, entre otras. El encoder procesa espectrogramas log-Mel de 30 segundos y el decoder genera tokens de texto de forma autorregresiva. Esta publicacion no modifica ni reentrena la arquitectura: se limita a exportar el checkpoint a ONNX y a generar variantes cuantizadas.

El autor no documenta el proceso de exportacion ni el dataset de calibracion empleado para las cuantizaciones. Si indica que los grafos float32 son la referencia a partir de la cual se construyen el resto y que no se publican. Tambien senala que las variantes que perdian calidad fueron eliminadas en lugar de listarse. No hay informacion sobre RLHF, DPO ni sobre la composicion del corpus de entrenamiento original, que corresponde integramente a OpenAI.

## Capacidades

- Transcripcion automatica del habla en multiples idiomas, heredada de Whisper medium.
- Traduccion de voz a texto en ingles.
- Deteccion de actividad de voz y tareas auxiliares del modelo base.
- Ejecucion en ONNX Runtime desde Python, C++, C# y transformers.js.
- Despliegue en GPU (CUDA, WebGPU), NPU y CPU segun la precision elegida.
- Soporte de cuantizacion de 4 y 8 bits para reducir huella de memoria.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, ya que no son propias de un modelo ASR.

## Casos de uso

- Transcripcion por lotes en servidores sin PyTorch: la variante `fp16` permite procesar audio a 13,8 veces tiempo real en una RTX 4070 Ti, util para pipelines de subtitulado.
- Subtitulado en tiempo casi real en aplicaciones de escritorio: `q4f16` alcanza 17,8 veces tiempo real con 3.821 MB de VRAM, adecuado para equipos con GPU de gama media.
- Transcripcion en el navegador con transformers.js: las variantes `fp16` y `q4f16` estan pensadas para WebGPU, lo que permite dictado o subtitulos sin backend.
- Despliegue en CPU en entornos sin GPU: la variante `q4` esta orientada a CPU y conserva un WER de 6,28 % en FLEURS-en.
- Integracion en aplicaciones .NET o C++ nativas: al ser grafos ONNX con pesos externos, se cargan directamente desde ONNX Runtime sin dependencias de Python.
- Transcripcion de audio largo en frances: `q4` obtiene un WER de 7,57 % en el conjunto long-fr, el mejor de las variantes medidas, lo que lo hace apto para reuniones o podcasts.
- Procesamiento en NPU: la variante `int16` esta disenada para aceleradores NPU con fidelidad 0,999 respecto a float32.

## Benchmarks y rendimiento

El autor publica mediciones sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29. La calidad se expresa como WER (menor es mejor) o como fidelidad coseno respecto al grafo float32 (1 = identico).

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 3.256 MB | GPU, WebGPU | waves-fr held 4354,25; fleurs-en WER 7,36 %; fleurs-fr WER 6,42 %; long-fr WER 10,26 % | 13,8x tiempo real | 2.900 MB |
| fp8 | 1.227 MB | CUDA, TensorRT | fidelidad 0,985 | no disponible | no disponible |
| int16 | 1.517 MB | NPU | fidelidad 0,999 | no disponible | no disponible |
| q4 | 1.504 MB | CPU | waves-fr held 4621,25; fleurs-en WER 6,28 %; fleurs-fr WER 6,91 %; long-fr WER 7,57 % | no disponible | no disponible |
| q4f16 | 1.218 MB | GPU, WebGPU | waves-fr held 2876,23; fleurs-en WER 5,71 %; fleurs-fr WER 6,34 %; long-fr WER 8,77 % | 17,8x tiempo real | 3.821 MB |
| q8f16 | 2.001 MB | GPU, wasm | waves-fr held 3212,24; fleurs-en WER 5,57 %; fleurs-fr WER 5,97 %; long-fr WER 9,36 % | 17,8x tiempo real | 5.215 MB |

No se proporcionan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM medida: 2.900 MB para `fp16`, 3.821 MB para `q4f16` y 5.215 MB para `q8f16` en una RTX 4070 Ti.
- GPU recomendadas: RTX 4070 Ti o superior para las variantes GPU medidas; CUDA y TensorRT para `fp8`; NPU para `int16`.
- Cabe en GPU de consumo: si, las variantes `fp16`, `q4f16` y `q8f16` caben en tarjetas de 8 GB o mas; `q4` esta pensada para CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), CUDA, WebGPU, wasm y NPU.
- Latencia y throughput: 13,8x tiempo real con `fp16` y 17,8x tiempo real con `q4f16` y `q8f16` en la RTX 4070 Ti; sin datos para `fp8`, `int16` ni `q4`.
- El repositorio ocupa 10,7 GB en total por incluir todas las precisiones.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Contexto de audio | Notas |
|---|---|---|---|---|---|
| Younicorn/whisper-medium-ONNX | 769 M (base) | ONNX multi-precision | apache-2.0 | 30 s por ventana (base) | Conversion de terceros con mediciones propias |
| openai/whisper-medium | 769 M | PyTorch (safetensors/bin) | apache-2.0 | 30 s por ventana | Modelo original, requiere PyTorch |
| openai/whisper-small | 244 M | PyTorch | apache-2.0 | 30 s por ventana | Menor calidad, menor coste |
| openai/whisper-large-v3 | 1.550 M | PyTorch | apache-2.0 | 30 s por ventana | Mayor calidad y coste |

Los datos de parametros y contexto de los modelos comparados provienen del conocimiento general de la familia Whisper; la informacion proporcionada solo detalla el modelo base y sus variantes ONNX.

## Limitaciones y advertencias

- Repositorio sin descargas ni likes: no hay evidencia de uso en produccion ni validacion independiente.
- El autor no documenta el proceso de exportacion ni el conjunto de calibracion de las cuantizaciones, lo que dificulta reproducir los resultados.
- Los grafos float32 de referencia no se publican, por lo que la fidelidad reportada no es verificable de forma directa.
- Solo se miden velocidades y VRAM para algunas precisiones; `fp8`, `int16` y `q4` carecen de datos de rendimiento.
- Whisper medium puede alucinar texto en silencios o audio ruidoso, limitacion conocida del modelo base.
- La ventana de audio es de 30 segundos por segmento; audios mas largos requieren troceado y gestion de solapamientos.
- Los metadatos no declaran idiomas soportados; la cobertura linguistica depende del modelo base.
- Licencia apache-2.0, permisiva para uso comercial, pero conviene conservar la atribucion a OpenAI y al autor de la conversion.
- No hay garantia de mantenimiento ni de soporte por parte del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/whisper-medium-ONNX
- Modelo base: https://huggingface.co/openai/whisper-medium
- Repositorio de OpenAI Whisper (codigo): https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
