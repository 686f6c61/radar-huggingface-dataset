# Younicorn/bert-base-multilingual-uncased-sentiment-ONNX

## Resumen

`Younicorn/bert-base-multilingual-uncased-sentiment-ONNX` es un repositorio de grafos ONNX derivados de `Xenova/bert-base-multilingual-uncased-sentiment`, un modelo BERT multilingue sin distincion de mayusculas afinado para clasificacion de sentimiento en cinco clases (de una a cinco estrellas). El autor, Younicorn, publica en un unico repositorio el modelo convertido a multiples precisiones (fp16, fp8, int16, mxfp4, q4a8, q4f16 y q8), con pesos externos en ficheros `*.onnx_data` adyacentes, de modo que cualquier runtime compatible con ONNX (Python, C++, C#, transformers.js) puede cargarlos directamente.

El modelo base es un transformer encoder tipo BERT de aproximadamente 178 millones de parametros con contexto de 512 tokens, entrenado originalmente para analisis de sentimiento multilingue sobre resenas. El valor de esta publicacion no reside en el modelo en si, sino en el empaquetado multi-precision con metricas de calidad, velocidad y memoria medidas en un entorno concreto (RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29), lo que facilita elegir el compromiso adecuado entre latencia, huella de memoria y fidelidad respecto al grafo float32 de referencia.

Es relevante ahora porque permite desplegar un clasificador de sentimiento multilingue en entornos de produccion con recursos limitados, desde CPU y WASM hasta GPU con TensorRT, sin necesidad de convertir manualmente el modelo ni de depender de frameworks de aprendizaje profundo completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) |
| Parametros totales | no disponible (modelo base BERT-base, ~178 M segun arquitectura estandar; no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (BERT-base estandar: 512 tokens; no confirmado en la informacion proporcionada) |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), mxfp4, q4a8, q4f16, q8 (int8 dinamico) |
| Idiomas soportados | no disponible (el modelo base es multilingue sin distincion de mayusculas) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es un BERT multilingue sin distincion de mayusculas (arquitectura transformer encoder) afinado para clasificacion de sentimiento con cinco etiquetas. El repositorio publicado por Younicorn no contiene un modelo entrenado desde cero, sino la conversion del checkpoint `Xenova/bert-base-multilingual-uncased-sentiment` a grafos ONNX en varias precisiones. No se proporcionan en la informacion disponible datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, algo esperable en un modelo de clasificacion.

La innovacion tecnica del repositorio es el empaquetado multi-precision con fidelidad medida frente al grafo float32 de referencia (similitud coseno de las salidas sobre entradas reales). Se descartaron las variantes que perdian calidad o no aportaban ganancia. Cada precision declara en que hardware y runtimes puede ejecutarse: fp16 en GPU, CPU, WebGPU y WASM; fp8 en TensorRT y CUDA; int16 en NPU, CPU, WebNN y WASM; mxfp4 en TensorRT y CPU; q4a8 y q8 en CPU y WASM; q4f16 en GPU, CPU, WebGPU y WASM.

## Capacidades

- Clasificacion de sentimiento en cinco clases (una a cinco estrellas) sobre texto multilingue.
- Procesamiento de texto sin distincion de mayusculas (uncased).
- Ejecucion en multiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, TensorRT, WebNN y NPU.
- Inferencia en CPU, GPU y aceleradores dedicados segun la precision elegida.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente: es un modelo discriminativo de clasificacion.

## Casos de uso

- Analisis de resenas en comercio electronico: clasificar resenas de usuarios en cinco niveles de satisfaccion en varios idiomas, usando la variante q8 o q4a8 en CPU para procesar lotes sin GPU y la variante fp16 o q4f16 en GPU cuando se requiere alto throughput (hasta 1261 textos/s en q4f16 sobre RTX 4070 Ti).
- Monitorizacion de redes sociales: puntuar el sentimiento de menciones y publicaciones en tiempo real desplegando la variante fp16 en WebGPU o WASM dentro de un navegador o edge worker, con 605 MB de memoria en carga ligera.
- Enrutado de tickets de soporte: asignar prioridad o categoria segun el tono del mensaje del cliente, ejecutando q8 en CPU (31,9 textos/s, 196 MB) en un servidor modesto sin GPU.
- Analisis de encuestas NPS: convertir respuestas abiertas multilingues en una puntuacion ordinal de cinco niveles para agregacion estadistica, aprovechando la salida de clasificacion del modelo base.
- Filtrado de contenido en pipelines de moderacion: detectar comentarios claramente negativos como primera etapa de un sistema de moderacion, con la variante fp8 en TensorRT (1425,6 textos/s) cuando el volumen es alto.
- Clasificacion en dispositivos sin conexion: integrar la variante int16 en NPU o WebNN, o q4f16 en WebGPU, para aplicaciones moviles o de escritorio que deben funcionar sin acceso a la nube.
- Procesamiento por lotes en C++ o C#: incrustar los grafos ONNX directamente en una aplicacion nativa de escritorio para analizar opiniones de usuarios sin dependencias de Python.

