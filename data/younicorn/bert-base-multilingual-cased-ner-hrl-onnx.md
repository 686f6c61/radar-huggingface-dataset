# Younicorn/bert-base-multilingual-cased-ner-hrl-ONNX

## Resumen

`Younicorn/bert-base-multilingual-cased-ner-hrl-ONNX` es un repositorio de grafos ONNX derivados del modelo `Xenova/bert-base-multilingual-cased-ner-hrl`, un BERT multilingüe ajustado para reconocimiento de entidades nombradas (NER) de alta precisión. El autor, Younicorn, publica en un único repositorio varias precisiones numéricas (fp16, fp8, int16, q4f16 y q8f16) junto con sus pesos externos, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente sin conversión adicional.

El interés del repositorio es de despliegue: ofrece alternativas cuantizadas que reducen el tamaño de 355 MB (fp16) hasta 178 MB (fp8) o 233 MB (q4f16), manteniendo una fidelidad alta respecto al grafo float32 de referencia (cosine similarity superior a 0,99 en la mayoría de variantes, según la model card). Está pensado para inferencia en producción, en el navegador (WASM, WebGPU) o en GPU de consumo, con un modelo base de arquitectura transformer encoder y ~178 M de parámetros.

La licencia AFL-3.0 se hereda del modelo base. El repositorio tiene un uso muy bajo (31 descargas, 0 likes) y no incluye información sobre idiomas soportados ni pipeline en los metadatos de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base multilingual) |
| Parámetros totales | ~178 M (heredados del BERT base multilingual; no se indica explícitamente en la model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no indicada en la model card; el modelo base BERT admite hasta 512 tokens) |
| Tipos de cuantización | fp16, fp8 (E4M3 W8A8), int16 (A16W8), q4f16, q8f16 |
| Idiomas soportados | No disponibles en los metadatos; el modelo base es multilingüe |
| Licencia | AFL-3.0 |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es un BERT base multilingüe con encoder transformer, ajustado para NER de alta precisión (hrl, high-resource languages) sobre el checkpoint `Xenova/bert-base-multilingual-cased-ner-hrl`. Este repositorio no entrena un modelo nuevo: exporta y cuantiza el checkpoint base a grafos ONNX en varias precisiones.

Las precisiones publicadas y sus características son:

| Precisión | Tamaño | Plataformas | Calidad (NER-fr, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 355 MB | GPU, CPU, WebGPU, WASM | 55,05 | 184,6 textos/s (GPU) | 623 MB |
| fp8 | 178 MB | TensorRT, CUDA | 54,57 | 228,9 textos/s | 519 MB |
| int16 | 455 MB | NPU, CPU, WebNN, WASM | 55,11 | No medida | No medida |
| q4f16 | 233 MB | GPU, CPU, WebGPU, WASM | 54,31 | 220,3 textos/s (GPU) | 445 MB |
| q8f16 | 275 MB | GPU, CPU, WASM | 55,06 | 167,9 textos/s (GPU) | 523 MB |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad se mide como similitud coseno frente al grafo float32 de referencia (1 = idéntico). Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. Los grafos float32 de referencia no se publican.

## Capacidades

- Reconocimiento de entidades nombradas (NER) multilingüe: identificación de personas, organizaciones, localizaciones y otras categorías según el modelo base.
- Clasificación de tokens a nivel de secuencia (tarea estándar de NER).
- Ejecución en múltiples plataformas: GPU con CUDA/TensorRT, CPU, WebGPU, WASM y WebNN.
- Integración directa con ONNX Runtime en Python, C++, C#, transformers.js y otros lenguajes con bindings de ONNX Runtime.
- Inferencia en el navegador mediante transformers.js (variantes fp16, q4f16, q8f16 y int16).
- No dispone de generación de texto, tool calling, agentes ni capacidades multimodales: es un modelo discriminativo de etiquetado.

## Casos de uso

- **Extracción de entidades en documentos multilingües**: el modelo etiqueta personas, organizaciones y localizaciones en textos en varios idiomas, adecuado para pipelines de extracción de información en backends Python con ONNX Runtime.
- **NER en el navegador sin backend**: con las variantes fp16, q4f16 o q8f16 y transformers.js, se puede ejecutar la detección de entidades en cliente (WebGPU o WASM), evitando enviar texto a un servidor y reduciendo latencia.
- **Preprocesado para búsqueda y RAG**: etiquetar entidades antes de indexar documentos permite construir índices por entidad (personas, organizaciones, lugares) y mejorar la recuperación en sistemas de búsqueda o RAG.
- **Anonimización y moderación de contenido**: detectar nombres de personas y organizaciones para enmascararlos en registros, currículums o textos antes de su publicación o almacenamiento.
- **Despliegue en entornos con recursos limitados**: la variante fp8 (178 MB) o q4f16 (233 MB) permite ejecutar el modelo en dispositivos con poca memoria, como portátiles o entornos edge con NPU o CPU, manteniendo calidad cercana a fp16.
- **Servicio de etiquetado de alta concurrencia**: con 184–228 textos/s en GPU (RTX 4070 Ti) según la precisión, es viable para servicios de procesamiento por lotes o APIs de extracción de entidades con tráfico moderado.
- **Integración en aplicaciones .NET o C++**: al ser ONNX puro, se puede cargar desde C# o C++ sin dependencias de Python, útil en aplicaciones de escritorio o servicios empresariales.

## Benchmarks y rendimiento

La model card solo publica métricas de calidad (score de clasificación NER-fr) y de rendimiento por precisión, no benchmarks estándar como MMLU, GLUE o F1 en datasets de NER.

| Precisión | Calidad NER-fr (%) | Velocidad (textos/s) | Memoria (MB) |
|---|---|---|---|
| fp16 | 55,05 | 184,6 (GPU) | 623 |
| fp8 | 54,57 | 228,9 | 519 |
| int16 | 55,11 | No medida | No medida |
| q4f16 | 54,31 | 220,3 (GPU) | 445 |
| q8f16 | 55,06 | 167,9 (GPU) | 523 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, F1 en CoNLL) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: entre 445 MB (q4f16) y 623 MB (fp16) en carga ligera según la model card; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- **GPU recomendadas**: cualquier GPU con CUDA para fp16/fp8/q4f16/q8f16; TensorRT para fp8. Las mediciones se hicieron en una RTX 4070 Ti (12 GB).
- **GPU de consumo**: sí, cabe holgadamente en cualquier GPU consumer moderna (RTX 3060, RTX 4070, etc.) y en muchas integradas con WebGPU.
- **CPU**: ejecutable en CPU (Intel i7-8700K usado en las mediciones) con las variantes fp16, int16, q4f16 y q8f16.
- **Opciones de despliegue**: ONNX Runtime (Python, C++, C#), TensorRT (fp8), transformers.js (navegador), WebNN y WASM.
- **Latencia y throughput**: 167,9–228,9 textos/s en GPU según precisión; no se publican latencias por texto ni throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/bert-base-multilingual-cased-ner-hrl-ONNX | ~178 M | No disponible (base: 512) | ONNX (5 precisiones) | AFL-3.0 | Hugging Face (31 descargas) |
| Xenova/bert-base-multilingual-cased-ner-hrl | ~178 M | 512 | Safetensors / ONNX | AFL-3.0 | Hugging Face (modelo base) |
| bert-base-multilingual-cased (Google) | ~178 M | 512 | Safetensors | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada. La ventaja diferencial del repositorio de Younicorn es la disponibilidad de cinco precisiones ONNX en un único lugar con métricas de calidad y velocidad medidas.

## Limitaciones y advertencias

- **Modelo discriminativo, no generativo**: no sirve para generación de texto, razonamiento, código ni conversación; solo para etiquetado NER.
- **Idiomas no declarados**: los metadatos de Hugging Face no listan idiomas soportados; el modelo base es multilingüe, pero no se garantiza cobertura ni calidad por idioma.
- **Contexto limitado**: no se indica la longitud de contexto en la model card; el BERT base subyacente admite hasta 512 tokens, lo que limita documentos largos sin troceado.
- **Calidad modesta en la métrica publicada**: el score NER-fr ronda el 55 %, lo que sugiere que la métrica no es F1 estándar y no permite comparación directa con benchmarks de NER; conviene validar en el dominio objetivo.
- **Licencia AFL-3.0**: permite uso comercial con obligaciones de atribución y reciprocidad; revisar los términos antes de integrarlo en productos.
- **Repositorio con muy poco uso**: 31 descargas y 0 likes; no hay evidencia de validación comunitaria ni de mantenimiento continuado.
- **Pesos externos**: los grafos ONNX requieren los ficheros `*.onnx_data` junto a ellos; hay que distribuir ambos.
- **Riesgo de alucinación**: no aplica en sentido generativo, pero sí hay riesgo de falsos positivos y negativos en la detección de entidades, especialmente en dominios especializados.
- **Precisión fp8 limitada a TensorRT/CUDA**: no es portable a CPU ni navegador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/bert-base-multilingual-cased-ner-hrl-ONNX
- Modelo base: https://huggingface.co/Xenova/bert-base-multilingual-cased-ner-hrl
