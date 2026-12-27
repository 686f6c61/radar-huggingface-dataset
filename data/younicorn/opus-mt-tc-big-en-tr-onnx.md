# Younicorn/opus-mt-tc-big-en-tr-ONNX

## Resumen

`Younicorn/opus-mt-tc-big-en-tr-ONNX` es una conversión a formato ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-tc-big-en-tr`, desarrollado originalmente por el grupo de investigación de la Universidad de Helsinki (Language Technology). Resuelve la tarea de traducción de inglés a turco dentro de la familia OPUS-MT, un conjunto de modelos Marian entrenados sobre corpus paralelos masivos.

Su relevancia radica en que empaqueta el modelo original en un único repositorio con múltiples precisiones (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) y grafos ONNX independientes por componente, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js o navegador) puede cargarlos directamente sin necesidad de framework de deep learning. El autor incluye además métricas de fidelidad, tamaño, velocidad y memoria medidas en un entorno concreto (RTX 4070 Ti de 12 GB e Intel i7-8700K).

El modelo está pensado para despliegues ligeros de traducción en/a y desde inglés, con un tamaño de repositorio de 6,4 GB que agrupa todas las variantes cuantizadas. La arquitectura subyacente es un transformer encoder-decoder de tipo Marian, con licencia cc-by-4.0 heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estático), q8 (int8 dinámico), yd-q4sf16 (4,5 bits medios, cómputo fp16), mxfp4 (floats de 4 bits en bloques de 32) |
| Idiomas soportados | inglés (en), turco (tr) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`); grafos por componente `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de la familia Marian, arquitectura estándar de los modelos OPUS-MT de Helsinki-NLP, especializada en traducción automática neuronal. El repositorio de `Younicorn` no contiene un modelo nuevo: es una conversión del modelo base `Helsinki-NLP/opus-mt-tc-big-en-tr` a grafos ONNX, separando los componentes (encoder y decoder, con opción de decoder fusionado o dividido) y generando distintas precisiones como ficheros independientes con pesos externos.

El autor indica que las variantes que perdían calidad o no aportaban nada fueron eliminadas y que los grafos float32 son la referencia de la que se construyen las demás, pero no se publican. La model card no detalla datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) del modelo original, por lo que esos datos no están disponibles en la información proporcionada.

La calidad de cada precisión se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico), con resultados muy altos (entre 0,990 y 1,000 según variante). La cuantización `yd-q4sf16` ("Youni Dynamic") usa 4,5 bits de media con cómputo en float16, y `mxfp4` almacena pesos en floats de 4 bits con escala compartida por bloques de 32 (OCP Microscaling), pensado para GPUs con cómputo FP4.

## Capacidades

- Traducción automática de inglés a turco.
- Inferencia en múltiples precisiones con/sin pérdida prácticamente despreciable respecto al float32 de referencia.
- Ejecución en ONNX Runtime: GPU con CUDA, TensorRT, NPU, CPU, WebGPU y WASM.
- Despliegue en navegador mediante `onnxruntime-web` 1.30 o superior (WebGPU) o WASM.
- Compatible con `transformers.js` para ejecución en JavaScript.
- Pesos con cuantizaciones para entornos edge/NPU (int16, int8) y para GPU de bajo consumo (fp16, yd-q4sf16).
- Soporte para GPUs con cómputo de FP4 vía la variante mxfp4 (requiere kernels compatibles, no presentes en ONNX Runtime 1.29).
- Soporte de tool calling, agentes, visión o razonamiento multi-paso: no disponible (el modelo es un traductor puro, no un LLM generalista).

## Casos de uso

- Traducción en tiempo real en aplicaciones web en el navegador: las variantes q8, int8 y fp16 se ejecutan con `onnxruntime-web` (WASM o WebGPU), lo que permite traducir texto del inglés al turco sin backend, útil en aplicaciones cliente-side que priorizan privacidad.
- Servicio de traducción en producción con inferencia en GPU: la variante fp16 rinde 39,1 ejecuciones por segundo con 2.383 MB de memoria en una RTX 4070 Ti, por lo que encaja en un microservicio web con requisitos moderados de latencia.
- Procesado por lotes en CPU: la variante int8 ofrece 11,0 ejecuciones/s con 1.170 MB de memoria en un i7-8700K, adecuada para pipelines batch de traducción documental sin GPU.
- Despliegue en dispositivos edge o sistemas con NPU: las variantes int16 e int8 están orientadas a NPU, WebNN y WASM para entornos integrados.
- Traducción en aplicaciones de escritorio o móviles con ONNX Runtime nativo (C++/C#): los grafos pueden cargarse directamente sin Python, útil para clientes de escritorio que necesitan un módulo de traducción offline.
- Pipelines mixtos con `transformers.js` en Node.js: la exportación ONNX permite integrar la traducción en servicios JavaScript sin depender de PyTorch en producción.
- Evaluación de cuantizaciones en investigación: el repositorio sirve como banco de pruebas de técnicas de cuantización (int8 estático, q8 dinámico, mxfp4, Youni Dynamic) con datos de fidelidad coseno, tamaño, velocidad y memoria por variante.

## Benchmarks y rendimiento

| Precisión | Tamaño | Plataformas | Fidelidad (coseno vs. fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 708 MB | GPU, CPU, WebGPU, WASM | 1,000 | 39,1 ejec/s (GPU) | 2.383 MB |
| fp8 | 575 MB | TensorRT, CUDA | 0,999 | no medido | no medido |
| int16 | 1.099 MB | NPU, CPU, WebNN, WASM | 1,000 | no medido | no medido |
| int8 | 1.099 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,997 | 11,0 ejec/s (CPU) | 1.170 MB |
| q8 | 355 MB | CPU, WASM | 0,999 | 17,2 ejec/s | 376 MB |
| yd-q4sf16 | 273 MB | GPU, CPU, WASM | 0,996 | 37,9 ejec/s (GPU) | 1.941 MB |
| mxfp4 | 364 MB | TensorRT, CPU | 0,990 | no medido | no medido |

Mediciones realizadas con ONNX Runtime 1.29 en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y en un Intel i7-8700K para las precisiones de CPU. Una "ejecución" es una llamada completa de todos los componentes sobre entradas grabadas. La memoria corresponde a la carga ligera del proceso. Para mxfp4 la fidelidad se midió decodificando los pesos a fp16 porque ONNX Runtime 1.29 no dispone de kernels para 4 bits flotantes en la máquina de prueba. No se han publicado resultados de benchmarks estándar (BLEU, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; la configuración fp16 en GPU consume 2.383 MB de memoria de proceso y yd-q4sf16 1.941 MB, según las mediciones del autor.
- GPUs recomendadas: RTX 4070 Ti (usada en las pruebas), cualquier GPU NVIDIA con CUDA o TensorRT para fp16/fp8/int8; GPUs con cómputo FP4 para mxfp4.
- Cabe holgadamente en GPUs de consumo (12 GB o menos): sí, las variantes fp16 y yd-q4sf16 usan menos de 2,5 GB.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), TensorRT, ONNX Runtime WebGPU/WASM (`onnxruntime-web` 1.30+), transformers.js, WebNN.
- Latencia y throughput: 39,1 ejecuciones/s en GPU (fp16), 37,9 ejecuciones/s en GPU (yd-q4sf16), 17,2 ejecuciones/s en CPU (q8), 11,0 ejecuciones/s en CPU (int8) sobre las máquinas indicadas.
- Nota: para WebGPU en navegador es necesario importar `onnxruntime-web/webgpu`; el import clásico `onnxruntime-web` usa el proveedor WebGPU antiguo y puede producir salidas incorrectas con algunos grafos fp16.

## Comparativa con modelos similares

| Modelo | Tarea | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/opus-mt-tc-big-en-tr-ONNX` | Traducción | en → tr | ONNX (7 precisiones) | cc-by-4.0 | Este repositorio (0 descargas, 0 likes) |
| `Helsinki-NLP/opus-mt-tc-big-en-tr` | Traducción | en → tr | PyTorch | cc-by-4.0 | Modelo base original, ampliamente disponible |
| Otros modelos OPUS-MT de la familia en-tr | Traducción | en → tr | PyTorch / ONNX (según conversión) | cc-by-4.0 en su mayoría | no disponible en la información proporcionada |