## Benchmarks y rendimiento

Los datos publicados corresponden a la precision de clasificacion en el conjunto `sentiment-fr` (score en porcentaje) y a metricas de velocidad y memoria medidas en una RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Calidad (sentiment-fr, %) | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 335 MB | 81,67 | 1149,5 textos/s (GPU) | 605 MB |
| fp8 | 168 MB | 82,00 | 1425,6 textos/s | 498 MB |
| int16 | 414 MB | 81,33 | no disponible | no disponible |
| mxfp4 | 209 MB | 81,67 | no disponible | no disponible |
| q4a8 | 375 MB | 81,67 | 9,0 textos/s | 411 MB |
| q4f16 | 213 MB | 82,00 | 1261,1 textos/s (GPU) | 425 MB |
| q8 | 168 MB | 81,33 | 31,9 textos/s | 196 MB |

La velocidad y memoria de fp8 son la ganancia sobre fp16 en TensorRT aplicada a la fila de fp16. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, dado que el modelo es un clasificador de sentimiento y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada: entre 196 MB (q8 en CPU) y 605 MB (fp16 en GPU) segun la precision; el grafo fp16 ocupa 335 MB en disco y el q8 168 MB.
- GPU recomendadas: RTX 4070 Ti (12 GB) es el entorno de medida; fp16 y q4f16 funcionan en GPU con CUDA, fp8 requiere TensorRT o CUDA, mxfp4 requiere TensorRT o CPU.
- Cabe en GPU de consumo: si, cualquier GPU con al menos 1 GB de VRAM libre para fp16 o q4f16; tambien en CPU, WASM, WebGPU, WebNN y NPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT para fp8 y mxfp4, WebGPU y WASM para navegador, WebNN y NPU para int16.
- Latencia y throughput: 1149,5 textos/s en fp16 GPU, 1261,1 textos/s en q4f16 GPU, 1425,6 textos/s en fp8 TensorRT, 31,9 textos/s en q8 CPU y 9,0 textos/s en q4a8 CPU, medidos en el entorno indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (sentiment-fr) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/bert-base-multilingual-uncased-sentiment-ONNX | no disponible (~178 M segun BERT-base) | no disponible (512 estandar) | 81,33-82,00 % | MIT | ONNX multi-precision |
| Xenova/bert-base-multilingual-uncased-sentiment | no disponible (~178 M segun BERT-base) | no disponible (512 estandar) | no disponible | MIT | transformers.js / PyTorch |
| Modelos de sentimiento multilingue tipo XLM-R o mBERT afinados | no disponible | no disponible | no disponible | variable | variable |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada; la comparativa se limita al modelo base del que deriva este repositorio.

## Limitaciones y advertencias

- Es un modelo de clasificacion de sentimiento en cinco clases, no un modelo generativo: no puede responder preguntas, generar texto ni ejecutar tareas de razonamiento.
- La calidad se ha medido solo en `sentiment-fr` (un conjunto en frances); no hay datos de rendimiento en otros idiomas pese a la naturaleza multilingue del modelo base.
- Riesgo de sesgo y de alucinacion en la etiqueta asignada: el modelo puede clasificar incorrectamente textos sarcasticos, ironicos o con sentimiento mixto.
- La longitud de contexto no se especifica en la informacion disponible; textos largos pueden truncarse.
- La licencia MIT permite uso comercial, pero el repositorio no incluye el grafo float32 de referencia, solo las precisiones cuantizadas.
- La memoria indicada corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.
- Las metricas de velocidad y memoria se midieron en un hardware concreto (RTX 4070 Ti e i7-8700K) y pueden variar en otros entornos.
- El repositorio tiene 38 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/bert-base-multilingual-uncased-sentiment-ONNX
- Modelo base: https://huggingface.co/Xenova/bert-base-multilingual-uncased-sentiment
