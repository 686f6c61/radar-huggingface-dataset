# Younicorn/opus-mt-en-nl-ONNX

## Resumen

Younicorn/opus-mt-en-nl-ONNX es un paquete de grafos ONNX del modelo de traduccion automatica Helsinki-NLP/opus-mt-en-nl, orientado a la traduccion de ingles a neerlandes. Lo publica el usuario Younicorn el 27 de diciembre de 2026 y actualiza el 31 de diciembre de 2026; el repositorio ocupa 2,8 GB porque incluye todas las variantes de precision junto con sus pesos externos (`*.onnx_data`).

El valor principal del repositorio no es un modelo nuevo, sino la disponibilidad de una unica coleccion de grafos ONNX en siete precisiones (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) que cualquier runtime de ONNX Runtime puede cargar directamente desde Python, C++, C#, transformers.js o el navegador. El modelo origen es un transformer Marian de traduccion entrenado por el grupo Language Technology de la Universidad de Helsinki en el marco del proyecto OPUS.

Es relevante ahora porque permite desplegar traduccion en, nl en entornos heterogeneos (GPU CUDA, TensorRT, CPU, NPU, WebGPU y WASM) con ficheros de entre 115 MB y 227 MB por variante y una fidelidad medida frente al grafo float32 de referencia entre 0,958 y 1,000. No se publican parametros, longitud de contexto ni datos de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Marian (seq2seq), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (W8A8 FP8 E4M3), int16 (A16W8), int8 estatico (W8A8), q8 int8 dinamico, yd-q4sf16 (4,5 bits de media, computo fp16), mxfp4 (floats de 4 bits en bloques de 32) |
| Idiomas soportados | en (ingles) y nl (neerlandes) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos `.onnx_data` |

Tamano por variante segun la model card: fp16 227 MB, fp8 175 MB, int16 176 MB, int8 176 MB, q8 115 MB, yd-q4sf16 170 MB, mxfp4 163 MB. El tamanio del repositorio completo es de 2,8 GB.

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder-decoder de tipo Marian, el modelo base Helsinki-NLP/opus-mt-en-nl, especializado en traduccion en, nl. El repositorio publicado contiene exclusivamente los grafos ONNX derivados de ese modelo: la model card indica que los grafos float32 son la referencia a partir de la cual se construyen las demas variantes y que no se publican.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO ni innovaciones de entrenamiento. La aportacion tecnica destacable es la conversion y cuantizacion a ONNX: cada variante se identifica por componentes (`onnx/{component}_{precision}.onnx`) y se acompana de sus pesos externos, de modo que un mismo programa puede seleccionar la precision adecuada al hardware. Se emplea el esquema OCP Microscaling para mxfp4 y una cuantizacion propietaria `yd-q4sf16` (Youni Dynamic) de 4,5 bits medios con computo en float16.

## Capacidades

- Traduccion automatica de texto de ingles a neerlandes (pipeline `translation`).
- Exportacion ONNX consumible desde Python, C++, C#, transformers.js y navegador.
- Ejecucion en GPU CUDA, TensorRT, CPU, NPU, WebNN, WebGPU y WASM segun la precision elegida.
- Variantes con fidelidad cercana al float32: fp16 e int16 con 1,000; fp8 0,997; q8 0,986; yd-q4sf16 0,983; mxfp4 0,981; int8 0,958.
- Soporte de cuantizacion dinamica (q8) y estatica (int8 W8A8) para reducir huella de memoria.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multietapa, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion de documentacion tecnica en, nl en pipelines de CI: el grafo fp16 puede invocarse con ONNX Runtime desde un script de build para generar versiones neerlandes de manuales y README de forma reproducible.
- Traduccion en navegador sin backend: con `onnxruntime-web` 1.30 o posterior y las variantes fp16 o q8 se puede ejecutar el modelo via WebGPU o WASM en el cliente para traducir texto introducido por el usuario sin enviar contenido a un servidor.
- Traduccion embebida en aplicaciones de escritorio C# o C++: la variante int8 reduce el conjunto a 176 MB y se ejecuta en CPU, NPU o WebNN, adecuada para herramientas internas de escritorio.
- Inferencia en CPU de bajo consumo: q8 ocupa 115 MB y se ejecuta solo en CPU o WASM con una fidelidad de 0,986; util para servicios internos con pocas peticiones y sin GPU.
- Despliegue en GPU de datacenter o estaciones TensorRT: las variantes fp8 y mxfp4 estan orientadas a TensorRT y GPUs que calculan FP4, permitiendo alta densidad por tarjeta.
- Servicio de traduccion por lotes en una RTX 4070 Ti: la variante fp16 alcanza 40,0 ejecuciones por segundo en GPU con 2.165 MB de memoria de proceso durante la medicion del autor.
- Pruebas de conformidad entre precisiones: como todas las variantes comparten entradas grabadas, se puede comparar la fidelidad frente al float32 y elegir la menor precision que cumpla el umbral de calidad del proyecto.

