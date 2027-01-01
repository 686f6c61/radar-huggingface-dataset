# Younicorn/opus-mt-en-uk-ONNX

## Resumen

`Younicorn/opus-mt-en-uk-ONNX` es una coleccion de grafos ONNX cuantizados del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-uk`, que traduce de ingles a ucraniano. Lo publica el usuario Younicorn y no es un modelo nuevo: reempaqueta el modelo base de Helsinki-NLP en siete precisiones distintas (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) dentro de un unico repositorio, con los pesos externos en ficheros `*.onnx_data` adyacentes.

El problema que resuelve es de despliegue: cualquier runtime de ONNX (Python, C++, C#, transformers.js u onnxruntime-web) puede cargar estos grafos directamente sin necesidad de convertir el modelo original. Esto permite ejecutar la traduccion en CPU, GPU, navegador (WebGPU/WASM) o NPU segun la precision elegida, con tamanos que van de 109 MB (q8) a 216 MB (fp16).

Es relevante porque el modelo base es de arquitectura Marian (transformer encoder-decoder orientado a traduccion) y las variantes publicadas mantienen una fidelidad alta respecto al grafo float32 de referencia, medida como similitud coseno entre 0,981 y 1,000, con velocidades de hasta 37,1 ejecuciones por segundo en GPU y 33,9 en CPU para las variantes adecuadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder para traduccion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media), mxfp4 (4-bit float en bloques de 32, escala compartida) |
| Idiomas soportados | ingles (en), ucraniano (uk) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion y conversion a ONNX de `Helsinki-NLP/opus-mt-en-uk`, un modelo Marian. Marian es una implementacion de transformer encoder-decoder optimizada para traduccion automatica neuronal, del ecosistema OPUS de Helsinki-NLP. El repositorio no documenta detalles adicionales de la arquitectura del modelo base ni del proceso de entrenamiento: no se indican numero de tokens de entrenamiento, composicion del dataset, capas, dimensiones de embeddings ni si hubo tecnicas de ajuste como RLHF o DPO.

Las innovaciones tecnicas del repositorio son de despliegue, no de modelado. Destacan: (1) la publicacion de todas las precisiones en un mismo repositorio con nomenclatura `onnx/{component}_{precision}.onnx`, incluyendo variantes con decodificador fusionado o dividido en par; (2) la variante propietaria `yd-q4sf16` ("Youni Dynamic"), que promedia 4,5 bits con computo en float16; y (3) la inclusion de `mxfp4` con formato microscaling OCP, pensado para GPUs con computo FP4. El autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas, y que los grafos float32 de referencia no se publican.

## Capacidades

- Traduccion de texto de ingles a ucraniano (pipeline `translation`).
- Ejecucion en multiples precisiones con diferentes compromisos de fidelidad, velocidad y memoria.
- Compatible con ONNX Runtime en Python, C++ y C#, y con `onnxruntime-web` (1.30 o posterior) en navegador mediante WebGPU y WASM.
- Soporte de aceleracion en GPU (CUDA), CPU, NPU, TensorRT y WebNN segun la precision.
- Decodificador disponible en forma fusionada o como par dividido.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, vision, audio ni modo de pensamiento; es un modelo dedicado exclusivamente a traduccion.
- Capacidad multilingue limitada a la pareja en-uk.

## Casos de uso

- Traduccion de documentacion tecnica en tiempo real: el grafo fp16 (216 MB) puede desplegarse en un servidor con GPU y alcanza 37,1 ejecuciones por segundo, adecuado para traducir paginas de referencia o articulos bajo demanda.
- Traduccion en el navegador sin backend: las variantes q8 (109 MB) y yd-q4sf16 (167 MB) se ejecutan en WASM o WebGPU con onnxruntime-web 1.30+, permitiendo traducir contenido de forma local y sin enviar texto a un servidor.
- Integracion en pipelines C++ o C# de escritorio: al ser ONNX, cualquier aplicacion nativa puede cargar los grafos con ONNX Runtime sin dependencias de Python, util para herramientas de traduccion embebidas en productos de escritorio.
- Servicio de traduccion en CPU de bajo coste: la variante int8 (W8A8 estatica) logra 33,9 ejecuciones por segundo en un Intel i7-8700K con 697 MB de memoria de proceso, apto para microservicios sin GPU.
- Traduccion por lotes de corpus en-uk: cargando el grafo con lotes mayores se aprovecha el throughput en GPU; la variante fp16 o yd-q4sf16 mantiene fidelidad de 0,993-1,000 respecto a float32.
- Despliegue en dispositivos con NPU: la variante int16 (A16W8, 168 MB) esta pensada para NPU, CPU, WebNN y WASM, permitiendo traduccion en portatiles o dispositivos edge con acelerador neuronal.
- Evaluacion de despliegue en GPU con computo FP4: la variante mxfp4 prepara el modelo para GPUs con soporte de FP4 aunque en el equipo de prueba no se midio velocidad ni memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de traduccion (BLEU, chrF u otros) en la informacion disponible. La model card si publica mediciones de fidelidad, velocidad y memoria por precision, realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Fidelidad (coseno a float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 216 MB | GPU, CPU, WebGPU, WASM | 1,000 | 37,1 ejec/s (GPU) | 1.229 MB |
| fp8 | 167 MB | TensorRT, CUDA | 0,998 | no disponible | no disponible |
| int16 | 168 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| int8 | 167 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,982 | 33,9 ejec/s (CPU) | 697 MB |
| q8 | 109 MB | CPU, WASM | 0,993 | 15,3 ejec/s | 362 MB |
| yd-q4sf16 | 167 MB | GPU, CPU, WASM | 0,993 | 37,1 ejec/s (GPU) | 985 MB |
| mxfp4 | 152 MB | TensorRT, CPU | 0,981 | no disponible | no disponible |

Notas de medicion segun el autor: una ejecucion es una llamada de todos los componentes sobre entradas grabadas; la memoria corresponde al proceso bajo carga ligera (lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas); el tamano es lo que carga un programa (decodificador fusionado o el par dividido, no ambos); y en mxfp4 la calidad se midio con los pesos decodificados a float16 porque ONNX Runtime 1.29 no dispone de kernel FP4 en el equipo de prueba.

## Requisitos de hardware

- VRAM/memoria de proceso estimada: entre 362 MB (q8 en CPU) y 1.229 MB (fp16 en GPU) en carga ligera, segun las mediciones del autor.
- GPU recomendadas: el autor midio con una NVIDIA RTX 4070 Ti (12 GB); cualquier GPU NVIDIA con CUDA soporta las variantes fp16, fp8 (con TensorRT) y yd-q4sf16. mxfp4 requiere GPUs con computo FP4 aunque no se ha medido velocidad en esas condiciones.
- Cabe en GPU de consumo: si, con holgura; el grafo mas grande (fp16, 216 MB) ocupa una fraccion minima de una RTX 4070 Ti.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30+ (WebGPU y WASM), TensorRT (para fp8 e int8), WebNN y NPU (int16 e int8).
- Latencia y throughput: 37,1 ejecuciones por segundo en GPU con fp16 y yd-q4sf16; 33,9 ejecuciones por segundo en CPU (i7-8700K) con int8; 15,3 ejecuciones por segundo en CPU con q8.
- Advertencia de navegador: con el importe plano de `onnxruntime-web` (proveedor WebGPU antiguo) algunos grafos fp16 dan salidas incorrectas; hay que importar `onnxruntime-web/webgpu` (1.30 o posterior) y crear la sesion con `executionProviders: ["webgpu"]`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/opus-mt-en-uk-ONNX | no disponible | no disponible | fidelidad 0,981-1,000 a float32; hasta 37,1 ejec/s GPU | apache-2.0 | ONNX (7 precisiones) |
| Helsinki-NLP/opus-mt-en-uk | no disponible | no disponible | no disponible | apache-2.0 | PyTorch/safetensors (modelo base) |
| Alternativas Marian en ONNX de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

El comparativo directo es el modelo base `Helsinki-NLP/opus-mt-en-uk`, que ofrece los mismos pesos sin cuantizar y en formato original; este repositorio anade las conversiones a ONNX y las cuantizaciones, con fidelidad documentada. No se dispone en la informacion proporcionada de comparaciones con otros sistemas de traduccion en-uk como NLLB o M2M100.

## Limitaciones y advertencias

- Modelo dedicado exclusivamente a la pareja ingles-ucraniano; no cubre otros idiomas.
- Mayor riesgo de artefactos con las cuantizaciones de menor fidelidad: int8 (0,982) y mxfp4 (0,981) son las mas degradadas respecto a float32.
- mxfp4 no tiene mediciones de velocidad ni memoria en el equipo de prueba, y ONNX Runtime 1.29 no lo ejecuta con kernel FP4: requiere hardware con computo FP4.
- En navegador, el proveedor WebGPU antiguo de `onnxruntime-web` produce salidas incorrectas con algunos grafos fp16; es obligatorio onnxruntime-web 1.30+ con el importe `/webgpu`.
- La memoria del proceso crece con lotes mayores y con el pool por defecto de ONNX Runtime.
- Licencia apache-2.0, la misma del modelo base, sin restricciones adicionales documentadas para uso comercial.
- No se han publicado metricas de calidad de traduccion (BLEU, chrF) en la informacion disponible; la fidelidad coseno mide similitud de salida al grafo float32, no calidad linguistica absoluta.
- El repositorio no documenta el proceso de entrenamiento, los sesgos ni la cobertura dialectal del ucraniano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-uk-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-uk
