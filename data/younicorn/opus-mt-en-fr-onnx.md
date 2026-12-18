# Younicorn/opus-mt-en-fr-ONNX

## Resumen

`Younicorn/opus-mt-en-fr-ONNX` es una conversion a ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-fr`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo traduce de ingles a frances y emplea la arquitectura Marian, un transformer encoder-decoder de tipo seq2seq disenado especificamente para traduccion neuronal.

La aportacion de este repositorio no es un modelo nuevo, sino el empaquetado del modelo base en grafos ONNX con multiples precisiones (fp16, fp8, int16, int8, q8 y mxfp4) en un unico repositorio. Esto permite ejecutar la traduccion con ONNX Runtime en Python, C++, C#, transformers.js, navegadores (WebGPU y WASM) y aceleradores como TensorRT. El modelo base tiene aproximadamente 77 millones de parametros y un contexto de 512 tokens, propio de los modelos Marian de OPUS.

Su relevancia actual radica en que ofrece una via sencilla para desplegar traduccion en entornos sin PyTorch, incluidos navegador y dispositivos con NPU, con opciones cuantizadas de entre 107 MB y 438 MB por grafo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | no disponible (el modelo base Marian de OPUS en esta direccion ronda los 77 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (los modelos Marian de OPUS usan tipicamente 512 tokens, no confirmado en la informacion) |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 estatico (W8A8), q8 dinamico, mxfp4 (4-bit float en bloques de 32) |
| Idiomas soportados | ingles (en) y frances (fr) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-en-fr` es un transformer encoder-decoder de la familia Marian, entrenado por el proyecto OPUS de la Universidad de Helsinki para traduccion automatica neuronal. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los modelos Marian de OPUS se entrenan con datos paralelos de OPUS y suelen emplear decodificacion por haz en inferencia.

La innovacion de este repositorio es el empaquetado multprecision en ONNX: cada componente se publica como `onnx/{component}_{precision}.onnx` con sus pesos externos al lado. El autor midio fidelidad (similitud coseno frente al grafo float32) y calidad de traduccion (chrF en wmt-en-fr) para cada precision, y elimino las variantes que perdian calidad o no aportaban nada. Los grafos float32 de referencia no se publican. La variante `mxfp4` almacena pesos como floats de 4 bits en bloques de 32 con una escala compartida (OCP Microscaling), pensada para GPUs que computan FP4; en la maquina de prueba no habia kernel para computar FP4, por lo que su calidad se midio decodificando los mismos pesos a float16.

## Capacidades

- Traduccion automatica de texto de ingles a frances, tarea principal del modelo.
- Generacion de texto seq2seq (pipeline `text2text-generation`).
- Ejecucion multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecucion en navegador via WebGPU y WASM con onnxruntime-web 1.30 o posterior.
- Ejecucion en aceleradores: CUDA, TensorRT, NPU, WebNN.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision.

## Casos de uso

