# Younicorn/grammar_error_correcter_v1-ONNX

## Resumen

`Younicorn/grammar_error_correcter_v1-ONNX` es una coleccion de grafos ONNX cuantizados del modelo `prithivida/grammar_error_correcter_v1`, un T5 fine-tuneado para correccion de errores gramaticales y ortograficos en ingles. El repositorio lo publica el usuario Younicorn y su proposito es ofrecer el modelo en formatos ejecutables por ONNX Runtime (Python, C++, C#, transformers.js) con multiples precisiones, desde `fp16` hasta `mxfp4`, en un unico espacio de nombres `onnx/{componente}_{precision}.onnx`.

El modelo es relevante para despliegues en produccion de correccion de texto y reescritura ligera: las precisiones de 4 bits reducen el peso cargado a entre 205 MB y 304 MB, lo que permite ejecucion en CPU, WASM y WebGPU, mientras que las variantes `fp16` y `fp8` mantienen fidelidad casi identica al grafo float32 (0,992-1,000 de similitud coseno). El modelo base es un T5 con 220 M de parametros segun la informacion del modelo original; el repositorio ONNX ocupa 7,3 GB porque contiene todas las precisiones y sus pesos externos.

La ficha se centra en el repositorio ONNX, sin datos adicionales sobre el entrenamiento del modelo original que no esten en la model card o en la informacion del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5) exportado a ONNX |
| Parametros totales | No disponible en la model card (el modelo base T5-small reporta 220 M; no confirmado aqui) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `fp16`, `fp8` (FP8 E4M3 W8A8), `int16` (A16W8), `int8` (W8A8 estatico), `q8` (int8 dinamico), `q4f16`, `q4`, `mxfp4` (4-bit floats en bloques de 32, OCP Microscaling) |
| Idiomas soportados | No disponible (los benchmarks publicados son solo en ingles: JFLEG-en) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos `*.onnx_data` |

## Arquitectura y entrenamiento

El modelo subyacente es un T5 (encoder-decoder denso) de la familia `prithivida/grammar_error_correcter_v1`, exportado a grafos ONNX por componentes (`onnx/{componente}_{precision}.onnx`) con pesos externos en ficheros `*.onnx_data`. Cada precision se genera a partir de un grafo float32 de referencia no publicado. Las variantes que perdieron calidad o no aportaron ganancia fueron descartadas y no figuran en el repositorio.

No se dispone de datos del entrenamiento del modelo original en la informacion proporcionada: no consta numero de tokens, composicion del dataset, ni si se empleo RLHF, DPO o destilacion. La model card solo documenta la conversion a ONNX y las metricas de fidelidad de cada grafica respecto al float32.

## Capacidades

- Generacion de texto con T5 encoder-decoder, orientada a correccion gramatical y ortografica en ingles.
- Reescritura de frases con errores y normalizacion de texto.
- Ejecucion en navegador mediante `onnxruntime-web` (WASM en cualquier import; WebGPU con `onnxruntime-web/webgpu` 1.30 o posterior).
- Ejecucion en GPU con CUDA, TensorRT y NPU, y en CPU con los kernels de ONNX Runtime.
- Precisiones de 4 y 8 bits para despliegue con requisitos de memoria reducidos.
- Soporte multilingue: no disponible en la documentacion.
- Tool calling, agentes y razonamiento multi-paso: no son capacidades del modelo; no constan en la model card.
- Modo thinking, vision o audio: no disponibles.
- Metricas de calidad reportadas: JFLEG-en chrF 90,68 % (`fp16`), 90,56 % (`q8`), 90,75 % (`q4f16`), 90,26 % (`q4`).

## Casos de uso

