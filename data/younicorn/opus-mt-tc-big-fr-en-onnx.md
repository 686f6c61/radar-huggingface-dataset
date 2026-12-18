# Younicorn/opus-mt-tc-big-fr-en-ONNX

## Resumen

`Younicorn/opus-mt-tc-big-fr-en-ONNX` es una conversion a formato ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt-tc-big-fr-en`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro de la familia OPUS-MT (arquitectura Marian, encoder-decoder transformer). Resuelve la tarea de traduccion frances a ingles (fr-en) y se publica como un unico repositorio que agrupa el mismo grafo exportado en multiples precisiones: fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4.

La relevancia de esta publicacion es practica: al ofrecer todas las precisiones en un solo repositorio con pesos externos (`*.onnx_data`), cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargar el modelo directamente, incluido el navegador mediante WebGPU o WASM con onnxruntime-web 1.30 o superior. El modelo base tiene 7.7 GB de tamano de repositorio y la variante mas ligera (`yd-q4sf16`) ocupa 268 MB, lo que permite desplegar traduccion de calidad cercana a float32 en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder, text2text-generation) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 estatico (W8A8), q8 dinamico, yd-q4sf16 (Youni Dynamic, 4.5 bits de media con computo fp16), mxfp4 (4-bit float en bloques de 32) |
| Idiomas soportados | frances (fr) e ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 7.7 GB |
| Libreria | onnx |
| Pipeline | translation |
| Modelo base | Helsinki-NLP/opus-mt-tc-big-fr-en |

## Arquitectura y entrenamiento

El modelo es una exportacion ONNX del modelo Marian `Helsinki-NLP/opus-mt-tc-big-fr-en`, un transformer encoder-decoder disenado para traduccion neuronal. La model card de esta conversion no documenta la arquitectura interna (numero de capas, dimensiones, cabezas de atencion) ni los datos de entrenamiento del modelo base: numero de tokens, composicion del corpus, uso de tecnicas de alineamiento o fine-tuning. Toda esa informacion corresponde al repositorio original de Helsinki-NLP y no se reproduce aqui.

La innovacion tecnica de esta publicacion es la ingenieria de cuantizacion y empaquetado. Se ofrecen siete precisiones distintas en un mismo repositorio, con nombres de fichero del tipo `onnx/{component}_{precision}.onnx`, y se documenta explicitamente que las variantes que perdian calidad o no aportaban ganancia fueron eliminadas. Se incluye una precision propia, `yd-q4sf16` (Youni Dynamic), que promedia 4.5 bits por peso manteniendo el computo en float16. Los grafos float32 de referencia se usan para construir el resto pero no se publican.

## Capacidades

- Traduccion automatica de texto frances a ingles (fr-en), tarea principal del modelo.
- Generacion de texto seq2seq (text2text-generation) mediante ONNX Runtime.
- Ejecucion en multiples backends: GPU con CUDA, TensorRT, CPU, NPU, WebNN, WebGPU y WASM.
- Ejecucion en navegador con onnxruntime-web 1.30 o superior; el proveedor WebGPU requiere importar `onnxruntime-web/webgpu` y crear la sesion con `executionProviders: ["webgpu"]`.
- La variante mxfp4 esta pensada para GPUs que computan FP4 (OCP Microscaling).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion de documentacion tecnica francesa a ingles en pipelines de localizacion: el modelo puede procesar lotes de segmentos en CPU o GPU con la precision adecuada segun presupuesto, usando `q8` o `yd-q4sf16` para volumen alto en servidores sin GPU.
- Traduccion en el navegador sin backend: con `onnxruntime-web` 1.30 y la variante `q8` (343 MB) o `yd-q4sf16` (268 MB), una aplicacion web puede traducir texto frances localmente sin enviar datos a un servidor.
- Traduccion en dispositivos de borde o NPU: la variante `int16` (A16W8) esta orientada a NPU, CPU, WebNN y WASM, y la `int8` estatica a NPU y TensorRT, lo que permite integrar el modelo en dispositivos con aceleradores dedicados.
- Servicio de traduccion de baja latencia en GPU: la variante `fp16` alcanza 38.8 ejecuciones por segundo en una RTX 4070 Ti con 935 MB de memoria, suficiente para atender peticiones concurrentes de traduccion de frases o parrafos cortos.
- Traduccion de contenido en tiempo real en aplicaciones de mensajeria o chat: con `fp8` en TensorRT o CUDA (39.0 ejecuciones por segundo, 756 MB) se puede mantener una latencia baja por segmento.
- Procesamiento por lotes de corpus franceses para analisis o indexacion: la variante `int8` en CPU rinde 10.1 ejecuciones por segundo con 1,121 MB de memoria, adecuada para trabajos offline en maquinas sin GPU.
- Integracion en aplicaciones .NET o C++: al ser grafos ONNX estandar con pesos externos, se cargan directamente desde ONNX Runtime en C# o C++ sin dependencias de Python.

## Benchmarks y rendimiento

La model card proporciona metricas de calidad (chrF en wmt-fr-en o fidelidad coseno frente a float32) y de velocidad/memoria medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Calidad | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 683 MB | chrF 62.65 (wmt-fr-en) | 38.8 runs/s (GPU) | 935 MB |
| fp8 | 554 MB | fidelidad a float32: 0.997 | 39.0 runs/s (GPU) | 756 MB |
| int16 | 1,041 MB | fidelidad a float32: 1.000 | no disponible | no disponible |
| int8 | 1,041 MB | fidelidad a float32: 0.966 | 10.1 runs/s (CPU) | 1,121 MB |
| q8 | 343 MB | chrF 62.61 (wmt-fr-en) | 14.2 runs/s (CPU) | 361 MB |
| yd-q4sf16 | 268 MB | chrF 61.80 (wmt-fr-en) | 35.7 runs/s (GPU) | 725 MB |
| mxfp4 | 345 MB | chrF 62.49 (wmt-fr-en) | no disponible | no disponible |

Notas de la model card: una ejecucion equivale a una llamada de cada componente sobre entradas grabadas; la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`; la calidad de `mxfp4` se midio decodificando los mismos pesos a float16 porque ONNX Runtime 1.29 no tiene kernel para 4-bit float en la maquina de pruebas, por lo que no se reporta velocidad ni memoria. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 361 MB (`q8` en CPU) y 1,121 MB (`int8` en CPU) segun la tabla de la model card; en GPU, `fp16` usa 935 MB, `fp8` 756 MB y `yd-q4sf16` 725 MB.
- GPU recomendadas: el modelo se midio en una NVIDIA RTX 4070 Ti (12 GB); las variantes `fp8` y `mxfp4` estan orientadas a TensorRT/CUDA y a GPUs con computo FP4 respectivamente.
- Cabe en cualquier GPU consumer: con menos de 1 GB de memoria en las variantes medidas, funciona en GPUs de gama baja y en iGPU siempre que el runtime lo soporte.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, onnxruntime-web (WebGPU y WASM) 1.30+, TensorRT, WebNN y NPU.
- Latencia y throughput: 38.8 runs/s en GPU con `fp16`, 39.0 runs/s con `fp8` en TensorRT, 35.7 runs/s con `yd-q4sf16` en GPU, 14.2 runs/s con `q8` en CPU y 10.1 runs/s con `int8` en CPU.
- Nota de compatibilidad: el import plano `onnxruntime-web` mantiene el proveedor WebGPU antiguo, donde las capas de 8 bits (`yd-q4sf16`) no cargan y algunos grafos `fp16` dan salidas incorrectas; para WebGPU hay que importar `onnxruntime-web/webgpu`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Younicorn/opus-mt-tc-big-fr-en-ONNX | no disponible | no disponible | fr, en | cc-by-4.0 | ONNX (multiples precisiones) | Hugging Face, 83 descargas |
| Helsinki-NLP/opus-mt-tc-big-fr-en | no disponible | no disponible | fr, en | cc-by-4.0 | PyTorch/safetensors (no confirmado en la informacion) | Hugging Face (modelo base) |
| Otros modelos de traduccion fr-en de la familia OPUS-MT | no disponible | no disponible | fr, en | cc-by-4.0 | no disponible | no disponible |

