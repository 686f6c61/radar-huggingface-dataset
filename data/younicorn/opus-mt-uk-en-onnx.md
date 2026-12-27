# Younicorn/opus-mt-uk-en-ONNX

## Resumen

`Younicorn/opus-mt-uk-en-ONNX` es una coleccion de grafos ONNX cuantizados del modelo de traduccion automatica `Helsinki-NLP/opus-mt-uk-en`, desarrollado por el usuario Younicorn a partir del modelo original de Helsinki-NLP. Resuelve la traduccion de ucraniano (`uk`) a ingles (`en`) en entornos donde no se puede ejecutar PyTorch: servidores sin GPU, navegadores web, dispositivos con NPU o aplicaciones de escritorio.

El paquete reune varias precisiones en un unico repositorio (FP16, FP8, INT16, INT8, Q8, `yd-q4sf16` y MXFP4), lo que permite elegir el equilibrio entre tamano, velocidad y fidelidad numerica respecto al grafo en float32. El modelo subyacente es una red neuronal de tipo Marian (transformer encoder-decoder) entrenada originalmente para traduccion; el repositorio ocupa 2,3 GB e incluye pesos externos en archivos `*.onnx_data`.

Es relevante porque ofrece una via de despliegue portable y de bajo consumo para una tarea concreta de traduccion, con opciones de 109 MB (Q8) hasta 451 MB (INT16), y compatibilidad con ONNX Runtime en Python, C++, C#, `transformers.js`, WebGPU y WASM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16, FP8 E4M3 (W8A8), INT16 (A16W8), INT8 estatico (W8A8), Q8 (int8 dinamico), `yd-q4sf16` (4,5 bits de media, computo FP16), MXFP4 (floats de 4 bits en bloques de 32) |
| Idiomas soportados | ucraniano (`uk`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es `Helsinki-NLP/opus-mt-uk-en`, perteneciente a la familia OPUS-MT de Helsinki-NLP. Se trata de una arquitectura transformer encoder-decoder de tipo Marian, orientada a traduccion automatica neuronal y entrenada sobre corpus paralelos del proyecto OPUS. No se dispone de informacion detallada sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

El repositorio de Younicorn no reentrena el modelo: convierte el modelo original a grafos ONNX y genera variantes cuantizadas, cada una con su fichero `onnx/{componente}_{precision}.onnx` y sus pesos externos. Las precisiones publicadas son las que mantuvieron la calidad o aportaron alguna ventaja; las variantes que perdieron calidad o no aportaron nada fueron eliminadas. El grafo float32 es la referencia y no se publica. La decodificacion usa un decoder fusionado o su par dividido, no ambos a la vez.

## Capacidades

- Traduccion automatica de ucraniano a ingles, tarea principal del modelo (`pipeline_tag: translation`).
- Ejecucion en ONNX Runtime desde Python, C++, C# y `transformers.js`.
- Compatibilidad con GPU (CUDA), CPU, NPU, WebNN, WASM y WebGPU (requiere `onnxruntime-web` 1.30 o superior para WebGPU).
- Seleccion de precision segun el entorno: FP16 para GPU/CPU/WebGPU/WASM, FP8 y MXFP4 para TensorRT/CUDA, INT8 e INT16 para NPU/CPU/WebNN/WASM, Q8 para CPU/WASM.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo "thinking".

## Casos de uso

- Traduccion de documentacion tecnica ucraniana a ingles en un pipeline de CI: usar la variante FP16 o `yd-q4sf16` en ONNX Runtime sobre CPU o GPU para traducir ficheros Markdown y paginas de manuales antes de publicarlos.
- Extension de navegador para traduccion in situ: desplegar la variante Q8 (109 MB) o `int8` con `onnxruntime-web`/WASM para traducir fragmentos de texto ucraniano sin enviar datos a un servidor externo.
- Atencion al cliente en un servicio multilingue: integrar el grafo `int8` o `fp16` en un backend C++ o C# que traduzca mensajes entrantes de usuarios ucranianos a ingles para su clasificacion o enrutado posterior.
- Subtitulado y transcripcion: traducir segmentos de audio transcritos en ucraniano a ingles en una aplicacion de escritorio con ONNX Runtime, aprovechando la baja huella de memoria (336 MB en Q8, 756 MB en `int8`).
- Procesamiento por lotes de corpus: en un servidor con GPU, usar FP16 (37,6 ejecuciones/s en RTX 4070 Ti) para traducir grandes volumenes de texto ucraniano en tareas de analisis o indexacion.
- Despliegue en dispositivos edge o NPU: emplear la variante `int16` (A16W8, 451 MB, fidelidad 1,000) en plataformas con aceleracion NPU o WebNN para traduccion local sin conexion.
- Investigacion y evaluacion de cuantizacion: comparar fidelidades (FP16 1,000, FP8 0,998, Q8 0,995, `yd-q4sf16` 0,993, INT8 0,989, MXFP4 0,980) en un caso real de traduccion para estudiar el impacto de cada esquema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de traduccion (BLEU, chrF, MMLU, etc.) en la informacion disponible. La model card si incluye mediciones de fidelidad numerica, velocidad y memoria por precision, tomadas en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 216 MB | GPU, CPU, WebGPU, WASM | 1,000 | 37,6 ejecuciones/s (GPU) | 1.445 MB |
| `fp8` | 167 MB | TensorRT, CUDA | 0,998 | no disponible | no disponible |
| `int16` | 451 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| `int8` | 450 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,989 | 21,1 ejecuciones/s (CPU) | 756 MB |
| `q8` | 109 MB | CPU, WASM | 0,995 | 8,9 ejecuciones/s | 336 MB |
| `yd-q4sf16` | 159 MB | GPU, CPU, WASM | 0,993 | 33,3 ejecuciones/s (GPU) | 989 MB |
| `mxfp4` | 152 MB | TensorRT, CPU | 0,980 | no disponible | no disponible |

Notas de la model card: la fidelidad es la similitud coseno de las salidas frente al grafo float32 en entradas reales (1 = identico); la memoria corresponde al proceso en carga ligera; una ejecucion es una llamada de todos los componentes sobre entradas grabadas. MXFP4 no tiene kernel de computo FP4 en ONNX Runtime 1.29, por lo que su calidad se midio decodificando los pesos a float16 y no se reporta velocidad ni memoria.

## Requisitos de hardware

- Memoria: desde 336 MB en Q8 hasta 1.445 MB en FP16 en carga ligera (medido en el proceso con ONNX Runtime 1.29); el pool de memoria por defecto de ONNX Runtime o lotes mayores incrementan el consumo.
- GPU recomendadas: RTX 4070 Ti (12 GB) es la referencia usada para las mediciones; FP8 y MXFP4 estan pensados para TensorRT/CUDA y GPUs que computen FP4 respectivamente.
- CPU: Intel i7-8700K usado como referencia; las variantes INT8, Q8, INT16, FP16 y MXFP4 admiten ejecucion en CPU.
- Cabe holgadamente en GPUs de consumo: con 216 MB (FP16) o 159 MB (`yd-q4sf16`) entra en cualquier GPU de gama baja, integrada o dedicada, e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` con WebGPU (1.30+) o WASM, TensorRT, WebNN.
- Rendimiento medido: 37,6 ejecuciones/s en GPU con FP16, 33,3 con `yd-q4sf16`, 21,1 en CPU con INT8 y 8,9 con Q8.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato / precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-uk-en-ONNX | Marian (ONNX) | uk, en | ONNX; FP16 a MXFP4 | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-uk-en | Marian (PyTorch) | uk, en | PyTorch | Apache 2.0 | Hugging Face |
| Otros OPUS-MT por par de idiomas | Marian | pares especificos | PyTorch (originalmente) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta la direccion ucraniano a ingles; no es un modelo multilingue general.
- No se documentan datos sobre sesgos, dominio de entrenamiento ni cobertura terminologica; el riesgo de alucinacion o traduccion incorrecta en dominios especializados (juridico, medico, tecnico) no esta medido.
- La longitud de contexto no esta especificada y los textos largos pueden requerir segmentacion.
- MXFP4 no puede ejecutarse con kernels FP4 en ONNX Runtime 1.29; en esas condiciones se decodifica a float16, por lo que el rendimiento real en hardware FP4 no esta verificado.
- La variante `fp16` con WebGPU requiere `onnxruntime-web` 1.30 o superior; con el import antiguo de WebGPU algunos grafos FP16 producen salidas incorrectas (segun la model card).
- El repositorio pesa 2,3 GB por incluir todas las precisiones y los pesos externos; conviene descargar solo los ficheros de la variante necesaria.
- El grafo float32 de referencia no se publica, por lo que no es posible reproducir la fidelidad medida sin reconstruirlo.
- El repositorio no registra descargas ni likes, lo que impide valorar su adopcion o mantenimiento continuo.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt-uk-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-uk-en
