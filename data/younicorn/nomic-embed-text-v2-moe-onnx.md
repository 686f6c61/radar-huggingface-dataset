# Younicorn/nomic-embed-text-v2-moe-ONNX

## Resumen

`Younicorn/nomic-embed-text-v2-moe-ONNX` es una conversión a ONNX del modelo de embeddings `nomic-ai/nomic-embed-text-v2-moe`, un transformer tipo MoE (mixture of experts) de Nomic AI pensado para generación de embeddings de texto y similitud semántica. La conversión la mantiene el usuario Younicorn y su valor principal es que empaqueta en un único repositorio todas las precisiones de inferencia en formato ONNX (`fp16`, `int16`, `q8`, `yd-q4sf16`, `q4f16` y `q4`), con la arquitectura `nomic_bert` y pesos externos en ficheros `*.onnx_data`.

El modelo base está orientado a `feature-extraction` y `sentence-similarity` en un entorno multilingüe amplio, y su versión ONNX permite ejecutarlo con ONNX Runtime desde Python, C++, C#, transformers.js y navegador (WebGPU y WASM con onnxruntime-web 1.30 o posterior). Es relevante porque ofrece embeddings multilingües de calidad próxima a la referencia en float32 con tamaños de entre 298 MB y 1,055 MB por precisión, lo que habilita búsqueda semántica, RAG y clustering en CPU, GPU o incluso navegador. La licencia heredada del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (`nomic_bert`, modelo base `nomic-ai/nomic-embed-text-v2-moe`) |
| Parametros totales | No disponible en la información proporcionada |
| Parametros activos | No disponible en la información proporcionada |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | fp16, int16 (A16W8), q8 (int8 dinámico), yd-q4sf16 (4,5 bits medios + cómputo fp16), q4f16 (pesos 4 bits + cómputo fp16), q4 (pesos 4 bits + cómputo fp32) |
| Idiomas soportados | 100+ idiomas declarados en la model card del modelo base (entre ellos en, es, fr, de, it, pt, ca, eu, gl, ru, zh, ja, ar, hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La ficha corresponde a una conversión ONNX del modelo base `nomic-ai/nomic-embed-text-v2-moe`, identificado en los tags como `nomic_bert`. Se trata de un transformer con mezcla de expertos (MoE) para generación de embeddings de frases, con pipeline `sentence-similarity` y `feature-extraction`. No se detallan en la información disponible el número de capas, la dimensión del embedding, el número de expertos ni la configuración concreta del enrutador.

Tampoco se documentan los datos de entrenamiento del modelo base en esta ficha (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas de alineamiento), ni innovaciones de entrenamiento específicas. La conversión a ONNX no incluye reentrenamiento; el autor indica que las variantes con pérdida de calidad o sin ventaja fueron eliminadas y que los grafos en float32 sirven de referencia pero no se publican. La fidelidad de cada precisión se mide como similitud coseno frente al grafo float32 sobre entradas reales (fp16 1,000; int16 0,999; q8 0,998; yd-q4sf16 0,988; q4f16 0,955; q4 0,932).

## Capacidades

- Generación de embeddings de texto para similitud semántica (`sentence-similarity`) y extracción de características (`feature-extraction`).
- Soporte multilingüe amplio: el modelo base declara más de 100 idiomas en su model card, incluidos castellano, catalán, euskera y gallego.
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, transformers.js y navegador con WebGPU o WASM.
- Compatible con Text Embeddings Inference (`text-embeddings-inference`) y con endpoints compatibles, según los tags del repositorio.
- Precisión seleccionable según dispositivo: GPU, CPU, NPU (int16), WebGPU o WASM.
- No es un modelo de generación de texto: no ofrece tool calling, agentes, modo de razonamiento ni capacidades de visión o audio.

## Casos de uso

- Búsqueda semántica y RAG en producción: usar la precisión `yd-q4sf16` o `q4f16` en GPU para indexar y consultar corpus multilingües manteniendo fidelidad coseno ≥ 0,95 frente al grafo float32 y un tamaño por instancia de 298-545 MB.
- Búsqueda semántica en CPU sin GPU: `q8` (512 MB, similitud 0,998, ~1,4 ejecuciones/s en una CPU i7-8700K) permite desplegar embeddings en servidores modestos o contenedores ligeros.
- Clasificación y deduplicación de documentos: generar embeddings y aplicar clustering o comparación por coseno para detectar duplicados y agrupar temáticamente noticias, tickets o artículos.
- Embeddings en el navegador: con onnxruntime-web 1.30 o posterior y ejecución WASM o WebGPU, se pueden generar embeddings en cliente sin enviar datos a servidores, útil en herramientas de búsqueda local y extensiones.
- Sistemas de recomendación de contenido: representar ítems y perfiles de usuario en el mismo espacio vectorial multilingüe para recuperar candidatos por similitud.
- Moderación y filtrado semántico de contenido: comparar entradas de usuario contra una lista de patrones embebidos para flagging previo a revisión humana.
- Normalización y enlazado de entidades multilingües: alinear descripciones, nombres de producto o fichas en varios idiomas mediante similitud entre sus embeddings.

## Benchmarks y rendimiento

La model card no publica benchmarks académicos (MMLU, MTEB, etc.) del modelo base; solo reporta métricas de fidelidad y rendimiento de la conversión ONNX medidas en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29.

| Precisión | Tamaño | Dispositivos | Fidelidad (coseno vs fp32) | Velocidad | Memoria del proceso |
|---|---|---|---|---|---|
| fp16 | 952 MB | GPU, CPU, WebGPU, WASM | 1,000 | 55,9 ejecuciones/s (GPU) | 1.173 MB |
| int16 (A16W8) | 1.055 MB | NPU, CPU, WebNN, WASM | 0,999 | no medida | no medida |
| q8 | 512 MB | CPU, WASM | 0,998 | 1,4 ejecuciones/s | 536 MB |
| yd-q4sf16 | 298 MB | GPU, CPU, WebGPU, WASM | 0,988 | 50,6 ejecuciones/s (GPU) | 579 MB |
| q4f16 | 545 MB | GPU, CPU, WebGPU, WASM | 0,955 | 51,1 ejecuciones/s (GPU) | 677 MB |
| q4 | 920 MB | CPU, WASM | 0,932 | 6,9 ejecuciones/s | 906 MB |

Cada «ejecución» es una llamada a todos los componentes del grafo sobre entradas grabadas. No se han publicado resultados de benchmarks académicos en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada por precisión (mediciones del autor): fp16 ~1.173 MB, int16 no medida, q8 ~536 MB, yd-q4sf16 ~579 MB, q4f16 ~677 MB, q4 ~906 MB. Son valores a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: una RTX 4070 Ti (12 GB) se usa como referencia y ejecuta fp16 a 55,9 ejecuciones/s, yd-q4sf16 a 50,6 y q4f16 a 51,1. No hay datos publicados para A100, H100 u otras gamas.
- Cabe en GPU consumer: sí, todas las precisiones con soporte GPU caben en tarjetas de 12 GB como la RTX 4070 Ti y, por tamaño (<1,2 MB de memoria de proceso), en tarjetas de gama media con 6-8 GB.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Web), transformers.js, onnxruntime-web 1.30 o posterior para WebGPU/WASM, Text Embeddings Inference (tag `text-embeddings-inference`) y servidores compatibles con endpoints de embeddings.
- Para NPU se recomienda int16; para CPU, q8 (1,4 ejecuciones/s en i7-8700K) o q4 (6,9 ejecuciones/s); para WebGPU es necesario onnxruntime-web 1.30 o superior y el proveedor `webgpu`.
- Latencia y throughput: disponibles solo para las precisiones indicadas en la tabla de benchmarks (GPU y CPU de referencia); el resto no está medido.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas con otros modelos de embeddings (por ejemplo, otros MoE de embeddings o alternativas multilingües). Se resume únicamente la comparación interna entre el modelo base y su versión ONNX.

