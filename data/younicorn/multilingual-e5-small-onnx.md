# Younicorn/multilingual-e5-small-ONNX

## Resumen

Younicorn/multilingual-e5-small-ONNX es una conversión a formato ONNX del modelo de embeddings de frases intfloat/multilingual-e5-small, publicado por el usuario Younicorn. Se trata de un encoder tipo BERT orientado a similitud semántica entre frases (pipeline sentence-similarity) que cubre más de 90 idiomas, incluido el castellano. Su propósito es generar representaciones vectoriales densas que permitan búsqueda semántica, recuperación de información y clustering multilingüe sin necesidad de infraestructura de inferencia de modelos generativos.

El valor diferencial de este repositorio es que empaqueta múltiples precisiones cuantizadas (fp16, fp8, int16, q8, mxfp4 y una cuantización dinámica propia llamada yd-q4mf16) en un único conjunto de grafos ONNX, de modo que cualquier runtime compatible con ONNX (Python, C++, C#, transformers.js, onnxruntime-web) puede cargarlos directamente. El tamaño del repositorio es de 1,5 GB, pero cada variante individual ocupa entre 79 MB (yd-q4mf16) y 407 MB (int16), lo que facilita el despliegue en CPU, GPU, NPU y navegador.

La relevancia actual radica en que ofrece una alternativa lista para producción de un modelo de embeddings multilingüe ampliamente utilizado, con opciones de cuantización que reducen el consumo de memoria hasta 148 MB en CPU (q8) y 285 MB en GPU (yd-q4mf16), manteniendo una fidelidad medida por similitud coseno frente al grafo float32 de referencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) |
| Parámetros totales | No disponible (el modelo base intfloat/multilingual-e5-small tiene aproximadamente 118M, dato no confirmado en la información proporcionada) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | fp16, fp8 (W8A8), int16 (A16W8), q8 (int8 dinámico), yd-q4mf16 (4,85 bits de media, cómputo fp16), mxfp4 (4 bits en bloques de 32) |
| Idiomas soportados | Más de 90 idiomas, incluidos af, am, ar, bg, bn, ca, cs, da, de, el, en, es, eu, fa, fi, fr, gl, he, hi, hu, id, it, ja, ko, nl, no, pl, pt, ro, ru, sv, sw, ta, th, tr, uk, vi, zh, entre otros |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (*.onnx_data) |

## Arquitectura y entrenamiento

El modelo subyacente es intfloat/multilingual-e5-small, un encoder transformer de tipo BERT entrenado para producir embeddings de frases y pasajes. La conversión realizada por Younicorn no modifica la arquitectura: genera grafos ONNX equivalentes en distintas precisiones numéricas. Los grafos float32 de referencia se usaron para construir el resto de variantes y no se publican; las variantes que perdían calidad o no aportaban ganancia fueron eliminadas.

Las precisiones disponibles cubren distintos escenarios de ejecución: fp16 (pesos y cómputo en float16), fp8 (pesos y activaciones FP8 E4M3, W8A8), int16 (activaciones int16 con pesos int8, A16W8), q8 (int8 dinámico en pesos y activaciones), yd-q4mf16 (cuantización dinámica propia de 4,85 bits de media con cómputo fp16) y mxfp4 (pesos MXFP4 de 4 bits en bloques de 32 con una escala compartida, formato OCP Microscaling). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de embeddings de frases y pasajes para similitud semántica.
- Recuperación de información multilingüe (retrieval) y búsqueda semántica entre idiomas.
- Clustering y deduplicación de documentos por similitud vectorial.
- Soporte de más de 90 idiomas, lo que permite alinear consultas y documentos en lenguas distintas.
- Ejecución en múltiples backends mediante ONNX Runtime: CPU, GPU con CUDA, TensorRT, NPU, WebNN, WASM y WebGPU.
- Compatible con la librería onnx y con el ecosistema Sentence Transformers para el pipeline de similitud de frases.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni modos de pensamiento.

## Casos de uso

- Búsqueda semántica multilingüe en bases documentales: el modelo genera embeddings de consultas y documentos en más de 90 idiomas, permitiendo recuperar pasajes relevantes aunque la consulta y el documento estén en lenguas distintas, con latencias de milisegundos en GPU (hasta 3228 queries/s en fp16 sobre RTX 4070 Ti).
- Sistemas de preguntas y respuestas sobre corpus internos (RAG): se usa como componente de recuperación para seleccionar fragmentos candidatos antes de pasarlos a un modelo generativo, reduciendo el coste frente a modelos de mayor tamaño.
- Deduplicación y agrupamiento de contenidos: cálculo de similitud coseno entre pares de textos para eliminar duplicados en catálogos, foros o bases de conocimiento, ejecutable en CPU con la variante q8 (148 MB de memoria).
- Moderación y clasificación de similitud: comparación de mensajes de usuario contra una lista de patrones conocidos para detectar reincidencias o contenido similar, desplegable en el navegador con WebGPU o WASM.
- Recomendación de contenido: generación de embeddings de ítems y usuarios para sistemas de recomendación basados en vecinos más cercanos, con la variante yd-q4mf16 (79 MB) para despliegues con restricciones de memoria.
- Procesamiento en el borde (edge) y navegador: la variante q8 o yd-q4mf16 permite ejecutar búsqueda semántica local en aplicaciones web sin enviar datos a servidores, usando onnxruntime-web 1.30 o superior.
- Análisis de similitud entre idiomas para tareas de traducción o alineación de corpus: el modelo proyecta frases equivalentes en distintos idiomas a vectores cercanos, útil para validar pares de traducción.

