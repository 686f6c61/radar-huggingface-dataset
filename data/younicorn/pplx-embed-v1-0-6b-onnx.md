# Younicorn/pplx-embed-v1-0.6b-ONNX

## Resumen

pplx-embed-v1-0.6b-ONNX es una distribucion en formato ONNX del modelo de embeddings `perplexity-ai/pplx-embed-v1-0.6b`, publicado por el usuario Younicorn. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion y cuantizacion del modelo base de Perplexity AI a grafos ONNX con multiples precisiones, pensada para su despliegue en ONNX Runtime desde Python, C++, C#, transformers.js o WebGPU. El repositorio empaqueta todas las precisiones en un unico paquete de 5,3 GB.

El modelo base es un encoder bidireccional de aproximadamente 0,6 mil millones de parametros, derivado de la familia Qwen3 segun la etiqueta `bidirectional_pplx_qwen3`, especializado en generacion de embeddings para tareas de recuperacion (retrieval) y similitud semantica. La contribucion de esta ficha es la matriz de precisiones: fp16, fp8, int16, int8, q4, q4f16, q8 y una variante propietaria `yd-q4sf16` (Youni Dynamic), con tamanos que van de 382 MB a 1.201 MB.

Es relevante para desarrolladores que necesitan integrar un modelo de embeddings en produccion sin dependencia de PyTorch, con opciones que caben en GPU de consumo, CPU, NPU y navegador. La licencia MIT del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional (encoder), etiqueta `bidirectional_pplx_qwen3` |
| Parametros totales | aproximadamente 0,6 mil millones (segun nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatico), q4 (pesos 4 bits, computo fp32), q4f16 (pesos 4 bits, computo fp16), q8 (int8 dinamico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media, computo fp16) |
| Idiomas soportados | no disponible (los benchmarks incluidos cubren retrieval fr-en y en) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura del modelo base corresponde a un transformer bidireccional de la familia Qwen3, segun la etiqueta `bidirectional_pplx_qwen3` asociada al repositorio. Se trata de un encoder de embeddings, no de un modelo generativo: produce representaciones vectoriales para tareas de similitud y recuperacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en la conversion a ONNX y en la estrategia de cuantizacion. Cada componente del modelo se distribuye como un grafo independiente con nombre `onnx/{componente}_{precision}.onnx` y pesos externos adyacentes. La variante `yd-q4sf16` (Youni Dynamic) aplica 4,5 bits de media con computo en float16, y la model card indica que las variantes que perdian calidad fueron eliminadas en lugar de publicarse. Los grafos float32 de referencia no se publican.

## Capacidades

- Generacion de embeddings de texto para recuperacion (retrieval) y similitud semantica.
- Busqueda semantica bilingue: los benchmarks incluidos miden retrieval en pares fr-en y en `squad-en`.
- Ejecucion en multiples backends via ONNX Runtime: Python, C++, C#, transformers.js y WebGPU.
- Despliegue en GPU, CPU, NPU y navegador segun la precision elegida.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica (es un encoder, no un modelo generativo).
- Capacidades multilingues: no confirmadas mas alla de los pares fr-en y en evaluados.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Busqueda semantica en produccion sin PyTorch: los grafos ONNX se cargan directamente en ONNX Runtime, lo que elimina la dependencia del ecosistema PyTorch y simplifica el despliegue en servicios C++, C# o Node.js.
- Recuperacion aumentada (RAG) en aplicaciones web: la variante `yd-q4sf16` (382 MB) y `q4f16` (568 MB) pueden ejecutarse en WebGPU, permitiendo calcular embeddings en el navegador del cliente sin enviar texto a un servidor.
- Indexacion masiva en CPU: las variantes `q4` (874 MB) y `q8` (614 MB) estan pensadas para CPU, adecuadas para pipelines de indexacion por lotes donde no hay GPU disponible.
- Servicio de embeddings de baja latencia en GPU de consumo: `fp16` alcanza 1.646,4 items/s con 2.305 MB de VRAM en una RTX 4070 Ti, suficiente para atender consultas concurrentes en una sola tarjeta.
- Despliegue en dispositivos edge con NPU: las variantes `int16` e `int8` estan orientadas a NPU y TensorRT, utiles en entornos con aceleradores dedicados de bajo consumo.
- Deduplicacion y clustering de documentos: al ser un encoder de similitud, permite agrupar documentos por cercania vectorial en pipelines de curacion de datos o moderacion de contenido.
- Busqueda bilingue frances-ingles: los benchmarks de retrieval fr-en (ndcg10 entre 99,67 % y 100,00 %) respaldan su uso en sistemas de busqueda que cruzan ambos idiomas.

