# Younicorn/monot5-base-msmarco-ONNX

## Resumen

`Younicorn/monot5-base-msmarco-ONNX` es una conversión a ONNX del modelo de reranking `castorini/monot5-base-msmarco`, un T5-base afinado sobre MS MARCO para puntuar la relevancia de pares consulta-documento. Lo publica el usuario Younicorn el 12 de diciembre de 2026 y su interés principal es que reúne en un único repositorio (3,0 GB) los grafos ONNX del modelo en nueve precisiones distintas, desde `fp16` hasta `mxfp4` y cuantizaciones dinámicas de 4 bits, con pesos externos en archivos `*.onnx_data`.

El modelo resuelve la segunda fase del pipeline de búsqueda: dado un conjunto de candidatos recuperados por un retriever (BM25 o bi-encoder), el reranker asigna una puntuación de relevancia más precisa a cada par. Al estar en formato ONNX, se puede ejecutar con ONNX Runtime en Python, C++, C#, WebGPU y WASM (onnxruntime-web 1.30 o superior), lo que facilita despliegues en servidor, en el navegador y en dispositivos sin GPU dedicada.

La relevancia de esta publicación radica en las cifras de fidelidad y tamaño reportadas por el autor: la variante `q8` ocupa 273 MB y alcanza un nDCG@10 de 95,99 % en el conjunto squad-en, mientras que las variantes de 4 bits se quedan en torno al 95,2-95,7 % con tamaños de 183-228 MB. No se especifican idiomas soportados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (transformer encoder-decoder), base |
| Parametros totales | no disponible (modelo base T5-base; tampoco se detalla en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8f16, fp8, int16, q8, yd-q4sbf16, q4bf16, q4f16, mxfp4 |
| Idiomas soportados | no disponible |
| Licencia | other / base-model-licence (ver licencia de castorini/monot5-base-msmarco) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Detalle de las precisiones disponibles y su ubicacion: `onnx/{component}_{precision}.onnx`, con el archivo de pesos externos al lado. No se publican los grafos en float32, que son la referencia desde la que se generan las demás precisiones. No existe `encoder_model` en `fp8`; en ese caso debe usarse el de `fp16`.

## Arquitectura y entrenamiento

La arquitectura subyacente es T5, un transformer encoder-decoder, en su variante base y afinada por el equipo Castorini sobre MS MARCO como modelo de ranking monoT5. En el pipeline de Castorini, monoT5 recibe un par consulta-documento formateado como secuencia de entrada y produce como salida el token «true» o «false», cuya probabilidad se usa como puntuación de relevancia para reordenar los candidatos. Esta publicación no aporta información adicional sobre el entrenamiento (número de tokens, composición del dataset, RLHF/DPO): todos esos datos remiten al modelo base `castorini/monot5-base-msmarco`.

La innovación técnica de esta ficha es el empaquetado multiformato en ONNX. El autor reporta para cada precisión el tamaño en disco, las plataformas en las que se ejecuta, la calidad medida como similitud coseno frente al grafo float32 (o nDCG@10 en squad-en) y el consumo de memoria y velocidad medidos en una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29. Destaca el uso de MXFP4 (bloques de 32 con una escala compartida, OCP Microscaling) y la cuantización dinámica propietaria `yd-q4sbf16` («Youni Dynamic», 4,5 bits de media con cómputo en bfloat16). Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas y no aparecen en la tabla del autor.

## Capacidades

- Reranking de documentos para búsqueda: puntuar pares consulta-documento y reordenar candidatos de un retriever.
- Generación texto-a-texto (`text2text-generation`) propia de la arquitectura T5, orientada a la salida binaria de relevancia.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, navegador con WebGPU y WASM (onnxruntime-web 1.30 o superior).
- Aceleración en GPU vía CUDA y TensorRT (para `fp8`), en NPU/CPU/WebNN/WASM para `int16`, y en CPU/WASM para `q8`.
- No se documentan capacidades de tool calling, agentes, visión, audio, modo de razonamiento ni etiquetas think.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Motor de búsqueda empresarial: integrar el reranker como segunda fase tras un retriever léxico (BM25) o denso. La variante `q8` (273 MB) o `q4f16` (228 MB) permiten ejecutarlo en CPU o en una GPU modesta con pérdida mínima de nDCG@10.
- Reranking en el navegador: con `onnxruntime-web/webgpu` (1.30 o posterior) se puede cargar `fp16` o `q4f16` y puntuar resultados localmente sin enviar consultas ni documentos al servidor, útil para privacidad de datos.
- Asistente de documentación técnica: reordenar fragmentos recuperados por un RAG antes de pasarlos al LLM generador; la puntuación de monoT5 mejora la precisión del contexto seleccionado con un coste de inferencia pequeño.
- Búsqueda en catálogos de comercio electrónico: reordenar candidatos por relevancia consulta-producto usando `q8` en CPU para picos de tráfico, con latencia medible en 0,25 consultas/s por proceso según el autor.
- Servicio de búsqueda en dispositivos edge o sin GPU: la variante `int16` (423 MB) está pensada para NPU, CPU, WebNN y WASM, y `q8` para CPU/WASM, cubriendo despliegues donde CUDA no está disponible.
- Evaluación offline de pipelines de recuperación: usar la variante `fp16` (772 MB, nDCG@10 95,74 % en squad-en) como referencia de calidad para calibrar umbrales de relevancia antes de pasar a producción.
- Servicio de alto rendimiento en GPU: `fp8` sobre TensorRT ofrece 10,3 consultas/s y 206 MB en disco, adecuado para reranking en tiempo real con latencia baja en una RTX 4070 Ti o superior.

## Benchmarks y rendimiento

El autor publica métricas de calidad sobre el conjunto squad-en (nDCG@10) y una medida de fidelidad frente al grafo float32 para `fp8`. No se reportan resultados de benchmarks generales (MMLU, HumanEval, GSM8K, MTEB, etc.) en la información disponible.

| Precision | Tamano | Ejecucion | Calidad (squad-en nDCG@10 / fidelidad) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 772 MB | GPU, CPU, WebGPU, WASM | 95,74 % | 9,9 q/s (GPU) | 1.539 MB |
| q8f16 | 340 MB | GPU, CPU, WASM | 95,74 % | 9,8 q/s (GPU) | 1.139 MB |
| fp8 | 206 MB | TensorRT, CUDA | fidelidad a float32: 1,000 | 10,3 q/s | 1.241 MB |
| int16 | 423 MB | NPU, CPU, WebNN, WASM | 95,92 % | no disponible | no disponible |
| q8 | 273 MB | CPU, WASM | 95,99 % | 0,25 q/s | 291 MB |
| yd-q4sbf16 | 183 MB | CUDA | 95,22 % | 10,0 q/s | 901 MB |
| q4bf16 | 225 MB | CUDA | 95,59 % | 10,0 q/s | 941 MB |
| q4f16 | 228 MB | GPU, CPU, WebGPU, WASM | 95,59 % | 9,5 q/s (GPU) | 947 MB |
| mxfp4 | 317 MB | TensorRT, CPU | 95,71 % | no disponible | no disponible |

Notas del autor: las cifras de velocidad y memoria de `fp8` son la ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`, no una medición directa de `fp8`. La velocidad de `mxfp4` no se pudo medir porque ONNX Runtime 1.29 carece de kernel para calcular floats de 4 bits en la máquina de pruebas; la calidad indicada corresponde a los mismos pesos decodificados a float16. Las medidas se tomaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29; «memoria» es el consumo del proceso en carga ligera, y aumenta con lotes más grandes o con el pool de memoria por defecto de ONNX Runtime.

## Requisitos de hardware

- Inferencia en GPU: desde 901 MB de memoria de proceso para `yd-q4sbf16` hasta 1.539 MB para `fp16`, medido en una RTX 4070 Ti con CUDA y ONNX Runtime 1.29.
- Inferencia en CPU: `q8` ocupa 291 MB de memoria y rinde 0,25 consultas/s en el i7-8700K de prueba; las variantes `fp16`, `q8f16` y `q4f16` también admiten CPU.
- Cabe en GPU de consumo: sí, todas las variantes medidas caben con holgura en una RTX 4070 Ti de 12 GB; los tamaños de memoria reportados (menos de 1,6 GB) son compatibles también con GPU de gama media, aunque el autor no publica pruebas en otros modelos.
- Aceleración: CUDA para `fp16`, `q8f16`, `fp8`, `yd-q4sbf16`, `q4bf16`, `q4f16`; TensorRT para `fp8` y `mxfp4`; NPU, CPU, WebNN y WASM para `int16`; CPU y WASM para `q8` y `q4f16`; WebGPU (provider WebGPU de ONNX Runtime 1.30 o posterior) para `fp16`, `q4f16` y `q8f16`.
- Opciones de despliegue: cualquier programa que use ONNX Runtime (Python, C++, C#, transformers.js/onnxruntime-web). Para navegador, importar `onnxruntime-web/webgpu` (1.30+) y crear la sesión con `executionProviders: ["webgpu"]`; la importación antigua de `onnxruntime-web` usa un proveedor WebGPU más viejo donde algunos grafos `fp16` producen salidas incorrectas.
- Latencia y throughput: 9,5-10,3 consultas/s por proceso en GPU según la precisión; 0,25 consultas/s en CPU con `q8`. No se publican latencias en milisegundos ni resultados con lotes mayores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| castorini/monot5-base-msmarco | T5-base | no disponible | Referencia original en PyTorch | other (base-model-licence) | Hugging Face |
| Younicorn/monot5-base-msmarco-ONNX | T5-base | no disponible | squad-en nDCG@10 95,22-95,99 % segun precision | other (base-model-licence) | Hugging Face, ONNX |
| Otros modelos de la serie monoT5 (no verificados) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni especificaciones de alternativas como monoT5-large o T5 rerankers comparables dentro de la información proporcionada, por lo que la comparativa se limita al modelo base del que deriva esta conversión. La ventaja concreta de esta publicación frente al base son las nueve precisiones ONNX con tamaños de 183-772 MB y la ejecución verificada en WebGPU/WASM.

## Limitaciones y advertencias

- Sesgos: no disponibles en la información proporcionada; al proceder de MS MARCO el modelo puede heredar los sesgos del corpus.
- Riesgo de alucinación: al ser un reranker que emite una decisión de relevancia, el riesgo principal es una ordenación incorrecta de documentos, no la invención de contenido.
- La evaluación de calidad del autor usa únicamente squad-en (nDCG@10); no hay mediciones en otros conjuntos ni en otros idiomas.
- La licencia es «other / base-model-licence» y remite a la de `castorini/monot5-base-msmarco`; no se detallan las condiciones comerciales en esta ficha y deben revisarse en el modelo base antes de un uso en producción.
- No se publica el grafo float32 de referencia, por lo que no es posible reproducir las medidas de fidelidad desde el repositorio.
- `fp8` no incluye `encoder_model`; si se usa un pipeline que requiere el encoder por separado hay que tomar el de `fp16`.
- `mxfp4` no tiene kernel de cómputo en ONNX Runtime 1.29 en el entorno del autor y no se reportan velocidad ni memoria; su uso requiere GPU que compute FP4.
- En navegador, la importación `onnxruntime-web` sin el sufijo `/webgpu` usa un proveedor WebGPU antiguo y puede dar salidas incorrectas con algunos grafos `fp16`; es necesario onnxruntime-web 1.30 o posterior.
- Las cifras de velocidad y memoria corresponden a una única configuración (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29) y a carga ligera; no deben extrapolarse a lotes grandes.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/monot5-base-msmarco-ONNX
- Modelo base: https://huggingface.co/castorini/monot5-base-msmarco
- Licencia del modelo base: https://huggingface.co/castorini/monot5-base-msmarco