No se dispone de datos de modelos competidores externos (NLLB, M2M-100, etc.) en la información proporcionada para una comparativa numérica fiable.

## Limitaciones y advertencias

- El modelo es un traductor en→tr y no un LLM generalista: no soporta tool calling, razonamiento, visión ni tareas fuera de la traducción.
- Alucinación: los modelos de traducción neuronal pueden omitir o alterar contenido sobre todo en textos largos o con dominios técnicos; no hay evaluación BLEU/COMET en la información disponible.
- Sesgos: no documentados por el autor en la model card; heredados de los datos de entrenamiento del modelo base.
- Idioma: solo se han declarado inglés y turco; no hay garantía de cobertura de otros idiomas ni dialectos.
- Licencia: cc-by-4.0 permite uso comercial con atribución; el autor indica que mantiene la licencia del modelo base.
- Restricciones técnicas: la variante mxfp4 no tiene kernels disponibles en ONNX Runtime 1.29 y requiere GPUs con cómputo FP4; los grafos fp16 con el proveedor WebGPU antiguo pueden producir resultados incorrectos en navegador.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; el autor no garantiza mantenimiento futuro.
- Repositorio grande (6,4 GB) por agrupar todas las precisiones; en producción conviene descargar solo la variante necesaria.

## Enlaces

- Repositorio principal: https://huggingface.co/Younicorn/opus-mt-tc-big-en-tr-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-tr
