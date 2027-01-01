# Younicorn/opus-mt-en-fr-ONNX

## Resumen
Repositorio de grafos ONNX del modelo de traduccion automatica Helsinki-NLP/opus-mt-en-fr, publicado por el usuario Younicorn. Reune en un solo espacio las distintas precisiones del modelo Marian original (traduccion ingles-frances) para que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlas directamente sin depender de PyTorch.

El valor principal es la matriz de precisiones optimizadas por hardware y plataforma: fp16, fp8, int16, int8, q8 y mxfp4, cada una con fidelidad medida frente al grafo float32 de referencia y con tamanos de 107-255 MB por programa cargado. Esto lo hace util en despliegues de inferencia ligera (CPU, NPU, WebGPU, WASM) y en navegador, con onnxruntime-web 1.30 o posterior.

El modelo subyacente es un transformer secuencia-a-secuencia de la familia Marian, especializado en traduccion en-fr. Es relevante para casos donde se requiere traduccion local, sin GPU dedicada o embebida en aplicaciones cliente, con la licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) exportado a ONNX |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), mxfp4 (OCP Microscaling, bloques de 32 con escala compartida) |
| Idiomas soportados | en, fr |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento
El modelo es un export a ONNX de Helsinki-NLP/opus-mt-en-fr, un transformer Marian encoder-decoder de traduccion. El repositorio incluye grafos separados por precision (`onnx/{component}_{precision}.onnx`) con los pesos externos adjacent en archivos `.onnx_data`. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponden al modelo base y no aparecen en la model card.

Las precisiones publicadas se midieron con ONNX Runtime 1.29 sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K. La fidelidad frente al grafo float32 (similitud coseno sobre entradas reales) es de 1.000 en fp16 e int16, 0.998 en fp8, 0.993 en q8, 0.983 en mxfp4 y 0.982 en int8. Las variantes que perdian calidad o no aportaban nada fueron eliminadas. El grafo float32 de referencia no se publica. mxfp4 usa pesos FP4 con escalas compartidas por bloques de 32 (formato OCP Microscaling) y esta pensado para GPUs con computo FP4; en la maquina de pruebas, ONNX Runtime 1.29 no tenia kernel para 4-bit floats, por lo que su calidad se midio decodificando los pesos a float16.

## Capacidades
- Traduccion automatica de ingles a frances (pipeline `translation`).
- Ejecucion en multiples backends via ONNX Runtime: CUDA, TensorRT, CPU, NPU, WebNN, WebGPU y WASM.
- Compatibilidad con transformers.js y aplicaciones en navegador (WebGPU y WASM con onnxruntime-web 1.30 o superior).
- Carga directa desde Python, C++, C# y cualquier programa que use ONNX Runtime.
- Seleccion de precision segun plataforma y presupuesto de memoria/calidad.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso
- Traduccion en aplicaciones de escritorio: incrustar los grafos q8 o int8 en un cliente C++/C# para traducir texto en ingles a frances offline, con 107-255 MB por programa cargado.
- Traduccion en el navegador: cargar los grafos fp16 o q8 con onnxruntime-web (WebGPU o WASM) para ofrecer traduccion en-fr del lado del cliente sin enviar texto a un servidor.
- Servicios backend ligeros en CPU: desplegar la precision int8 (48,3 runs/s en CPU segun la tabla) para traduccion de alto volumen en entornos sin GPU.
- Sistemas embebidos y edge con NPU: usar int16 (A16W8) para inferencia en NPU manteniendo fidelidad 1.000 respecto a float32.
- Pipelines de localizacion de contenido: integrar la traduccion en procesos que normalizan texto en ingles a frances antes de publicarlo.
- Inferencia de baja latencia en GPU: usar fp8 con TensorRT en GPUs compatibles para obtener 36,9 runs/s con fidelidad 0.998.
- Prototipos con presupuesto minimo de memoria: q8 (328 MB de proceso, 107 MB de fichero) para entornos con RAM restringida.