- Correccion de texto en produccion con CPU: la variante `q8` (348 MB) o `q4` (304 MB) ejecuta 6,9-11,3 runs/s en un i7-8700K con 528-625 MB de memoria, suficiente para una API interna de correccion sin GPU.
- Asistente de escritura en navegador: `q4f16` (216 MB) corre con WebGPU y WASM, integrable en una web de edicion de textos para corregir parrafos en el cliente sin enviar datos al servidor.
- Correccion en lote de documentacion: con `fp16` (722 MB) a 24,3 runs/s en una RTX 4070 Ti, un pipeline puede procesar decenas de miles de frases al dia en una sola GPU consumer.
- Integracion en herramientas de escritorio (C++/C#) mediante ONNX Runtime: el formato de grafo es comun a todos los lenguajes con bindings de ONNX Runtime, sin necesidad de dependencias de PyTorch.
- Preprocesado en pipelines de NLP: corregir la entrada de datos antes de alimentar otros modelos (resumen, extraccion, busqueda) para reducir ruido gramatical en ingles.
- Despliegue en GPU con TensorRT: `fp8` (387 MB) reporta 22,5 runs/s con 679 MB de memoria, con fidelidad 0,998 respecto a float32, adecuado para servidores con GPUs compatibles y requisitos de baja latencia.
- Prototipado rapido en WASM: para demos y pruebas en entornos sin GPU donde no compensa una infraestructura de servir modelos.

## Benchmarks y rendimiento

Metricas declaradas en la model card del repositorio ONNX (medidas en una NVIDIA RTX 4070 Ti de 12 GB con CUDA y un Intel i7-8700K, ONNX Runtime 1.29; "run" = una llamada a cada componente sobre entradas grabadas):

| Precision | Tamano | JFLEG-en chrF | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 722 MB | 90,68 % | 1,000 | 24,3 runs/s (GPU) | 1.139 MB |
| fp8 | 387 MB | no reportado | 0,998 | 22,5 runs/s (TensorRT, estimado) | 679 MB |
| int16 | 597 MB | no reportado | 1,000 | no disponible | no disponible |
| int8 | 375 MB | no reportado | 0,998 | 11,7 runs/s (CPU) | 1.117 MB |
| q8 | 348 MB | 90,56 % | 0,993 | 11,3 runs/s (CPU) | 528 MB |
| q4f16 | 216 MB | 90,75 % | 0,992 | 22,7 runs/s (GPU) | 631 MB |
| q4 | 304 MB | 90,26 % | 0,988 | 6,9 runs/s (CPU) | 625 MB |
| mxfp4 | 205 MB | no reportado | 0,988 | no disponible (sin kernels FP4 en la maquina de prueba) | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible para tareas distintas de la correccion gramatical (por ejemplo MMLU, HumanEval o GSM8K), ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM: no es un modelo de difusion, sino un T5 pequeno; segun la tabla, el consumo de memoria de proceso oscila entre 528 MB (`q8`) y 1.139 MB (`fp16`), lo que cabe en practicamente cualquier GPU con 2 GB o mas.
- GPU recomendadas: RTX 4070 Ti (12 GB) usada en las mediciones; valen GPUs consumer inferiores (por ejemplo, GTX 16xx o RTX 20xx con 4 GB) para las variantes 4 y 8 bits.
- CPU: las variantes `q8` y `q4` funcionan en CPU (medido en i7-8700K con 528-625 MB de memoria); `int16` apunta a NPU, CPU y WASM.
- Despliegue: ONNX Runtime 1.29 (Python, C++, C#, `onnxruntime-web` 1.30 o posterior para WebGPU y WASM); `fp8` y `mxfp4` requieren TensorRT o kernels especificos, y `mxfp4` esta pensado para GPUs con computo FP4.
- Latencia y throughput: 24,3 runs/s en GPU con `fp16`; 22,7 runs/s con `q4f16`; 11,7 runs/s en CPU con `int8`; 11,3 runs/s con `q8`; 6,9 runs/s con `q4`. No se reporta latencia p99 ni throughput con batching grande.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/grammar_error_correcter_v1-ONNX` (este) | No disponible (base T5 pequeno) | No disponible | JFLEG-en chrF 90,26-90,75 % segun precision | MIT | Hugging Face (ONNX) |
| `prithivida/grammar_error_correcter_v1` (modelo base) | 220 M (segun ficha del modelo base; no confirmado en esta busqueda) | No disponible | No disponible en esta ficha | MIT | Hugging Face |
| Alternativas de correccion gramatical (GECToR, T5-base GEC, BART GEC) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas. La unica comparativa fiable es frente al modelo base y entre las propias precisiones ONNX del repositorio (tabla de benchmarks).

## Limitaciones y advertencias

- Ssesgos: no se documentan sesgos del modelo en la informacion disponible.
- Alucinacion: es un modelo de correccion; en frases muy degradadas o fuera de dominio puede reescribir en lugar de corregir, sin que haya evaluacion reportada al respecto.
- Idioma: los benchmarks solo cubren ingles (JFLEG-en); no se declara soporte multilingue.
- Contexto: la longitud de contexto no consta; el encoder-decoder T5 suele estar limitado a secuencias cortas, pero no se confirma.
- Licencia MIT: permite uso comercial con atribucion; los grafos ONNX heredan la licencia del modelo base.
- `fp16` con `onnxruntime-web` antiguo: la model card advierte de que el proveedor WebGPU antiguo (import `onnxruntime-web` sin `/webgpu`) produce salidas incorrectas en algunos grafos `fp16`; es necesario `onnxruntime-web` 1.30 o posterior y el import `/webgpu`.
- `mxfp4`: la calidad reportada (0,988) se midio decodificando los pesos a float16, no ejecutando FP4 nativamente; no hay datos de velocidad ni memoria en la maquina de prueba, y requiere GPUs con computo FP4.
- `fp8`, `int16`, `q8`, `q4`, `int8` y `mxfp4` no tienen checkpoints de calidad publicados en esta ficha; solo se reportan fidelidad y metricas de `fp16`, `q8`, `q4f16` y `q4`.
- El repositorio ocupa 7,3 GB: importa tener en cuenta el ancho de banda de descarga y almacenamiento si se clona completo; conviene bajar solo la precision necesaria.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/grammar_error_correcter_v1-ONNX
- Modelo base: https://huggingface.co/prithivida/grammar_error_correcter_v1
- ONNX Runtime Web: https://onnxruntime.ai/docs/get-started/with-javascript/web.html (referencia general de ONNX Runtime; no se enlaza un enlace especifico de la busqueda)
- ONNX Runtime: https://onnxruntime.ai/
