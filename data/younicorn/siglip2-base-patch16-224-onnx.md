# Younicorn/siglip2-base-patch16-224-ONNX

## Resumen

Repositorio de grafos ONNX cuantizados del modelo SigLIP 2 base (patch 16, resolucion 224) de Google, publicado por el usuario Younicorn. SigLIP 2 es una familia de modelos de vision-lenguaje de tipo contrastivo (variante mejorada de CLIP) disenada para tareas de clasificacion de imagenes zero-shot, recuperacion texto-imagen y alineamiento multimodal. Este repositorio no contiene un modelo nuevo, sino conversiones a ONNX del checkpoint original `google/siglip2-base-patch16-224` en siete precisiones distintas, desde fp16 hasta 4 bits.

El valor practico del repositorio esta en la portabilidad: los grafos ONNX permiten ejecutar el modelo con ONNX Runtime en Python, C++, C#, WebGPU y WASM (navegador), sin depender de PyTorch. Incluye una precision dinamica propia (`yd-q4mf16`, 4,85 bits de media) que reduce el tamano a 256 MB manteniendo una fidelidad de 0,980 respecto al grafo float32 de referencia. El repositorio ocupa 6,1 GB porque agrupa todas las variantes en un unico lugar.

La relevancia actual radica en que SigLIP 2 mejora a CLIP y SigLIP originales en clasificacion zero-shot y localizacion, y estas conversiones facilitan su despliegue en entornos de produccion con restricciones de memoria o en el navegador. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) contrastivo texto-imagen, variante SigLIP 2 |
| Parametros totales | no disponible (variante "base"; el repo no declara el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; no es un LLM generativo) |
| Tipos de cuantizacion | fp16, q8f16, fp8, int16, yd-q4mf16, q4f16, q4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafos `.onnx` con pesos externos `.onnx_data`) |

Precisiones publicadas y sus caracteristicas segun la model card:

| Precision | Tamano | Ejecucion | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 751 MB | GPU, CPU, WebGPU, WASM | 1.000 | 76,0 runs/s (GPU) | 1.093 MB |
| q8f16 | 587 MB | GPU, CPU, WebGPU, WASM | 1.000 | 61,9 runs/s (GPU) | 869 MB |
| fp8 | 379 MB | TensorRT, CUDA | 0,964 | 79,5 runs/s | 871 MB |
| int16 | 975 MB | NPU, CPU, WebNN, WASM | 0,999 | no disponible | no disponible |
| yd-q4mf16 | 256 MB | GPU, CPU, WebGPU, WASM | 0,980 | 64,6 runs/s (GPU) | 487 MB |
| q4f16 | 500 MB | GPU, CPU, WebGPU, WASM | 0,964 | 70,1 runs/s (GPU) | 709 MB |
| q4 | 896 MB | CPU, WASM | 0,929 | 7,3 runs/s | 884 MB |

## Arquitectura y entrenamiento

El modelo base es SigLIP 2 en configuracion base con patch de 16x16 y resolucion de entrada 224x224. SigLIP 2 es un modelo de vision-lenguaje contrastivo: consta de un codificador de imagenes (ViT) y un codificador de texto entrenados conjuntamente con una funcion de perdida sigmoidea (en lugar del softmax de CLIP), lo que permite clasificacion zero-shot y recuperacion imagen-texto mediante similitud de embeddings.

Este repositorio solo contiene la conversion a ONNX y la cuantizacion de ese checkpoint; no aporta entrenamiento nuevo. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de ajuste adicionales (RLHF/DPO no aplica a un modelo contrastivo). La innovacion tecnica destacable del repositorio es la precision `yd-q4mf16` ("Youni Dynamic"), una cuantizacion dinamica de 4,85 bits de media con computo en float16, y la inclusion de variantes especificas para distintos backends (FP8 E4M3 W8A8 para TensorRT/CUDA, int16 A16W8 para NPU/WebNN/WASM).

## Capacidades

- Clasificacion de imagenes zero-shot: asignar etiquetas arbitrarias en texto a una imagen sin reentrenamiento.
- Recuperacion texto-imagen e imagen-texto mediante embeddings contrastivos.
- Extraccion de embeddings de imagen y de texto por separado (componentes independientes en el grafo ONNX).
- Ejecucion en navegador via onnxruntime-web con WebGPU o WASM (requiere onnxruntime-web 1.30 o superior para WebGPU).
- Ejecucion en Python, C++ y C# mediante ONNX Runtime.
- Despliegue en NPU y WebNN con la variante int16.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto libre.
- Capacidades multilingues: no disponible (depende del codificador de texto del modelo base).

## Casos de uso