## Benchmarks y rendimiento

Los datos publicados miden calidad de recuperacion y fidelidad respecto al grafo float32. No se han publicado resultados en benchmarks estandar como MMLU o HumanEval, que no aplican a un modelo de embeddings.

| Precision | Tamano | Ejecuta en | Retrieval bitext-fr-en (ndcg10) | Retrieval squad-en (ndcg10) | Velocidad | VRAM |
|---|---|---|---|---|---|---|
| fp16 | 1.201 MB | GPU, WebGPU | 99,88 % | 89,40 % | 1.646,4 items/s | 2.305 MB |
| fp8 | 606 MB | CUDA, TensorRT | 100,00 % | 89,25 % | no disponible | no disponible |
| int16 | 1.082 MB | NPU | 100,00 % | 89,26 % | no disponible | no disponible |
| int8 | 1.082 MB | NPU, TensorRT, CPU | 99,67 % | 89,06 % | no disponible | no disponible |
| q4 | 874 MB | CPU | 99,88 % | 89,07 % | no disponible | no disponible |
| q4f16 | 568 MB | GPU, WebGPU | 100,00 % | 89,73 % | 1.564,3 items/s | 1.703 MB |
| q8 | 614 MB | CPU | 99,83 % | 88,99 % | no disponible | no disponible |
| yd-q4sf16 | 382 MB | GPU, CPU, wasm | 100,00 % | 89,27 % | 1.816,9 items/s | 1.543 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones exclusivas de CPU. La velocidad y la VRAM solo se publican donde fueron medidas en las condiciones propias de cada precision.

## Requisitos de hardware

- VRAM de inferencia: entre 1.543 MB (`yd-q4sf16`) y 2.305 MB (`fp16`) medidos en RTX 4070 Ti.
- GPU recomendadas: cualquier GPU con al menos 3 GB de VRAM libre; la RTX 4070 Ti es la referencia medida. Para `fp8` se requiere hardware FP8 (TensorRT); para `int16` e `int8`, NPU o TensorRT.
- GPU de consumo: si, cabe holgadamente en tarjetas de 8 GB o mas (RTX 3060, 4060, 4070, etc.) en todas las precisiones.
- CPU: `q4`, `q8` y `yd-q4sf16` estan orientadas a CPU; `yd-q4sf16` tambien funciona en wasm.
- Navegador: `fp16`, `q4f16` y `yd-q4sf16` soportan WebGPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT para `fp8` e `int8`.
- Latencia y throughput: 1.816,9 items/s con `yd-q4sf16`, 1.646,4 items/s con `fp16` y 1.564,3 items/s con `q4f16` en la configuracion medida.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Contexto | Notas |
|---|---|---|---|---|---|
| pplx-embed-v1-0.6b-ONNX (esta ficha) | ~0,6 B | ONNX multi-precision | MIT | no disponible | Conversion cuantizada del modelo de Perplexity |
| perplexity-ai/pplx-embed-v1-0.6b | ~0,6 B | safetensors (presumiblemente) | MIT | no disponible | Modelo base original en PyTorch |
| Alternativas de embeddings de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Es un encoder de embeddings: no genera texto ni soporta razonamiento, tool calling ni agentes.
- No se han publicado datos sobre sesgos, idiomas soportados mas alla de fr-en y en, ni evaluaciones de robustez.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la calidad de recuperacion depende del dominio; los ndcg10 de `squad-en` (en torno al 89 %) indican margen de error en recuperacion.
- La longitud de contexto no esta documentada; textos largos pueden requerir truncado o fragmentacion.
- La licencia MIT del modelo base se mantiene, pero conviene verificar las condiciones del modelo original de Perplexity antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion comunitaria.
- Los grafos float32 de referencia no se publican, lo que dificulta reproducir la fidelidad declarada.
- El autor del repositorio (Younicorn) no es el desarrollador original del modelo; la calidad de la conversion depende de terceros.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/pplx-embed-v1-0.6b-ONNX
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v1-0.6b
- ONNX Runtime: https://onnxruntime.ai/
- Documentacion de transformers.js: https://huggingface.co/docs/transformers.js
