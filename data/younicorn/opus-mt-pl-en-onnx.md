# Younicorn/opus-mt-pl-en-ONNX

## Resumen

opus-mt-pl-en-ONNX es una coleccion de grafos ONNX cuantizados del modelo de traduccion automatica Helsinki-NLP/opus-mt-pl-en, publicado por el usuario Younicorn. El modelo base es un sistema Marian de traduccion polaco-ingles desarrollado por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. Esta version empaqueta en un unico repositorio varias precisiones (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) con los pesos externos en ficheros `*.onnx_data`, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

El interes practico del modelo radica en la bateria de precisiones publicadas junto con metricas de fidelidad frente al grafo float32 (similitud coseno), velocidad y memoria medidas sobre una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29. Con tamanos que van de 111 MB (q8) a 220 MB (fp16), el modelo cabe holgadamente en GPU de consumo, en CPU y en navegador mediante onnxruntime-web 1.30 o superior (WebGPU y WASM).

Es relevante porque permite desplegar traduccion polaco-ingles de baja latencia en entornos restringidos, incluidos navegadores y dispositivos sin GPU dedicada, manteniendo una fidelidad respecto al modelo original entre 0,981 y 1,000 segun la precision elegida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, modelo base Helsinki-NLP/opus-mt-pl-en) |
| Parametros totales | no disponible (el repositorio publica la coleccion de grafos ONNX cuantizados, no el recuento de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (W8A8), int16 (A16W8), int8 estatico (W8A8), q8 (int8 dinamico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media con computo fp16), mxfp4 (pesos FP4 en bloques de 32, OCP Microscaling) |
| Idiomas soportados | polaco (pl) y ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder-decoder de la familia Marian, el framework de traduccion neuronal de Helsinki-NLP entrenado sobre corpus paralelos del proyecto OPUS. La model card no documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO; estos detalles corresponderian al modelo original Helsinki-NLP/opus-mt-pl-en, no incluidos en esta ficha.

La aportacion de este repositorio es la conversion a ONNX y la cuantizacion sistematica de los grafos. Se publican siete precisiones, incluidas variantes novedosas como Youni Dynamic (`yd-q4sf16`, 4,5 bits de media con computo en fp16) y MXFP4 (`mxfp4`, pesos en punto flotante de 4 bits en bloques de 32 con una escala compartida). Los grafos float32 son la referencia frente a la que se mide la fidelidad y no se publican; las variantes que perdian calidad o no aportaban ventaja se eliminaron. Cada precision se distribuye con sus pesos externos adyacentes y un decodificador fusionado o su par dividido, no ambos.

## Capacidades

- Traduccion automatica polaco a ingles, tarea unica del pipeline `translation`.
- Ejecucion en multiples backends: ONNX Runtime en Python, C++ y C#, transformers.js en navegador.
- Aceleracion WebGPU y WASM mediante onnxruntime-web 1.30 o posterior.
- Soporte de despliegue en GPU (CUDA, TensorRT), CPU, NPU, WebNN y WASM segun la precision elegida.
- Control fino de la relacion calidad, tamano y memoria mediante la seleccion de grafos cuantizados (fidelidad medida entre 0,981 y 1,000).
- No dispone de tool calling, modo de razonamiento, vision, audio ni capacidades de agente: es exclusivamente un modelo de traduccion de dos idiomas.

## Casos de uso

- Traduccion de documentacion tecnica de polaco a ingles en pipelines backend: el grafo q8 (111 MB) o int8 (170 MB) permite ejecutar inferencia en CPU con 17,8 y 39,3 ejecuciones por segundo respectivamente, adecuado para procesar lotes de articulos o manuales.
- Traduccion en el navegador sin servidor: con onnxruntime-web 1.30 o superior y la precision fp16 (220 MB) o q8 (111 MB) se puede traducir texto de formularios o comentarios directamente en el cliente por WebGPU o WASM, sin enviar datos a un servidor.
- Integracion en aplicaciones de escritorio o moviles con ONNX Runtime C++/C#: el tamano reducido de q8 (111 MB) y su consumo de memoria de 345 MB permiten empaquetar el traductor dentro de una aplicacion sin requerir conexion a red.
- Servicio de traduccion de baja latencia en GPU de consumo: con fp16 sobre una RTX 4070 Ti se obtienen 41,5 ejecuciones por segundo y 1.229 MB de memoria de proceso, adecuado para una API interna de traduccion de mensajes o tickets.
- Traduccion con aceleracion en NPU o entornos WebNN: la precision int16 (171 MB) esta pensada para NPU, CPU y WASM, lo que facilita el despliegue en dispositivos con acelerador neuronal que no admiten fp16 o int8 completos.
- Traduccion de contenido polaco a ingles en servidores sin GPU: la precision q8 y la int8 son las variantes optimizadas para CPU, con fidelidades de 0,994 y 0,982 frente al grafo float32.
- Base para evaluar estrategias de cuantizacion: el repositorio proporciona metricas comparables de fidelidad, velocidad y memoria entre siete precisiones sobre el mismo hardware, util para decidir el compromiso calidad-coste en proyectos de inferencia.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks de traduccion (BLEU, COMET, MMLU u otros). Se publican metricas de fidelidad, velocidad y memoria del propio proceso de inferencia con ONNX Runtime 1.29:

| Precision | Tamano | Plataformas | Fidelidad (coseno vs. float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 220 MB | GPU, CPU, WebGPU, WASM | 1,000 | 41,5 ejec./s (GPU) | 1.229 MB |
| fp8 | 169 MB | TensorRT, CUDA | 0,998 | no disponible | no disponible |
| int16 | 171 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| int8 | 170 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,982 | 39,3 ejec./s (CPU) | 718 MB |
| q8 | 111 MB | CPU, WASM | 0,994 | 17,8 ejec./s | 345 MB |
| yd-q4sf16 | 163 MB | GPU, CPU, WASM | 0,990 | 39,8 ejec./s (GPU) | 997 MB |
| mxfp4 | 156 MB | TensorRT, CPU | 0,981 | no disponible | no disponible |

Notas de medida de la model card: una ejecucion corresponde a una llamada de cada componente sobre entradas grabadas; los datos se midieron en una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29, usando CUDA en GPU y CPU en las precisiones destinadas a ella; la memoria es la del proceso con carga ligera; la velocidad y la memoria de mxfp4 no se midieron porque ONNX Runtime 1.29 no dispone de kernel para FP4 en ese equipo (la fidelidad se evaluo decodificando los mismos pesos a float16).

No se han publicado resultados de benchmarks de traduccion en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 345 MB (q8) y 1.229 MB (fp16) de memoria de proceso en carga ligera; el consumo crece con el tamano de lote y con el pool de memoria por defecto de ONNX Runtime.
- GPU recomendadas: la model card reporta medidas sobre una NVIDIA RTX 4070 Ti de 12 GB. La precision fp8 requiere TensorRT o CUDA; mxfp4 esta orientada a GPU con computo FP4; fp16 y yd-q4sf16 funcionan en GPU con CUDA.
- Cabe en cualquier GPU de consumo y en CPU: el grafo fp16 ocupa 220 MB en disco y 1.229 MB de proceso; las variantes int16, int8 y q8 estan pensadas ademas para NPU, WebNN y WASM.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; en navegador, onnxruntime-web 1.30 o posterior con provider WebGPU (importando `onnxruntime-web/webgpu`) o WASM; TensorRT para fp8, int8 y mxfp4; WebNN y NPU para int16 e int8.
- Latencia y throughput reportados: 41,5 ejecuciones por segundo en GPU con fp16, 39,8 ejecuciones por segundo en GPU con yd-q4sf16, 39,3 ejecuciones por segundo en CPU con int8 y 17,8 ejecuciones por segundo con q8 en CPU.

## Comparativa con modelos similares

La model card no incluye comparativas con otros modelos y no hay datos de benchmarks en la informacion proporcionada. La unica referencia disponible es el propio modelo base del que se derivan todas las precisiones:

| Modelo | Precision/formatos | Tamano | Fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-pl-en-ONNX | ONNX cuantizado (7 precisiones: fp16 a 4 bits) | 111-220 MB por grafo | 0,981-1,000 frente a float32 | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-pl-en | Pesos originales (no cuantizados) | no disponible | referencia (float32) | Apache 2.0 | Hugging Face |

No se dispone de alternativas comparables documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo solo polaco-ingles: no soporta otros pares de idiomas ni deteccion de idioma.
- No se han publicado metricas de calidad de traduccion (BLEU, COMET, evaluacion humana); la fidelidad reportada es similitud coseno frente al grafo float32, no calidad linguistica.
- El backend WebGPU antiguo del importe plano de `onnxruntime-web` puede producir salidas incorrectas con algunos grafos fp16; es necesario importar `onnxruntime-web/webgpu` 1.30 o posterior.
- mxfp4 no tiene kernel de inferencia probado en ONNX Runtime 1.29 sobre el hardware de medida: no hay datos de velocidad ni memoria, y su fidelidad se midio decodificando a float16.
- Las variantes descartadas (las que perdian calidad sin ganancia) no se documentan; no se puede consultar su rendimiento.
- Los recuentos de parametros y la longitud de contexto del modelo base no se detallan en el repositorio.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y avisos correspondientes; debe respetarse tambien la licencia del modelo base Helsinki-NLP/opus-mt-pl-en.
- La memoria medida corresponde a carga ligera; en produccion con lotes grandes o el pool de memoria por defecto de ONNX Runtime el consumo puede ser mayor.
- El repositorio pesa 2,7 GB en total porque contiene todas las precisiones y sus pesos externos; desplegar solo la precision necesaria reduce sustancialmente el espacio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-pl-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-pl-en