- Clasificacion de imagenes zero-shot en produccion: etiquetar imagenes con categorias definidas en tiempo de ejecucion (por ejemplo, moderacion de contenido o triaje de imagenes) sin entrenar un clasificador especifico, usando la precision q8f16 o yd-q4mf16 para reducir memoria.
- Busqueda semantica de imagenes: indexar embeddings de imagen y consultar con texto mediante similitud coseno, util en catalogos de producto o archivos multimedia.
- Ejecucion en navegador: integrar clasificacion de imagenes en una aplicacion web con onnxruntime-web y WebGPU, sin backend de servidor, usando las variantes fp16 o q8f16.
- Despliegue en dispositivos con NPU: usar la variante int16 (A16W8) en hardware con acelerador neuronal o WebNN para clasificacion en el borde.
- Servicio de inferencia de alto rendimiento en GPU: desplegar fp8 en TensorRT o CUDA para obtener el mayor throughput medido (79,5 runs/s) con una fidelidad de 0,964.
- Pipelines de CPU sin GPU: emplear la variante q4 (7,3 runs/s) en entornos solo-CPU donde el tamano y el soporte WASM son prioritarios, asumiendo una fidelidad de 0,929.
- Filtrado y deduplicacion de datasets: generar embeddings de imagen para agrupar o deduplicar grandes colecciones antes de entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, ImageNet zero-shot, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad, velocidad y memoria de las conversiones ONNX, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Fidelidad (coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|
| fp16 | 1.000 | 76,0 runs/s (GPU) | 1.093 MB |
| q8f16 | 1.000 | 61,9 runs/s (GPU) | 869 MB |
| fp8 | 0,964 | 79,5 runs/s | 871 MB |
| int16 | 0,999 | no disponible | no disponible |
| yd-q4mf16 | 0,980 | 64,6 runs/s (GPU) | 487 MB |
| q4f16 | 0,964 | 70,1 runs/s (GPU) | 709 MB |
| q4 | 0,929 | 7,3 runs/s | 884 MB |

Nota: la velocidad y memoria de fp8 son su ganancia sobre fp16 en TensorRT aplicada a la fila de fp16; una celda vacia indica que no se midio en las condiciones de esa precision.

## Requisitos de hardware

- VRAM estimada: entre 256 MB (yd-q4mf16) y 975 MB (int16) de pesos; el proceso completo consume entre 487 MB (yd-q4mf16) y 1.093 MB (fp16) en carga ligera.
- GPU recomendadas: cualquier GPU con CUDA para fp16/q8f16/q4f16/fp8; TensorRT para fp8. Los datos se midieron en una RTX 4070 Ti (12 GB).
- Cabe en GPU de consumo: si, con amplio margen; incluso GPUs de gama baja pueden ejecutar las variantes de 4 y 8 bits.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web (WebGPU/WASM, version 1.30+ para WebGPU), TensorRT (fp8), WebNN y NPU (int16).
- Latencia y throughput: 61,9 a 79,5 runs/s en GPU segun precision; 7,3 runs/s en CPU con q4 (medido en un i7-8700K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/siglip2-base-patch16-224-ONNX | base (ViT-B/16, 224) | no disponible | fidelidad 0,929-1.000 vs fp32; 61,9-79,5 runs/s GPU | apache-2.0 | Hugging Face, ONNX |
| google/siglip2-base-patch16-224 | base (ViT-B/16, 224) | no disponible | referencia fp32 del repo | apache-2.0 | Hugging Face, PyTorch |
| CLIP ViT-B/32 (OpenAI) | base | no disponible | inferior a SigLIP 2 en zero-shot segun la literatura | MIT (no confirmado en esta busqueda) | Hugging Face, PyTorch |

No se dispone en la informacion proporcionada de cifras de benchmarks que permitan una comparacion numerica de rendimiento entre estos modelos; la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo es de vision-lenguaje contrastivo, no generativo: no produce texto ni razona; no debe usarse para tareas de generacion.
- La cuantizacion introduce perdida de fidelidad: q4 baja a 0,929 y fp8/q4f16 a 0,964 respecto a float32; en tareas sensibles conviene usar fp16 o q8f16.
- Los grafos float32 de referencia no estan publicados; solo las variantes cuantizadas.
- En navegador, la importacion simple `onnxruntime-web` usa un proveedor WebGPU antiguo en el que las capas de 8 bits no cargan y algunos grafos fp16 dan salidas incorrectas; es necesario `onnxruntime-web/webgpu` 1.30 o superior.
- Los datos de velocidad y memoria se midieron en un unico hardware (RTX 4070 Ti + i7-8700K) y con carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No se detallan sesgos conocidos, cobertura de idiomas ni limitaciones del codificador de texto en la informacion disponible.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero conviene verificar las condiciones del checkpoint original de Google.
- El repositorio tiene 91 descargas y 0 likes; es una conversion de terceros, no oficial de Google.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/siglip2-base-patch16-224-ONNX
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