## Benchmarks y rendimiento
| Precision | Tamano | Plataforma | Calidad (wmt-en-fr, chrf) | Fidelidad vs float32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 212 MB | GPU, CPU, WebGPU, WASM | 62.06 | 1.000 | 37,4 runs/s (GPU) | 621 MB |
| fp8 | 163 MB | TensorRT, CUDA | no disponible | 0.998 | 36,9 runs/s | 554 MB |
| int16 | 165 MB | NPU, CPU, WebNN, WASM | no disponible | 1.000 | no disponible | no disponible |
| int8 | 255 MB | NPU, TensorRT, CPU, WebNN, WASM | no disponible | 0.982 | 48,3 runs/s (CPU) | 387 MB |
| q8 | 107 MB | CPU, WASM | 62.12 | 0.993 | 16,1 runs/s | 328 MB |
| mxfp4 | 148 MB | TensorRT, CPU | 62.32 | 0.983 | no disponible | no disponible |

Mediciones realizadas en ONNX Runtime 1.29 sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K. La velocidad y memoria de fp8 corresponden a la mejora sobre fp16 en TensorRT aplicada a la fila de fp16. Los campos vacios no se midieron en las condiciones de esa precision. mxfp4 no tiene velocidad ni memoria porque ONNX Runtime 1.29 no dispone de kernel FP4 en la maquina de pruebas. La memoria refleja el proceso bajo carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.

## Requisitos de hardware
- GPU: RTX 4070 Ti 12 GB como referencia de las mediciones; fp16 y fp8 corren en GPU con CUDA; fp8 requiere TensorRT o CUDA; mxfp4 requiere GPU con computo FP4.
- CPU: int8 alcanza 48,3 runs/s en i7-8700K; q8 alcanza 16,1 runs/s y usa el menor tamano de fichero (107 MB).
- NPU: int16 (A16W8) y int8 estan pensados tambien para NPU.
- Navegador: WebGPU (proveedor propio de ONNX Runtime, import `onnxruntime-web/webgpu`, version 1.30 o posterior) y WASM via `onnxruntime-web`; advertencia documentada de que con el import plano de `onnxruntime-web` algunos grafos fp16 producen salidas incorrectas.
- Memoria de proceso estimada: 328 MB (q8) a 621 MB (fp16) en carga ligera; el pool por defecto de ONNX Runtime o lotes mayores incrementan el consumo.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, WebNN, WebGPU, WASM y transformers.js; TensorRT para fp8, int8 y mxfp4.
- Latencia y throughput: expressados como runs/s por llamada de todos los componentes sobre entradas grabadas; no se ofrece latencia en milisegundos por token.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-en-fr-ONNX | no disponible | no disponible | ONNX (multiples precisiones) | apache-2.0 | Hugging Face, 116 descargas |
| Helsinki-NLP/opus-mt-en-fr | no disponible en esta informacion | no disponible | PyTorch (transformers) | apache-2.0 | modelo base referenciado |
| Otras exportaciones Marian en-fr | no disponible | no disponible | ONNX/PyTorch | variable | no disponibles como dato concreto |

El modelo base Helsinki-NLP/opus-mt-en-fr proporciona la misma capacidad de traduccion en formato PyTorch, mientras que este repositorio aporta grafos ONNX cuantizados con metricas de fidelidad frente a float32. No se dispone de datos de comparacion con otros modelos en-fr de la misma categoria.

## Limitaciones y advertencias
- Solo traduce ingles a frances; no cubre direccion inversa ni otros idiomas.
- No se documenta el numero de tokens de contexto, por lo que no se puede garantizar el rendimiento en textos largos sin pruebas propias.
- La precision mxfp4 no dispone de mediciones de velocidad ni memoria y requiere hardware con computo FP4; en ONNX Runtime 1.29 sin kernel FP4 solo se validó su calidad decodificando a float16.
- En el navegador, con el import plano de `onnxruntime-web`, algunos grafos fp16 dan salidas incorrectas; es imprescindible usar `onnxruntime-web/webgpu` 1.30 o posterior para WebGPU.
- La memoria de proceso se mide con carga ligera; lotes grandes o el pool por defecto de ONNX Runtime aumentan el consumo.
- Las cifras de calidad chrf se reportan solo para fp16, q8 y mxfp4; para fp8, int16 e int8 no hay calidad chrf publicada, solo fidelidad frente a float32.
- El grafo float32 de referencia no esta publicado, por lo que no hay un punto de comparacion reproducible fuera del repo.
- Riesgo de alucinacion y sesgos no se documentan en la informacion disponible; la traduccion automatica Marian puede arrastrar sesgos del corpus de entrenamiento del modelo base.
- Licencia Apache 2.0 permitida para uso comercial segun la model card, heredada del modelo base.

## Enlaces
- Repositorio: https://huggingface.co/Younicorn/opus-mt-en-fr-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-fr
