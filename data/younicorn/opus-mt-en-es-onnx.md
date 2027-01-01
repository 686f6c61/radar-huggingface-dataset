# Younicorn/opus-mt-en-es-ONNX

## Resumen
`Younicorn/opus-mt-en-es-ONNX` es un paquete de grafos ONNX cuantizados del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-es`, basado en la arquitectura Marian (transformer encoder-decoder) de Helsinki-NLP. Su proposito es ofrecer traduccion ingles-espanol en infraestructuras muy diversas: GPU, CPU, NPU, navegador (WebGPU y WASM) y TensorRT, con un mismo punto de distribucion.

El repositorio reune varias precisiones (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) en ficheros `onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`, de modo que cualquier programa que use ONNX Runtime pueda cargarlos directamente. La rigurosidad del autor se refleja en que aporta metricas de fidelidad (similitud coseno frente al grafo float32), velocidad y memoria para cada precision.

Es relevante como ejemplo de distribucion practica de modelos de traduccion para despliegue local: los grafos mas ligeros (116-174 MB) permiten ejecutar traduccion en CPU o navegador con velocidades del orden de 13-48 ejecuciones por segundo, y el paquete mantiene la licencia permisiva Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8, int16, int8, q8 (int8 dinamico), yd-q4sf16 (4,5 bits de media), mxfp4 (4-bit float en bloques de 32) |
| Idiomas soportados | ingles (en), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento
El modelo subyacente es `Helsinki-NLP/opus-mt-en-es`, un modelo de traduccion neuronal basado en la arquitectura Marian (transformer encoder-decoder), perteneciente a la familia OPUS-MT de Helsinki-NLP. Esta orientado a traduccion unidireccional ingles a espanol.

No se disponen en la informacion proporcionada datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni el uso de tecnicas como RLHF o DPO para el modelo base. Este repositorio no entrena un modelo: produce grafos ONNX cuantizados a partir del modelo float32 de referencia, cuyo origen es `Helsinki-NLP/opus-mt-en-es`. Se menciona que los grafos float32 son la referencia y no se publican, y que las variantes que perdian calidad o no aportaban nada fueron eliminadas del repositorio.

## Capacidades
- Traduccion automatica ingles-espanol (pipeline: translation).
- Ejecucion en multiples backends mediante ONNX Runtime: Python, C++, C# y transformers.js.
- Ejecucion en navegador con WebGPU y WASM (requiere `onnxruntime-web` 1.30 o superior).
- Ejecucion en TensorRT, CUDA, NPU, WebNN y WASM segun la precision:
  - `fp16`: GPU, CPU, WebGPU, WASM.
  - `fp8`: TensorRT, CUDA.
  - `int16`: NPU, CPU, WebNN, WASM.
  - `int8`: NPU, TensorRT, CPU, WebNN, WASM.
  - `q8`: CPU, WASM.
  - `yd-q4sf16`: GPU, CPU, WASM.
  - `mxfp4`: TensorRT, CPU.
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.
- No se especifican lenguajes adicionales fuera de ingles y espanol.

## Casos de uso
- Traduccion local en CPU: usar la precision `q8` (116 MB, 13,2 ejecuciones/s en CPU con un Intel i7-8700K) o `int8` (173 MB, 47,9 ejecuciones/s en CPU) para traducir textos en servidores sin GPU.
- Aplicaciones de escritorio multiplataforma: cargar los grafos `int8` o `int16` desde C# o C++ con ONNX Runtime para integraciones offline.
- Traduccion en el navegador: emplear `fp16` con WebGPU (39,9 ejecuciones/s en una RTX 4070 Ti) o WASM desde `onnxruntime-web` 1.30 o superior; `fp16` es compatible con WebGPU, WASM, CPU y GPU.
- Inferencia acelerada en GPU con TensorRT: usar `fp8` (172 MB, fidelidad 0.995) o `mxfp4` (159 MB) en entornos con GPU que computen FP4 o TensorRT.
- Despliegue en NPU y WebNN: usar `int16` (173 MB, fidelidad 1.000) en dispositivos con aceleracion NPU.
- Como referencia en experimentos de cuantizacion: el repositorio incluye metricas de fidelidad frente al grafo float32 (por ejemplo, `int8` con fidelidad 0.955 y `q8` con 0.999) y metricas de memoria y velocidad, lo que permite evaluar el compromiso calidad-rendimiento antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de traduccion (por ejemplo, BLEU) en la informacion disponible. El autor si publica metricas de fidelidad frente al grafo float32, velocidad y memoria.

| Precion | Fidelidad (coseno, float32 = 1) | Velocidad | Memoria | Ejecuta en |
|---|---|---|---|---|
| `fp16` | 1.000 | 39.9 ejecuciones/s (GPU) | 1,205 MB | GPU, CPU, WebGPU, WASM |
| `fp8` | 0.995 | no disponible | no disponible | TensorRT, CUDA |
| `int16` | 1.000 | no disponible | no disponible | NPU, CPU, WebNN, WASM |
| `int8` | 0.955 | 47.9 ejecuciones/s (CPU) | 734 MB | NPU, TensorRT, CPU, WebNN, WASM |
| `q8` | 0.999 | 13.2 ejecuciones/s | 374 MB | CPU, WASM |
| `yd-q4sf16` | 0.980 | 37.8 ejecuciones/s (GPU) | 1,117 MB | GPU, CPU, WASM |
| `mxfp4` | 0.983 | no disponible | no disponible | TensorRT, CPU |

Notas de las mediciones: realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29; la fidelidad es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales; la memoria es la que consume el proceso con carga ligera; una ejecucion es una llamada de todos los componentes sobre entradas grabadas. En `mxfp4` la calidad se midio decodificando los mismos pesos a float16 porque ONNX Runtime 1.29 no tiene kernel para computar 4-bit float en esa maquina.

## Requisitos de hardware
- VRAM estimada: no se indica VRAM, pero se reporta memoria de proceso de referencia: 1,205 MB (`fp16`), 1,117 MB (`yd-q4sf16`), 734 MB (`int8`), 374 MB (`q8`). Los tamanos de fichero son de 116 MB a 223 MB por programa cargado.
- GPU recomendadas: la medicion se hizo en NVIDIA RTX 4070 Ti (12 GB); `fp8` y `mxfp4` requieren TensorRT o GPU que compute FP4, respectivamente.
- GPU de consumo: si, cabe en GPU de consumo; la RTX 4070 Ti (12 GB) ejecuta `fp16`, `yd-q4sf16` y `q8` con las metricas indicadas.
- CPU: Intel i7-8700K sirve para `int8` (47,9 ejecuciones/s) y `q8` (13,2 ejecuciones/s).
- Despliegue: ONNX Runtime en Python, C++, C#; onnxruntime-web (WebGPU/WASM) para navegador con version 1.30 o superior; TensorRT para `fp8` y `mxfp4`; WebNN para `int16`.
- Latencia y throughput: throughput de 13,2 a 47,9 ejecuciones/s en CPU y 37,8 a 39,9 ejecuciones/s en GPU segun precision; no se reportan latencias por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Idiomas |
|---|---|---|---|---|---|
| `Younicorn/opus-mt-en-es-ONNX` | no disponible | no disponible | Apache 2.0 | ONNX (multiples precisiones) | en, es |
| `Helsinki-NLP/opus-mt-en-es` (modelo base) | no disponible | no disponible | Apache 2.0 | no disponible en esta ficha | en, es |
| Alternativas de traduccion en-navegador o ONNX | no disponible | no disponible | no disponible | no disponible | no disponible |

En la informacion proporcionada no hay otros modelos comparables con datos publicados; la comparacion principal es con el modelo base `Helsinki-NLP/opus-mt-en-es`, del que este repositorio deriva. Este paquete anade formatos ONNX cuantizados y metricas de fidelidad, velocidad y memoria, mientras que el modelo base no figure con esos datos en la informacion disponible.

## Limitaciones y advertencias
- Solo traduce de ingles a espanol; no es un modelo multilingue general ni bidireccional.
- No hay datos de benchmarks de calidad de traduccion (BLEU u otros) en la informacion disponible; la fidelidad medida es respecto al grafo float32 y no garantiza calidad linguistica.
- Riesgo de alucinacion o errores de traduccion propio de modelos de traduccion automatica pequenos, no cuantificado en la informacion disponible.
- `int8` reduce la fidelidad a 0.955 frente a 1.000 de `fp16`; `yd-q4sf16` queda en 0.980 y `mxfp4` en 0.983, por lo que hay que evaluar el compromiso.
- `mxfp4` necesita GPU que compute FP4; en ONNX Runtime 1.29 no se pudo medir su velocidad porque no hay kernel para 4-bit float en la maquina de pruebas.
- WebGPU en `onnxruntime-web` anterior a 1.30 puede dar salidas incorrectas en algunos grafos `fp16`; se requiere la version 1.30 o superior con `executionProviders: ["webgpu"]`.
- Los grafos float32 de referencia no se publican; no hay punto de comparacion directo para reproducir las metricas.
- Repositorio de 3,1 GB que contiene todas las precisiones; hay que cargar solo la precision necesaria para no consumir memoria innecesaria.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `Helsinki-NLP/opus-mt-en-es`.

## Enlaces
- https://huggingface.co/Younicorn/opus-mt-en-es-ONNX
- https://huggingface.co/Helsinki-NLP/opus-mt-en-es
