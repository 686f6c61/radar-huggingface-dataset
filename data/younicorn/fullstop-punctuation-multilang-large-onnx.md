# Younicorn/fullstop-punctuation-multilang-large-ONNX

## Resumen

`Younicorn/fullstop-punctuation-multilang-large-ONNX` es una conversión a formato ONNX del modelo `oliverguhr/fullstop-punctuation-multilang-large`, un sistema de restauración de puntuación basado en XLM-RoBERTa large. El repositorio publica los grafos ONNX en siete precisiones distintas (fp16, fp8, int16, mxfp4, q4f16, q8 y yd-q4sf16) junto con sus pesos externos, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente. El autor de la conversión es Younicorn y el modelo base pertenece a Oliver Guhr.

El modelo resuelve una tarea concreta de NLP: insertar signos de puntuación (punto, coma, signo de interrogación, etc.) en texto sin puntuar, algo habitual en transcripciones automáticas de voz, subtítulos o texto generado por ASR. Al estar cuantizado en múltiples precisiones, permite elegir entre fidelidad y tamaño/velocidad según el entorno de despliegue (GPU, CPU, NPU, WebGPU o WASM). El repositorio ocupa 6,5 GB en total y la licencia es MIT.

Su relevancia actual radica en que ofrece una alternativa lista para producción en entornos donde no se dispone de GPU dedicada o donde se requiere integración en navegador o dispositivos de borde, manteniendo una calidad muy cercana al grafo float32 de referencia (cosine similarity cercana a 1 según la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa large (transformer encoder) |
| Parametros totales | no disponible (modelo base: XLM-RoBERTa large, ~560 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), mxfp4 (4-bit float, bloques de 32), q4f16, q8 (int8 dinamico), yd-q4sf16 (4,5 bits de media) |
| Idiomas soportados | no disponibles (el modelo base es multilingue; la model card reporta evaluacion en fleurs-en y fleurs-fr) |
| Licencia | MIT |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`) |
| Tamano del repo | 6,5 GB |
| Libreria | onnx |

## Arquitectura y entrenamiento

Se trata de un modelo de la familia XLM-RoBERTa en su variante large, es decir, un transformer encoder multilingue. La tarea es de clasificacion por token: cada token de entrada recibe una etiqueta de puntuacion. La model card del repositorio de conversión no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde al modelo base `oliverguhr/fullstop-punctuation-multilang-large`, no disponible en la informacion proporcionada.

La innovacion tecnica destacable de este repositorio no esta en la arquitectura sino en el empaquetado: se publican grafos ONNX en siete precisiones, cada uno con sus pesos externos, y se eliminan las variantes que perdian calidad o no aportaban nada. El grafo float32 de referencia no se publica. La fidelidad de cada precision se mide como cosine similarity de las salidas frente al grafo float32 sobre entradas reales.

## Capacidades

- Restauracion de puntuacion en texto sin puntuar (clasificacion por token de signos como punto, coma, interrogacion, etc.).
- Procesamiento multilingue, con evaluacion reportada en ingles y frances (fleurs-en y fleurs-fr).
- Ejecucion en multiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, NPU y TensorRT.
- Seleccion de precision segun el entorno: fp16 y q4f16 para GPU/WebGPU/WASM, q8 para CPU/WASM, fp8 para TensorRT/CUDA, int16 para NPU/CPU/WebNN/WASM, mxfp4 para TensorRT/CPU y yd-q4sf16 para GPU/CPU/WASM.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni vision: es un modelo discriminativo especializado en puntuacion.

## Casos de uso

- Puntuacion de transcripciones ASR: tras un sistema de reconocimiento de voz que produce texto sin signos, el modelo inserta puntos, comas e interrogaciones token a token, mejorando la legibilidad de subtitulos y actas.
- Subtitulado y post-procesado de video: en pipelines de generacion de subtitulos automaticos, se aplica el grafo q8 en CPU o fp16 en GPU para anadir puntuacion antes de publicar.
- Integracion en navegador con transformers.js: la precision q4f16 o yd-q4sf16 (351-684 MB) permite ejecutar la puntuacion en cliente via WebGPU/WASM sin servidor.
- Despliegue en dispositivos de borde con NPU: la precision int16 (A16W8) esta pensada para NPU, CPU, WebNN y WASM, adecuada para hardware embebido.
- Servicio de alto rendimiento en GPU: el grafo fp16 alcanza 892,4 textos/s en una RTX 4070 Ti y el yd-q4sf16 870,0 textos/s, util para procesar lotes masivos de documentos.
- Servicio en CPU sin GPU: el grafo q8 ocupa 329 MB de memoria y procesa 9,8 textos/s, suficiente para volumenes moderados en servidores sin acelerador.
- Normalizacion de texto para downstream: insertar puntuacion antes de tareas como traduccion, resumen o analisis de sentimiento mejora la calidad de esos pipelines.

## Benchmarks y rendimiento

La model card reporta calidad (punct_f1) y velocidad por precision. No se comparan con otros modelos.

| Precision | Tamano | Calidad fleurs-en (punct_f1) | Calidad fleurs-fr (punct_f1) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.118 MB | 67,43 % | 64,87 % | 892,4 textos/s (GPU) | 1.273 MB |
| fp8 | 561 MB | 67,43 % | 64,87 % | no medida | no medida |
| int16 | 1.332 MB | 67,43 % | 64,87 % | no medida | no medida |
| mxfp4 | 675 MB | 66,43 % | 64,87 % | no medida | no medida |
| q4f16 | 684 MB | 67,88 % | 64,87 % | 877,9 textos/s (GPU) | 873 MB |
| q8 | 561 MB | 67,26 % | 64,87 % | 9,8 textos/s (CPU) | 329 MB |
| yd-q4sf16 | 351 MB | 67,43 % | 64,87 % | 870,0 textos/s (GPU) | 555 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad se mide como cosine similarity frente al grafo float32 (1 = identico). Las celdas vacias en la model card indican que no se midieron en las condiciones propias de esa precision.

## Requisitos de hardware

- VRAM estimada: entre 555 MB (yd-q4sf16) y 1.273 MB (fp16) en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consume mas.
- GPU recomendadas: el autor midio en una RTX 4070 Ti (12 GB); cualquier GPU con CUDA o TensorRT sirve para fp16, fp8, q4f16 y yd-q4sf16.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos ~1,3 GB de VRAM libre para fp16, y menos para las cuantizadas.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, NPU y TensorRT.
- Latencia y throughput: 892,4 textos/s (fp16, GPU), 877,9 textos/s (q4f16, GPU), 870,0 textos/s (yd-q4sf16, GPU) y 9,8 textos/s (q8, CPU).
- CPU: el grafo q8 ocupa 329 MB y funciona sin GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Younicorn/fullstop-punctuation-multilang-large-ONNX | XLM-RoBERTa large (~560 M) | no disponible | MIT | ONNX (7 precisiones) | Conversion cuantizada del base |
| oliverguhr/fullstop-punctuation-multilang-large | XLM-RoBERTa large (~560 M) | no disponible | MIT | PyTorch (safetensors) | Modelo base original |
| Alternativas de restauracion de puntuacion | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al ser un modelo multilingue entrenado sobre corpus web, es esperable sesgo de dominio, pero no hay datos concretos.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede insertar puntuacion incorrecta en textos con estructura atipica (listas, codigo, tablas).
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; la evaluacion reportada solo cubre ingles y frances, aunque el modelo base es multilingue.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; hereda la licencia del modelo base.
- Caveats para produccion: las precisiones fp8, int16 y mxfp4 no tienen velocidad ni memoria medidas en la model card; el grafo float32 de referencia no se publica; el repositorio ocupa 6,5 GB porque incluye todas las precisiones, por lo que conviene descargar solo el grafo necesario.
- La model card advierte de que variantes que perdian calidad o no aportaban nada fueron eliminadas, de modo que no todas las cuantizaciones posibles estan disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/fullstop-punctuation-multilang-large-ONNX
- Modelo base: https://huggingface.co/oliverguhr/fullstop-punctuation-multilang-large
