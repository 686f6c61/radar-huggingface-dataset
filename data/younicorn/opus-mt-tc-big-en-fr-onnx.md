# Younicorn/opus-mt-tc-big-en-fr-ONNX

## Resumen

`Younicorn/opus-mt-tc-big-en-fr-ONNX` es una coleccion de grafos ONNX derivados del modelo de traduccion automatica `Helsinki-NLP/opus-mt-tc-big-en-fr`, un sistema neuronal de traduccion ingles-frances basado en la arquitectura Marian (transformer encoder-decoder). El autor, Younicorn, publica en un unico repositorio multiples precisiones de cuantizacion (fp16, fp8, int16, int8, mxfp4, q4f16, q8 y una variante propietaria `yd-q4sf16`) para que cualquier runtime compatible con ONNX Runtime pueda cargarlas directamente en Python, C++, C# o transformers.js.

El modelo resuelve la traduccion de texto de ingles a frances con un enfoque de traduccion neuronal de secuencia a secuencia. Su relevancia practica radica en que ofrece alternativas de despliegue muy ligeras (desde 343 MB en `q8` hasta 1.041 MB en `int8`/`int16`) con fidelidad medida frente al grafo float32 de referencia y calidad BLEU/CHRF evaluada sobre el conjunto wmt-en-fr, lo que permite ejecutar traduccion de calidad en CPU, GPU consumer, WebGPU o incluso entornos WASM/NPU sin necesidad de infraestructura de servidor dedicada.

