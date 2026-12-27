# Younicorn/pplx-embed-v1-0.6b-ONNX

## Resumen

`Younicorn/pplx-embed-v1-0.6b-ONNX` es la conversion a ONNX del modelo de embeddings `perplexity-ai/pplx-embed-v1-0.6b`, un codificador bidireccional derivado de la familia Qwen3 con 0,6 mil millones de parametros, disenado para tareas de recuperacion y similitud semantica (pipeline `feature-extraction`). El repositorio, publicado por el usuario Younicorn, no entrena un modelo nuevo: empaqueta el modelo base en grafos ONNX con seis precisiones distintas (fp16, int16, int8, q8, q4f16 y una cuantizacion dinamica propia denominada `yd-q4sf16`) para que cualquier runtime ONNX Runtime pueda cargarlos en Python, C++, C#, WebGPU o WASM.

Su relevancia practica esta en la portabilidad y el tamano: las variantes van de 382 MB (`yd-q4sf16`) a 1.201 MB (`fp16`), y el autor publica calidad medida como coseno frente al grafo float32 o como nDCG@10 en tareas de recuperacion (`bitext-fr-en` y `squad-en`), ademas de velocidad y memoria en una RTX 4070 Ti y un Intel i7-8700K. El modelo base esta orientado a embeddings multilingues evaluados en MTEB y se distribuye bajo licencia MIT, lo que facilita su uso comercial y su integracion en motores de busqueda vectorial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional derivado de Qwen3 (tag `bidirectional_pplx_qwen3`) |
| Parametros totales | 0,6 mil millones (segun el nombre del modelo base `pplx-embed-v1-0.6b`) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 estatico (W8A8), q8 dinamico, `yd-q4sf16` (4,5 bits de media, computo fp16) y q4f16 (pesos de 4 bits, computo fp16) |
| Idiomas soportados | Multilingue (etiqueta `multilingual`; no se detalla la lista de idiomas) |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | ONNX (`onnx/{componente}_{precision}.onnx` con pesos externos `*.onnx_data`); repositorio de 6,4 GB |
| Dimension del embedding | No disponible |
| Libreria / runtime | ONNX Runtime (Python, C++, C#, transformers.js, onnxruntime-web 1.30+ para WebGPU y WASM) |

## Arquitectura y entrenamiento

El modelo base es un codificador tipo transformer bidireccional, derivado de Qwen3, especializado en generar representaciones vectoriales para recuperacion y similitud semantica. Al tratarse de una conversion ONNX, este repositorio no aporta informacion sobre el entrenamiento del modelo original: no se documentan el numero de tokens, la composicion del corpus ni el uso de RLHF, DPO u otros metodos de alineacion. Los datos disponibles unicamente confirman que el modelo se evalua en tareas de MTEB y que produce embeddings multilingues.

La innovacion tecnica del repositorio es el empaquetado multi-precision: cada componente del modelo se exporta por separado en `onnx/{componente}_{precision}.onnx` con pesos externos, de modo que un programa descarga solo la variante que necesita. El autor documenta que las variantes que perdian calidad o no aportaban mejora fueron eliminadas, y que los grafos float32 (referencia para construir el resto) no se publican. Destaca la precision propietaria `yd-q4sf16` (Youni Dynamic), que promedia 4,5 bits por peso con computo en float16 y reduce el tamano a 382 MB manteniendo, segun la medicion del autor, un nDCG@10 de 100,00 % en `bitext-fr-en` y 89,27 % en `squad-en`.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion (pipeline `feature-extraction`).
- Codificacion bidireccional de secuencias, adecuada para búsqueda semantica y re-ranking con similitud coseno.
- Soporte multilingue declarado en las etiquetas del repositorio.
- Evaluacion en tareas de MTEB (recuperacion en pares de frases `bitext-fr-en` y `squad-en` reportadas por el autor).
- Ejecucion en navegador mediante ONNX Runtime Web, con backend WebGPU o WASM (se requiere onnxruntime-web 1.30 o superior para WebGPU).
- Ejecucion en CPU, GPU (CUDA), NPU y WebNN segun la precision elegida.
- No es un modelo generativo: no dispone de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No incorpora vision ni audio.

## Casos de uso

- Busqueda semantica en produccion: indexar documentos con `q8` (614 MB) o `yd-q4sf16` (382 MB) en CPU y servir consultas con `fp16` en GPU, manteniendo nDCG@10 cercano al grafo float32 segun las mediciones del autor.
- Búsqueda en el navegador sin backend: usar `q4f16` o `yd-q4sf16` con onnxruntime-web y WebGPU para calcular embeddings de documentos o consultas en cliente, evitando enviar texto a un servidor.
- Re-ranking en pipelines RAG: calcular similitudes entre la consulta y los diez o veinte candidatos devueltos por un recuperador lexical, con `fp16` en CUDA (76,1 ejecuciones/s en una RTX 4070 Ti segun el autor).
- Deteccion de duplicados y deduplicacion de corpus: comparar embeddings con similitud coseno en lotes sobre CPU con `int8` (453 MB de memoria, 5,5 ejecuciones/s en un i7-8700K), adecuado para procesos por lotes no interactivos.
- Clasificacion y clustering de textos multilingues: generar embeddings y agrupar con k-means o entrenar un clasificador ligero por encima, aprovechando el soporte multilingue del modelo base.
- Despliegue en entornos con NPU o TensorRT: la variante `int8` estatica (W8A8) esta orientada a NPU, TensorRT, CPU, WebNN y WASM, lo que permite integrarla en dispositivos de borde.
- Compatibilidad con Text Embeddings Inference y endpoints: el repositorio esta etiquetado como `text-embeddings-inference` y `endpoints_compatible`, por lo que puede servirse en infraestructura estandar de embeddings.

## Benchmarks y rendimiento

Datos publicados en la model card del repositorio, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Calidad | Velocidad | Memoria |
|---|---|---|---|---|
| `fp16` | 1.201 MB | `bitext-fr-en`: nDCG@10 99,88 %; `squad-en`: nDCG@10 89,40 % | 76,1 ejecuciones/s (GPU) | 1.363 MB |
| `int16` | 1.082 MB | `bitext-fr-en`: nDCG@10 100,00 %; `squad-en`: nDCG@10 89,26 % | No disponible | No disponible |
| `int8` | 1.082 MB | Fidelidad al float32: 0,891 (coseno) | 5,5 ejecuciones/s (CPU) | 453 MB |
| `q8` | 614 MB | `bitext-fr-en`: nDCG@10 99,83 %; `squad-en`: nDCG@10 88,99 % | 5,0 ejecuciones/s (CPU) | 496 MB |
| `yd-q4sf16` | 382 MB | `bitext-fr-en`: nDCG@10 100,00 %; `squad-en`: nDCG@10 89,27 % | 69,6 ejecuciones/s (GPU) | 611 MB |
| `q4f16` | 568 MB | `bitext-fr-en`: nDCG@10 100,00 %; `squad-en`: nDCG@10 89,73 % | 70,7 ejecuciones/s (GPU) | 773 MB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generativos, al no ser un modelo generativo. La calidad se expresa como coseno frente al grafo float32 o como nDCG@10 en recuperacion. Una ejecucion equivale a una llamada de todos los componentes sobre entradas pregrabadas; la memoria indicada corresponde a carga ligera y aumenta con lotes mayores o con el pool de memoria por defecto de ONNX Runtime.

## Requisitos de hardware

- VRAM/RAM por precision: de 382 MB (`yd-q4sf16`) a 1.201 MB (`fp16`) de pesos; consumo de proceso medido de 453 MB (`int8`) a 1.363 MB (`fp16`).
- Cabe en cualquier GPU de consumo: el propio autor mide en una RTX 4070 Ti (12 GB), y por tamano entra tambien en GPUs de 4-6 GB sin problema.
- En CPU funciona en i7-8700K con `q8` e `int8` a unas 5-5,5 ejecuciones/s; no se reportan datos de CPU para `fp16`.
- Backends admitidos por precision: `fp16` y `q4f16` en GPU, CPU, WebGPU y WASM; `int16` en NPU, CPU, WebNN y WASM; `int8` en NPU, TensorRT, CPU, WebNN y WASM; `q8` en CPU y WASM; `yd-q4sf16` en GPU, CPU, WebGPU y WASM.
- Navegador: requiere onnxruntime-web 1.30 o superior con el proveedor WebGPU; la importacion antigua de WebGPU no carga las capas de 8 bits (`yd-q4sf16`) y da salidas incorrectas en algunos grafos `fp16`.
- Opciones de despliegue: ONNX Runtime en Python/C++/C#, transformers.js, onnxruntime-web (WebGPU/WASM), Text Embeddings Inference (etiqueta del repo) y TensorRT/NPU para la variante `int8`.
- Throughput estimado en GPU con lote ligero: 69,6-76,1 ejecuciones/s segun precision (`fp16`, `yd-q4sf16`, `q4f16`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Younicorn/pplx-embed-v1-0.6b-ONNX | 0,6 B | No disponible | MIT | ONNX (6 precisiones) | Conversion cuantizada; calidad medida frente al float32 |
| perplexity-ai/pplx-embed-v1-0.6b | 0,6 B | No disponible | MIT | No disponible | Modelo base original; referencia de calidad |
| Otros modelos de embeddings de ~0,5-0,6 B | No disponible | No disponible | No disponible | No disponible | No hay datos en la informacion disponible |

La unica comparacion con datos en la informacion proporcionada es con el modelo base `perplexity-ai/pplx-embed-v1-0.6b`, del que este repositorio es una conversion de formato y precision; no se han encontrado en la informacion disponible alternativas comparables documentadas con numeros.

## Limitaciones y advertencias

- Es un modelo de embeddings, no un modelo generativo: no puede responder preguntas ni generar texto, solo producir vectores.
- La variante `int8` estatica presenta una fidelidad de 0,891 en coseno frente al float32, por debajo del resto; para aplicaciones sensibles a la precision conviene preferir `q4f16` o `fp16`.
- Los nDCG@10 publicados provienen de dos conjuntos (`bitext-fr-en` y `squad-en`) medidos por el propio autor; no hay evaluacion MTEB completa en la informacion disponible.
- Los graficos float32 de referencia no se publican, por lo que no es posible reproducir la linea base directamente desde este repositorio.
- La memoria indicada corresponde a carga ligera: lotes mayores o configuraciones por defecto de ONNX Runtime elevan el consumo.
- En navegador, usar la importacion antigua de WebGPU provoca fallos con `yd-q4sf16` y salidas incorrectas en algunos grafos `fp16`; es obligatorio onnxruntime-web 1.30 o superior.
- La precision `yd-q4sf16` es una cuantizacion dinamica propietaria ("Youni Dynamic") documentada solo a nivel de descripcion; no se detalla su metodo de cuantizacion.
- El repositorio ocupa 6,4 GB por incluir todas las precisiones; conviene descargar solo los archivos de la variante necesaria.
- No se documentan sesgos, riesgos de alucinacion (no aplica a un codificador), idiomas concretos soportados ni longitud maxima de contexto.
- Licencia MIT heredada del modelo base: permite uso comercial, pero se recomienda conservar los avisos de copyright exigidos por la licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/pplx-embed-v1-0.6b-ONNX
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v1-0.6b
- ONNX Runtime Web (documentacion de referencia citada por el autor): no disponible como enlace en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
