# Younicorn/opus-mt-en-hi-ONNX

## Resumen

`Younicorn/opus-mt-en-hi-ONNX` es un repositorio de grafos ONNX cuantizados del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-hi`, un transformer Marian entrenado para traducir de ingles a hindi. El autor, Younicorn, publica el modelo en multiples precisiones (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) dentro de un mismo repositorio, de forma que cualquier programa basado en ONNX Runtime puede cargarlos directamente en Python, C++, C#, transformers.js, navegador (WebGPU/WASM) o CPU.

El valor practico del repositorio es la portabilidad y el control de recursos: incluye variantes de tan solo 110 MB (`q8`) hasta 453 MB (`int16`), con metricas de fidelidad frente al grafo float32 original (coseno entre 0.988 y 1.000) y mediciones de velocidad y memoria en una RTX 4070 Ti de 12 GB y un Intel i7-8700K. La licencia es Apache 2.0, heredada del modelo base.

La relevancia actual esta en el despliegue en entornos restringidos: traduccion en cliente, navegador o dispositivos sin GPU dedicada, con cuantizacion estatica/dinamica y formatos modernos como MXFP4 orientados a GPUs con computo FP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Marian (encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (W8A8), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), yd-q4sf16 (4.5 bits medios, computo fp16), mxfp4 (pesos FP4 en bloques de 32) |
| Idiomas soportados | en, hi |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafo `.onnx` con pesos externos `.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es una traduccion directa en formato ONNX del modelo base `Helsinki-NLP/opus-mt-en-hi`, que emplea la arquitectura Marian, un transformer encoder-decoder con atencion estandar orientado a traduccion automatica neuronal. No se proporcionan detalles sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si hubo tecnicas de ajuste como RLHF o DPO; esa informacion corresponde al modelo base y no se detalla en la informacion disponible.

La innovacion tecnica del repositorio es el conjunto de precisiones exportadas y validadas experimentalmente. El autor mide la fidelidad respecto al grafo float32 de referencia mediante similitud coseno sobre entradas reales, y descarta explicitamente las variantes que perdian calidad o no aportaban ganancia. Incluye formatos especificos para diferentes aceleradores: `fp8` (E4M3, W8A8) para TensorRT/CUDA, `int16` (A16W8) para NPU y WebNN, `int8` estatico para NPU/TensorRT/CPU/WebNN/WASM, `q8` dinamico para CPU/WASM y `mxfp4` (OCP Microscaling) para GPUs con computo FP4. Para navegador, indica que WebGPU y WASM requieren `onnxruntime-web` 1.30 o superior, y advierte de que el importe plano `onnxruntime-web` conserva un proveedor WebGPU antiguo que produce salidas incorrectas en algunos grafos `fp16`.

## Capacidades

- Traduccion automatica de ingles a hindi (pipeline `translation`).
- Ejecucion en ONNX Runtime en CPU, GPU (CUDA), TensorRT, NPU, WebNN, WebGPU y WASM.
- Integracion en aplicaciones nativas en Python, C++ y C# y en entornos web mediante transformers.js u `onnxruntime-web`.
- Multiples precisiones para ajustar calidad, tamano y velocidad a cada plataforma.
- No soporta tool calling, agentes, razonamiento multi-paso ni vision: es un modelo de traduccion puro y unidireccional.
- Capacidad multilingue limitada a un unico par de idiomas (en a hi).

## Casos de uso

- Traduccion en el navegador: con el grafo `q8` (110 MB) o `fp16` (217 MB) y `onnxruntime-web` 1.30 con proveedor WebGPU o WASM, se puede traducir texto del ingles al hindi directamente en el cliente sin enviar datos a un servidor.
- Traduccion en el borde (edge) en dispositivos con NPU: usando las variantes `int16` o `int8` con proveedores WebNN o TensorRT, adecuadas para moviles, portatiles o hardware empotrado.
- Microservicio de traduccion en CPU: el grafo `int8` alcanza 23.6 runs/s y 756 MB de memoria en un i7-8700K, suficiente para traducir lotes pequenos en un servidor sin GPU.
- Aplicaciones de escritorio en Python/C#: integracion directa de los grafos `.onnx` en un programa nativo para traduccion de documentos o interfaces, sin dependencias de frameworks de deep learning completos.
- Servicio con GPU mediante TensorRT: las variantes `fp8`, `int8` o `mxfp4` pueden desplegarse en GPUs con soporte de calculo reducido, obteniendo baja latencia en peticiones de traduccion.
- Pipelines de internacionalizacion y localizacion: procesamiento por lotes de cadenas de recursos (JSON, .po, subtitulos) de ingles a hindi con el grafo `fp16` en GPU (41.0 runs/s en RTX 4070 Ti).
- Traduccion cuantizada para dispositivos con poca memoria: el grafo `q8` reduce la huella a 335 MB de memoria de proceso, aplicable en entornos restringidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MLU, HumanEval, GSM8K, BLEU u otros). El autor publica unicamente metricas de fidelidad, velocidad y memoria de las precisiones ONNX:

