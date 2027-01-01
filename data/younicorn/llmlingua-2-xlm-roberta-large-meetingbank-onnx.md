# Younicorn/llmlingua-2-xlm-roberta-large-meetingbank-ONNX

## Resumen

`Younicorn/llmlingua-2-xlm-roberta-large-meetingbank-ONNX` es un paquete de grafos ONNX cuantizados del modelo de compresión de prompts `microsoft/llmlingua-2-xlm-roberta-large-meetingbank`, publicado por el usuario Younicorn. No es un modelo generativo nuevo, sino una redistribución optimizada para inferencia en distintos entornos (CPU, GPU, WebGPU y WASM) del modelo base de Microsoft, que realiza una tarea de token-classification para identificar tokens prescindibles en un prompt.

El modelo base se apoya en la arquitectura XLM-RoBERTa large (transformer encoder de tipo masked language model) adaptada a clasificación de tokens, y se utiliza como compresor de prompts: reduce la longitud de las entradas manteniendo la información relevante antes de pasarlas a un LLM. Este es un problema operativo relevante porque reduce coste de inferencia, latencia y uso de contexto en aplicaciones de RAG y agentes.

La contribución de este repositorio es ofrecer todas las precisiones en un único paquete: `fp16`, `fp8`, `int16`, `q8` y una cuantización propia `yd-q4sf16` (4,5 bits de media), con pesos externos (`*.onnx_data`) y ejecución directa desde ONNX Runtime o `onnxruntime-web` 1.30 o superior. El repo ocupa 4,5 GB y acumula 468 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa large (transformer encoder, base de tipo encoder) para token-classification |
| Parametros totales | no disponible (el modelo base XLM-RoBERTa large tiene ~560 M, dato no indicado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8 (int8 dinámico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tarea (pipeline) | token-classification |
| Modelo base | `microsoft/llmlingua-2-xlm-roberta-large-meetingbank` |
| Repositorio | 4,5 GB, 468 descargas |

## Arquitectura y entrenamiento

El modelo base es `microsoft/llmlingua-2-xlm-roberta-large-meetingbank`: un XLM-RoBERTa large forzado a una cabeza de token-classification que asigna a cada token del prompt una etiqueta indicando si debe conservarse o eliminarse en la compresión. El pipeline resultante (LLMLingua-2) suprime tokens de forma conjunta mediante clasificación por token, en lugar de la compresión iterativa con perplejidad del LLMLingua original.

Este repositorio no reentrena el modelo: exporta el grafo a ONNX y aplica cuantizaciones (fp16, fp8, int16, q8 dinámico y `yd-q4sf16` de autor propio). El autor informa de fidelidades de coseno frente al grafo float32 (no publicado) medidas sobre entradas reales:

| Precision | Tamano | Plataformas | Fidelidad frente a fp32 | Calidad (SQuAD-en conservado, %) | Velocidad (RTX 4070 Ti) | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 1.119 MB | GPU, CPU, WebGPU, WASM | 1,000 | 74,00 | 93,1 textos/s | 1.275 MB |
| fp8 | 561 MB | TensorRT, CUDA | 0,996 | 74,50 | 116,7 textos/s | 993 MB |
| int16 | 1.332 MB | NPU, CPU, WebNN, WASM | 1,000 | 74,00 | no disponible | no disponible |
| q8 | 561 MB | CPU, WASM | 0,990 | 75,00 | 3,2 textos/s | 313 MB |
| yd-q4sf16 | 351 MB | GPU, CPU, WebGPU, WASM | 0,984 | 74,00 | 77,3 textos/s | 555 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29. La velocidad de `fp8` es la ganancia frente a `fp16` en TensorRT aplicada a la fila de `fp16`.

## Capacidades

- Clasificación por token para compresión de prompts (selección de tokens a conservar o eliminar).
- Reducción de longitud de contexto en pipelines RAG y agentes antes de llamar al LLM.
- Ejecución en navegador vía `onnxruntime-web` (WebGPU y WASM) con ONNX Runtime 1.30 o superior.
- Ejecución en servidor con ONNX Runtime (Python, C++, C#) y TensorRT/CUDA para `fp8`.
- Soporte en CPU también para las precisiones pensadas para ese entorno (`q8`, `int16`).
- No es un modelo generativo: no produce texto, razonamiento, código ni matemáticas.
- Soporte de tool calling y agentes: no disponible.
- Capacidades multilingües: no disponibles (no se documentan).

## Casos de uso

- Compresión de prompts en pipelines RAG: se pasa el prompt candidato por el modelo ONNX, se eliminan los tokens etiquetados como prescindibles y se envía el resultado comprimido al LLM, reduciendo tokens consumidos y latencia; es adecuado porque conserva ~74 % de contenido en SQuAD-en según el autor.
- Atención al cliente automatizada: comprimir prompts compuestos por historial de conversación e instrucciones antes de invocar al modelo generativo, lo que reduce coste por turno.
- Ejecución en navegador: utilizar `fp16` o `yd-q4sf16` con `onnxruntime-web/webgpu` (1.30+) en aplicaciones web con on-device compresión de prompts; WASM cubre entornos sin WebGPU.
- Despliegue en servidor con Estado Asistido de GPU: usar `fp8` en TensorRT/CUDA para ~116 textos/s en una RTX 4070 Ti con 993 MB de memoria, adecuado para servicios de compresión de alta concurrencia.
- Automatización en aplicaciones de escritorio y CLI: proceso de compresión de prompts dentro de scripts en Python o C# mediante ONNX Runtime, usando `q8` en CPU (313 MB, ~3,2 textos/s) para entornos sin GPU.
- Integración en pipelines de CI/CD y preprocesado de evaluación: reducir el tamaño de los prompts de test para disminuir coste de evaluación de modelos LLM, con fidelidad >0,98 frente a fp32 en las cuantizaciones disponibles.
- Edge y dispositivos NPU: la precisión `int16` (A16W8) está orientada a NPU, CPU, WebNN y WASM, útil en equipos sin aceleración CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta calidad (porcentaje de conservación en prompt compression, SQuAD-en), fidelidad de coseno frente al grafo float32, velocidad (textos/s) y memoria del proceso.

## Requisitos de hardware

- Memoria del proceso: 313 MB (`q8`), 555 MB (`yd-q4sf16`), 993 MB (`fp8`), 1.275 MB (`fp16`), según mediciones del autor en carga ligera.
- Requisitos para grafos de mayor precisión: la cuantización está orientada a diferentes backends, `fp8` solo en TensorRT/CUDA; `int16` en NPU/CPU/WebNN/WASM; `q8` en CPU/WASM; `fp16` y `yd-q4sf16` en GPU, CPU, WebGPU y WASM.
- GPU recomendadas: no se indica una lista explícita; las mediciones se hicieron en una NVIDIA RTX 4070 Ti (12 GB) para GPU y un Intel i7-8700K para CPU.
- Cabe en GPU de consumo: sí, todas las precisiones producen grafos de entre 351 MB y 1,3 GB, compatibles con GPUs de 8 GB o inferiores bajo ONNX Runtime.
- Opciones de despliegue: ONNX Runtime en Python, C++ y C#; TensorRT y CUDA para `fp8`; `onnxruntime-web` 1.30 o superior (WebGPU o WASM) en navegador.
- Latencia y throughput: 93,1 textos/s (`fp16`, GPU), 77,3 textos/s (`yd-q4sf16`, GPU), 116,7 textos/s (`fp8` con TensorRT, estimado sobre la ganancia frente a `fp16`), 3,2 textos/s (`q8`, CPU). No hay cifras de latencia por debajo del lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisiones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (ONNX) | no disponible | no disponible | fp16, fp8, int16, q8, yd-q4sf16 | MIT | HF, ONNX Runtime, navegador |
| `microsoft/llmlingua-2-xlm-roberta-large-meetingbank` | no disponible (XLM-RoBERTa large, ~560 M) | no disponible | safetensors en punto flotante | MIT | HF, transformers |
| `microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank` | no disponible | no disponible | safetensors en punto flotante | MIT | HF, transformers |

No se dispone en la información proporcionada de comparativas oficiales de calidad entre estos modelos ni de alternativas adicionales.

## Limitaciones y advertencias

- El repositorio solo redistribuye los grafos ONNX cuantizados: no se documentan los parámetros exactos del modelo base ni la metodología de entrenamiento original.
- El grafo float32 de referencia no se publica, por lo que cualquier verificación de fidelidad debe basarse en las cifras del autor.
- El rendimiento de `fp8` se mide como ganancia frente a `fp16` en TensorRT y puede variar en otros entornos.
- `yd-q4sf16` tiene pérdida de fidelidad frente a fp32 (0,984) y puede perder calidad en dominios alejados de SQuAD-en.
- WebGPU: las capas de 8 bits (`yd-q4sf16`) no cargan con la versión antigua del proveedor de WebGPU; se requiere `onnxruntime-web/webgpu` 1.30 o superior. Algunos grafos `fp16` pueden dar salidas incorrectas con el proveedor antiguo.
- No hay información sobre sesgos, cobertura de idiomas ni comportamiento en prompts fuera de inglés.
- La licencia MIT se hereda del modelo base de Microsoft; el autor no añade restricciones adicionales documentadas.
- El repositorio ocupa 4,5 GB, lo que puede ser inapropiado para entornos con límites de almacenamiento o descarga.
- El pipeline es token-classification, no generación: no debe usarse como sustituto de un LLM generativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/llmlingua-2-xlm-roberta-large-meetingbank-ONNX
- Modelo base: https://huggingface.co/microsoft/llmlingua-2-xlm-roberta-large-meetingbank
- Repositorio LLMLingua (GitHub): https://github.com/microsoft/LLMLingua
- ONNX Runtime (runtime compatible): https://onnxruntime.ai/
- `onnxruntime-web` (WebGPU y WASM): https://www.npmjs.com/package/onnxruntime-web