El repositorio ocupa 7,0 GB en total porque incluye todas las precisiones y los pesos externos (`*.onnx_data`) asociados a cada grafo. La licencia es CC-BY-4.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (FP8 E4M3 W8A8), int16 (A16W8), int8 (W8A8), mxfp4 (4-bit float, bloques de 32), q4f16 (4-bit pesos, compute fp16), q8 (int8 dinamico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media, compute fp16) |
| Idiomas soportados | ingles y frances (direccion en->fr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente, `Helsinki-NLP/opus-mt-tc-big-en-fr`, pertenece a la familia OPUS-MT de Helsinki-NLP, que utiliza la arquitectura Marian: un transformer encoder-decoder entrenado para traduccion automatica neuronal. La variante `tc-big` corresponde a un modelo de mayor capacidad dentro de la coleccion OPUS-MT. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion concreta no reside en el entrenamiento sino en la exportacion y cuantizacion: se generan grafos ONNX con pesos externos para cada precision, y se reporta la fidelidad (similitud coseno de las salidas frente al grafo float32 de referencia) y la calidad de traduccion (CHRF sobre wmt-en-fr) de cada variante. Las variantes que perdian calidad o no aportaban ganancia fueron eliminadas y no se listan. Los grafos float32 de referencia no se publican.

## Capacidades

- Traduccion automatica de texto de ingles a frances.
- Ejecucion en multiples backends via ONNX Runtime: GPU con CUDA, CPU, WebGPU, WASM, TensorRT, NPU y WebNN segun la precision.
- Carga directa desde Python, C++, C# y transformers.js.
- Variantes optimizadas para distintos compromisos de tamano, velocidad y fidelidad.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Traduccion de contenido web en el navegador: con la precision `q4f16` (352 MB) o `fp16` (683 MB) ejecutable en WebGPU/WASM, se puede traducir texto en cliente sin enviar datos a un servidor, reduciendo latencia y mejorando la privacidad.
- Traduccion por lotes en servidor con CPU: la variante `q8` (343 MB, 13,1 runs/s en CPU i7-8700K) permite procesar volumenes de documentos en infraestructura sin GPU manteniendo CHRF 63,61.
- Traduccion de baja latencia en GPU consumer: `fp16` alcanza 36,8 runs/s en una RTX 4070 Ti con 959 MB de memoria, adecuada para pipelines interactivos de traduccion en tiempo real.
- Despliegue en dispositivos edge o NPU: las variantes `int16` e `int8` estan pensadas para NPU, WebNN y WASM, lo que permite integrar traduccion en aplicaciones de escritorio o moviles con aceleracion dedicada.
- Integracion en aplicaciones .NET o C++: al ser grafos ONNX con pesos externos, se pueden cargar desde C# o C++ sin dependencias de Python, util en software de escritorio o sistemas embebidos.
- Traduccion en entornos con memoria muy restringida: `mxfp4` (345 MB) y `q8` (343 MB) ofrecen el menor consumo de memoria (363 MB en proceso para `q8`), aptos para contenedores ligeros o funciones serverless.
- Evaluacion y comparacion de tecnicas de cuantizacion: el repositorio publica fidelidad y CHRF por precision, lo que sirve como referencia para estudiar el impacto de cuantizacion en modelos de traduccion.

## Benchmarks y rendimiento

Datos publicados en la model card (medidos en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 683 MB | GPU, CPU, WebGPU, WASM | wmt-en-fr CHRF 63,93 | 36,8 runs/s (GPU) | 959 MB |
| fp8 | 554 MB | TensorRT, CUDA | fidelidad a float32: 0,997 | no disponible | no disponible |
| int16 | 1.041 MB | NPU, CPU, WebNN, WASM | fidelidad a float32: 1,000 | no disponible | no disponible |
| int8 | 1.041 MB | NPU, TensorRT, CPU, WebNN, WASM | fidelidad a float32: 0,929 | 9,6 runs/s | 1.125 MB |
| mxfp4 | 345 MB | TensorRT, CPU | wmt-en-fr CHRF 63,75 | no disponible | no disponible |
| q4f16 | 352 MB | GPU, CPU, WebGPU, WASM | wmt-en-fr CHRF 63,20 | 34,9 runs/s (GPU) | 805 MB |
| q8 | 343 MB | CPU, WASM | wmt-en-fr CHRF 63,61 | 13,1 runs/s | 363 MB |
| yd-q4sf16 | 363 MB | GPU, CPU, WASM | wmt-en-fr CHRF 63,85 | 35,6 runs/s (GPU) | 665 MB |

Notas de medicion segun la model card: la fidelidad es la similitud coseno frente al grafo float32 en entradas reales (1 = identico); la memoria es la del proceso en carga ligera; el tamano es lo que carga un programa (decoder fusionado o su par dividido, no ambos); una celda vacia indica que no se midio en esas condiciones. Un "run" es una llamada de todos los componentes sobre entradas grabadas.

## Requisitos de hardware

- VRAM estimada: entre 363 MB (q8 en proceso) y 1.125 MB (int8); fp16 requiere 959 MB en proceso y q4f16 805 MB.
- GPU recomendadas: cualquier GPU con CUDA para fp16/fp8/q4f16/yd-q4sf16; TensorRT para fp8, int8 y mxfp4. La medicion de referencia se hizo en una RTX 4070 Ti de 12 GB.
- Cabe en GPU consumer: si, con amplio margen; incluso en GPUs de gama baja por debajo de 2 GB de VRAM dedicada.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT, WebGPU, WASM, WebNN y NPU.
- Latencia y throughput: 36,8 runs/s en GPU con fp16, 35,6 con yd-q4sf16, 34,9 con q4f16 y 13,1 runs/s en CPU con q8 (i7-8700K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-tc-big-en-fr-ONNX | no disponible | no disponible | CHRF 63,2-63,93 segun precision | CC-BY-4.0 | ONNX en HF |
| Helsinki-NLP/opus-mt-tc-big-en-fr | no disponible | no disponible | referencia float32 | CC-BY-4.0 | PyTorch en HF |
| Otros modelos de traduccion en->fr | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otros modelos de traduccion en->fr no esta documentada en la informacion proporcionada. El unico punto de comparacion disponible es el modelo base `Helsinki-NLP/opus-mt-tc-big-en-fr`, del que este repositorio es una exportacion cuantizada a ONNX.

## Limitaciones y advertencias

- Solo soporta la direccion de traduccion ingles a frances; no es un modelo multilingue general.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos, pero al ser un modelo de traduccion neuronal puede producir traducciones inexactas o inventar contenido en entradas ambiguas o fuera de dominio.
- La longitud de contexto no esta documentada; las entradas muy largas pueden requerir segmentacion.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es necesario cumplir los terminos de atribucion del modelo base Helsinki-NLP.
- Las variantes cuantizadas pierden fidelidad frente al float32: int8 baja a 0,929 de similitud coseno, aunque la calidad CHRF en wmt-en-fr se mantiene por encima de 63 en las variantes medidas.
- Los grafos float32 de referencia no se publican, por lo que no se puede reproducir la comparacion de fidelidad desde el repositorio.
- El rendimiento reportado se midio en un hardware concreto (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29); en otras configuraciones puede variar.
- El repositorio pesa 7,0 GB por incluir todas las precisiones; descargar solo la variante necesaria requiere filtrar los archivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-tc-big-en-fr-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-fr
