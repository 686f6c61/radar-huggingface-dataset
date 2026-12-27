# Younicorn/opus-mt-ar-en-ONNX

## Resumen

Younicorn/opus-mt-ar-en-ONNX es un repositorio de grafos ONNX cuantizados del modelo de traduccion automatica Helsinki-NLP/opus-mt-ar-en, orientado a la traduccion de arabe a ingles. Lo publica el usuario Younicorn como empaquetado de ingenieria sobre el modelo original de la Universidad de Helsinki (grupo Language Technology), y agrupa en un unico repositorio varias precisiones de cuantizacion (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) con pesos externos en ficheros `*.onnx_data`.

El modelo subyacente es un transformer de arquitectura Marian, la familia de modelos de traduccion neuronal de OPUS, entrenada para traducir entre arabe y ingles. La relevancia de este repositorio no esta en el modelo en si, sino en la distribucion: permite cargar los grafos directamente con ONNX Runtime en Python, C++, C#, transformers.js o navegador (WebGPU y WASM desde onnxruntime-web 1.30), con artefactos de entre 111 MB y 458 MB segun la precision, lo que facilita el despliegue en entorno cliente y en hardware sin GPU dedicada.

El repositorio tiene 2,4 GB de tamano total, 0 descargas y 0 likes en el momento de la consulta, y se publica bajo licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Marian (modelo base Helsinki-NLP/opus-mt-ar-en) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 estatico (W8A8), q8 dinamico (int8 en pesos y activaciones), yd-q4sf16 (Youni Dynamic, 4,5 bits de media con computo fp16), mxfp4 (MXFP4, bloques de 32) |
| Idiomas soportados | arabe (ar) y ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Marian, un transformer encoder-decoder de traduccion neuronal desarrollado en el proyecto OPUS de la Universidad de Helsinki. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones de atencion, cabezas, vocabulario ni numero de tokens de entrenamiento. Tampoco se documenta si hubo etapas de RLHF, DPO u otras tecnicas de alineacion; en modelos Marian de traduccion lo habitual es entrenamiento supervisado sobre corpus paralelos, pero este dato no se confirma en la informacion disponible.

El trabajo tecnico de este repositorio es la conversion a ONNX y el empaquetado multi-precision. Cada componente se exporta como `onnx/{component}_{precision}.onnx` con sus pesos externos adyacentes. El autor indica que las variantes que perdian calidad o no aportaban nada se eliminaron y no se listan, y que los grafos float32 son la referencia a partir de la cual se generan el resto y no se publican. Para mxfp4 se advierte que ONNX Runtime 1.29 no dispone de kernel que compute floats de 4 bits en el equipo de pruebas, por lo que la calidad se midio decodificando esos pesos a float16; esta pensado para GPUs con computo FP4 nativo.

## Capacidades

- Traduccion de texto de arabe a ingles (`pipeline_tag: translation`).
- Ejecucion en ONNX Runtime en Python, C++, C#, transformers.js y navegador.
- Soporte de WebGPU y WASM en navegador con onnxruntime-web 1.30 o superior; con el import `onnxruntime-web` antiguo, algunos grafos fp16 producen salidas incorrectas.
- Ejecucion en CPU sin GPU dedicada con las precisiones int8, q8 e int16.
- Ejecucion en GPU con fp16, yd-q4sf16 y fp8 (TensorRT/CUDA).
- Soporte de NPU y WebNN con int16 e int8.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Traduccion de documentos en servidor sin GPU: con las variantes q8 (111 MB) o int8 (458 MB) se puede traducir texto arabe a ingles en CPU, con un consumo de proceso de 340 MB y 768 MB respectivamente segun las mediciones del autor.
- Traduccion en navegador: integracion en una aplicacion web con WebGPU o WASM mediante onnxruntime-web 1.30+, cargando el grafo fp16 y traduciendo en cliente sin enviar el texto a un servidor.
- Enrutado y moderacion de contenido en tiempo real: procesar entradas en arabe en un backend de bajo coste con q8 y traducir a ingles antes de aplicar clasificadores entrenados en ingles.
- Normalizacion de datos para pipelines de analitica: traduccion por lotes de resenas o incidencias en arabe a ingles para su ingesta en un almacen de datos o en un buscador.
- Despliegue en dispositivo o borde: la variante q8 de 111 MB y la mxfp4 de 154 MB permiten ejecutar traduccion en portatiles, mini-PCs o nodos de borde con consumo de memoria limitado.
- Traduccion asistida en aplicaciones de escritorio: carga directa de los grafos desde C# o C++ con ONNX Runtime, sin dependencia de un servicio de traduccion externo, util en entornos con requisitos de privacidad o conectividad intermitente.
- Integracion en pipelines de transformers.js para aplicaciones Node.js que necesiten traducir arabe a ingles sin salir del ecosistema JavaScript.