| Precision | Tamano | Plataformas | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 217 MB | GPU, CPU, WebGPU, WASM | 1.000 | 41.0 runs/s (GPU) | 1,437 MB |
| fp8 | 167 MB | TensorRT, CUDA | 0.999 | no disponible | no disponible |
| int16 | 453 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| int8 | 452 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.996 | 23.6 runs/s (CPU) | 756 MB |
| q8 | 110 MB | CPU, WASM | 0.998 | 18.4 runs/s | 335 MB |
| yd-q4sf16 | 165 MB | GPU, CPU, WASM | 0.996 | 36.8 runs/s (GPU) | 977 MB |
| mxfp4 | 153 MB | TensorRT, CPU | 0.988 | no disponible | no disponible |

Las mediciones se realizaron con ONNX Runtime 1.29 en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K. La fidelidad es la similitud coseno con las salidas del grafo float32; un run equivale a una llamada de cada componente sobre entradas grabadas. Para `mxfp4`, la calidad se midio decodificando los pesos a float16 porque ONNX Runtime 1.29 no dispone de kernel FP4 en la maquina de pruebas.

## Requisitos de hardware

- VRAM/memoria de proceso estimada: entre 335 MB (`q8`) y 1,437 MB (`fp16`) segun la precision y la plataforma; valores mayores con lotes grandes o el pool de memoria por defecto de ONNX Runtime.
- GPU recomendadas: NVIDIA RTX 4070 Ti (medida en la ficha), GPUs con soporte CUDA, TensorRT o computo FP4 para `fp8` y `mxfp4`.
- Cabe en GPU de consumo: si, con el grafo `fp16` (1.4 GB de memoria) o `yd-q4sf16` (977 MB) en tarjetas de 6-12 GB.
- CPU: ejecutable con `int8` (23.6 runs/s en i7-8700K), `q8` (18.4 runs/s) e `int16`.
- Despliegue: ONNX Runtime (Python, C++, C#), TensorRT, `onnxruntime-web` 1.30+ (WebGPU/WASM), WebNN y transformers.js. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 41.0 runs/s en GPU con `fp16`, 36.8 runs/s con `yd-q4sf16`, 23.6 runs/s en CPU con `int8` y 18.4 runs/s con `q8`; latencias por peticion no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Calidad/salida |
|---|---|---|---|---|---|---|
| Younicorn/opus-mt-en-hi-ONNX | no disponible | no disponible | en, hi | apache-2.0 | ONNX | Coseno 0.988-1.000 frente a float32 |
| Helsinki-NLP/opus-mt-en-hi (base) | no disponible | no disponible | en, hi | apache-2.0 | safetensors | Referencia original (float32) |
| Otras variantes ONNX de modelos Marian | no disponible | no disponible | segun modelo | apache-2.0 (heredada) | ONNX | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos de traduccion (NLLB, M2M100, IndicTrans u otros), por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Traduccion unidireccional y de un solo par de idiomas (en a hi); no admite direccion inversa ni otros idiomas.
- Riesgo de alucinacion y de traduccion imprecisa inherente al modelo base Marian; no se han publicado evaluaciones BLEU/comet ni tasas de error en esta informacion.
- Sesgos linguisticos del modelo base: el autor no documenta auditoria de sesgos ni cobertura sobre dominios especializados (medico, legal, tecnico).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base del que deriva debe verificarse por el usuario para sus condiciones de despliegue.
- La cuantizacion reduce ligeramente la calidad (`mxfp4` coseno 0.988, `int8` 0.996); en produccion conviene validar con corpus propios.
- El grafo `mxfp4` no dispone de kernel FP4 en ONNX Runtime 1.29 y no se han publicado metricas propias de velocidad o memoria.
- En navegador, usar `onnxruntime-web` 1.30 o superior con el importe `onnxruntime-web/webgpu`; el importe plano `onnxruntime-web` conserva un proveedor WebGPU antiguo con salidas incorrectas en algunos grafos `fp16`.
- El repositorio tiene 0 descargas y 0 likes y se publico el 27 de diciembre de 2026: no hay validacion externa ni ecosistema que respalde su calidad.
- Los grafos float32 de referencia no se publican; las mediciones de fidelidad no son reproducibles sin el material original.
- El repositorio ocupa 2.4 GB por acumular todas las precisiones; el despliegue debe descargar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-hi-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-hi
