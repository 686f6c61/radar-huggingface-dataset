# Younicorn/opus-mt-en-nl-ONNX

## Resumen

`Younicorn/opus-mt-en-nl-ONNX` es un paquete de grafos ONNX cuantizados en múltiples precisiones del modelo de traduccion `Helsinki-NLP/opus-mt-en-nl`, desarrollado por el usuario Younicorn. El modelo original es un transformer seq2seq de la familia Marian, entrenado por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS para traduccion automatica neuronal ingles-neerlandes.

La relevancia de este repositorio no esta en el modelo base, sino en la ingenieria de despliegue: reune en un unico repo siete variantes de precision (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) con pesos externos, pensadas para ejecutarse en ONNX Runtime en GPU, CPU, NPU, WebGPU y WASM. Esto permite integrar traduccion EN-NL en navegador o en entornos sin PyTorch con un coste de memoria tan bajo como 368 MB.

El repositorio ocupa 2,5 GB en total, aunque cada programa carga solo una variante (por ejemplo, 115 MB en q8 o 227 MB en fp16). La licencia es Apache 2.0, heredada del modelo base, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (Marian), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 estatico (W8A8), q8 dinamico, yd-q4sf16 (4,5 bits de media), mxfp4 (4-bit float en bloques de 32) |
| Idiomas soportados | ingles (en) y neerlandes (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-en-nl` es un transformer encoder-decoder de la familia Marian, la arquitectura desarrollada por el grupo de Helsinki para traduccion automatica neuronal. Se entreno sobre corpus paralelos del proyecto OPUS, aunque la informacion disponible no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La aportacion de este repositorio es la exportacion a ONNX y la generacion de variantes cuantizadas con metodos distintos: cuantizacion estatica int8 (activaciones y pesos), int16 con activaciones de 16 bits y pesos de 8, cuantizacion dinamica q8, un esquema propio denominado Youni Dynamic con 4,5 bits de media y computo en float16, y MXFP4 con pesos de 4 bits en bloques de 32 segun el formato OCP Microscaling. Las variantes que perdian calidad o no aportaban ventaja fueron eliminadas. Los grafos en float32 se usaron como referencia para medir fidelidad y no se publican.

## Capacidades

- Traduccion automatica de texto de ingles a neerlandes.
- Ejecucion en multiples backends: GPU (CUDA, TensorRT), CPU, NPU, WebNN y WASM.
- Ejecucion en navegador mediante onnxruntime-web 1.30 o posterior, con proveedor WebGPU o WASM.
- Carga directa desde Python, C++, C# y transformers.js sin dependencia de PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.
- No es un modelo generativo multiuso: su unica tarea es la traduccion.

## Casos de uso

- Traduccion EN-NL en el navegador: la variante q8 (115 MB) o fp16 (227 MB) puede cargarse con onnxruntime-web en WebGPU o WASM, permitiendo traducir texto en cliente sin enviar datos a un servidor.
- Microservicio de traduccion en CPU: con int8 estatico (24,6 runs/s en un i7-8700K) o q8 (15,2 runs/s), se puede desplegar un endpoint ligero en contenedores sin GPU.
- Traduccion por lotes en pipelines de datos: integracion en procesos ETL para traducir corpus EN a NL antes de indexarlos o analizarlos.
- Extension de navegador o plugin de escritorio: el tamano reducido de mxfp4 (163 MB) o q8 (115 MB) permite distribuir el modelo junto a la aplicacion cliente.
- Traduccion en dispositivos con NPU: la variante int16 (A16W8, 484 MB) esta pensada para aceleradores neuronales y WebNN.
- Despliegue en GPUs de consumo: fp16 alcanza 40 runs/s en una RTX 4070 Ti con 2.165 MB de memoria de proceso, adecuado para prototipos locales de traduccion.
- Traduccion de documentacion tecnica EN-NL en entornos air-gapped: el modelo ONNX se ejecuta sin conexion y con licencia Apache 2.0, sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de traduccion (BLEU, COMET, etc.) en la informacion disponible. El autor proporciona metricas de fidelidad respecto al grafo float32 y de velocidad y memoria medidas en una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 227 MB | GPU, CPU, WebGPU, WASM | 1,000 | 40,0 runs/s (GPU) | 2.165 MB |
| fp8 | 175 MB | TensorRT, CUDA | 0,997 | no disponible | no disponible |
| int16 | 484 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| int8 | 483 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,958 | 24,6 runs/s (CPU) | 811 MB |
| q8 | 115 MB | CPU, WASM | 0,986 | 15,2 runs/s | 368 MB |
| yd-q4sf16 | 170 MB | GPU, CPU, WASM | 0,983 | 39,0 runs/s (GPU) | 1.513 MB |
| mxfp4 | 163 MB | TensorRT, CPU | 0,981 | no disponible | no disponible |

La fidelidad se mide como similitud coseno de las salidas respecto al grafo float32 sobre entradas reales. Una ejecucion corresponde a una llamada de cada componente sobre entradas grabadas.

## Requisitos de hardware

- VRAM estimada: desde 368 MB de memoria de proceso en q8 hasta 2.165 MB en fp16; yd-q4sf16 ocupa 1.513 MB y int8 811 MB.
- GPU recomendadas: RTX 4070 Ti para las mediciones publicadas (fp16 a 40 runs/s, yd-q4sf16 a 39 runs/s); fp8 requiere TensorRT o CUDA; mxfp4 esta pensado para GPUs que computen FP4.
- Cabe en GPUs de consumo: si, cualquier GPU con al menos 2-3 GB de VRAM puede ejecutar las variantes fp16, yd-q4sf16 o q8.
- Despliegue: ONNX Runtime en Python, C++, C# y transformers.js; en navegador con onnxruntime-web 1.30 o posterior (WebGPU o WASM).
- Latencia y throughput: 40,0 runs/s en GPU con fp16, 39,0 runs/s en GPU con yd-q4sf16, 24,6 runs/s en CPU con int8 y 15,2 runs/s en CPU con q8.
- No disponible: velocidad y memoria de fp8, int16 y mxfp4 en sus condiciones propias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/opus-mt-en-nl-ONNX | no disponible | no disponible | en, nl | Apache 2.0 | ONNX cuantizado |
| Helsinki-NLP/opus-mt-en-nl | no disponible | no disponible | en, nl | Apache 2.0 | PyTorch/Safetensors |
| Otros modelos Marian OPUS en ONNX | no disponible | no disponible | segun modelo | Apache 2.0 | ONNX |

La alternativa directa es el modelo original `Helsinki-NLP/opus-mt-en-nl`, con la misma calidad base pero sin cuantizacion ni formato ONNX. Cualquier otro modelo de traduccion EN-NL de la familia Marian o de modelos multilingues como NLLB o M2M-100 no aparece en la informacion proporcionada, por lo que no se comparan cifras concretas.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en traduccion EN-NL; no sirve para otras tareas ni direcciones (NL-EN no esta incluido).
- Solo soporta dos idiomas; no es multilingue.
- La fidelidad de int8 baja a 0,958 respecto a float32, la mas baja de la tabla, por lo que puede introducir degradaciones en casos dificiles.
- Los grafos float32 de referencia no se publican, de modo que no es posible reproducir la comparacion de fidelidad sin construir la referencia.
- mxfp4 no tiene kernel de computo en ONNX Runtime 1.29 en la maquina de pruebas; su calidad se midio decodificando los pesos a float16, y no se garantiza el rendimiento en GPUs sin soporte FP4.
- En navegador, el import `onnxruntime-web` antiguo puede dar salidas incorrectas con algunos grafos fp16 en su proveedor WebGPU; se requiere onnxruntime-web 1.30 o posterior.
- Riesgo de alucinacion inherente a los modelos de traduccion neuronal, especialmente en textos fuera de dominio o con terminologia tecnica.
- No se dispone de datos de sesgo ni de evaluacion de calidad por dominio en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los corpus OPUS subyacentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-nl-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-nl
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- Proyecto OPUS: https://opus.nlpl.eu/
- Especificacion OCP Microscaling (MX): no disponible en la informacion proporcionada
- Paper de Marian: no disponible en la informacion proporcionada