## Benchmarks y rendimiento

El autor publica mediciones de fidelidad frente al grafo float32 (similitud del coseno de las salidas sobre entradas reales), velocidad y memoria, obtenidas en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29. Cada ejecucion corresponde a una llamada a todos los componentes sobre entradas grabadas.

| Precision | Tamano | Plataformas | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 219 MB | GPU, CPU, WebGPU, WASM | 1,000 | 41,3 runs/s (GPU) | 1.223 MB |
| fp8 | 168 MB | TensorRT, CUDA | 0,998 | no disponible | no disponible |
| int16 | 458 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| int8 | 458 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,986 | 26,7 runs/s (CPU) | 768 MB |
| q8 | 111 MB | CPU, WASM | 0,994 | 18,5 runs/s | 340 MB |
| yd-q4sf16 | 164 MB | GPU, CPU, WASM | 0,990 | 40,6 runs/s (GPU) | 981 MB |
| mxfp4 | 154 MB | TensorRT, CPU | 0,980 | no disponible | no disponible |

No hay resultados de benchmarks de traduccion (BLEU, chrF, MMLU, HumanEval u otros) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: con fp16 el proceso ocupa 1.223 MB de memoria; con yd-q4sf16, 981 MB e con int8, 768 MB, segun las mediciones del autor en carga ligera. Un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: el autor no enumera hardware objetivo, solo indica que las variantes fp16, fp8 y yd-q4sf16 estan orientadas a GPU. La referencia de pruebas es una RTX 4070 Ti de 12 GB, y fp8 apunta a TensorRT y CUDA; mxfp4 esta disenada para GPUs con computo FP4.
- GPU de consumo: el modelo cabe sin problema en GPUs de consumo; con 219 MB (fp16) o 164 MB (yd-q4sf16) de pesos, las cifras de memoria medida (en torno a 1 GB de proceso) son compatibles con tarjetas de 6-8 GB o inferiores.
- CPU: q8 e int8 son las opciones orientadas a CPU, con 340 MB y 768 MB de proceso respectivamente; int16 tambien contempla CPU y NPU/WebNN.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js, onnxruntime-web con WebGPU y WASM), TensorRT para fp8, mxfp4 e int8, y proveedores WebNN y NPU para int16 e int8.
- Latencia y throughput: 41,3 runs/s en GPU con fp16, 40,6 runs/s en GPU con yd-q4sf16, 26,7 runs/s en CPU con int8 y 18,5 runs/s con q8. No se reportan latencias individuales por frase.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Observaciones |
|---|---|---|---|---|---|
| Younicorn/opus-mt-ar-en-ONNX | no disponible | no disponible | ONNX multi-precision | Apache 2.0 | 7 precisiones, mediciones de fidelidad, velocidad y memoria publicadas |
| Helsinki-NLP/opus-mt-ar-en | no disponible | no disponible | Safetensors/PyTorch | Apache 2.0 | Modelo base original; requiere PyTorch o conversion para ONNX |
| Otros modelos Marian OPUS ar-en de Helsinki-NLP | no disponible | no disponible | Safetensors/PyTorch | Apache 2.0 | Misma familia; no se dispone de datos de otras variantes ONNX en la informacion |

No se dispone de datos comparativos de calidad de traduccion (BLEU/chrF) frente a otros sistemas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo traduce en la direccion arabe a ingles y unicamente cubre esos dos idiomas.
- La fidelidad inferior a 1 de las cuantizaciones implica perdida de calidad frente al modelo original: int8 queda en 0,986, mxfp4 en 0,980 e yd-q4sf16 en 0,990; en traduccion esa diferencia puede manifestarse como errores lexicales o gramaticales en frases concretas.
- La cuantizacion int8 estatica y q8 dinamica pueden degradar terminologia tecnica o nombres propios; no se publican evaluaciones de calidad de traduccion.
- mxfp4 no tiene kernel de computo en ONNX Runtime 1.29 y su velocidad y memoria no se han medido; su uso practico exige GPUs con computo FP4.
- En navegador, con el import antiguo `onnxruntime-web`, algunos grafos fp16 dan salidas incorrectas; es necesario onnxruntime-web 1.30 o superior con `executionProviders: ["webgpu"]`.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad frente a la referencia desde el repositorio.
- No se documentan sesgos, riesgo de alucinacion especifico ni limitaciones de longitud de contexto en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; no hay restricciones adicionales documentadas.
- Repositorio sin descargas ni likes: no hay evidencia de uso en produccion ni de mantenimiento posterior a su publicacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/opus-mt-ar-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ar-en
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
- Especificacion OCP Microscaling (MXFP4): no disponible en los enlaces proporcionados
