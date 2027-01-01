# Younicorn/embeddinggemma-2-ONNX

## Resumen

`Younicorn/embeddinggemma-2-ONNX` es un repositorio de grafos ONNX cuantizados del modelo multimodal de embeddings `google/embeddinggemma-2`, mantenido por el usuario Younicorn. No se trata de un modelo entrenado desde cero, sino de una conversión a ONNX Runtime en seis precisiones (fp16, q8f16, int16, q8, q4f16 y mxfp4) que cubren GPU, CPU, NPU y navegador (WebGPU y WASM).

El modelo resuelve la extracción de características y la generación de embeddings en modalidades múltiples: texto, imagen, audio y vídeo, todo en un único grafo por componente que cualquier programa de ONNX Runtime puede cargar directamente (Python, C++, C# o transformers.js). Su relevancia actual radica en que ofrece alternativas de cuantización con fidelidad medida frente al grafo float32 de referencia, permitiendo desplegar búsqueda semántica y recuperación multimodal en entornos sin GPU dedicada, en NPU o incluso en el navegador.

El repositorio ocupa 7,1 GB porque agrupa todas las precisiones, pero cada variante individual pesa entre 610 MB (mxfp4) y 1.465 MB (fp16). La licencia es Apache 2.0, heredada del modelo base de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (grafo ONNX del modelo base `google/embeddinggemma-2`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8f16 (int8 pesos + fp16), int16 (A16W8), q8 (int8 dinamico), q4f16 (int4 + fp16), mxfp4 (MXFP4, bloques de 32) |
| Idiomas soportados | multilingue (lista de idiomas no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el número de parámetros, los datos de entrenamiento ni el proceso de alineación del modelo base `google/embeddinggemma-2`. Lo que sí documenta la model card es el proceso de conversión: los grafos float32 de referencia (no publicados) sirven de base para generar las variantes cuantizadas, y las que perdían calidad o no aportaban ganancia fueron eliminadas del repositorio.

Las precisiones disponibles son: `fp16` (pesos y cómputo en float16), `q8f16` (pesos int8 con cómputo float16), `int16` (activaciones int16 y pesos int8, esquema A16W8), `q8` (int8 dinámico en pesos y activaciones), `q4f16` (pesos de 4 bits con cómputo float16) y `mxfp4` (pesos MXFP4 en bloques de 32 con una escala compartida, formato OCP Microscaling). La fidelidad se evalúa como la similitud coseno de las salidas frente al grafo float32 sobre entradas reales, con valores entre 0,917 y 1,000.

## Capacidades

- Extracción de características y generación de embeddings para texto, imagen, audio y vídeo (etiquetas `multimodal-embedding`, `image-feature-extraction`, `audio-feature-extraction`, `video-feature-extraction`).
- Recuperación de información y búsqueda semántica, evaluada en `retrieval bitext-fr-en` y `retrieval squad-en`.
- Clasificación zero-shot, evaluada sobre CIFAR-10 y STL-10.
- Soporte multilingüe, aunque el listado concreto de idiomas no está disponible.
- Ejecución en GPU (CUDA y WebGPU), CPU, NPU (WebNN) y navegador (WASM) según la precisión.
- No se documentan capacidades de generación de texto, tool calling ni agentes: es un modelo de embeddings, no un modelo generativo.

## Casos de uso

- Búsqueda semántica multilingüe en backend CPU: usando la variante `q8` (781 MB, ndcg@10 de 99,71 % en bitext-fr-en y 83,83 % en squad-en) puede montarse un índice de recuperación sin GPU, con 27,1 consultas por segundo en un Intel i7-8700K.
- Búsqueda de texto e imagen combinada en navegador: con `q4f16` (629 MB) o `q8f16` (920 MB) vía `onnxruntime-web/webgpu` se puede hacer búsqueda semántica local sobre el corpus del usuario sin enviar datos al servidor.
- Recuperación aumentada (RAG) con filtrado por imagen: el modelo genera embeddings de imagen hasta 94,40 % top-1 en CIFAR-10 en `fp16`/`q8f16`, lo que permite indexar y recuperar contenido visual junto al textual.
- Clasificación zero-shot de catálogo audiovisual: usando los embeddings de audio y vídeo (ndcg@10 de 99,83 % en bitext-fr-en) se pueden etiquetar fragmentos sin entrenamiento adicional.
- Deduplicación semántica en pipelines de ingesta: con `q8f16` en GPU (1.384,6 consultas/s en RTX 4070 Ti) se pueden procesar lotes grandes para detectar documentos o imágenes casi idénticos.
- Despliegue en dispositivo sin GPU: la variante `int16` está orientada a NPU, CPU y WASM, adecuada para portátiles, Raspberry Pi o móviles con WebNN.
- Servicio de embeddings de baja latencia en GPUs que calculan FP4: la variante `mxfp4` (610 MB) está pensada para hardware con soporte nativo de FP4, aunque en la máquina de pruebas no se pudo medir velocidad ni memoria.

## Benchmarks y rendimiento

Resultados documentados en la model card (NVIDIA RTX 4070 Ti de 12 GB con CUDA y Intel i7-8700K, ONNX Runtime 1.29):

| Precision | Tamano | Calidad | Fidelidad vs fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.465 MB | bitext-fr-en ndcg@10 99,83 % · squad-en ndcg@10 85,87 % · CIFAR-10 top-1 94,40 % · STL-10 top-1 98,20 % | 1,000 | 1.720,9 queries/s (GPU) | 2.611 MB |
| q8f16 | 920 MB | bitext-fr-en 99,83 % · squad-en 86,20 % · CIFAR-10 94,40 % · STL-10 98,20 % | 0,999 | 1.384,6 queries/s (GPU) | 2.061 MB |
| int16 | 1.187 MB | bitext-fr-en 99,83 % · squad-en 86,14 % · CIFAR-10 94,40 % · STL-10 98,20 % | 0,999 | no disponible | no disponible |
| q8 | 781 MB | bitext-fr-en 99,71 % · squad-en 83,83 % · CIFAR-10 93,20 % · STL-10 96,40 % | 0,988 | 27,1 queries/s (CPU) | 1.430 MB |
| q4f16 | 629 MB | bitext-fr-en 99,88 % · squad-en 85,45 % · CIFAR-10 94,00 % · STL-10 98,20 % | 0,959 | 1.031,6 queries/s (GPU) | 1.713 MB |
| mxfp4 | 610 MB | bitext-fr-en 99,88 % · squad-en 84,85 % · CIFAR-10 93,20 % · STL-10 97,80 % | 0,917 | no disponible | no disponible |

La memoria indicada corresponde al consumo del proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo. Las variantes `int16` y `mxfp4` no tienen datos propios de velocidad ni memoria.

## Requisitos de hardware

- VRAM estimada: entre 610 MB y 1.465 MB de pesos por variante; el proceso completo de inferencia en carga ligera consume entre 1.430 MB y 2.611 MB según la precisión.
- GPU probada: NVIDIA RTX 4070 Ti de 12 GB con CUDA. Cualquier GPU con más de 3 GB será suficiente para las variantes fp16, q8f16 y q4f16.
- En GPU consumer: cabe en tarjetas de gama media (p. ej. RTX 3060 de 12 GB, RTX 4060 de 8 GB) y en GPUs integradas con cuantización q8.
- CPU: la variante `q8` está pensada para CPU y WASM; el `int16` está diseñado para NPU, CPU y WASM con orientación WebNN.
- Navegador: WebGPU requiere `onnxruntime-web/webgpu` 1.30 o posterior (el import antiguo no carga `q8f16` y produce salidas incorrectas en algunos grafos `fp16`); WASM funciona desde ambas importaciones.
- Despliegue: ONNX Runtime (Python, C++, C#, transformers.js), con providers CUDA, WebGPU, WebNN, WASM y TensorRT (para mxfp4).
- Latencia y throughput: hasta 1.720,9 queries/s en GPU con `fp16` y 27,1 queries/s en CPU con `q8`, medidos en la RTX 4070 Ti y el i7-8700K.

## Comparativa con modelos similares

| Modelo | Tamaño | Modalidades | Cuantizaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/embeddinggemma-2-ONNX | 610–1.465 MB por variante | texto, imagen, audio, vídeo | fp16, q8f16, int16, q8, q4f16, mxfp4 | Apache 2.0 | Hugging Face |
| google/embeddinggemma-2 (base) | no disponible | texto, imagen, audio, vídeo | no disponible | Apache 2.0 | Hugging Face |
| Otras conversiones ONNX de modelos de embeddings multilingües | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias

- El modelo es exclusivamente de embeddings: no genera texto ni admite tool calling ni razonamiento multi-paso.
- La lista de idiomas soportados no está publicada, pese a declararse como multilingüe.
- El repositorio pesa 7,1 GB en total; descargar la variante deseada requiere filtrar los archivos, no clonar el repo completo.
- Los grafos float32 de referencia no están publicados, por lo que la fidelidad solo puede verificarse de forma indirecta.
- La variante `mxfp4` requiere hardware con kernels FP4; en ONNX Runtime 1.29 no había kernel disponible en la máquina de pruebas, y su calidad se midió decodificando los pesos a float16.
- La variante `int16` usa un esquema A16W8 cuya compatibilidad con todos los backends no está detallada.
- Uso de WebGPU: es obligatorio `onnxruntime-web/webgpu` 1.30 o posterior; la importación genérica de `onnxruntime-web` produce resultados incorrectos en algunos grafos fp16.
- Riesgo de sesgos y alucinación: no evaluados en la model card; al ser un modelo de recuperación, errores en el embedding se traducen en resultados irrelevantes para el usuario.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, aunque se recomienda revisar los términos del repositorio `google/embeddinggemma-2` por si el modelo base añade condiciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/embeddinggemma-2-ONNX
- Modelo base: https://huggingface.co/google/embeddinggemma-2
