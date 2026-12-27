# Younicorn/opus-mt-tc-big-en-pt-ONNX

## Resumen

`Younicorn/opus-mt-tc-big-en-pt-ONNX` es una conversion a formato ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt-tc-big-en-pt`, desarrollado por el grupo Language Technology de la Universidad de Helsinki dentro de la familia OPUS-MT. El modelo original pertenece a la generacion "tc-big" (transformer con atencion y modelo grande) de OPUS-MT y cubre la direccion de traduccion ingles a portugues. El repositorio ha sido creado por el usuario Younicorn y publicado el 27 de diciembre de 2026.

La aportacion principal de este repositorio no es un nuevo modelo, sino un paquete de grafos ONNX cuantizados en siete precisiones distintas (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4), cada una con sus pesos externos (`*.onnx_data`), de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente sin conversion previa. Esto facilita el despliegue en entornos muy diversos: desde GPU con CUDA o TensorRT hasta CPU, NPU, WebNN, WebGPU y WASM en navegador.

Es relevante porque reduce la friccion de produccion en traduccion en linea: el grafo `q8` ocupa 348 MB con una fidelidad de 0,998 respecto a float32 y alcanza 13,8 ejecuciones por segundo en CPU, mientras que `fp16` (694 MB) llega a 40,1 ejecuciones por segundo en una RTX 4070 Ti. El repositorio completo pesa 6,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Marian (familia OPUS-MT, variante tc-big) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media con computo fp16), mxfp4 (MXFP4, bloques de 32) |
| Idiomas soportados | en (ingles), pt (portugues) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-tc-big-en-pt`, un transformer de traduccion neuronica de la familia Marian correspondiente a la variante "tc-big" de OPUS-MT. Este repositorio no entrena ni ajusta el modelo: se limita a exportar los grafos a ONNX y a generar versiones cuantizadas de cada componente, con los grafos float32 como referencia interna (no publicados).

