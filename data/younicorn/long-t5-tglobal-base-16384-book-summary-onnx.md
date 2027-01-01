# Younicorn/long-t5-tglobal-base-16384-book-summary-ONNX

## Resumen

Este repositorio publica una colección de grafos ONNX cuantizados del modelo `pszemraj/long-t5-tglobal-base-16384-book-summary`, un LongT5 base (120 millones de parámetros) especializado en resumen abstractivo de documentos largos, originalmente ajustado sobre el corpus BookSum y con contexto de hasta 16 384 tokens. Lo distribuye el usuario Younicorn y su aportación no es un nuevo entrenamiento, sino un empaquetado multicomponente y multi-preci sión en formato ONNX: todas las precisiones conviven en un único repositorio con pesos externos (`*.onnx_data`).

El modelo resuelve un problema concreto: resumir libros, informes o artículos largos sin truncar el contexto, manteniendo una huella reducida que permite ejecución en GPU de consumo, CPU y navegador mediante onnxruntime-web 1.30 o superior (WebGPU o WASM). Al ser LongT5 con atención global dispersa, la memoria de atención no crece de forma cuadrática como en un T5 convencional, lo que hace viable el contexto de 16 384 tokens en tamaños pequeños.

La relevancia actual está en el despliegue de bajo coste y portabilidad: una misma arquitectura exportada a FP16, q8f16, FP8, int16 y q4f16, con fidelidad medida frente al grafo de referencia en FP32 (de 1,000 en FP16 a 0,921 en q4f16). El repositorio ocupa 4,8 GB en total, pero cada precisión carga solo una fracción (de 212 MB en q4f16 a 699 MB en fp16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LongT5 (encoder-decoder transformer, atencion global TGlobal) |
| Parametros totales | 120 millones (variante base de LongT5, según el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16 384 tokens |
| Tipos de cuantizacion | fp16, q8f16, fp8 (E4M3 W8A8), int16 (A16W8), q4f16 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0-and-bsd-3-clause |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

LongT5 es una variante de T5 en la que la atención se sustituye por atención global de tipo TGlobal (sparse, con copias de activación de consulta y clave a escala global). Esta modificación reduce el coste de memoria de la atención y permite manejar secuencias de 16 384 tokens con un modelo de 120 millones de parámetros. El modelo base original de pszemraj fue ajustado sobre datos de BookSum para resumen de documentos largos, con la salida orientada a resúmenes abstractivos en lugar de extractivos.

Este repositorio de Younicorn es exclusivamente una exportación y cuantización en ONNX. Los detalles de entrenamiento del modelo base (número de tokens, composición exacta del corpus, uso de RLHF o DPO, procesos de ajuste finos) no están documentados en la información disponible; la única evidencia de ajuste es la nomenclatura del checkpoint sobre BookSum y la tarea `summarization`. Las precisiones publicadas se obtuvieron midiendo fidelidad (similitud coseno frente a la salida del grafo FP32, no publicado) y calidad (ROUGE-L sobre CNN/DailyMail). Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas y no se listan. El componente `encoder_model` no está disponible en `fp8` y el autor indica usar el de `fp16`.

## Capacidades

- Resumen abstractivo de documentos largos: hasta 16 384 tokens de entrada, orientado a capítulos de libro e informes extensos.
- Salida de resumen de formato largo (`long-form`), con dos pasos de generación típicos en el pipeline de `summarization`.
- Ejecución portable en ONNX Runtime: Python, C++, C#, Rust y transformers.js.
- Ejecución en navegador con onnxruntime-web 1.30 o superior, mediante WebGPU (tabla y WASM) o WASM.
- Soporte de GPU CUDA, TensorRT (`fp8`), NPU/CPU/WebNN/WASM (`int16`).
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso (no documentadas).
- No dispone de visión, audio ni modo de razonamiento (no documentadas).

## Casos de uso

- Resumen de capítulos de libro en pipelines literarios: con 16 384 tokens de contexto, el modelo digiere un capítulo completo de una novela o un documento comparable y produce un resumen abstractivo sin trocear la entrada.
- Resumen de informes y documentos legales o técnicos extensos: se integra como paso de preprocesado en un pipeline antes de un llm principal, reduciendo coste y manteniendo cobertura de documentos de decenas de miles de palabras.
- Ejecución local en escritorio: la precisión q4f16 (212 MB) corre en CPU y WASM, lo que permite resumir artículos en un portátil sin GPU ni servicios externos.
- Procesamiento en servidor con CUDA: la precisión fp16 o q8f16 sobre una RTX 4070 Ti ofrece alrededor de 0,25 a 0,34 artículos por segundo, adecuada para lotes medios de noticias o reportes.
- Resumen en el navegador: gracias a onnxruntime-web 1.30, el modelo puede empaquetarse en una extensión o aplicación web y resumir textos largos localmente con WebGPU (fp16, q8f16, q4f16) sin enviar datos a la nube.
- Despliegue industrial en infraestructura heterogénea: con `int16` pensado para NPU y `fp8` para TensorRT, sirve para resumir en entornos de borde y de cálculos acelerados según la disponibilidad de hardware.
- Construcción de un sistema de búsqueda de documentos: como generador de resúmenes por documento antes de indexar, el modelo permite agrupar y filtrar antes de un reranker de mayor tamaño.

## Benchmarks y rendimiento

Métricas publicadas por el autor: calidad medida como ROUGE-L sobre CNN/DailyMail (porcentaje) y fidelidad entendida como similitud coseno frente al grafo FP32 (1 = idéntico).

| Precisión | Tamaño | Calidad (ROUGE-L CNN/DailyMail) | Fidelidad | Velocidad | Memoria | Hardware |
|---|---|---|---|---|---|---|
| fp16 | 699 MB | 19,02 % | 1,000 | 0,25 artículos/s | 2 073 MB | RTX 4070 Ti 12 GB (CUDA) |
| q8f16 | 369 MB | 19,96 % | 0,999 | 0,34 artículos/s | 1 699 MB | RTX 4070 Ti 12 GB (CUDA) |
| fp8 | 356 MB | no disponible | 0,999 | 0,25 (ganancia estimada sobre fp16 en TensorRT) | 1 808 MB | TensorRT / CUDA |
| int16 | 501 MB | no disponible | 0,998 | no disponible | no disponible | NPU, CPU, WebNN, WASM |
| q4f16 | 212 MB | 19,55 % | 0,921 | 0,33 artículos/s | 1 553 MB | RTX 4070 Ti 12 GB (CUDA) |

Mediciones realizadas con ONNX Runtime 1.29 sobre un Intel i7-8700K y una NVIDIA RTX 4070 Ti de 12 GB. La velocidad y memoria de fp8 corresponden a la ganancia frente a fp16 aplicada en TensorRT, no a una medición independiente. No se publican resultados de benchmarks específicos de BookSum (por ejemplo ROUGE en BookSum) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,5 GB en q4f16 (memoria de proceso 1 553 MB) hasta 2,1 GB en fp16 (2 073 MB), según las mediciones del autor con carga ligera.
- GPU recomendadas: cualquier GPU con CUDA para fp16/q8f16/q4f16; TensorRT para fp8; NPU/CPU/WebNN para int16. El autor midió en una RTX 4070 Ti de 12 GB.
- Cabe en GPU de consumo: sí, sin problemas en tarjetas de 4 GB o superiores en q4f16 y q8f16; una RTX 4090 o RTX 4070 Ti permite fp16 con margen.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Rust), onnxruntime-web 1.30+ con WebGPU o WASM (navegador), TensorRT para fp8. No se propone vLLM, Ollama ni llama.cpp, que no son aplicables a este formato de ONNX para un LongT5.
- Latencia y throughput estimados: 0,25 artículos/s en fp16 con GPU, 0,33-0,34 artículos/s en q8f16 y q4f16 con GPU. El rendimiento en CPU o NPU no está medido en la información disponible. El modelo crece en memoria con el tamaño de lote y con el pool de memoria por defecto de ONNX Runtime.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Younicorn/long-t5-tglobal-base-16384-book-summary-ONNX | 120 M base LongT5 | 16 384 tokens | ONNX cuantizado (fp16, q8f16, fp8, int16, q4f16) | apache-2.0-and-bsd-3-clause | Portable a navegador, NPU y TensorRT; fidelidad 0,921-0,999 |
| pszemraj/long-t5-tglobal-base-16384-book-summary | 120 M | 16 384 tokens | PyTorch (safetensors) | apache-2.0-and-bsd-3-clause | Modelo original sin ONNX; requiere PyTorch o convertir |
| LongT5-base (google/long-t5-tglobal-base) | 120 M | 16 384 tokens | PyTorch / TF | Apache 2.0 | Base generalista no ajustada a BookSum |
| T5-base | 220 M | 512 tokens | PyTorch | Apache 2.0 | Sin soporte para documentos largos; contexto muy inferior |

La comparativa con alternativas de la misma tarea (resumen de documentos largos, modelos de 100-300M) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo base está ajustado específicamente para resumen de libros en inglés (BookSum); el idioma de salida y los idiomas soportados no están declarados en la información disponible, pero LongT5 base ha sido entrenado principalmente en inglés, por lo que los resúmenes en castellano probablemente no sean fiables.
- El grafo FP32 de referencia no se publica: las fidelidades se miden frente a él, pero no es posible reproducir esas comparaciones sin el propio FP32.
- El componente `encoder_model` no está en `fp8`; hay que tomar el de `fp16`, lo que obliga a mezclar precisiones si se usa fp8 y se necesita encoder y decoder.
- La memoria y la velocidad dependen del tamaño de lote y del pool de memoria de ONNX Runtime; los valores de la tabla son cargas ligeras.
- Los benchmarks de calidad publicados usan CNN/DailyMail como sustituto, no BookSum: no hay resultados oficiales en el dataset de destino.
- No hay datos de sesgos ni de tasas de alucinación; al ser un modelo abstractivo, puede producir resúmenes que omitan matices o inventen contenido cuando el contexto es ambiguo.
- Restricciones de licencia: la licencia es doble, Apache 2.0 y BSD 3-Clause; el uso comercial está permitido, pero hay que conservar los avisos de copyright y las cláusulas indicadas en el modelo base.
- El uso en navegador requiere onnxruntime-web 1.30 o superior; versiones anteriores no cargan estos grafos (WebGPU y WASM).
- El repositorio está orientado a la tarea de resumir; no se documentan capacidades de generación libre, instrucciones o razonamiento general.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/long-t5-tglobal-base-16384-book-summary-ONNX
- Modelo base original: https://huggingface.co/pszemraj/long-t5-tglobal-base-16384-book-summary
- Licencia referida en la model card: https://huggingface.co/pszemraj/long-t5-tglobal-base-16384-book-summary
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