| Modelo | Formato | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|
| nomic-ai/nomic-embed-text-v2-moe | Pesos originales (no ONNX) | float32 y otras según librería original | Apache 2.0 | Hugging Face |
| Younicorn/nomic-embed-text-v2-moe-ONNX | ONNX + `*.onnx_data` | fp16, int16, q8, yd-q4sf16, q4f16, q4 | Apache 2.0 | Hugging Face (124 descargas) |

No disponible para comparativa con modelos de terceros.

## Limitaciones y advertencias

- Los grafos float32 (referencia) no se publican; las fidelidades reportadas son medidas por el autor sobre entradas grabadas concretas y pueden variar con otros dominios.
- q4 y q4f16 pierden calidad apreciable frente a fp32 (similitud 0,932 y 0,955 respectivamente); para aplicaciones sensibles conviene q8, int16, yd-q4sf16 o fp16.
- En navegador, usar onnxruntime-web 1.30 o posterior: la versión anterior del proveedor WebGPU no carga las capas de 8 bits (`yd-q4sf16`) y produce salidas erróneas en algunos grafos `fp16`.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento; su uso está limitado a embeddings.
- No se detallan sesgos, riesgos de alucinación ni limitaciones de longitud de contexto en la información disponible; al ser un modelo de embeddings, el riesgo de alucinación no aplica como en modelos generativos, pero la calidad de la recuperación depende del corpus y del preprocesado.
- Licencia Apache 2.0 heredada del modelo base: uso comercial permitido con atribución según los términos de la licencia; conviene conservar el aviso de licencia y la referencia al repositorio original de Nomic AI.
- Repositorio con 0 «likes» y 124 descargas en el momento de la consulta: la conversión es de un tercero, no del autor original, por lo que su mantenimiento y soporte no están garantizados.
- Los requisitos de memoria son a carga ligera; en producción con lotes grandes hay que dimensionar de nuevo y validar la precisión elegida con datos propios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/nomic-embed-text-v2-moe-ONNX
- Modelo base: https://huggingface.co/nomic-ai/nomic-embed-text-v2-moe
- Librería ONNX Runtime: https://onnxruntime.ai/
- ONNX Runtime Web (WebGPU/WASM): https://onnxruntime.ai/docs/tutorials/web/
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