## Benchmarks y rendimiento

La model card no publica benchmarks de calidad de traduccion (BLEU, COMET), sino fidelidad frente al grafo float32 y mediciones de velocidad y memoria. Las mediciones se hicieron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29; la velocidad se mide como ejecuciones completas de todos los componentes sobre entradas grabadas.

| Precision | Tamano | Ejecuta en | Fidelidad (coseno vs float32) | Velocidad | Memoria de proceso |
|---|---|---|---|---|---|
| fp16 | 227 MB | GPU, CPU, WebGPU, WASM | 1,000 | 40,0 runs/s (GPU) | 2.165 MB |
| fp8 | 175 MB | TensorRT, CUDA | 0,997 | no disponible | no disponible |
| int16 | 176 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| int8 | 176 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,958 | 36,8 runs/s (CPU) | 765 MB |
| q8 | 115 MB | CPU, WASM | 0,986 | 15,2 runs/s | 368 MB |
| yd-q4sf16 | 170 MB | GPU, CPU, WASM | 0,983 | 39,0 runs/s (GPU) | 1.513 MB |
| mxfp4 | 163 MB | TensorRT, CPU | 0,981 | no disponible | no disponible |

No se publican tambien resultados de MMLU, HumanEval, GSM8K ni de otras tareas; no se inventan numeros.

## Requisitos de hardware

- GPU con CUDA: recomendada para fp16 (40,0 runs/s en RTX 4070 Ti), yd-q4sf16 (39,0 runs/s) y fp8 (TensorRT, CUDA). Memoria de proceso medida: 2.165 MB para fp16 y 1.513 MB para yd-q4sf16 en carga ligera.
- CPU: int8 ejecuta 36,8 runs/s con 765 MB de proceso en un Intel i7-8700K; q8 ejecuta 15,2 runs/s con 368 MB.
- Aceleradores: NPU y WebNN soportan int16 e int8; WASM admite fp16, int16, int8, q8 y yd-q4sf16; q8 se limita a CPU y WASM.
- GPU con calculo FP4: mxfp4 esta pensada para GPUs que computan FP4; ONNX Runtime 1.29 no dispone de kernel de floats de 4 bits en la maquina de prueba, por lo que no hay datos de velocidad ni memoria.
- GPU consumer: si, con RTX 4070 Ti (12 GB) y en general cualquier GPU con CUDA para fp16, yd-q4sf16 y fp8 via TensorRT; el consumo de memoria medido es inferior a 2,2 GB en carga ligera.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` 1.30 o posterior con `executionProviders: ["webgpu"]` para WebGPU, WASM, TensorRT, WebNN y NPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los valores publicados son de ejecuciones completas sobre entradas grabadas (ver tabla de benchmarks), no de latencias de produccion con lotes variables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-en-nl-ONNX | no disponible | no disponible | fidelidad 0,958-1,000 vs float32; 40,0 runs/s en GPU con fp16 | Apache 2.0 | Hugging Face, repo ONNX con 7 precisiones |
| Helsinki-NLP/opus-mt-en-nl | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, modelo base original |
| Otros modelos Marian en, nl de OPUS | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar el paquete ONNX con su modelo base; no se han documentado alternativas concretas con datos verificables.

## Limitaciones y advertencias

- El modelo solo cubre el par en, nl; no se documenta soporte para otros idiomas.
- No se publican valores de calidad de traduccion (BLEU, COMET), solo fidelidad frente al float32; la fidelidad coseno no garantiza calidad linguistica equivalente.
- int8 obtiene la fidelidad mas baja (0,958); util como orientacion, no como garantia.
- mxfp4 no tiene kernel en ONNX Runtime 1.29 en la maquina de prueba; su calidad se midio decodificando los pesos a float16, y no hay datos de velocidad ni memoria.
- WebGPU requiere `onnxruntime-web` 1.30 o posterior; con la importacion plana `onnxruntime-web` algunos grafos fp16 dan salidas incorrectas.
- Los datos de velocidad y memoria corresponden a carga ligera y lotes pequenos; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- Los grafos float32 de referencia no se publican, por lo que no se puede reproducir la comparacion de fidelidad en local.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion disponible; al tratarse de un modelo de traduccion, los errores se manifiestan como traducciones incorrectas u omisiones.
- Licencia Apache 2.0, heredada de Helsinki-NLP/opus-mt-en-nl; no se indican restricciones adicionales para uso comercial.
- El repositorio pesa 2,8 GB al incluir todas las precisiones; desplegar una variante concreta requiere descargar solo los ficheros correspondientes.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/opus-mt-en-nl-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-nl
- No se han proporcionado otros enlaces (papers, blogs, demos o repos de codigo) en la informacion disponible.
