# Younicorn/gte-modernbert-base-ONNX

## Resumen

gte-modernbert-base-ONNX es una distribucion en formato ONNX del modelo de embeddings de texto Alibaba-NLP/gte-modernbert-base, publicada por el usuario Younicorn. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion del modelo original de Alibaba a grafos ONNX en multiples precisiones, empaquetados en un unico repositorio. El objetivo es facilitar el despliegue del modelo de embeddings en entornos de inferencia heterogeneos (GPU, CPU, WebGPU, NPU) con un solo artefacto descargable.

El modelo base, gte-modernbert-base, es un encoder de la familia ModernBERT orientado a la generacion de embeddings (retrieval, similitud semantica, clasificacion), con una longitud de contexto larga propia de la arquitectura ModernBERT. Esta conversion ONNX conserva la funcionalidad de embedding y anade variantes cuantizadas (fp16, fp8, int16, q8f16, yd-q8mf16) con metricas de calidad y rendimiento medidas sobre una RTX 4070 Ti.

La relevancia de esta publicacion es practica: permite ejecutar el modelo de embeddings original en runtimes ONNX Runtime (Python, C++, C#, transformers.js) sin necesidad de PyTorch, y ofrece precisiones alternativas con perdidas de calidad minimas segun las metricas de retrieval reportadas por el autor. La licencia es apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), exportado a ONNX |
| Parametros totales | no disponible (modelo base "base"; el repo pesa 1.1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8f16, yd-q8mf16 (Youni Dynamic, 8.4 bits de media) |
| Idiomas soportados | no disponible (las metricas de retrieval incluyen bitext-fr-en y squad-en) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafos `onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es gte-modernbert-base de Alibaba-NLP, un encoder basado en la arquitectura ModernBERT. ModernBERT es una evolucion del transformer encoder clasico de BERT que incorpora mejoras como attention con rotatory positional embeddings (RoPE), alternancia de capas de attention global y local, y kernels optimizados, orientada a contextos mas largos y mayor eficiencia que BERT original. El modelo se utiliza para producir embeddings de frases y documentos.

Esta publicacion concreta no entrena ni afina el modelo: exporta los pesos del modelo base a grafos ONNX en varias precisiones. El autor indica que los grafos float32 son la referencia a partir de la cual se construyen las demas variantes y que no se publican. Las variantes que perdian calidad fueron descartadas y no se listan. No se proporcionan datos sobre el dataset de entrenamiento original, numero de tokens ni si hubo RLHF/DPO, ya que esa informacion corresponde al modelo base y no se incluye aqui.

## Capacidades

- Generacion de embeddings de texto para retrieval y similitud semantica (el modelo base es un modelo de embeddings, no generativo).
- Busqueda semantica y recuperacion de documentos: las metricas reportadas son ndcg10 sobre bitext-fr-en y squad-en.
- Ejecucion en multiples backends via ONNX Runtime: Python, C++, C#, transformers.js.
- Despliegue en GPU (CUDA), WebGPU, CPU, wasm y NPU segun la precision elegida.
- Capacidades multilingues: no confirmadas explicitamente; las metricas incluyen un par frances-ingles.
- No se documentan tool calling, agentes, vision ni audio (no aplica a un encoder de embeddings).

## Casos de uso

- Busqueda semantica en produccion: usar los grafos ONNX con ONNX Runtime para indexar y consultar un corpus documental, generando embeddings de consulta y de documento y calculando similitud coseno. La variante q8f16 o yd-q8mf16 reduce el peso del modelo a ~166-195 MB con ndcg10 practicamente identico al fp16.
- Recuperacion aumentada (RAG): integrar el modelo como componente de embedding en un pipeline RAG, ejecutandolo en CPU o GPU segun la carga, sin dependencia de PyTorch.
- Inferencia en el navegador: emplear la variante q8f16 (compatible con wasm/WebGPU) para busqueda semantica del lado del cliente con transformers.js.
- Deduplicacion y clustering de textos: calcular embeddings de grandes volumenes de registros y agrupar por similitud; el throughput medido (hasta ~3851 items/s en fp16 sobre RTX 4070 Ti) permite procesar lotes grandes.
- Clasificacion y filtrado semantico: usar los embeddings como features para un clasificador ligero en tareas de moderacion o enrutamiento de tickets.
- Despliegue en hardware heterogeneo: elegir int16 para NPU o fp8 para CUDA/TensorRT en entornos donde el hardware impone restricciones de precision, manteniendo la calidad de retrieval reportada.
- Servicio de embeddings de baja latencia en edge: la variante yd-q8mf16 (166 MB) cabe en dispositivos con memoria limitada y mantiene ndcg10 de 94.68 % en bitext-fr-en.

## Benchmarks y rendimiento

Metricas reportadas por el autor sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29. La calidad se mide como ndcg10 (mayor es mejor).

| Precision | Tamano | Calidad bitext-fr-en (ndcg10) | Calidad squad-en (ndcg10) | Velocidad (items/s) | VRAM |
|---|---|---|---|---|---|
| fp16 | 299 MB | 94.67 % | 89.12 % | 3851.0 | 985 MB |
| fp8 | 150 MB | 93.65 % | 88.99 % | no medida | no medida |
| int16 | 267 MB | 94.37 % | 88.81 % | no medida | no medida |
| q8f16 | 195 MB | 94.67 % | 88.95 % | 3352.7 | 843 MB |
| yd-q8mf16 | 166 MB | 94.68 % | 89.00 % | 3674.7 | 896 MB |

No se han publicado resultados de benchmarks del modelo base frente a modelos comparables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 843 MB (q8f16) y 985 MB (fp16) medidas en RTX 4070 Ti; el resto de precisiones no tienen VRAM medida.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre para las variantes medidas; el autor uso una RTX 4070 Ti (12 GB).
- Cabe en GPU de consumo: si, con margen amplio dado el bajo consumo de memoria (menos de 1 GB en las variantes medidas).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js) en CUDA, WebGPU, CPU, wasm y NPU segun la precision. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder ONNX de este tipo).
- Latencia y throughput: hasta 3851.0 items/s en fp16, 3674.7 items/s en yd-q8mf16 y 3352.7 items/s en q8f16 sobre RTX 4070 Ti. No se reportan latencias individuales ni cifras para fp8 e int16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gte-modernbert-base-ONNX (esta ficha) | no disponible (base) | no disponible | ONNX multi-precision | apache-2.0 | Hugging Face |
| Alibaba-NLP/gte-modernbert-base | no disponible (base) | no disponible | safetensors/PyTorch | apache-2.0 | Hugging Face |
| Otras alternativas de embeddings | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, razonamiento, codigo ni respuestas conversacionales.
- No se documentan sesgos del modelo base en esta publicacion; deben evaluarse a partir de la model card de Alibaba-NLP/gte-modernbert-base.
- Riesgo de alucinacion no aplica en el sentido generativo, pero los embeddings pueden producir similitudes erroneas en dominios fuera de distribucion.
- Cobertura idiomatica no confirmada: solo se reportan metricas en frances-ingles e ingles.
- Longitud de contexto no indicada en esta ficha; debe consultarse la model card del modelo base.
- Las cifras de velocidad y VRAM solo estan medidas para fp16, q8f16 y yd-q8mf16 en una RTX 4070 Ti; no son extrapolables a otro hardware.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria de los artefactos publicados.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la comparacion de fidelidad directamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/gte-modernbert-base-ONNX
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-modernbert-base
