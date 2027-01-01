# Younicorn/bge-m3-ONNX

## Resumen

`Younicorn/bge-m3-ONNX` es una recopilación de grafos ONNX derivados de `BAAI/bge-m3`, el modelo de embeddings multilingüe de BAAI basado en arquitectura XLM-RoBERTa. El repositorio exporta el modelo base en seis precisiones distintas (`fp16`, `fp8`, `int16`, `q8`, `yd-q4sf16` y `mxfp4`), todas en un único paquete con pesos externos (`*.onnx_data`), de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js u onnxruntime-web) puede cargarlas directamente.

El propósito del repositorio es ofrecer alternativas cuantizadas del modelo original con métricas de fidelidad explícitas frente al grafo en float32: desde `fp16` con fidelidad 1.000 hasta `mxfp4` con 0.941. Los tamaños oscilan entre 591 MB (`yd-q4sf16`) y 1.589 MB (`int16`), lo que permite desplegar búsqueda semántica o recuperación de documentos en GPUs de consumo, CPUs y navegadores.

Es relevante ahora porque `bge-m3` es uno de los modelos de embeddings más usados en pipelines RAG multilingües, y esta exportación cubre precisamente las rutas de despliegue (WebGPU, WASM, CUDA, TensorRT, NPU) donde el formato PyTorch original no es directamente utilizable. La licencia MIT del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) exportado a ONNX |
| Parametros totales | no disponible (heredados de BAAI/bge-m3, no se indica cifra en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8 dinamico, yd-q4sf16 (4.5 bits medios), mxfp4 (4-bit float en bloques de 32) |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base BAAI/bge-m3 es multilingue) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: exporta `BAAI/bge-m3` a ONNX y produce variantes cuantizadas. La arquitectura subyacente es XLM-RoBERTa, un transformer encoder utilizado para generar representaciones vectoriales de texto (feature-extraction y sentence-similarity). Cada componente se distribuye como `onnx/{componente}_{precision}.onnx` acompañado de sus ficheros `*.onnx_data` con los pesos externos.

Las precisiones se generan con esquemas diferenciados: `fp16` usa pesos y cómputo float16; `fp8` usa pesos y activaciones FP8 E4M3 (W8A8); `int16` combina activaciones int16 con pesos int8 (A16W8); `q8` es cuantización dinámica int8 en pesos y activaciones; `yd-q4sf16` (Youni Dynamic) promedia 4.5 bits con cómputo float16; y `mxfp4` almacena pesos como float de 4 bits en bloques de 32 con una escala compartida (OCP Microscaling). El autor indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas, y que los grafos float32 de referencia no se publican.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y sentence-similarity.
- Recuperación densa (dense retrieval) y evaluación con métricas ndcg10 sobre conjuntos como bitext-fr-en y squad-en.
- Extracción de características (feature-extraction) mediante el pipeline `sentence-similarity`.
- Ejecución multiplataforma: GPU con CUDA y TensorRT, CPU, WebGPU, WASM, WebNN y NPU.
- Compatibilidad con `text-embeddings-inference` y con `endpoints_compatible`.
- Uso en navegador mediante `onnxruntime-web` 1.30 o superior para WebGPU y WASM.
- Soporte de cuantización variable que permite ajustar el compromiso entre fidelidad y tamaño.

## Casos de uso

- Búsqueda semántica en navegador: con `onnxruntime-web` 1.30 o superior en WebGPU se puede cargar `fp16` (1.136 MB) o `yd-q4sf16` (591 MB) y ejecutar búsqueda vectorial en cliente sin backend, usando WASM como alternativa.
- Pipelines RAG en servidor con TensorRT: `fp8` (645 MB) rinde 2.186 queries/s en la máquina de referencia (RTX 4070 Ti) y conserva ndcg10 85,80 % en squad-en, adecuado para recuperación de alto rendimiento.
- Despliegue en CPU de bajo coste: `q8` (595 MB) alcanza 23,9 queries/s en un Intel i7-8700K, suficiente para servicios internos de similitud o clasificación documental por lotes.
- Recuperación multilingüe (fr-en): todas las precisiones mantienen ndcg10 100,00 % en bitext-fr-en, por lo que pueden usarse para búsqueda bilingüe o alineación de documentos entre idiomas.
- Edge computing y dispositivos con NPU: `int16` (1.589 MB) está pensado para NPU, CPU, WebNN y WASM, con fidelidad 0.999 frente a float32.
- Cuantización para modelos en dispositivos embebidos: `yd-q4sf16` reduce el tamaño a 591 MB con fidelidad 0.974 y mantiene 1.655,8 queries/s en GPU, útil donde el espacio de memoria es restrictivo.
- Integración en pipelines de CI/CD: al ser ONNX con pesos externos, se puede versionar y verificar la fidelidad de cada precisión frente al grafo float32 antes de desplegar.

