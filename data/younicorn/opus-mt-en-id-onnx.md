# Younicorn/opus-mt-en-id-ONNX

## Resumen

`Younicorn/opus-mt-en-id-ONNX` es una conversion a formato ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-id` del proyecto OPUS-MT (Helsinki-NLP), orientada a la traduccion de ingles a indonesio. El autor, Younicorn, publica en un unico repositorio los grafos ONNX en multiples precisiones (`fp16`, `fp8`, `int16`, `int8`, `q8`, `yd-q4sf16` y `mxfp4`) junto con sus pesos externos, de forma que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js o navegador via WASM/WebGPU) pueda cargarlos directamente.

La relevancia de esta publicacion es practica: no aporta un modelo nuevo, sino un paquete de despliegue listo para entornos de inferencia sin PyTorch, con variantes que van de 102 MB (`q8`) a 409 MB (`int16`) y con metricas de fidelidad frente al grafo float32 de referencia. El repositorio ocupa 2,1 GB porque contiene todas las precisiones, aunque un programa solo carga una de ellas.

Se trata de un modelo Marian de traduccion de tipo encoder-decoder, con licencia Apache 2.0 heredada del modelo base. El modelo base no publica en esta informacion el numero de parametros ni la longitud de contexto, por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, proyecto OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `fp16`, `fp8` (W8A8, E4M3), `int16` (A16W8), `int8` estatico (W8A8), `q8` dinamico, `yd-q4sf16` (media de 4,5 bits, computo fp16), `mxfp4` (4 bits en bloques de 32) |
| Idiomas soportados | ingles (en) e indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); ficheros `onnx/{componente}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-en-id`, un transformer encoder-decoder de la familia Marian entrenado por Helsinki-NLP dentro del proyecto OPUS-MT para traduccion automatica neuronal. En esta informacion no se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica el mecanismo de tokenizacion ni el numero de capas o dimensiones.

La contribucion del repositorio es la exportacion a ONNX y la generacion de variantes cuantizadas. El autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas, y que los grafos float32 usados como referencia no se publican. Para `mxfp4`, los pesos se almacenan como floats de 4 bits en bloques de 32 con una escala compartida (OCP Microscaling); como ONNX Runtime 1.29 no dispone de kernel para FP4 en la maquina de pruebas, la calidad reportada se midio decodificando esos mismos pesos a float16. La variante `yd-q4sf16` corresponde a un esquema propietario del autor ("Youni Dynamic") de 4,5 bits de media con computo en float16.

Las metricas de fidelidad publicadas son:

| Precision | Tamano | Ejecucion | Fidelidad (coseno frente a float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 202 MB | GPU, CPU, WebGPU, WASM | 1,000 | 42,0 runs/s (GPU) | 1.195 MB |
| `fp8` | 156 MB | TensorRT, CUDA | 0,997 | no disponible | no disponible |
| `int16` | 409 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| `int8` | 408 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,987 | 25,1 runs/s (CPU) | 687 MB |
| `q8` | 102 MB | CPU, WASM | 0,994 | 20,4 runs/s | 308 MB |
| `yd-q4sf16` | 138 MB | GPU, CPU, WASM | 0,985 | 42,2 runs/s (GPU) | 851 MB |
| `mxfp4` | 138 MB | TensorRT, CPU | 0,973 | no disponible | no disponible |

Las mediciones se tomaron sobre una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29; la definicion de "un run" es una llamada a todos los componentes sobre entradas grabadas.

## Capacidades

- Traduccion automatica de ingles a indonesio (pipeline `translation`).
- Pares de idiomas limitados a en -> id; no se declara soporte bidireccional.
- Inferencia sin PyTorch mediante ONNX Runtime en Python, C++, C# y transformers.js.
- Despliegue en navegador con WebGPU y WASM, requiriendo `onnxruntime-web` 1.30 o superior.
- Ejecucion en GPU CUDA, CPU, NPU, WebNN, TensorRT y WebGPU, segun la precision elegida.
- No se declaran capacidades de tool calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion de documentacion tecnica y bancos de conocimiento: el modelo puede usarse como servicio HTTP de traduccion en ONNX Runtime, integrandose en pipelines de documentacion (por ejemplo, traduccion de guias inglesas al indonesio) sin dependencias de PyTorch.
- Traduccion en el navegador: con `onnxruntime-web` 1.30 y WebGPU, el modelo `fp16` permite ofrecer traduccion en cliente para secciones de texto, evitando enviar contenido a servidores externos.
- Procesamiento por lotes de contenido de soporte: la variante `int8` (408 MB, 25,1 runs/s en CPU) permite traducir tickets o correos en un servidor sin GPU, manteniendo una fidelidad de 0,987 frente a float32.
- Despliegue en entornos embebidos o de bajo presupuesto: `q8` (102 MB, 308 MB de memoria) es adecuada para entornos WASM o servidores con memoria constreñida donde la latencia no es critica (20,4 runs/s).
- Microservicio de traduccion con aceleracion GPU: las variantes `fp16` o `yd-q4sf16` alcanzan en torno a 42 runs/s en una RTX 4070 Ti, aptas para APIs de traduccion de baja latencia con lotes pequeños.
- Investigacion y evaluacion de cuantizacion ONNX: el repositorio reune multiples precisiones del mismo modelo con fidelidad documentada, lo que sirve como referencia para comparar esquemas de cuantizacion (W8A8 estatico frente a dinamico o esquemas de 4 bits) en tareas de traduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son las cifras de fidelidad, velocidad y memoria por precision recogidas en la seccion de arquitectura y entrenamiento.

## Requisitos de hardware

- Un programa carga una unica precision: entre 102 MB (`q8`) y 409 MB (`int16`), aunque el repo completo suma 2,1 GB.
- Memoria del proceso a carga ligera segun la model card: 308 MB (`q8`), 687 MB (`int8`), 851 MB (`yd-q4sf16`) y 1.195 MB (`fp16`).
- `fp16` y `yd-q4sf16` aprovechan GPU y alcanzan 42,0 y 42,2 runs/s respectivamente sobre RTX 4070 Ti (12 GB).
- `q8` e `int8` estan pensadas para CPU: 20,4 runs/s (q8) y 25,1 runs/s (int8) sobre Intel i7-8700K.
- `fp8` y `mxfp4` requieren aceleracion especifica: TensorRT/CUDA en el caso de `fp8` y TensorRT o CPU para `mxfp4`; no se publican cifras de velocidad ni memoria.
- `int16` apunta a NPU, CPU, WebNN y WASM; no se proporcionan mediciones propias.
- Cabe en GPUs de consumo: el autor midio sobre una RTX 4070 Ti (12 GB) con un pico de memoria de proceso de 1.195 MB en `fp16`.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), ONNX Runtime con providers CUDA, TensorRT, WebGPU, WebNN y WASM, y el paquete `onnxruntime-web` 1.30 o posterior para navegador.
- Advertencia de proveedor: la importacion plana de `onnxruntime-web` mantiene el proveedor WebGPU antiguo, donde algunos grafos `fp16` producen salidas incorrectas; debe usarse `onnxruntime-web/webgpu`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisiones disponibles | Licencia | Notas |
|---|---|---|---|---|---|
| `Younicorn/opus-mt-en-id-ONNX` | no disponible | no disponible | ONNX fp16, fp8, int16, int8, q8, yd-q4sf16, mxfp4 | Apache 2.0 | Exportacion ONNX multi-precision, con metricas de fidelidad y velocidad |
| `Helsinki-NLP/opus-mt-en-id` | no disponible | no disponible | pesos originales del modelo base | Apache 2.0 | Modelo de referencia sin cuantizar en ONNX; requiere PyTorch o conversion propia |
| Otras conversiones ONNX de modelos Marian del proyecto OPUS-MT | no disponible | no disponible | variable | Apache 2.0 (heredada) | No se dispone de datos concretos de repositorios comparables en esta informacion |

## Limitaciones y advertencias

- Solo traduce de ingles a indonesio; no se declara soporte para otros pares de idiomas ni para traduccion inversa.
- No se publican resultados de calidad de traduccion (BLEU, COMET ni similares), unicamente fidelidad respecto al grafo float32; una fidelidad alta no implica una traduccion correcta.
- La variante `mxfp4` no fue ejecutada realmente en FPGA/GPU con kernels FP4 en las pruebas del autor: la fidelidad de 0,973 se obtuvo decodificando a float16, y no hay datos de velocidad ni memoria.
- `fp8` y `mxfp4` no tienen cifras publicadas de velocidad o memoria, por lo que su rendimiento en produccion queda sin verificar.
- El uso de `onnxruntime-web` sin el import `onnxruntime-web/webgpu` puede producir salidas incorrectas con grafos `fp16`.
- Los pesos float32 de referencia no se publican, lo que impide reproducir la comparacion de fidelidad.
- El repositorio no tiene descargas ni likes registrados en el momento de la consulta y fue creado el 27 de diciembre de 2026, por lo que su uso en produccion carece de validacion de la comunidad.
- Licencia Apache 2.0 heredada del modelo base; no se indican restricciones adicionales, pero conviene revisar la licencia de `Helsinki-NLP/opus-mt-en-id` antes de usos comerciales.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion en traduccion ni sobre el tratamiento de contenido sensible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-id-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-id
- Proyecto OPUS-MT (Helsinki-NLP): no disponible en la informacion proporcionada
- Paper o blog asociado: no disponible en la informacion proporcionada
- Repositorio de codigo o demo: no disponible en la informacion proporcionada