La comparativa se limita al modelo base y a la familia OPUS-MT porque la informacion proporcionada no incluye datos de modelos alternativos (parametros, contexto, benchmarks). No se dispone de cifras para comparar rendimiento frente a otros sistemas de traduccion.

## Limitaciones y advertencias

- Solo soporta la direccion frances a ingles; no es un modelo multilingue general.
- La model card no documenta sesgos, tasas de alucinacion ni limitaciones de contexto o de dominio del modelo base.
- La licencia cc-by-4.0 permite uso comercial con atribucion; es la licencia del modelo base Helsinki-NLP/opus-mt-tc-big-fr-en y se hereda en esta conversion.
- Los grafos float32 de referencia no se publican, por lo que no se puede reproducir la fidelidad frente a float32 sin reconstruirlos.
- La variante `mxfp4` no tiene kernel de computo en ONNX Runtime 1.29 en la maquina de pruebas; su velocidad y memoria no estan medidas y depende de GPUs con soporte FP4.
- En navegador, usar el import plano `onnxruntime-web` puede producir salidas incorrectas en algunos grafos `fp16` y fallos de carga en `yd-q4sf16`; es obligatorio `onnxruntime-web/webgpu` 1.30+ para WebGPU.
- Las cifras de velocidad y memoria se midieron con carga ligera y entradas grabadas; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas recursos.
- El modelo tiene 83 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion comunitaria extensa.
- No se han publicado resultados de benchmarks estandar (BLEU, MMLU, etc.) en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-tc-big-fr-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-fr-en
- ONNX Runtime Web (documentacion de WebGPU y WASM): no disponible en la informacion proporcionada
- Paper o blog del autor de la conversion: no disponible en la informacion proporcionada