## Benchmarks y rendimiento

| Precision | Tamano | Calidad (bitext-fr-en, ndcg10) | Calidad (squad-en, ndcg10) | Fidelidad vs float32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 1.136 MB | 100,00 % | 86,82 % | 1.000 | 1.698,6 queries/s (GPU) | 1.295 MB |
| fp8 | 645 MB | 100,00 % | 85,80 % | 0.991 | 2.186,0 queries/s | 1.104 MB |
| int16 | 1.589 MB | 100,00 % | 86,86 % | 0.999 | no disponible | no disponible |
| q8 | 595 MB | 100,00 % | 86,47 % | 0.981 | 23,9 queries/s | 602 MB |
| yd-q4sf16 | 591 MB | 100,00 % | 86,60 % | 0.974 | 1.655,8 queries/s (GPU) | 785 MB |
| mxfp4 | 801 MB | 100,00 % | 86,56 % | 0.941 | no disponible | no disponible |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y un Intel i7-8700K con ONNX Runtime 1.29. La velocidad y memoria de `fp8` corresponden a la ganancia sobre `fp16` en TensorRT. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre ~600 MB (`q8`, `yd-q4sf16`) y ~1,6 GB (`int16`) según precisión; `fp16` requiere ~1.295 MB en carga ligera.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) es la referencia medida; también compatible con CUDA y TensorRT. `mxfp4` está pensado para GPUs que computan FP4.
- CPU: las variantes `q8`, `int16`, `mxfp4` y `yd-q4sf16` funcionan en CPU; referencia medida en Intel i7-8700K.
- Cabe en GPUs de consumo: sí, todas las precisiones caben holgadamente en GPUs consumer con 4 GB o más.
- Navegador: WebGPU y WASM mediante `onnxruntime-web` 1.30 o superior; NPU con `int16` a través de WebNN.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js, onnxruntime-web), TensorRT, `text-embeddings-inference`.
- Latencia y throughput: 1.698,6 queries/s en `fp16` GPU, 2.186,0 queries/s en `fp8`, 1.655,8 queries/s en `yd-q4sf16`, 23,9 queries/s en `q8` CPU.

## Comparativa con modelos similares

| Modelo | Precisiones disponibles | Tamano | Licencia | Comentario |
|---|---|---|---|---|
| Younicorn/bge-m3-ONNX | 6 (fp16, fp8, int16, q8, yd-q4sf16, mxfp4) | 591–1.589 MB | MIT | Exportación ONNX del modelo base con métricas de fidelidad publicadas |
| BAAI/bge-m3 | Unica (float32/bf16 PyTorch) | no disponible | MIT | Modelo base original, no cuantizado, sin exportación ONNX directa |
| Alternativas ONNX de XLM-RoBERTa | Variable | Variable | Variable | no disponible en la información proporcionada |

No hay en la información proporcionada suficientes datos de terceros para comparar cifras concretas con alternativas; las comparaciones se limitan al modelo base `BAAI/bge-m3` y las precisiones del propio repositorio.

## Limitaciones y advertencias

- Sesgos: no disponibles en la información proporcionada; heredados del modelo base `BAAI/bge-m3`.
- Riesgo de alucinación: el modelo produce embeddings, no texto generativo; el riesgo se traduce en recuperación incorrecta cuando la fidelidad de la cuantización cae (mínimo 0.941 en `mxfp4`).
- Limitación de contexto: no indicada en la información disponible.
- `mxfp4` no tiene kernels que computen 4-bit floats en ONNX Runtime 1.29; su velocidad y memoria no se han medido y solo se ha evaluado su calidad con pesos decodificados a float16.
- En navegador, el import plano `onnxruntime-web` no carga correctamente `yd-q4sf16` y puede producir salidas incorrectas en algunos grafos `fp16`; es necesario `onnxruntime-web` 1.30 o superior con `executionProviders: ["webgpu"]`.
- Los grafos float32 de referencia no se publican, por lo que la fidelidad solo es verificable frente a las métricas del autor.
- Restricciones de licencia: MIT, permite uso comercial sin condiciones adicionales.
- Advertencia de producción: el rendimiento y la memoria miden carga ligera; con lotes grandes o el pool de memoria por defecto de ONNX Runtime los requisitos aumentan.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/bge-m3-ONNX
- Modelo base: https://huggingface.co/BAAI/bge-m3