## Benchmarks y rendimiento

Los datos de calidad y rendimiento publicados en la model card se midieron sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad se expresa como similitud coseno de las salidas frente al grafo float32 en entradas reales (1 = idéntico), y se reportan métricas de retrieval nDCG@10 en dos conjuntos: bitext-fr-en y squad-en.

| Precisión | Tamaño | Ejecuta en | Calidad (bitext-fr-en nDCG@10) | Calidad (squad-en nDCG@10) | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 235 MB | GPU, CPU, WebGPU, WASM | 97,17 % | 87,22 % | 3228,2 queries/s (GPU) | 441 MB |
| fp8 | 118 MB | TensorRT, CUDA | 96,66 % | 87,51 % | 3976,3 queries/s | 384 MB |
| int16 | 407 MB | NPU, CPU, WebNN, WASM | 97,30 % | 87,22 % | No disponible | No disponible |
| q8 | 118 MB | CPU, WASM | 98,38 % | 85,38 % | 186,2 queries/s | 148 MB |
| yd-q4mf16 | 79 MB | GPU, CPU, WebGPU, WASM | 97,32 % | 87,04 % | 2223,9 queries/s (GPU) | 285 MB |
| mxfp4 | 204 MB | TensorRT, CPU | 97,21 % | 86,74 % | No disponible | No disponible |

Notas de la model card: la velocidad y memoria de fp8 corresponden a su ganancia sobre fp16 en TensorRT aplicada a la fila de fp16. Para mxfp4, ONNX Runtime 1.29 no dispone de kernel que compute floats de 4 bits en la máquina de pruebas, por lo que su calidad se midió decodificando los pesos a float16; no se reportan velocidad ni memoria. Los datos de memoria corresponden a la carga ligera del proceso; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 148 MB (q8 en CPU) y 441 MB (fp16 en GPU) según la precisión y el backend; la variante yd-q4mf16 requiere 285 MB en GPU.
- GPU recomendadas: el modelo se midió en una NVIDIA RTX 4070 Ti (12 GB); por su tamaño reducido cabe en cualquier GPU consumer con CUDA, incluidas RTX 3060, RTX 4060 o superiores. fp8 y mxfp4 están orientados a TensorRT y GPUs con soporte de FP4/FP8.
- Cabe en GPU consumer: sí, todas las variantes caben holgadamente en GPUs con 4 GB o más de VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), TensorRT, onnxruntime-web 1.30 o superior con WebGPU o WASM, transformers.js, WebNN y NPU. El repositorio incluye la etiqueta text-embeddings-inference y endpoints_compatible.
- Latencia y throughput estimados: 3228,2 queries/s en fp16 (GPU), 3976,3 queries/s en fp8 (TensorRT), 2223,9 queries/s en yd-q4mf16 (GPU) y 186,2 queries/s en q8 (CPU), medidos en RTX 4070 Ti e i7-8700K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| Younicorn/multilingual-e5-small-ONNX | No disponible (base small, ~118M no confirmado) | No disponible | Más de 90 | MIT | ONNX cuantizado | nDCG@10 85,38-98,38 % según precisión |
| intfloat/multilingual-e5-small | ~118M (no confirmado en la información) | No disponible | Más de 90 | MIT | PyTorch/safetensors | No disponible en la información |
| intfloat/multilingual-e5-base | No disponible | No disponible | Más de 90 | MIT | PyTorch/safetensors | No disponible en la información |
| intfloat/multilingual-e5-large | No disponible | No disponible | Más de 90 | MIT | PyTorch/safetensors | No disponible en la información |

La comparativa se limita a la familia e5 multilingüe de intfloat, de la que este repositorio es una conversión. No se dispone de datos de benchmarks de los modelos base en la información proporcionada para establecer una comparación numérica directa.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto ni responde preguntas; solo devuelve vectores.
- La longitud máxima de contexto no está documentada en la información disponible; conviene consultar la model card del modelo base antes de usarlo con pasajes largos.
- Los sesgos del modelo base intfloat/multilingual-e5-small se heredan en la conversión; no se han publicado evaluaciones de sesgo específicas para esta versión ONNX.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de recuperación errónea cuando los embeddings de frases distintas son cercanos; la calidad depende de la precisión elegida (q8 reduce nDCG@10 en squad-en a 85,38 % frente a 87,22 % en fp16).
- La variante mxfp4 no tiene kernel de cómputo disponible en ONNX Runtime 1.29 en la máquina de pruebas; su uso en producción requiere GPUs con soporte FP4.
- En navegador, WebGPU requiere onnxruntime-web 1.30 o superior; la importación antigua de onnxruntime-web no carga las capas de 8 bits de yd-q4mf16 y puede dar salidas incorrectas en algunos grafos fp16.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base intfloat/multilingual-e5-small.
- El repositorio tiene 86 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción amplia en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/multilingual-e5-small-ONNX
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Documentación de ONNX Runtime: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