- Traduccion de contenido web en el navegador: los grafos `fp16` (212 MB) y `q8` (107 MB) pueden cargarse con onnxruntime-web 1.30 o posterior via WebGPU o WASM, permitiendo traducir texto en cliente sin enviar datos a un servidor.
- Traduccion por lotes en servidor con GPU: la variante `fp16` alcanza 43,5 frases por segundo en una RTX 4070 Ti con CUDA, adecuada para procesar documentacion o articulos en pipelines de ingestion.
- Traduccion en CPU con bajo consumo de memoria: la variante `q8` ocupa 328 MB en memoria y rinde 3,2 frases por segundo en un Intel i7-8700K, util para entornos sin GPU.
- Despliegue en dispositivos con NPU: las variantes `int16` e `int8` estan orientadas a NPU, WebNN y WASM, apropiadas para portatiles y dispositivos edge.
- Integracion en aplicaciones .NET o C++: al ser grafos ONNX con pesos externos, se cargan directamente desde ONNX Runtime en C# o C++ sin dependencia de PyTorch.
- Servicio de traduccion en TensorRT: las variantes `fp8` (163 MB) y `mxfp4` (148 MB) estan pensadas para GPUs con soporte FP8 o FP4, reduciendo huella de memoria frente a `fp16`.
- Traduccion de soporte y atencion al cliente en tiempo real: con 43,5 frases por segundo en GPU, el modelo puede traducir turnos de conversacion con latencia baja, aunque limitado a pares ingles-frances.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (medidos en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Plataforma | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 212 MB | GPU, CPU, WebGPU, WASM | chrF 62,06 en wmt-en-fr | 43,5 frases/s (GPU) | 621 MB |
| fp8 | 163 MB | TensorRT, CUDA | fidelidad a float32: 0,998 | 42,9 frases/s | 554 MB |
| int16 | 438 MB | NPU, CPU, WebNN, WASM | fidelidad a float32: 1,000 | no disponible | no disponible |
| int8 | 437 MB | NPU, TensorRT, CPU, WebNN, WASM | chrF 2,91 en wmt-en-fr | 1,0 frases/s (CPU) | 737 MB |
| q8 | 107 MB | CPU, WASM | chrF 62,12 en wmt-en-fr | 3,2 frases/s | 328 MB |
| mxfp4 | 148 MB | TensorRT, CPU | chrF 62,32 en wmt-en-fr | no disponible | no disponible |

Notas del autor: la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila `fp16`; la calidad de `mxfp4` se midio con los pesos decodificados a float16 porque ONNX Runtime 1.29 no tiene kernel FP4 en la maquina de prueba. La metrica chrF de `int8` (2,91) indica una perdida de calidad severa en esa configuracion.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 328 MB (`q8`) y 737 MB (`int8`) de memoria de proceso; `fp16` requiere 621 MB y `fp8` 554 MB, segun las mediciones del autor.
- GPU recomendadas: RTX 4070 Ti (medida por el autor) para `fp16` y `fp8`; GPUs con soporte TensorRT para `fp8` e `int8`; GPUs con computo FP4 para `mxfp4`; NPUs para `int16` e `int8`.
- Cabe en GPU de consumo: si, todas las variantes caben ampliamente en cualquier GPU de consumo actual, incluidas GPUs integradas, dado que el mayor grafo ocupa 438 MB.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web 1.30 o posterior con WebGPU y WASM, TensorRT, WebNN, NPU.
- Latencia y throughput: 43,5 frases/s en GPU (`fp16`), 42,9 frases/s (`fp8`), 3,2 frases/s en CPU (`q8`) y 1,0 frases/s en CPU (`int8`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-en-fr-ONNX | no disponible (base Marian ~77 M) | no disponible | chrF 62,06 (fp16) en wmt-en-fr | apache-2.0 | ONNX multprecision |
| Helsinki-NLP/opus-mt-en-fr | no disponible (base Marian ~77 M) | no disponible | no disponible en la informacion | apache-2.0 | PyTorch / safetensors en Hugging Face |
| Otros modelos Marian OPUS en-fr | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |

La informacion disponible no permite comparar directamente con alternativas de traduccion de mayor tamano (por ejemplo, modelos NLLB o M2M-100) porque no se aportan sus datos de rendimiento en esta fuente.

## Limitaciones y advertencias

- El modelo solo cubre la direccion ingles a frances; no traduce a otros idiomas ni en sentido inverso.
- La variante `int8` estatica muestra una calidad muy degradada (chrF 2,91 frente a 62,06 de `fp16`); no debe usarse en produccion sin validacion previa.
- La variante `mxfp4` no tiene mediciones de velocidad ni memoria porque ONNX Runtime 1.29 carecia de kernel FP4 en la maquina de prueba; su rendimiento real en GPUs con computo FP4 no esta documentado.
- En navegador, el import `onnxruntime-web` antiguo puede producir salidas incorrectas con algunos grafos `fp16`; es necesario onnxruntime-web 1.30 o posterior con `onnxruntime-web/webgpu`.
- No se documentan sesgos, tasa de alucinacion ni limitaciones de contexto en la informacion proporcionada.
- La licencia apache-2.0 permite uso comercial, pero se hereda del modelo base Helsinki-NLP/opus-mt-en-fr y conviene verificar las condiciones del modelo original.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir las mediciones de fidelidad sin reconstruirlos.
- El repo ocupa 2,6 GB porque agrupa todas las precisiones; en despliegue conviene descargar solo la variante necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-fr-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-fr
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
