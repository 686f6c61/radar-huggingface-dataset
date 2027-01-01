# Younicorn/opus-mt-en-ur-ONNX

## Resumen

`Younicorn/opus-mt-en-ur-ONNX` es un paquete de grafos ONNX derivados del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-ur`, basado en la arquitectura Marian (transformer encoder-decoder) y orientado a la traduccion de ingles a urdu. Lo publica el usuario Younicorn el 27 de diciembre de 2026 y lo actualiza el 31 de diciembre de 2026. El repositorio reune el modelo en siete precisiones distintas (`fp16`, `fp8`, `int16`, `int8`, `q8`, `yd-q4sf16` y `mxfp4`), con pesos externos en ficheros `*.onnx_data`, de modo que cualquier runtime compatible con ONNX Runtime puede cargarlos sin conversion adicional.

El problema que resuelve es el de ejecutar un traductor en-ur en entornos donde no se dispone de PyTorch o donde se necesita un binario compacto: navegador (WebGPU o WASM con onnxruntime-web 1.30 o superior), CPU sin GPU, NPU, TensorRT o aplicaciones en C++, C# o transformes.js. La precision mas ligera (`yd-q4sf16`, 4,5 bits de media) ocupa 119 MB y la mas fiel (`fp16`) 280 MB, frente a los 3,3 GB totales del repositorio, que agrupa todas las variantes.

Su relevancia actual es practica: el modelo base `Helsinki-NLP/opus-mt-en-ur` es una referencia consolidada de traduccion en-ur con licencia Apache 2.0, y esta publicacion permite desplegarlo en el navegador o en hardware modesto con perdidas de fidelidad medidas y cuantificadas (similitud coseno frente al grafo float32 entre 0,977 y 1,000). La ficha se redacta sobre la informacion disponible en la model card y en los metadatos de Hugging Face; no se dispone de datos de entrenamiento propios del autor del paquete ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) segun la model card del modelo base `Helsinki-NLP/opus-mt-en-ur`; el repositorio contiene grafos ONNX con pesos externos |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `fp16`, `fp8` (E4M3, W8A8), `int16` (A16W8), `int8` estatico (W8A8), `q8` dinamico (pesos y activaciones int8), `yd-q4sf16` (Youni Dynamic, 4,5 bits de media, computo en float16) y `mxfp4` (MXFP4, bloques de 32 con escala compartida) |
| Idiomas soportados | ingles (`en`) y urdu (`ur`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos `*.onnx_data`; nomenclatura `onnx/{component}_{precision}.onnx`, con decodificador unificado o par partido |

## Arquitectura y entrenamiento

El modelo base es `Helsinki-NLP/opus-mt-en-ur`, un traductor neuronal de la familia Marian, es decir, un transformer encoder-decoder entrenado para la direccion ingles a urdu. El paquete publicado no reentrena el modelo: genera grafos ONNX a partir de los pesos del modelo base y anade variantes cuantizadas que conservan la estructura de la red mientras reducen el tamano y el coste de computo.

Las precisiones reflejan estrategias distintas. `fp16` y `fp8` usan aritmetica y pesos de media y octava precision respectivamente; `int16` combina activaciones int16 con pesos int8 (A16W8); `int8` es un esquema estatico W8A8; `q8` aplica cuantizacion dinamica a pesos y activaciones; `yd-q4sf16` es un esquema propio del autor, "Youni Dynamic", con 4,5 bits de media y computo en float16; y `mxfp4` emplea floats de 4 bits en bloques de 32 con una escala compartida, segun el estandar OCP Microscaling. El autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas, y que los grafos float32 de referencia no se publican. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF o DPO).

## Capacidades

- Traduccion automatica de textos en ingles a urdu, tarea principal declarada en el pipeline (`translation`).
- Ejecucion multiplataforma de los grafos: Python, C++, C#, transformers.js y navegador mediante ONNX Runtime.
- Ejecucion en distintos aceleradores segun la precision: GPU con CUDA (fp16, fp8, yd-q4sf16), TensorRT (fp8, int8, mxfp4), NPU y WebNN (int16, int8), CPU y WASM (fp16, int16, int8, q8, yd-q4sf16, mxfp4).
- Ejecucion en navegador con WebGPU (proveedor WebGPU de ONNX Runtime empaquetado en onnxruntime-web 1.30 o superior) y WASM.
- Fidelidad frente al grafo float32 medida por similitud coseno: de 0,977 (`mxfp4`) a 1,000 (`fp16` e `int16`).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento; es un traductor puro.
- Cobertura bilingue limitada a ingles y urdu, segun los metadatos del modelo.

## Casos de uso

- Traduccion de contenido web en el navegador: el grafo `q8` (141 MB) o `yd-q4sf16` (119 MB) puede cargarse en una pagina con onnxruntime-web 1.30 y WebGPU o WASM para traducir parrafos de ingles a urdu del lado del cliente, sin enviar los textos a servidores externos.
- Atencion al cliente en urdu desde sistemas legados: una aplicacion en C# o C++ que ya use ONNX Runtime puede incorporar el grafo `int8` (232 MB) para traducir intercambios de clientes en ingles a urdu en tiempo real, sin dependencia de Python.
- Procesos batch en CPU: con `q8` y ONNX Runtime 1.29 se miden 35,2 ejecuciones por segundo y 170 MB de memoria en un Intel i7-8700K, una configuracion adecuada para procesar lotes de documentos en una maquina sin GPU.
- Despliegue en hardware de baja memoria: `yd-q4sf16` ocupa 977 MB de memoria en carga ligera en GPU y 119 MB de disco, lo que permite integrar el traductor en portatiles o mini-PC con GPU moderada.
- Pipelines de traduccion en GPU: `fp16` alcanza 37,1 ejecuciones por segundo en una RTX 4070 Ti con 1.215 MB de memoria en carga ligera y fidelidad 1,000 frente a float32, opcion indicada cuando la calidad de traduccion debe igualar al modelo original.
- Integracion en infraestructura TensorRT: las variantes `fp8`, `int8` y `mxfp4` estan pensadas para despliegues sobre TensorRT y GPUs que computan FP4, utiles en granjas de inferencia con requisitos de eficiencia energetica.
- Traduccion de articulos o documentacion en entornos ofimaticos y de escritorio: los grafos `int16` e `int8` cubren NPU, WebNN y WASM, permitiendo integrar la traduccion en aplicaciones que se ejecutan en dispositivos sin CUDA.
- Prototipado rapido en transforms.js: el repositorio incluye todas las precisiones en un solo lugar, de modo que un equipo puede comparar fidelidad y tamano sin reconstruir el grafo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de traduccion (BLEU, METEOR, COMET) en la informacion disponible. El autor publica, en cambio, medidas de fidelidad, velocidad y memoria por precision, obtenidas en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y en un Intel i7-8700K con ONNX Runtime 1.29. La "fidelidad" es la similitud coseno de las salidas respecto al grafo float32 sobre entradas reales (1 = identicas), y una "ejecucion" es una llamada a todos los componentes sobre entradas grabadas.

| Precision | Tamano | Plataformas | Fidelidad (vs float32) | Velocidad | Memoria en carga ligera |
|---|---|---|---|---|---|
| `fp16` | 280 MB | GPU, CPU, WebGPU, WASM | 1,000 | 37,1 ejec./s (GPU) | 1.215 MB |
| `fp8` | 231 MB | TensorRT, CUDA | 0,998 | no disponible | no disponible |
| `int16` | 232 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| `int8` | 232 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,997 | 39,6 ejec./s (CPU) | 459 MB |
| `q8` | 141 MB | CPU, WASM | 0,996 | 35,2 ejec./s | 170 MB |
| `yd-q4sf16` | 119 MB | GPU, CPU, WASM | 0,993 | 37,2 ejec./s (GPU) | 977 MB |
| `mxfp4` | 169 MB | TensorRT, CPU | 0,977 | no disponible | no disponible |

Notas del autor: las celdas vacias indican que esa precision no se midio en sus propias condiciones; un lote mayor o el pool de memoria por defecto de ONNX Runtime consumen mas memoria; el tamano corresponde a un programa que carga el decodificador unificado o su par partido, no ambos. Para `mxfp4`, ONNX Runtime 1.29 no dispone de kernel que calcule floats de 4 bits en la maquina de pruebas, por lo que la calidad se midio decodificando los mismos pesos a float16; se recomienda para GPUs con computo FP4.

## Requisitos de hardware

- VRAM estimada para inferencia (carga ligera, segun las medidas del autor): 1.215 MB con `fp16` en GPU; 977 MB con `yd-q4sf16` en GPU; 459 MB con `int8` en CPU; 170 MB con `q8` en CPU. Para `fp8` e `int16` no se publican medidas de memoria.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) es la GPU de referencia con la que se midieron los datos; por requisitos de backend, `fp8` e `int8` requieren TensorRT o CUDA, `mxfp4` apunta a GPUs con computo FP4, y el conjunto cabe holgadamente en GPUs consumer como una RTX 4070 Ti o superiores. No se han publicado medidas para A100 o H100.
- Cabe en GPU consumer: si, con `fp16` (1.215 MB de memoria) o `yd-q4sf16` (977 MB) sobre la RTX 4070 Ti de referencia; tambien cabe en CPU con `q8` (170 MB) o `int8` (459 MB).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, CAPI), ONNX Runtime con proveedor CUDA, TensorRT, WebGPU via onnxruntime-web 1.30 o superior (importando `onnxruntime-web/webgpu`), WASM, WebNN y NPU. No se mencionan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no cargan grafos ONNX de esta forma.
- Latencia y throughput estimados: 37,1 ejecuciones por segundo con `fp16` en GPU, 39,6 con `int8` en CPU, 35,2 con `q8` en CPU y 37,2 con `yd-q4sf16` en GPU (ONNX Runtime 1.29, una ejecucion = una llamada a todos los componentes sobre entradas grabadas). No se publican latencias por peticion ni cifras para `fp8`, `int16` ni `mxfp4`.
- Advertencia de navegador: la importacion simple de `onnxruntime-web` contiene un proveedor WebGPU anterior en el que algunos grafos `fp16` producen salidas incorrectas; debe usarse `onnxruntime-web/webgpu` 1.30 o posterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `Younicorn/opus-mt-en-ur-ONNX` (este) | no disponible | no disponible | en, ur | Apache 2.0 | ONNX con pesos externos, 7 precisiones | Paquete cuantizado del modelo base; fidelidad 0,977-1,000; ejecucion en GPU, CPU, NPU, WebGPU y WASM |
| `Helsinki-NLP/opus-mt-en-ur` (modelo base) | no disponible | no disponible | en, ur | Apache 2.0 | pesos Hugging Face (no ONNX) | Referencia float32 de la que derivan los grafos; requiere conversion a ONNX para su uso en runtime ONNX |
| `Younicorn/opus-mt-en-ur-ONNX` en `fp16` frente a `int8` | no disponible | no disponible | en, ur | Apache 2.0 | ONNX | Mismas capacidades; diferencias de fidelidad (1,000 frente a 0,997), tamano (280 MB frente a 232 MB) y plataformas |
| Otros traductores ONNX en-ur comparables | no disponible | no disponible | no disponible | no disponible | no disponible | No se han identificado en la informacion disponible alternativas ONNX en-ur con datos verificables |

## Limitaciones y advertencias

- El modelo es un traductor unidireccional ingles a urdu; no cubre traduccion inversa ni otros pares de idiomas.
- La model card no documenta sesgos conocidos, calidad por dominio ni evaluacion con BLEU/COMET; no hay evidencia publicada de su comportamiento en jerga tecnica, nombres propios, genero gramatical en urdu o dialectos.
- Riesgo de alucinacion: no se aportan datos especificos para traduccion, pero como todo modelo encoder-decoder puede omitir, repetir o inventar segmentos en entradas largas o ruidosas; sin cifras de fidelidad semantica no cuantificable desde la informacion disponible.
- Longitud de contexto no disponible: no se puede asumir una ventana concreta; hay que consultar el modelo base para fijar el limite de tokens.
- La fidelidad de `mxfp4` es la mas baja (0,977) y su velocidad y memoria no se midieron; no debe desplegarse en entornos donde el rendimiento sea critico sin prueba previa.
- ONNX Runtime 1.29 carece de kernel FP4 en la maquina de pruebas, lo que limita la evaluacion en produccion de `mxfp4`.
- La importacion simple de `onnxruntime-web` puede producir salidas incorrectas con grafos `fp16` en WebGPU; es obligatorio usar `onnxruntime-web/webgpu` 1.30 o superior.
- El repo pesa 3,3 GB porque acumula todas las precisiones; en produccion conviene descargar solo la variante necesaria.
- Licencia Apache 2.0 heredada del modelo base, sin restricciones adicionales conocidas para uso comercial, pero debe verificarse en el modelo base `Helsinki-NLP/opus-mt-en-ur`.
- El autor indica que las variantes que perdian calidad se eliminaron y que los grafos float32 de referencia no se publican, por lo que no es posible reproducir las medidas de fidelidad contra el original sin reconstruir el grafo float32.
- El paquete solo tiene 43 descargas y 0 likes en la informacion disponible; no ha sido validado por la comunidad ni por revisiones independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-ur-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-ur
- No se han encontrado otros enlaces web (papers, blogs, repos, demos) en la informacion disponible.