Los detalles de entrenamiento del modelo original (numero de tokens, composicion del corpus, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable de este repositorio es la matriz de precisiones: el autor midio la fidelidad de cada cuantizacion como similitud coseno frente a las salidas del grafo float32 sobre entradas reales, y descarto las variantes que perdian calidad o no aportaban ventaja. En `mxfp4`, al no existir en ONNX Runtime 1.29 un kernel que compute floats de 4 bits en la maquina de pruebas, la calidad se midio decodificando los mismos pesos a float16, por lo que se informa de fidelidad pero no de velocidad ni de memoria.

## Capacidades

- Traduccion automatica de ingles a portugues (pipeline `translation`).
- Ejecucion en ONNX Runtime en Python, C++, C# y transformers.js.
- Despliegue en navegador mediante `onnxruntime-web` 1.30 o superior: WebGPU (provider `webgpu`) para `fp16` y otros grafos, y WASM para `fp16`, `int16`, `int8`, `q8` y `yd-q4sf16`.
- Ejecucion en GPU mediante CUDA (y TensorRT para `fp8`, `int8` y `mxfp4`) y en CPU para todas las precisiones orientadas a CPU.
- Ejecucion en NPU y WebNN con `int16` e `int8`.
- No se documentan capacidades de razonamiento, generacion de codigo, matematicas, vision, tool calling ni agentes, propias de un modelo de traduccion dedicado.

## Casos de uso

- Traduccion en navegador sin backend: los grafos `q8` (348 MB, 371 MB de memoria) y `yd-q4sf16` (306 MB) se cargan con onnxruntime-web via WASM, lo que permite traducir textos de forma local en el cliente sin enviar contenido a un servidor.
- Traduccion en tiempo real en aplicaciones web con WebGPU: el grafo `fp16` (694 MB) ejecuta 40,1 runs/s en una RTX 4070 Ti, suficiente para traducir mensajes de chat o subtitulos en streaming con baja latencia.
- Servicio de traduccion en CPU en produccion: `q8` ofrece 13,8 runs/s en un Intel i7-8700K con 371 MB de memoria, adecuado para desplegar en contenedores sin GPU y con requisitos de memoria muy bajos.
- Traduccion de documentacion tecnica y fichas de producto de ingles a portugues: el modelo esta especializado en una unica direccion (en a pt), lo que reduce el espacio de busqueda del decodificador y simplifica su integracion en pipelines de localizacion.
- Procesamiento por lotes de correos o tickets de soporte: los grafos `int8` (1.066 MB, 1.146 MB de memoria, 10,6 runs/s en CPU) permiten ejecutar lotes en un servidor CPU-only con fidelidad 0,997 respecto a float32.
- Despliegue en dispositivos de borde o NPU: la variante `int16` (A16W8) esta orientada explicitamente a NPU, WebNN y WASM, ideal para dispositivos con aceleradores de inferencia de 8 bits y activaciones de 16 bits.
- Integracion en aplicaciones .NET o C++: al ser grafos ONNX estandar, pueden cargarse directamente desde C# o C++ sin dependencia del ecosistema Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de traduccion (BLEU, chrF, MMLU u otros) en la informacion disponible. El autor publica unicamente metricas de fidelidad y rendimiento del propio repositorio ONNX, medidas en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y en un Intel i7-8700K para CPU, con ONNX Runtime 1.29:

| Precision | Tamano | Donde se ejecuta | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 694 MB | GPU, CPU, WebGPU, WASM | 1,000 | 40,1 runs/s (GPU) | 2.411 MB |
| `fp8` | 563 MB | TensorRT, CUDA | 0,998 | no disponible | no disponible |
| `int16` | 1.066 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| `int8` | 1.066 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,997 | 10,6 runs/s (CPU) | 1.146 MB |
| `q8` | 348 MB | CPU, WASM | 0,998 | 13,8 runs/s | 371 MB |
| `yd-q4sf16` | 306 MB | GPU, CPU, WASM | 0,994 | 34,5 runs/s (GPU) | 1.685 MB |
| `mxfp4` | 353 MB | TensorRT, CPU | 0,985 | no disponible | no disponible |

Nota: una "run" es una llamada de cada componente del modelo sobre entradas grabadas. La fidelidad es la similitud coseno de las salidas frente al grafo float32; "quality" no es una medida de calidad de traduccion como BLEU.

## Requisitos de hardware

- VRAM estimada: el grafo `fp16` consume aproximadamente 2.411 MB de memoria de proceso con carga ligera; `yd-q4sf16` unos 1.685 MB. `q8` e `int8` con ~371 MB y ~1.146 MB respectivamente en CPU. Un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU de datacenter o workstation: no se han publicado pruebas en A100 ni H100 en la informacion disponible. En la prueba publicada se uso una NVIDIA RTX 4070 Ti (12 GB) con CUDA.
- GPU consumer: cabe con holgura en RTX 4070 Ti (12 GB) y en tarjetas de 8 GB o 6 GB con `fp16`, `yd-q4sf16` o `q8`, dado el tamano maximo de 1.066 MB por grafo.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; `onnxruntime-web` 1.30+ con provider `webgpu` o WASM para navegador; TensorRT y CUDA para `fp8`, `int8` y `mxfp4`; NPU y WebNN para `int16` e `int8`.
- Latencia y throughput: 40,1 runs/s en `fp16` sobre GPU (RTX 4070 Ti), 34,5 runs/s en `yd-q4sf16` sobre GPU, 10,6 runs/s en `int8` sobre CPU (i7-8700K) y 13,8 runs/s en `q8` sobre CPU.
- `mxfp4` esta pensado para GPU con computo FP4 nativo; en la maquina de pruebas no habia kernel para 4 bits, por lo que no hay medidas de velocidad ni memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| `Younicorn/opus-mt-tc-big-en-pt-ONNX` | no disponible | no disponible | Fidelidad 0,985-1,000 frente a float32; 40,1 runs/s en fp16 (GPU) | cc-by-4.0 | ONNX |
| `Helsinki-NLP/opus-mt-tc-big-en-pt` | no disponible | no disponible | no disponible (modelo original en PyTorch) | cc-by-4.0 | safetensors/PyTorch |
| Otros modelos ONNX de la familia OPUS-MT | no disponible | no disponible | no disponible | cc-by 4.0 (segun el modelo base) | ONNX |

No se dispone de datos de parametros, contexto ni calidad de traduccion (BLEU/chrF) del modelo base ni de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo traduce ingles a portugues; no cubre la direccion inversa ni otros pares de idiomas.
- No se han publicado metricas de calidad de traduccion (BLEU, chrF, COMET) en la informacion disponible; la fidelidad reportada mide la cercania a float32, no la calidad linguistica.
- El repositorio usa como referencia un grafo float32 que no se publica; las variantes que perdian calidad o no aportaban ventaja fueron eliminadas por el autor, por lo que no estan disponibles.
- `mxfp4` requiere una GPU con computo FP4 y kernels compatibles; en ONNX Runtime 1.29 no habia kernel de 4 bits en la maquina de pruebas, por lo que su rendimiento real es desconocido.
- Para WebGPU en navegador es necesario importar `onnxruntime-web/webgpu` con la version 1.30 o superior; la importacion simple `onnxruntime-web` usa el provider WebGPU antiguo y algunos grafos `fp16` producen salidas incorrectas.
- La licencia cc-by-4.0 permite uso comercial con atribucion; no impone restricciones adicionales, pero exige citar la autoría del modelo base.
- El repositorio pesa 6,3 GB por incluir todas las precisiones; en produccion conviene descargar unicamente la variante y sus `*.onnx_data` correspondientes.
- Los tiempos y la memoria publicados se midieron sobre hardware concreto (RTX 4070 Ti e i7-8700K) y pueden variar en otros entornos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-tc-big-en-pt-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-pt
