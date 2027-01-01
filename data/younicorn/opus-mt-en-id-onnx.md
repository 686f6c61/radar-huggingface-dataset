# Younicorn/opus-mt-en-id-ONNX

## Resumen

`Younicorn/opus-mt-en-id-ONNX` es un paquete de grafos ONNX cuantizados del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-id` (arquitectura Marian, desarrollada originalmente por el grupo de la Universidad de Helsinki para el proyecto OPUS). El modelo resuelve la traduccion de ingles a indonesio (en → id) y esta empaquetado en un unico repositorio con multiples precisiones de cuantizacion, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js, WebGPU o WASM en navegador) pueda cargarlo directamente.

La relevancia de esta publicacion es de despliegue: no cambia el modelo base, sino que ofrece variantes desde `fp16` (202 MB) hasta `q8` (102 MB) o `mxfp4` (138 MB), con medidas de fidelidad (similitud coseno frente al grafo float32 de referencia) y de rendimiento sobre una NVIDIA RTX 4070 Ti y un Intel i7-8700K. El autor reporta fidelidades entre 0.973 y 1.000 segun precision, y velocidades de hasta 47.0 ejecuciones por segundo en CPU con `int8`.

El modelo base es un transformer encoder-decoder de traduccion, con licencia Apache 2.0 heredada del original. El repositorio ocupa 2.5 GB por incluir todos los grafos y sus pesos externos (`*.onnx_data`), y esta pensado tanto para servidores con GPU TensorRT o CUDA como para inferencia en navegador o en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian / OPUS-MT) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), yd-q4sf16 (4.5 bits medios, computo fp16), mxfp4 (bloques de 32, OCP Microscaling) |
| Idiomas soportados | en, id |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Precisiones publicadas y sus medidas declaradas por el autor:

| Precision | Tamano | Plataformas | Fidelidad vs float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 202 MB | GPU, CPU, WebGPU, WASM | 1.000 | 42.0 runs/s (GPU) | 1,195 MB |
| fp8 | 156 MB | TensorRT, CUDA | 0.997 | no disponible | no disponible |
| int16 | 157 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| int8 | 157 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.987 | 47.0 runs/s (CPU) | 626 MB |
| q8 | 102 MB | CPU, WASM | 0.994 | 20.4 runs/s | 308 MB |
| yd-q4sf16 | 138 MB | GPU, CPU, WASM | 0.985 | 42.2 runs/s (GPU) | 851 MB |
| mxfp4 | 138 MB | TensorRT, CPU | 0.973 | no disponible | no disponible |

## Arquitectura y entrenamiento

El modelo subyacente es un MarianMT, un transformer de tipo encoder-decoder con atencion estandar, entrenado originalmente por el proyecto OPUS de la Universidad de Helsinki sobre corpus paralelos del ecosistema OPUS. El autor no publica detalles adicionales sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de destilacion o ajuste fino), por lo que esos datos deben consultarse en la model card de `Helsinki-NLP/opus-mt-en-id`.

La aportacion tecnica de esta publicacion es el proceso de exportacion y cuantizacion a ONNX: cada componente se distribuye como `onnx/{component}_{precision}.onnx` junto a sus pesos externos, y las variantes que perdian calidad o no aportaban ganancias fueron descartadas segun el autor. El grafo float32 de referencia no se publica. La variante `mxfp4` almacena los pesos como floats de 4 bits en bloques de 32 con una escala compartida (OCP Microscaling); en la maquina de pruebas de ONNX Runtime 1.29 no habia kernels para computar FP4, por lo que su calidad se midio decodificando los mismos pesos a float16, sin datos de velocidad ni memoria.

## Capacidades

- Traduccion automatica de ingles a indonesio (pipeline `translation`).
- Inferencia en multiples precisiones seleccionables segun el hardware: fp16 para GPU, q8 e int8 para CPU, int16/fp8/mxfp4 para aceleradores especializados.
- Ejecucion en navegador mediante onnxruntime-web 1.30 o superior: WebGPU usando `onnxruntime-web/webgpu` y WASM con cualquiera de los dos imports.
- Compatibilidad con programas ONNX Runtime en Python, C++, C# y transformers.js.
- Soporte de pesos externos (`*.onnx_data`) con carga directa desde disco o red.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio: el modelo es exclusivamente de traduccion.

## Casos de uso

- Traduccion de contenido web en el navegador: con las variantes `q8` (102 MB) o `fp16` (202 MB) y onnxruntime-web, se puede traducir texto en cliente sin enviar datos al servidor; el autor indica que WASM funciona con ambos imports y WebGPU requiere la version 1.30 o posterior.
- Localizacion de documentacion tecnica en backend: servir una variante `int8` o `q8` con ONNX Runtime en CPU permite procesar lotes de texto en pipelines de localizacion continua, con 47.0 runs/s en int8 sobre un i7-8700K segun las medidas del autor.
- Integracion en aplicaciones de escritorio o moviles con NPU: la variante `int16` (A16W8, 157 MB) esta pensada para NPU, CPU, WebNN y WASM, adecuada para apps nativas que traducen formularios o notificaciones.
- Servicios de alta concurrencia con TensorRT: `fp8` (156 MB) y `int8` (157 MB) estan orientadas a TensorRT y CUDA, lo que permite desplegar en GPU con baja huella de memoria.
- Sistemas de chat o atencion al cliente que necesiten traducir mensajes entrantes en indonesio: el modelo traduce en una direccion (en → id), por lo que encaja en flujos de salida en indonesio con preprocesado en ingles.
- Procesamiento de datos masivos con CPU y poca memoria: `q8` ocupa 308 MB de memoria de proceso y funciona en WASM, apto para entornos contenedorizados con presupuesto de memoria estricto.
- Evaluacion comparativa de cuantizaciones: el paquete incluye fidelidades frente a float32, lo que sirve como banco de pruebas para investigar el impacto de fp8, int8, q8, yd-q4sf16 y mxfp4 en calidad de traduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de traduccion (BLEU, METEOR ni similares) en la informacion disponible. El autor solo reporta fidelidad coseno frente al grafo float32 y velocidad en una maquina concreta:

| Precision | Fidelidad (coseno vs float32) | Velocidad | Memoria | Hardware de medida |
|---|---|---|---|---|
| fp16 | 1.000 | 42.0 runs/s | 1,195 MB | RTX 4070 Ti (GPU CUDA) |
| fp8 | 0.997 | no disponible | no disponible | no disponible |
| int16 | 1.000 | no disponible | no disponible | no disponible |
| int8 | 0.987 | 47.0 runs/s | 626 MB | Intel i7-8700K (CPU) |
| q8 | 0.994 | 20.4 runs/s | 308 MB | no especificado |
| yd-q4sf16 | 0.985 | 42.2 runs/s | 851 MB | RTX 4070 Ti (GPU CUDA) |
| mxfp4 | 0.973 | no disponible | no disponible | medido con pesos decodificados a float16 |

Nota del autor: una ejecucion ("run") es una llamada a cada componente sobre entradas grabadas; la memoria es la del proceso en carga ligera y la velocidad se midio con ONNX Runtime 1.29.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta 1,195 MB de memoria de proceso para `fp16` en GPU y 851 MB para `yd-q4sf16`; el resto de precisions no tiene medicion de memoria publicada.
- GPU recomendadas: las pruebas se hicieron en la serial de una NVIDIA RTX 4070 Ti (12 GB) con CUDA; `fp8` y `int8` estan orientadas a TensorRT/CUDA, `mxfp4` a GPU que computen FP4.
- Cabe en GPU consumer: si, la RTX 4070 Ti es el hardware de referencia del autor; no hay datos de gamas inferiores.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; onnxruntime-web 1.30 o superior para WebGPU y WASM; TensorRT para fp8, int8 y mxfp4; WebNN y NPU para int16.
- Latencia y throughput: 42.0 runs/s en GPU con `fp16`, 42.2 runs/s en GPU con `yd-q4sf16`, 47.0 runs/s en CPU con `int8` y 20.4 runs/s con `q8` (hardware no especificado en este ultimo caso).
- Almacenamiento: el repositorio completo ocupa 2.5 GB; un programa carga un solo grafo y sus pesos externos (entre 102 MB y 202 MB segun precision).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Fidelidad/rendimiento publicado |
|---|---|---|---|---|---|---|
| Younicorn/opus-mt-en-id-ONNX | no disponible | no disponible | en, id | apache-2.0 | ONNX (7 precisiones) | Fidelidad 0.973–1.000; 47 runs/s en CPU int8 |
| Helsinki-NLP/opus-mt-en-id (base) | no disponible | no disponible | en, id | apache-2.0 | PyTorch safetensors | no disponible en la informacion dada |
| Otras variantes ONNX de OPUS-MT | no disponible | no disponible | en, id | apache-2.0 | ONNX | no disponible en la informacion dada |

El unico comparable directo identificable en la informacion proporcionada es el propio modelo base `Helsinki-NLP/opus-mt-en-id`, del que este repositorio CNN derivado; no hay datos de parametros ni de benchmarks del base en la documentacion suministrada.

## Limitaciones y advertencias

- Direccion unica: el modelo traduce solo de ingles a indonesio; no cubre indonesio → ingles.
- Cobertura linguistica limitada a dos idiomas (en, id); no hay evaluacion multilingue ni de dominios especializados.
- Riesgo de alucinacion y errores de traduccion: aunque son menores que en modelos generativos, no hay evaluacion de calidad humana ni BLEU publicada en esta informacion.
- `mxfp4` no tiene kernels disponibles en ONNX Runtime 1.29 en la maquina de pruebas; su fidelidad se midio decodificando a float16 y no existen datos de velocidad o memoria.
- WebGPU requiere onnxruntime-web 1.30 o posterior y el import `onnxruntime-web/webgpu`; con el import antiguo, algunos grafos `fp16` producen salidas incorrectas segun el autor.
- La memoria de proceso depende del tamano de lote y del pool de memoria por defecto de ONNX Runtime, por lo que las cifras publicadas corresponden solo a carga ligera.
- El repositorio pesa 2.5 GB porque incluye todas las precisiones; para produccion conviene descargar solo el grafo y los pesos necesarios.
- Licencia Apache 2.0 heredada del modelo base; no se documentan restricciones adicionales del autor de la conversion.
- No se publican datos de contexto, parametros ni composicion del entrenamiento, lo que limita la evaluacion de riesgos de sesgo y de dominio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-id-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-id
- ONNX Runtime: https://onnxruntime.ai/
- ONNX Runtime Web (WebGPU/WASM): https://www.npmjs.com/package/onnxruntime-web
- Proyecto OPUS: https://opus.nlpl.eu/
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
