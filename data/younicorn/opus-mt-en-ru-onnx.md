# Younicorn/opus-mt-en-ru-ONNX

## Resumen

`Younicorn/opus-mt-en-ru-ONNX` es un paquete de grafos ONNX derivados del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-ru`, un modelo Marian de la familia OPUS-MT entrenado para traducir de ingles a ruso. Lo publica el usuario Younicorn y su aportacion principal no es un modelo nuevo, sino una reempaquetado sistematico del modelo base en multiples precisiones (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) dentro de un unico repositorio, con pesos externos al lado de cada grafo.

El modelo resuelve el problema de desplegar traduccion en-ru en entornos donde no hay PyTorch: cualquier programa que use ONNX Runtime (Python, C++, C#, transformers.js o navegador via WebGPU/WASM) puede cargar los grafos directamente. Es relevante porque ofrece variantes de 110 MB (q8) a 456 MB (int16/int8) con fidelidad medida frente al grafo float32 de referencia, lo que permite elegir el compromiso entre calidad, memoria y velocidad segun el hardware.

El repositorio ocupa 2.4 GB e incluye todas las precisiones, aunque solo se publican las variantes que no perdieron calidad o que aportaban algo frente a las demas. Los grafos float32 de referencia no se publican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 estatico (W8A8), q8 dinamico, yd-q4sf16 (4,5 bits de media, computo fp16), mxfp4 (bloques de 32) |
| Idiomas soportados | ingles (en), ruso (ru) |
| Licencia | apache-2.0 (heredada de Helsinki-NLP/opus-mt-en-ru) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es `Helsinki-NLP/opus-mt-en-ru`, un Marian de tipo transformer encoder-decoder especializado en traduccion en-ru. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original dentro de la informacion proporcionada.

La innovacion tecnica de este repositorio es la exportacion a ONNX en multiples precisiones con medicion explicita de fidelidad frente a los grafos float32 de referencia. Las precisiones disponibles son: `fp16` (pesos y computo float16), `fp8` (pesos y activaciones FP8 E4M3, W8A8), `int16` (activaciones int16, pesos int8, A16W8), `int8` (int8 estatico, W8A8), `q8` (int8 dinamico en pesos y activaciones), `yd-q4sf16` ("Youni Dynamic", 4,5 bits de media con computo float16) y `mxfp4` (pesos MXFP4 en bloques de 32 con una escala compartida, formato OCP Microscaling). Las variantes que perdian calidad o no aportaban nada fueron eliminadas.

## Capacidades

- Traduccion automatica de ingles a ruso, tarea unica del pipeline `translation`.
- Ejecucion en ONNX Runtime en Python, C++, C# y transformers.js.
- Ejecucion en navegador via onnxruntime-web 1.30 o superior, con proveedor WebGPU o WASM.
- Multiples precisiones con fidelidad medida frente a float32: fp16 (1.000), fp8 (0.997), int16 (1.000), int8 (0.981), q8 (0.989), yd-q4sf16 (0.988), mxfp4 (0.982).
- No dispone de tool calling, modo de razonamiento, vision, audio ni capacidades de agente.

## Casos de uso

- Traduccion de documentacion tecnica en-ingles a ruso en pipelines offline: se cargan los grafos ONNX con ONNX Runtime y se procesan lotes; la variante int8 (456 MB) o q8 (110 MB) permiten ejecutar en servidores sin GPU.
- Traduccion en navegador sin backend: con onnxruntime-web 1.30 y WebGPU, se puede traducir texto en cliente usando `fp16` (218 MB) o `yd-q4sf16` (166 MB); util para privacidad de datos y para evitar llamadas a API externas.
- Servicio de traduccion de baja latencia en CPU: la variante `q8` reporta 17,8 runs/s en un Intel i7-8700K con 342 MB de memoria, lo que permite servir peticiones individuales en un entorno sin GPU.
- Despliegue en GPU consumer para alto throughput: `fp16` en una RTX 4070 Ti (12 GB) alcanza 38,7 runs/s con 1.231 MB de memoria; `yd-q4sf16` alcanza 37,3 runs/s con 969 MB.
- Integracion en aplicaciones C# o C++ (por ejemplo, clientes de escritorio) mediante ONNX Runtime nativo, sin dependencia de Python ni de PyTorch.
- Despliegue en aceleradores NPU o WebNN: las variantes `int16` e `int8` estan orientadas a NPU, WebNN y WASM, lo que abre la puerta a terminales con aceleradores dedicados.
- Evaluacion rapida del efecto de la cuantizacion sobre un modelo de traduccion: el repositorio ofrece siete precisiones con fidelidad coseno medida frente a float32, util como base para experimentos de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor proporciona metricas de fidelidad coseno frente al grafo float32 y de velocidad y memoria en un equipo concreto:

| Precision | Tamano | Plataformas | Fidelidad (coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 218 MB | GPU, CPU, WebGPU, WASM | 1.000 | 38,7 runs/s (GPU) | 1.231 MB |
| fp8 | 168 MB | TensorRT, CUDA | 0.997 | no disponible | no disponible |
| int16 | 456 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| int8 | 456 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.981 | 23,8 runs/s (CPU) | 768 MB |
| q8 | 110 MB | CPU, WASM | 0.989 | 17,8 runs/s (CPU) | 342 MB |
| yd-q4sf16 | 166 MB | GPU, CPU, WASM | 0.988 | 37,3 runs/s (GPU) | 969 MB |
| mxfp4 | 154 MB | TensorRT, CPU | 0.982 | no disponible | no disponible |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y en un Intel i7-8700K, con ONNX Runtime 1.29. Cada "run" corresponde a una llamada de todos los componentes con entradas grabadas. La memoria refleja el proceso con carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma desglosada; la memoria de proceso medida va de 342 MB (q8) a 1.231 MB (fp16) en carga ligera.
- GPU recomendadas: RTX 4070 Ti (12 GB) es la referencia medida; para `fp8` se requiere TensorRT o CUDA; para `mxfp4` se recomiendan GPUs que computen FP4.
- Cabe en GPU consumer: si, con amplio margen, dado que la variante `fp16` usa 1.231 MB en la medicion del autor.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM), onnxruntime-web 1.30+ para navegador, TensorRT para `fp8`/`int8`/`mxfp4`, WebNN para `int16`/`int8`, y ejecucion en CPU para `q8`/`int8`/`mxfp4`.
- Latencia y throughput: 38,7 runs/s (fp16, GPU), 37,3 runs/s (yd-q4sf16, GPU), 23,8 runs/s (int8, CPU), 17,8 runs/s (q8, CPU).

## Comparativa con modelos similares

| Modelo | Formato | Tamanos disponibles | Fidelidad | Licencia |
|---|---|---|---|---|
| Younicorn/opus-mt-en-ru-ONNX | ONNX | 110-456 MB (7 precisiones) | 0.981-1.000 | apache-2.0 |
| Helsinki-NLP/opus-mt-en-ru | PyTorch | no disponible | referencia | apache-2.0 |

No se dispone de informacion sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo traduce de ingles a ruso; no hay direccion inversa ni otros pares de idiomas.
- La variante `mxfp4` no tiene kernel en ONNX Runtime 1.29 que compute 4-bit floats en la maquina de pruebas; su calidad se midio decodificando los pesos a float16, por lo que no hay velocidad ni memoria reportadas. Esta pensada para GPUs que computen FP4.
- En navegador, la importacion `onnxruntime-web` (sin sufijo) mantiene el proveedor WebGPU antiguo, donde algunos grafos `fp16` dan salidas incorrectas; es necesario importar `onnxruntime-web/webgpu` (1.30 o superior).
- La fidelidad coseno de 0.981 en `int8` implica degradacion medible frente a float32; conviene validar la calidad de traduccion en el dominio concreto antes de usarla en produccion.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir las mediciones de fidelidad directamente desde el repositorio.
- No se ha evaluado ni documentado el sesgo del modelo, ni el riesgo de alucinacion en traduccion; como en todo modelo OPUS-MT, los dominios especializados (legal, medico) pueden requerir fine-tuning.
- La licencia apache-2.0 permite uso comercial, pero hereda las condiciones del modelo base original.
