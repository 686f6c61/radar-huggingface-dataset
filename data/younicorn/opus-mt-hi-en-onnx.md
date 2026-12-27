# Younicorn/opus-mt-hi-en-ONNX

## Resumen

`Younicorn/opus-mt-hi-en-ONNX` es una conversión a formato ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-hi-en`, basado en la arquitectura Marian (transformer encoder-decoder) y entrenado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. Su tarea es la traducción neuronal de hindi (`hi`) a inglés (`en`), uno de los pares con menos recursos de los cubiertos por la familia OPUS-MT.

El repositorio empaqueta múltiples precisiones numéricas del mismo grafo en un único paquete de 2,3 GB: `fp16`, `fp8`, `int16`, `int8` estático, `q8` dinámico, `yd-q4sf16` (formato propietario "Youni Dynamic" de 4,5 bits de media con cómputo en `float16`) y `mxfp4` (floats de 4 bits en bloques de 32 con escala compartida, OCP Microscaling). Todos los ficheros siguen el patrón `onnx/{component}_ {precision}.onnx` con pesos externos (`*.onnx_data`), cargables directamente desde cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js).

La relevancia de esta variante es de despliegue: el modelo original pesa cientos de megabytes y requiere PyTorch, mientras que aquí el grafo `q8` ocupa 109 MB y consume 335 MB de memoria, y el grafo `fp16` alcanza 41,1 ejecuciones por segundo en una RTX 4070 Ti (12 GB) de consumo. Permite traducción `hi`→`en` en navegador (WebGPU/WASM con `onnxruntime-web` ≥ 1.30), en CPU de bajo coste o en GPUs con aceleración FP4 (TensorRT), sin dependencia de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia Marian), grafo exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `fp16`, `fp8` (E4M3, W8A8), `int16` (A16W8), `int8` estático (W8A8), `q8` dinámico (int8), `yd-q4sf16` (4,5 bits de media, cómputo fp16), `mxfp4` (4-bit float, bloques de 32) |
| Idiomas soportados | hindi (`hi`), inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); tamaños por precisión: `q8` 109 MB, `mxfp4` 151 MB, `yd-q4sf16` 162 MB, `fp8` 166 MB, `fp16` 215 MB, `int8` 447 MB, `int16` 448 MB |

## Arquitectura y entrenamiento

El modelo subyacente, `Helsinki-NLP/opus-mt-hi-en`, es un transformer encoder-decoder de la familia Marian NMT, entrenada con corpus paralelos del proyecto OPUS. Los detalles concretos del entrenamiento (número de tokens, composición del dataset, uso de técnicas como destilación, RLHF o DPO) no están documentados en la información disponible; Marian NMT se entrena habitualmente con supervisión directa sobre pares de frases, sin etapas de ajuste por preferencias.

La aportación técnica de esta variante es puramente de compilación y cuantización. Cada componente del modelo (encoder, decoder y decoder fusionado) se exporta a ONNX en distintas precisiones, y el autor reporta la fidelidad de cada una frente al grafo de referencia en `float32` mediante la similitud del coseno de las salidas sobre entradas reales: `fp16` e `int16` obtienen 1.000 (idénticas), `fp8` 0.998, `q8` 0.997, `int8` 0.996, `yd-q4sf16` 0.993 y `mxfp4` 0.979. El grafo `float32` no se publica: los demás se construyen a partir de él. Las variantes que perdieron calidad o no aportaron ventajas se eliminaron. Para `mxfp4` no se reportan velocidad ni memoria porque ONNX Runtime 1.29 carecía de kernel para 4-bit float en la máquina de pruebas; su calidad se midió decodificando los mismos pesos a `float16`.

## Capacidades

- Traducción neuronal de texto de hindi a inglés, entrenada sobre corpus OPUS.
- Ejecución directa con ONNX Runtime en múltiples lenguajes (Python, C++, C#) y en navegador mediante `transformers.js`.
- Despliegue en navegador con WebGPU (requiere `onnxruntime-web` 1.30 o posterior e importación de `onnxruntime-web/webgpu`) y WASM.
- Siete precisiones seleccionables según el objetivo: `fp16` para máxima fidelidad, `q8` e `int8` para CPU, `fp8` y `mxfp4` para TensorRT/CUDA, `int16` para NPU y WebNN.
- Inferencia sin Python ni PyTorch: los grafos se cargan directamente como sesiones ONNX.
- No se documentan capacidades de razonamiento, código, matemáticas, visión, audio, tool calling ni agentes; el pipeline es exclusivamente `translation`.

## Casos de uso

- Traducción de documentación técnica y artículos de noticias en hindi: el grafo `fp16` o `q8` puede ejecutarse en una cola de procesamiento por lotes con ONNX Runtime Python, traduciendo miles de frases en CPU sin servidor CUDA.
- Localización web en el navegador: integrando el grafo `fp16` o `q8` con `onnxruntime-web/webgpu` en una aplicación cliente, se traduce texto introducido por el usuario sin enviar datos a un servidor.
- Atención al cliente multilingüe: como etapa previa de normalización, cualquier mensaje en hindi se traduce a inglés antes de entrar en un clasificador o en un LLM que solo tenga contexto optimizado en inglés.
- Procesamiento en dispositivos de borde (NPU/WebNN): con el grafo `int16` (448 MB) o `int8` (447 MB) se puede ejecutar la traducción en laptops sin GPU dedicada o en SoCs con NPU.
- Integración en C# o aplicaciones de escritorio Windows: ONNX Runtime permite cargar el decoder fusionado y ofrecer traducción embebida en aplicaciones nativas sin redistribuir el stack de Python.
- Pipelines de datos para investigación: traduciendo corpus hindi de forma offline con `q8`/`int8` en CPU (26,0 ejecuciones por segundo con `int8` y 19,1 con `q8` sobre un Intel i7-8700K) antes de usarlos como dataset en inglés.
- Despliegue de bajo coste en TensorRT para GPUs con aceleración FP8/FP4: seleccionando `fp8` (166 MB) o `mxfp4` (151 MB) se minimiza el peso en disco y en memoria para servicios de traducción de alto volumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (BLEU, MMLU, HumanEval u otros) en la información disponible. El autor solo reporta métricas de fidelidad y de ejecución del propio grafo ONNX:

| Precision | Tamano | Plataformas | Fidelidad a float32 | Velocidad | Memoria del proceso |
|---|---|---|---|---|---|
| `fp16` | 215 MB | GPU, CPU, WebGPU, WASM | 1.000 | 41,1 ejec./s (GPU) | 1.227 MB |
| `fp8` | 166 MB | TensorRT, CUDA | 0.998 | no disponible | no disponible |
| `int16` | 448 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| `int8` | 447 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.996 | 26,0 ejec./s (CPU) | 751 MB |
| `q8` | 109 MB | CPU, WASM | 0.997 | 19,1 ejec./s | 335 MB |
| `yd-q4sf16` | 162 MB | GPU, CPU, WASM | 0.993 | 41,1 ejec./s (GPU) | 981 MB |
| `mxfp4` | 151 MB | TensorRT, CPU | 0.979 | no disponible | no disponible |

Las pruebas se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29; "una ejecución" es una llamada a cada componente con entradas grabadas. La memoria es la del proceso en carga ligera, y crece con lotes mayores o con el pool de memoria por defecto de ONNX Runtime.

## Requisitos de hardware

- VRAM estimada: el grafo `fp16` ocupa 215 MB en disco y el proceso consume 1.227 MB en carga ligera; el `yd-q4sf16` consume 981 MB de proceso; `q8` consume 335 MB y `int8` 751 MB, ejecutables solo en CPU o WASM.
- GPU recomendadas: cualquier GPU con CUDA para `fp16`/`q8`; TensorRT y CUDA para `fp8` (W8A8); GPUs con cómputo FP4 para `mxfp4`, orientado a hardware que ejecuta 4-bit float; el autor midió en una RTX 4070 Ti de 12 GB.
- Cabe en GPU de consumo: sí, cualquier GPU con más de ~1,3 GB libres ejecuta `fp16`; incluso GPUs integradas pueden ejecutar `q8` en CPU.
- Opciones de despliegue: ONNX Runtime Python/C++/C#; `onnxruntime-web` (WebGPU y WASM, versión 1.30 o posterior para WebGPU); TGI, vLLM, llama.cpp y Ollama no están documentados en la información disponible para este grafo.
- Latencia y throughput: `fp16` y `yd-q4sf16` a 41,1 ejecuciones por segundo en GPU; `int8` a 26,0 y `q8` a 19,1 ejecuciones por segundo en CPU; no hay datos para el resto de precisiones ni medidas de latencia en milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `Younicorn/opus-mt-hi-en-ONNX` (este) | no disponible | no disponible | hi→en | Apache 2.0 | ONNX | 7 precisiones; ejecución en navegador y CPU |
| `Helsinki-NLP/opus-mt-hi-en` (original) | no disponible | no disponible | hi→en | Apache 2.0 | PyTorch/safetensors | Modelo de referencia del que se construye el ONNX |
| Otros modelos OPUS-MT `hi-en` de la familia Marian | no disponible | no disponible | hi→en | Apache 2.0 | PyTorch | No hay datos de calidad comparativa publicados en esta ficha |

El único comparable documentado es el modelo original de Helsinki-LNLP: la variante ONNX conserva la licencia Apache 2.0 y la tarea, añade siete precisiones y elimina la dependencia de PyTorch, con un coste de fidelidad mínimo (0.993 a 0.979 según la precisión). No se dispone de datos de calidad de traducción que permitan comparar con modelos de traducción más grandes.

## Limitaciones y advertencias

- El par hindi-inglés pertenece a uno de los pares con menos recursos de OPUS; se espera mayor error en terminología especializada, nombres propios y registros coloquiales.
- No hay ninguna medida de calidad de traducción (BLEU, chrF, COMET) en la información disponible; la "fidelidad" reportada mide la semejanza con el grafo `float32`, no la calidad lingüística.
- Riesgo de alucinación y de omisión en frases largas: el modelo es un NMT uni-direccional y no reporta manejo de contexto largo; la longitud máxima de entrada no está documentada.
- Solo soporta `hi`→`en`; no es multilingüe ni reversible.
- La precisión `mxfp4` (fidelidad 0.979) es la que más se aleja del `float32` y no tiene medidas de velocidad o memoria porque ONNX Runtime 1.29 no dispone de kernel para FP4; en hardware sin FP4 no es una opción de producción.
- Con WebGPU, la importación antigua de `onnxruntime-web` puede producir salidas erróneas con algunos grafos `fp16`: es obligatorio importar `onnxruntime-web/webgpu` con versión 1.30 o posterior.
- Los grafos no son intercambiables en cuanto a memoria: el tamaño de goma es el que carga un programa con el decoder fusionado o el par dividido, no ambos.
- Licencia Apache 2.0, permisiva para uso comercial, pero debe conservarse la atribución y el aviso de licencia; cualquier responsabilidad sobre el uso de los corpus OPUS subyacentes corresponde al usuario.
- Los ficheros tienen 0 descargas y 0 likes en el momento de redactar la ficha; el autor no publica el grafo `float32` de referencia, por lo que no es posible reproducir la verificación de fidelidad sin regenerarlo.

## Enlaces

- Modelo en Hugging Face: <https://huggingface.co/Younicorn/opus-mt-hi-en-ONNX>
- Modelo base: <https://huggingface.co/Helsinki-NLP/opus-mt-hi-en>
- ONNX Runtime: <https://onnxruntime.ai/>
- `onnxruntime-web` (WebGPU): <https://www.npmjs.com/package/onnxruntime-web>
- Proyecto OPUS (corpus): <https://opus.nlpl.eu/>
- Paper de la familia Marian NMT: no disponible en la información proporcionada
- Blog o demo del autor: no disponible en la información proporcionada
