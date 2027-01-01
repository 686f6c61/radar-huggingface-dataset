# Younicorn/opus-mt-en-ru-ONNX

## Resumen
Younicorn/opus-mt-en-ru-ONNX es un repositorio de grafos ONNX del modelo de traduccion automatica Helsinki-NLP/opus-mt-en-ru, un transformer Marian de traduccion ingles-ruso. Lo publica el usuario Younicorn el 27 de diciembre de 2026 y actualiza el 31 de diciembre de 2026, con 33 descargas y 0 likes.

El objetivo del modelo es ofrecer el mismo traductor en multiples precisiones (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) dentro de un unico repositorio, de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargar los grafos directamente en servidor, escritorio, movil o navegador via WebGPU y WASM. Es relevante porque permite elegir el equilibrio entre fidelidad numerica, tamano, velocidad y memoria segun el hardware, con medidas publicadas para cada variante.

El repositorio ocupa 2,7 GB porque incluye los pesos externos (`*.onnx_data`) de todas las precisiones. No se publican los grafos float32 de referencia; solo los grafos convertidos y cuantizados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Marian (traduccion automatica neuronal seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 (W8A8 estatica), q8 (int8 dinamica), yd-q4sf16 (Youni Dynamic, 4,5 bits de media), mxfp4 (MXFP4, bloques de 32) |
| Idiomas soportados | ingles (en) y ruso (ru) |
| Licencia | Apache-2.0 (la misma que Helsinki-NLP/opus-mt-en-ru) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Tabla de precisiones publicada por el autor (medida en una NVIDIA RTX 4070 Ti de 12 GB con CUDA y un Intel i7-8700K con CPU, ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 218 MB | GPU, CPU, WebGPU, WASM | 1,000 | 38,7 ejecuciones/s (GPU) | 1.231 MB |
| fp8 | 168 MB | TensorRT, CUDA | 0,997 | no disponible | no disponible |
| int16 | 169 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| int8 | 169 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,981 | 42,7 ejecuciones/s (CPU) | 713 MB |
| q8 | 110 MB | CPU, WASM | 0,989 | 17,8 ejecuciones/s | 342 MB |
| yd-q4sf16 | 166 MB | GPU, CPU, WASM | 0,988 | 37,3 ejecuciones/s (GPU) | 969 MB |
| mxfp4 | 154 MB | TensorRT, CPU | 0,982 | no disponible | no disponible |

La fidelidad se define como la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico). Una ejecucion corresponde a una llamada de todos los componentes sobre entradas grabadas.

## Arquitectura y entrenamiento
El modelo base es Helsinki-NLP/opus-mt-en-ru, un transformer Marian de traduccion automatica neuronal (seq2seq con encoder y decoder). Este repositorio no reentrena el modelo: convierte los pesos originales a formato ONNX en multiples precisiones, con componentes separados por archivo (`onnx/{component}_{precision}.onnx`) y pesos externos al lado.

El autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas y no se listan. Los grafos float32 son la referencia a partir de la que se construyen las demas precisiones y no se publican. En `mxfp4` los pesos se almacenan como flotantes de 4 bits en bloques de 32 con una escala compartida (OCP Microscaling); como ONNX Runtime 1.29 no tiene kernel de computo para FP4 en la maquina de pruebas, la calidad se midio decodificando los mismos pesos a float16, de modo que la fidelidad y el tamano son validos, pero no se reportan velocidad ni memoria. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni metodologia de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades
- Traduccion automatica de ingles a ruso (pipeline `translation`).
- Ejecucion con ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y WASM.
- En navegador, WebGPU y WASM requieren onnxruntime-web 1.30 o superior; se recomienda la ruta `onnxruntime-web/webgpu` con `executionProviders: ["webgpu"]`, ya que la importacion generica `onnxruntime-web` incluye un proveedor WebGPU antiguo con el que algunos grafos fp16 producen salidas incorrectas.
- Seleccion de precision segun hardware: GPU (fp16, fp8, yd-q4sf16, mxfp4), CPU (int8, q8, fp16, int16), NPU (int16, int8), WebNN (int16, int8) y WASM (fp16, int16, int8, q8, yd-q4sf16).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso
- Traduccion de contenidos web en el navegador del usuario: cargando la variante q8 (110 MB) o fp16 via onnxruntime-web 1.30+ con WebGPU/WASM, se traduce texto en ingles a ruso sin enviar datos a un servidor.
- Localizacion de documentacion tecnica en ci/CD: el grafo int8 en CPU alcanza 42,7 ejecuciones/s, lo que permite traducir lotes de cadenas y ficheros Markdown en una etapa de build sin GPU.
- Servicio de traduccion de bajo coste en CPU: con q8 la memoria del proceso ronda 342 MB, adecuado para contenedores pequenos o VPS donde no hay acelerador.
- Integracion en aplicaciones de escritorio y moviles via C++/C#: los grafos ONNX con pesos externos se cargan con ONNX Runtime; int16 e int8 estan pensados para NPU y CPU, reduciendo el consumo en dispositivos.
- Atencion al cliente bilingue en backends ligeros: traducir mensajes de entrada en ingles para un equipo ruso (o al reves si se dispone del par inverso), con int8 estatico como opcion de menor huella que fp16.
- Despliegue en TensorRT/CUDA para alto rendimiento: fp8 (W8A8) y mxfp4 estan orientados a GPU con computo de baja precision; fp16 da 38,7 ejecuciones/s en RTX 4070 Ti con fidelidad 1,000.
- Evaluacion comparativa de cuantizaciones: el repositorio permite medir fidelidad y rendimiento de cada precision sobre el mismo modelo base, util para elegir configuracion en un pipeline.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (BLEU, MMLU, etc.) en la informacion disponible. El autor solo aporta metricas de fidelidad numerica frente a float32, velocidad y memoria por precision:

| Precision | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|
| fp16 | 1,000 | 38,7 ejecuciones/s (GPU) | 1.231 MB |
| fp8 | 0,997 | no disponible | no disponible |
| int16 | 1,000 | no disponible | no disponible |
| int8 | 0,981 | 42,7 ejecuciones/s (CPU) | 713 MB |
| q8 | 0,989 | 17,8 ejecuciones/s | 342 MB |
| yd-q4sf16 | 0,988 | 37,3 ejecuciones/s (GPU) | 969 MB |
| mxfp4 | 0,982 | no disponible | no disponible |

## Requisitos de hardware
- Tamano en disco por variante (consumido al cargar el programa): entre 110 MB (q8) y 218 MB (fp16); el repositorio completo ocupa 2,7 GB por incluir todas las variantes.
- Memoria del proceso en carga ligera: 342 MB con q8, 713 MB con int8, 969 MB con yd-q4sf16 y 1.231 MB con fp16. El autor advierte que lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.
- GPU probada: NVIDIA RTX 4070 Ti de 12 GB con CUDA y ONNX Runtime 1.29.
- GPU sugeridas segun proveedores soportados: CUDA y TensorRT. fp8 y mxfp4 estan orientados a GPU con computo de baja precision; yd-q4sf16 y fp16 funcionan en GPU CUDA.
- CPU probada: Intel i7-8700K. Variantes adecuadas para CPU: int8, q8, fp16, int16.
- Aceleradores: NPU y WebNN soportan int16 e int8; WebGPU soporta fp16 (y con onnxruntime-web 1.30+); WASM soporta fp16, int16, int8, q8 y yd-q4sf16.
- Cabe en GPU de consumo: si, la medida mas exigente es de 1.231 MB de memoria (fp16), muy por debajo de los 12 GB de la RTX 4070 Ti.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, ijar (transformers.js), onnxruntime-web (WebGPU/WASM), TensorRT, WebNN.
- Latencia y throughput medidos: 38,7 ejecuciones/s con fp16 en GPU, 37,3 ejecuciones/s con yd-q4sf16 en GPU, 42,7 ejecuciones/s con int8 en CPU (la condicion mas rapida de la tabla) y 17,8 ejecuciones/s con q8. Una ejecucion es una llamada de todos los componentes sobre entradas grabadas.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-en-ru-ONNX | no disponible (transformer Marian) | no disponible | ONNX: 38,7 ejec./s GPU (fp16), 42,7 ejec./s CPU (int8); fidelidad 0,981-1,000 | Apache-2.0 | Hugging Face, 33 descargas |
| Helsinki-NLP/opus-mt-en-ru | no disponible | no disponible | no disponible en la informacion proporcionada; es el modelo base de referencia | Apache-2.0 | Hugging Face (citado como modelo base) |
| Otras variantes MARIAN/ONNX | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa disponible es frente a Helsinki-NLP/opus-mt-en-ru, del que este repositorio es una conversion ONNX cuantizada. No se conocen modelos comparables con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias
- Direccion unica: traduccion solo de ingles a ruso; para el sentido contrario se necesita otro modelo base.
- Cobertura idiomatica reducida a dos idiomas (en, ru); no se documenta calidad fuera de ese par.
- No hay metricas de calidad de traduccion (BLEU/METEOR) publicadas; solo fidelidad numerica frente a float32.
- Riesgo de alucinacion y errores de traduccion probable como en cualquier modelo neural de traduccion, sin datos especificos en la ficha.
- Sesgos del modelo base: no disponibles en la informacion proporcionada.
- La variante `mxfp4` no tiene velocidad ni memoria reportadas y se midio decodificando a float16; en ONNX Runtime 1.29 no existe kernel de computo FP4 sobre la maquina de pruebas.
- En navegador, usar `onnxruntime-web` generico con WebGPU puede dar salidas incorrectas en algunos grafos fp16; debe importarse `onnxruntime-web/webgpu` (version 1.30 o superior).
- Los grafos float32 de referencia no se publican, aunque los pesos originales float32 estan en el modelo base Helsinki-NLP/opus-mt-en-ru.
- La licencia Apache-2.0 proviene del modelo base; se debe respetar tambien esa licencia al redistribuir.
- Los valores de memoria son en carga ligera; lotes grandes o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.

## Enlaces
- Repositorio ONNX: https://huggingface.co/Younicorn/opus-mt-en-ru-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-ru
- Licencia del modelo base (Apache-2.0): https://huggingface.co/Helsinki-NLP/opus-mt-en-ru
- ONNX Runtime y onnxruntime-web: no se incluyen enlaces en la informacion proporcionada.
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
